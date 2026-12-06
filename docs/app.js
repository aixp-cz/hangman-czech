/* Šibenice: uživatelské rozhraní. Jádro hadače je v engine.js (globální objekt Sib). */
(function () {
  'use strict';

  var LABELS = { common_hunspell: 'běžná slova', hunspell_nouns: 'velký slovník' };
  function listLabel(k) { return LABELS[k] || k; }
  var $ = function (id) { return document.getElementById(id); };
  var data = null;          // {lists: {...}}
  var prepCache = {};       // klíč -> prep
  var evalCache = {};       // klíč|délka -> Uint8Array chyb
  var worker = null, workerFailed = false, reqId = 0, pending = {};

  /* ---------- pomocné ---------- */
  function plural(n, one, few, many) { return n === 1 ? one : (n >= 2 && n <= 4 ? few : many); }
  function chyb(n) { return n + ' ' + plural(n, 'chybu', 'chyby', 'chyb'); }
  function zbyva(n) { return n + ' ' + plural(n, 'chyba', 'chyby', 'chyb'); }
  function fmt(n) { return n.toLocaleString('cs-CZ'); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }

  function settings() {
    var diak = document.querySelector('input[name=diak]:checked').value;
    var ch = document.querySelector('input[name=ch]:checked').value;
    return { list: $('list-select').value, merged: diak === 'merged', chOne: ch === 'one', limit: parseInt($('limit-select').value, 10) };
  }
  function currentRules() { var s = settings(); return Sib.makeRules(s); }
  function prepKey(s) { return s.list + '|' + (s.merged ? 'm' : 's') + (s.chOne ? '1' : '2'); }
  function getPrep() {
    var s = settings(), k = prepKey(s);
    if (!prepCache[k]) prepCache[k] = Sib.prepare(data.lists[s.list], Sib.makeRules(s));
    return prepCache[k];
  }
  function tokLabel(rules, id) { return rules.alphabet[id]; }

  /* ---------- šibenice (SVG) ---------- */
  var PARTS = [
    '<line x1="20" y1="225" x2="120" y2="225"/>', '<line x1="50" y1="225" x2="50" y2="25"/>',
    '<line x1="50" y1="25" x2="140" y2="25"/>', '<line x1="50" y1="60" x2="85" y2="25"/>',
    '<line x1="140" y1="25" x2="140" y2="55"/>', '<circle cx="140" cy="70" r="15"/>',
    '<line x1="140" y1="85" x2="140" y2="145"/>', '<line x1="140" y1="100" x2="115" y2="128"/>',
    '<line x1="140" y1="100" x2="165" y2="128"/>', '<line x1="140" y1="145" x2="118" y2="185"/>',
    '<line x1="140" y1="145" x2="162" y2="185"/>',
    '<path stroke-width="3" d="M133 64l5 5m0-5l-5 5m14-5l5 5m0-5l-5 5M134 77q6-4 12 0"/>'
  ];
  function drawGallows(svg, misses, limit) {
    var n = misses >= limit ? PARTS.length : Math.floor(misses * PARTS.length / limit);
    if (misses > 0 && n < 1) n = 1;
    var h = '', i;
    for (i = 0; i < n; i++) h += '<g class="g' + (i >= 4 ? ' p' : '') + '">' + PARTS[i] + '</g>';
    svg.innerHTML = h;
    svg.setAttribute('aria-label', 'Šibenice: ' + misses + ' z ' + limit + ' povolených chyb');
  }

  /* ---------- vzor slova ---------- */
  function renderPattern(box, rules, shown, cls) {
    clear(box);
    shown.forEach(function (id) {
      var s = el('span', 'slot' + (id === -1 ? '' : (id >= 0 && rules.alphabet[id].length > 1 ? ' wide' : '')) + (cls || ''));
      if (id >= 0) s.textContent = rules.alphabet[id];
      box.appendChild(s);
    });
    box.setAttribute('aria-label', 'Slovo: ' + shown.map(function (id) { return id >= 0 ? rules.alphabet[id] : 'neodkryto'; }).join(', '));
  }

  /* ---------- hodnocení celých seznamů (Worker s nouzovým během v hlavním vlákně) ---------- */
  function getWorker() {
    if (worker || workerFailed) return worker;
    try {
      worker = new Worker('worker.js');
      worker.onmessage = function (e) {
        var d = e.data, p = pending[d.id];
        if (!p) return;
        if (d.done) { delete pending[d.id]; p.resolve(); } else { evalCache[p.key + '|' + d.length] = d.misses; }
      };
      worker.onerror = function () {
        workerFailed = true; worker = null;
        Object.keys(pending).forEach(function (id) { var p = pending[id]; delete pending[id]; p.fallback(); });
      };
    } catch (err) { workerFailed = true; worker = null; }
    return worker;
  }

  function ensureEval(lengths) {
    var s = settings(), key = prepKey(s), prep = getPrep();
    var need = lengths.filter(function (L) { return prep.byLen[L] && !evalCache[key + '|' + L]; });
    if (!need.length) return Promise.resolve();
    function inMain() {
      return new Promise(function (resolve) {
        var i = 0;
        (function step() {
          if (i >= need.length) return resolve();
          var L = need[i++];
          evalCache[key + '|' + L] = Sib.evalLength(prep, L);
          setTimeout(step, 0);
        })();
      });
    }
    var w = getWorker();
    if (!w) return inMain();
    return new Promise(function (resolve) {
      var id = ++reqId;
      pending[id] = { key: key, resolve: resolve, fallback: function () { inMain().then(resolve); } };
      w.postMessage({ id: id, words: data.lists[s.list], rules: { merged: s.merged, chOne: s.chOne, limit: s.limit }, lengths: need });
    });
  }
  function evalOf(L) { return evalCache[prepKey(settings()) + '|' + L]; }

  /* ---------- režim 1: stroj hádá ---------- */
  var m1 = null;

  function m1Reset() {
    m1 = null;
    $('m1-game').hidden = true;
    $('m1-form').hidden = false;
    $('m1-err').hidden = true;
    $('m1-word').value = '';
  }

  function m1Start(ev) {
    ev.preventDefault();
    var rules = currentRules(), prep = getPrep();
    var raw = $('m1-word').value, ids = Sib.tokenize(raw, rules), err = $('m1-err');
    if (!raw.trim()) { err.textContent = 'Zadejte slovo.'; err.hidden = false; return; }
    if (!ids) { err.textContent = 'Slovo smí obsahovat jen písmena české abecedy' + (rules.merged ? '' : ' (diakritika je nastavena „zvlášť“, běžná písmena jiných jazyků se nepřijímají)') + '.'; err.hidden = false; return; }
    if (ids.length < 2 || ids.length > Sib.MAX_LEN) { err.textContent = 'Slovo musí mít 2 až ' + Sib.MAX_LEN + ' písmen.'; err.hidden = false; return; }
    err.hidden = true;
    m1 = {
      secret: ids, rules: rules, prep: prep, guesser: new Sib.Guesser(prep, ids.length),
      shown: Array.apply(null, Array(ids.length)).map(function () { return -1; }),
      misses: 0, steps: 0, over: false, used: []
    };
    $('m1-word').value = '';
    $('m1-form').hidden = true;
    $('m1-game').hidden = false;
    clear($('m1-log'));
    $('m1-result').hidden = true;
    $('m1-status').textContent = 'Stroj vidí jen to, že slovo má ' + ids.length + ' ' + plural(ids.length, 'políčko', 'políčka', 'políček') + '.';
    m1Render();
    $('m1-next').focus();
  }

  function m1Render() {
    var rules = m1.rules;
    renderPattern($('m1-pattern'), rules, m1.shown);
    $('m1-counter').textContent = 'Chyby stroje: ' + m1.misses + ' z ' + rules.limit;
    $('m1-used').textContent = m1.used.length ? 'Tipnutá písmena: ' + m1.used.map(function (u) { return u.label.toUpperCase() + (u.hit ? ' ✓' : ' ✗'); }).join(', ') : 'Zatím žádný tip.';
    drawGallows($('m1-svg'), m1.misses, rules.limit);
    $('m1-next').disabled = $('m1-finish').disabled = m1.over;
  }

  function positionsText(mask, len) {
    var p = [], j;
    for (j = 0; j < len; j++) if (mask & (1 << j)) p.push(j + 1);
    return p.join(', ');
  }

  function m1Step() {
    if (!m1 || m1.over) return;
    var rules = m1.rules, s = m1.guesser.next();
    // odpověď „hry“: jediné, co hadač dostane, je token a maska pozic
    var mask = Sib.maskOf(m1.secret, s.token), hit = mask !== 0, j;
    var after = m1.guesser.feed(s.token, mask);
    m1.steps++;
    if (hit) { for (j = 0; j < m1.secret.length; j++) if (mask & (1 << j)) m1.shown[j] = s.token; } else m1.misses++;
    var label = rules.alphabet[s.token];
    m1.used.push({ label: label, hit: hit });

    var li = el('li', hit ? 'hit' : 'miss');
    var head = el('span');
    head.appendChild(el('span', 'tag', 'Tip ' + m1.steps + ': „' + label.toUpperCase() + '“ – ' + (hit ? 'zásah' : 'chyba')));
    head.appendChild(document.createTextNode(hit ? ' (pozice ' + positionsText(mask, m1.secret.length) + ')' : ' (ve slově není)'));
    li.appendChild(head);
    var meta = el('span', 'meta');
    var t = s.blind
      ? 'Kandidátů před tipem: 0. Tohle slovo neznám, hádám naslepo (podle pevného pořadí četnosti písmen ve slovech stejné délky).'
      : 'Kandidátů před tipem: ' + fmt(s.before) + ', po tipu: ' + fmt(after) + '.';
    if (!s.blind && after === 0) t += ' Žádné slovo ze slovníku už nesedí, tohle slovo neznám, dál hádám naslepo.';
    else if (after > 0) t += ' Např.: ' + m1.guesser.samples(8).join(', ') + (after > 8 ? ', …' : '') + '.';
    meta.textContent = t;
    li.appendChild(meta);
    $('m1-log').appendChild(li);
    $('m1-status').textContent = 'Tip ' + m1.steps + ': „' + label.toUpperCase() + '“ – ' + (hit ? 'zásah.' : 'chyba.') + ' ' + (s.blind || after === 0 ? 'Stroj hádá naslepo.' : 'Zbývá kandidátů: ' + fmt(after) + '.');

    var won = m1.shown.every(function (x) { return x >= 0; });
    if (won || m1.misses >= rules.limit) { m1.over = true; m1Render(); m1Finish(won); } else m1Render();
  }

  function m1Finish(won) {
    var rules = m1.rules, prep = m1.prep, ids = m1.secret, L = ids.length, box = $('m1-result');
    var word = Array.prototype.map.call(ids, function (id) { return rules.alphabet[id]; }).join('');
    var text = (won ? 'Stroj uhodl slovo „' + word + '“ a udělal ' + chyb(m1.misses) + ' z ' + rules.limit + '.'
      : 'Stroj visí. Slovo „' + word + '“ neuhodl ani na ' + chyb(rules.limit) + '.');
    box.textContent = text;
    box.hidden = false;
    $('m1-status').textContent = text;
    var items = prep.byLen[L] || [], idx = -1, i, key = String.fromCharCode.apply(null, ids);
    for (i = 0; i < items.length; i++) if (String.fromCharCode.apply(null, items[i].ids) === key) { idx = i; break; }
    if (idx < 0) {
      box.textContent += ' Slovo ve zvoleném slovníku není, stroj ho tedy neměl šanci odvodit ze znalosti slov.';
      return;
    }
    ensureEval([L]).then(function () {
      var ev = evalOf(L), mine = ev[idx], harder = 0, k;
      for (k = 0; k < ev.length; k++) if (ev[k] > mine) harder++;
      var extra = ' Slovo je ve slovníku. Bez omezení počtu chyb by stroj udělal ' + chyb(mine) + '; ' + (harder ? 'hůř by si vedl u ' + fmt(harder) + ' z ' + fmt(ev.length) + ' slov délky ' + L + '.' : 'je to nejtěžší nebo stejně těžké slovo ze všech ' + fmt(ev.length) + ' slov délky ' + L + '.');
      if (m1 && m1.secret === ids) box.textContent += extra;
    });
  }

  function m1Finish_all() {
    while (m1 && !m1.over) m1Step();
  }

  /* ---------- režim 2: hádáte vy ---------- */
  var m2 = null, m2Token = 0;

  function m2FillLengths() {
    var prep = getPrep(), sel = $('m2-len'), prev = sel.value, L;
    clear(sel);
    var o = el('option', null, 'libovolná'); o.value = 'any'; sel.appendChild(o);
    for (L = 2; L < prep.byLen.length; L++) if (prep.byLen[L] && prep.byLen[L].length) {
      o = el('option', null, L + ' ' + plural(L, 'písmeno', 'písmena', 'písmen') + ' (' + fmt(prep.byLen[L].length) + ' slov)'); o.value = String(L); sel.appendChild(o);
    }
    if (prev && sel.querySelector('option[value="' + prev + '"]')) sel.value = prev;
  }

  function m2Reset() { m2Token++; m2 = null; $('m2-game').hidden = true; $('m2-busy').textContent = ''; $('m2-new').disabled = false; }

  function m2PickRandom(lengths) {
    var prep = getPrep(), all = [];
    lengths.forEach(function (L) { if (prep.byLen[L]) all = all.concat(prep.byLen[L]); });
    return all[Math.floor(Math.random() * all.length)];
  }

  function m2PickHard(lengths) {
    var prep = getPrep(), cand = [];
    lengths.forEach(function (L) {
      var ev = evalOf(L), items = prep.byLen[L];
      if (!ev) return;
      items.forEach(function (it, i) { cand.push({ it: it, m: ev[i] }); });
    });
    cand.sort(function (a, b) { return b.m - a.m; });
    var max = cand[0].m, n = 0;
    while (n < cand.length && cand[n].m === max) n++;
    n = Math.max(n, Math.min(12, cand.length));
    return cand[Math.floor(Math.random() * Math.min(n, 200))].it;
  }

  function m2New() {
    var prep = getPrep(), v = $('m2-len').value, hard = document.querySelector('input[name=diff]:checked').value === 'hard';
    var lengths = [], L;
    if (v === 'any') { for (L = 2; L < prep.byLen.length; L++) if (prep.byLen[L] && prep.byLen[L].length) lengths.push(L); } else lengths = [parseInt(v, 10)];
    if (!lengths.length) { $('m2-busy').textContent = 'Slovník neobsahuje žádná použitelná slova.'; return; }
    var tok = ++m2Token;
    $('m2-new').disabled = true;
    function go() {
      if (tok !== m2Token) return;
      var item = hard ? m2PickHard(lengths) : m2PickRandom(lengths);
      $('m2-busy').textContent = '';
      $('m2-new').disabled = false;
      m2Start(item);
    }
    if (hard) {
      $('m2-busy').textContent = 'Počítám, na kterých slovech by stroj udělal nejvíc chyb…';
      ensureEval(lengths).then(go);
    } else go();
  }

  function m2Start(item) {
    var rules = currentRules();
    m2 = { item: item, ids: item.ids, rules: rules, shown: Array.apply(null, Array(item.ids.length)).map(function () { return -1; }), misses: 0, done: {}, over: false };
    var kb = $('m2-keys');
    clear(kb);
    rules.display.forEach(function (t) {
      var id = rules.index[t];
      var b = el('button', null, t);
      b.type = 'button';
      b.setAttribute('data-id', id);
      b.setAttribute('aria-label', 'písmeno ' + t);
      b.addEventListener('click', function () { m2Guess(id); });
      kb.appendChild(b);
    });
    $('m2-game').hidden = false;
    $('m2-result').hidden = true;
    $('m2-status').textContent = 'Nové slovo má ' + item.ids.length + ' ' + plural(item.ids.length, 'políčko', 'políčka', 'políček') + '. Můžete tipovat.';
    m2Render();
  }

  function m2Render() {
    renderPattern($('m2-pattern'), m2.rules, m2.shown, '');
    $('m2-counter').textContent = 'Vaše chyby: ' + m2.misses + ' z ' + m2.rules.limit;
    drawGallows($('m2-svg'), m2.misses, m2.rules.limit);
  }

  function m2Guess(id) {
    if (!m2 || m2.over || m2.done[id]) return;
    var rules = m2.rules, mask = Sib.maskOf(m2.ids, id), hit = mask !== 0, j, label = rules.alphabet[id];
    m2.done[id] = 1;
    var b = $('m2-keys').querySelector('button[data-id="' + id + '"]');
    b.disabled = true; b.className = hit ? 'hit' : 'miss';
    b.setAttribute('aria-label', 'písmeno ' + label + (hit ? ', je ve slově' : ', není ve slově'));
    if (hit) { for (j = 0; j < m2.ids.length; j++) if (mask & (1 << j)) m2.shown[j] = id; } else m2.misses++;
    var won = m2.shown.every(function (x) { return x >= 0; });
    var lost = m2.misses >= rules.limit;
    var msg = 'Písmeno „' + label.toUpperCase() + '“: ' + (hit ? 'zásah.' : 'není ve slově.') + (won || lost ? '' : ' Zbývá ' + zbyva(rules.limit - m2.misses) + '.');
    if (won || lost) {
      m2.over = true;
      Array.prototype.forEach.call($('m2-keys').querySelectorAll('button'), function (x) { x.disabled = true; });
      var word = Array.prototype.map.call(m2.ids, function (x) { return rules.alphabet[x]; }).join('');
      if (lost) { m2.shown = Array.prototype.slice.call(m2.ids); }
      msg += won ? ' Uhodli jste slovo „' + word + '“ na ' + chyb(m2.misses) + '.' : ' Visíte. Slovo bylo „' + word + '“.';
      var mm = Sib.playMisses(getPrep(), m2.ids);
      var r = $('m2-result');
      r.textContent = (won ? 'Uhodli jste slovo „' + word + '“ na ' + chyb(m2.misses) + '.' : 'Visíte. Slovo bylo „' + word + '“.') +
        ' Stroj by na něm udělal ' + chyb(mm) + (mm >= rules.limit ? ' (při tomto limitu by také visel)' : '') + '.';
      r.hidden = false;
    }
    m2Render();
    if (lost) renderPattern($('m2-pattern'), rules, m2.shown, ' show');
    $('m2-status').textContent = msg;
  }

  /* ---------- načtení, nastavení, záložky ---------- */
  function onSettingsChange() {
    if (!data) return;
    var prep = getPrep(), s = settings();
    $('list-info').textContent = 'Slovník „' + listLabel(s.list) + '“: ' + fmt(prep.count) + ' ' + plural(prep.count, 'slovo', 'slova', 'slov') + ' po úpravě podle pravidel' + (prep.skipped ? ' (' + fmt(prep.skipped) + ' vynecháno, nevyhovují délkou nebo znaky)' : '') + '.';
    m1Reset(); m2Reset(); m2FillLengths();
  }

  function selectTab(n) {
    [1, 2].forEach(function (i) {
      var on = i === n;
      $('tab-' + i).setAttribute('aria-selected', on ? 'true' : 'false');
      $('tab-' + i).tabIndex = on ? 0 : -1;
      $('mode-' + i).hidden = !on;
    });
  }

  function init() {
    selectTab(1);
    [1, 2].forEach(function (i) {
      $('tab-' + i).addEventListener('click', function () { selectTab(i); });
      $('tab-' + i).addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { var n = i === 1 ? 2 : 1; selectTab(n); $('tab-' + n).focus(); }
      });
    });
    $('m1-form').addEventListener('submit', m1Start);
    $('m1-show').addEventListener('change', function () { $('m1-word').type = this.checked ? 'text' : 'password'; });
    $('m1-next').addEventListener('click', m1Step);
    $('m1-finish').addEventListener('click', m1Finish_all);
    $('m1-new').addEventListener('click', function () { m1Reset(); $('m1-word').focus(); });
    $('m2-new').addEventListener('click', m2New);
    ['list-select', 'limit-select'].forEach(function (id) { $(id).addEventListener('change', onSettingsChange); });
    Array.prototype.forEach.call(document.querySelectorAll('input[name=diak], input[name=ch]'), function (r) { r.addEventListener('change', onSettingsChange); });
    document.addEventListener('keydown', function (e) {
      if (!m2 || m2.over || $('mode-2').hidden || e.ctrlKey || e.metaKey || e.altKey) return;
      var t = e.target && e.target.tagName;
      if (t === 'INPUT' || t === 'SELECT' || t === 'TEXTAREA') return;
      var k = e.key.toLowerCase(), id = m2.rules.index[k];
      if (id !== undefined && e.key.length === 1) m2Guess(id);
    });

    fetch('data/words.json').then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (d) {
      data = d;
      var sel = $('list-select');
      clear(sel);
      Object.keys(d.lists).forEach(function (name) {
        var o = el('option', null, listLabel(name) + ' (' + fmt(d.lists[name].length) + ')'); o.value = name; sel.appendChild(o);
      });
      onSettingsChange();
    }).catch(function (err) {
      $('list-info').textContent = 'Slovník se nepodařilo načíst (' + err.message + '). Hra potřebuje soubor data/words.json a spuštění přes webový server.';
      $('m1-form').querySelector('button').disabled = true;
      $('m2-new').disabled = true;
    });
  }

  init();
})();
