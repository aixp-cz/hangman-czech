/* Web Worker: spočítá chyby greedy hadače pro všechna slova zadaných délek. */
importScripts('engine.js');

self.onmessage = function (e) {
  var d = e.data;
  var rules = Sib.makeRules(d.rules);
  var prep = Sib.prepare(d.words, rules);
  d.lengths.forEach(function (len) {
    if (!prep.byLen[len]) return;
    var res = Sib.evalLength(prep, len);
    self.postMessage({ id: d.id, length: len, misses: res }, [res.buffer]);
  });
  self.postMessage({ id: d.id, done: true });
};
