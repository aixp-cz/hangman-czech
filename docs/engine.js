/* Šibenice: jádro hry a greedy hadače. Používá stránka, Web Worker i Node (testy). */
(function (root) {
  'use strict';

  var ALPHA_SEP = ['a', 'á', 'b', 'c', 'č', 'd', 'ď', 'e', 'é', 'ě', 'f', 'g', 'h', 'i', 'í', 'j', 'k', 'l', 'm',
    'n', 'ň', 'o', 'ó', 'p', 'q', 'r', 'ř', 's', 'š', 't', 'ť', 'u', 'ú', 'ů', 'v', 'w', 'x', 'y', 'ý', 'z', 'ž'];
  var ALPHA_MERGED = 'abcdefghijklmnopqrstuvwxyz'.split('');
  var MAX_LEN = 28;
  var COMBINING = new RegExp('[' + String.fromCharCode(0x300) + '-' + String.fromCharCode(0x36f) + ']', 'g');

  /* opts: {merged: bool, chOne: bool, limit: int} */
  function makeRules(opts) {
    var alphabet = (opts.merged ? ALPHA_MERGED : ALPHA_SEP).slice();
    if (opts.chOne) alphabet.splice(alphabet.indexOf('h') + 1, 0, 'ch');
    var display = alphabet.slice();               // české pořadí pro klávesnici
    alphabet.sort();                               // id tokenů = pořadí podle kódu znaku (remízy jako v Pythonu)
    var index = {};
    alphabet.forEach(function (t, i) { index[t] = i; });
    return { merged: !!opts.merged, chOne: !!opts.chOne, limit: opts.limit || 8, alphabet: alphabet, display: display, index: index };
  }

  function normalize(word, rules) {
    var w = String(word).trim().toLowerCase();
    if (rules.merged) w = w.normalize('NFD').replace(COMBINING, '').normalize('NFC');
    return w;
  }

  /* Převod slova na pole id tokenů (Uint8Array), nebo null, když obsahuje cizí znak. */
  function tokenize(word, rules) {
    var w = normalize(word, rules), out = [], i = 0, id;
    while (i < w.length) {
      if (rules.chOne && w[i] === 'c' && w[i + 1] === 'h') { out.push(rules.index.ch); i += 2; continue; }
      id = rules.index[w[i]];
      if (id === undefined) return null;
      out.push(id); i++;
    }
    return new Uint8Array(out);
  }

  /* Připraví slovník: odstraní duplicity (po sloučení diacritiky), rozdělí podle délky. */
  function prepare(words, rules) {
    var seen = Object.create(null), byLen = [], count = 0, skipped = 0, i, w, ids, key;
    for (i = 0; i < words.length; i++) {
      w = String(words[i]).trim().toLowerCase();
      ids = tokenize(w, rules);
      if (!ids || ids.length < 2 || ids.length > MAX_LEN) { skipped++; continue; }
      key = String.fromCharCode.apply(null, ids);
      if (seen[key]) continue;
      seen[key] = 1;
      (byLen[ids.length] || (byLen[ids.length] = [])).push({ w: w, ids: ids });
      count++;
    }
    return { rules: rules, byLen: byLen, count: count, skipped: skipped, _freq: {} };
  }

  var stamp = new Int32Array(64), stampN = 0;

  /* počet kandidátů obsahujících každý token */
  function countTokens(cands, counts) {
    var i, j, t, ids;
    counts.fill(0);
    for (i = 0; i < cands.length; i++) {
      ids = cands[i].ids || cands[i];
      stampN++;
      for (j = 0; j < ids.length; j++) {
        t = ids[j];
        if (stamp[t] !== stampN) { stamp[t] = stampN; counts[t]++; }
      }
    }
  }

  /* největší počet; remíza = nižší id (abecedně) */
  function pickBest(counts, guessed, n) {
    var best = -1, bc = 0, t;
    for (t = 0; t < n; t++) if (!guessed[t] && counts[t] > bc) { bc = counts[t]; best = t; }
    return best;
  }

  /* maska pozic, na kterých je token v poli ids */
  function maskOf(ids, tok) {
    var m = 0, j;
    for (j = 0; j < ids.length; j++) if (ids[j] === tok) m |= (1 << j);
    return m;
  }

  /* Pevné pořadí podle četnosti písmen ve slovech dané délky (záloha, když slovo neznáme). */
  function freqOrder(prep, length) {
    if (prep._freq[length]) return prep._freq[length];
    var pool = prep.byLen[length] && prep.byLen[length].length ? prep.byLen[length] : [].concat.apply([], prep.byLen.filter(Boolean));
    var counts = new Int32Array(64), n = prep.rules.alphabet.length, order = [], t;
    countTokens(pool, counts);
    for (t = 0; t < n; t++) order.push(t);
    order.sort(function (a, b) { return counts[b] - counts[a] || a - b; });
    prep._freq[length] = order;
    return order;
  }

  /*
   * Hadač. Zná jen délku, slovník, pravidla a to, co mu hra sdělila přes feed()
   * (tipnutý token a maska pozic). Tajné slovo nikdy nedostane.
   */
  function Guesser(prep, length) {
    this.prep = prep;
    this.length = length;
    this.n = prep.rules.alphabet.length;
    this.cands = (prep.byLen[length] || []).slice();
    this.guessed = new Uint8Array(64);
    this.counts = new Int32Array(64);
  }

  Guesser.prototype.next = function () {
    var before = this.cands.length, tok = -1, blind = false;
    if (before) {
      countTokens(this.cands, this.counts);
      tok = pickBest(this.counts, this.guessed, this.n);
    }
    if (tok < 0) {
      blind = true;
      var order = freqOrder(this.prep, this.length), i;
      for (i = 0; i < order.length; i++) if (!this.guessed[order[i]]) { tok = order[i]; break; }
    }
    return { token: tok, before: before, blind: blind };
  };

  Guesser.prototype.feed = function (tok, mask) {
    this.guessed[tok] = 1;
    var out = [], i, c;
    for (i = 0; i < this.cands.length; i++) {
      c = this.cands[i];
      if (maskOf(c.ids, tok) === mask) out.push(c);
    }
    this.cands = out;
    return out.length;
  };

  Guesser.prototype.samples = function (max) {
    var n = this.cands.length, out = [], step, i;
    if (!n) return out;
    step = Math.max(1, Math.floor(n / max));
    for (i = 0; i < n && out.length < max; i += step) out.push(this.cands[i].w);
    return out;
  };

  /* Odehraje celou hru greedy hadače proti tajnému slovu (ids); vrátí počet chyb. */
  function playMisses(prep, ids, limit) {
    var g = new Guesser(prep, ids.length), misses = 0, revealed = 0, full = ids.length >= 31 ? -1 : (1 << ids.length) - 1, s, m;
    limit = limit || 1e9;
    while (revealed !== full && misses < limit) {
      s = g.next();
      m = maskOf(ids, s.token);
      g.feed(s.token, m);
      if (m) revealed |= m; else misses++;
    }
    return misses;
  }

  /*
   * Greedy hadač proti všem slovům dané délky najednou: rekurzivní dělení kandidátů
   * podle vzoru výskytu tipnutého tokenu. Vrací Uint8Array chyb (bez limitu), zarovnané
   * s prep.byLen[length]. Tipy jsou stejné jako u Guesser.
   */
  function evalLength(prep, length) {
    var items = prep.byLen[length] || [], N = items.length, res = new Uint8Array(N), n = prep.rules.alphabet.length;
    if (!N) return res;
    var all = new Int32Array(N), i;
    for (i = 0; i < N; i++) all[i] = i;
    var counts = new Int32Array(64);

    function rec(idxs, guessed, misses) {
      var k = idxs.length, j;
      if (k === 1) { res[idxs[0]] = Math.min(255, misses); return; }
      var cs = new Array(k);
      for (j = 0; j < k; j++) cs[j] = items[idxs[j]].ids;
      countTokens(cs, counts);
      var tok = pickBest(counts, guessed, n);
      if (tok < 0) { for (j = 0; j < k; j++) res[idxs[j]] = Math.min(255, misses); return; }
      var groups = new Map(), m, g;
      for (j = 0; j < k; j++) {
        m = maskOf(cs[j], tok);
        g = groups.get(m);
        if (!g) groups.set(m, g = []);
        g.push(idxs[j]);
      }
      var ng = new Uint8Array(guessed);
      ng[tok] = 1;
      groups.forEach(function (arr, mask) { rec(arr, ng, misses + (mask === 0 ? 1 : 0)); });
    }
    rec(Array.prototype.slice.call(all), new Uint8Array(64), 0);
    return res;
  }

  var api = {
    makeRules: makeRules, normalize: normalize, tokenize: tokenize, prepare: prepare, Guesser: Guesser,
    maskOf: maskOf, playMisses: playMisses, evalLength: evalLength, freqOrder: freqOrder, MAX_LEN: MAX_LEN
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Sib = api;
})(typeof self !== 'undefined' ? self : this);
