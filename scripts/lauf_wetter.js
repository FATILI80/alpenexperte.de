// Führt die neuen Server-Bausteine auf dem GitHub-Runner gegen die echten Quellen aus und speichert die Antworten
const fs = require('fs'), path = require('path'), W = require('../api/wetter.js'), N = require('../api/warnung.js');
const aus = process.argv[2]; fs.mkdirSync(aus, { recursive: true });
const ruf = (f, query) => new Promise((ok) => { const h = {}, r = { setHeader: (k, v) => { h[k] = v; }, status(c) { this.c = c; return this; }, json(o) { ok({ code: this.c, h, o }); } }; f({ query }, r); });
(async () => {
  const L = { firstalm: { ort: 'firstalm' }, drei: { ort: 'schliersee,firstalm,rotwand' }, foehn: { ort: 'bozen,innsbruck' }, regen: { ort: 'firstalm,brecherspitz' }, r23: { punkt: '47.6685,11.9091,1461' }, m22: { punkt: '47.602,11.8549,1672' }, falsch: { ort: 'paris' }, weit: { punkt: '45,11,1000' } };
  const log = [];
  for (const k in L) { const t = Date.now(), a = await ruf(W, L[k]); fs.writeFileSync(path.join(aus, k + '.json'), JSON.stringify(a.o)); log.push(k + ' ' + a.code + ' ' + (Date.now() - t) + ' ms ' + JSON.stringify(a.o).length + ' Zeichen ' + JSON.stringify(a.h) + ' ' + ((a.o[0] || a.o).hinweis || (a.o.fehler || ''))); }
  const w = await ruf(N, {}); fs.writeFileSync(path.join(aus, 'warnung.json'), JSON.stringify(w.o, null, 1)); log.push('warnung ' + w.code + ' ' + w.o.warnungen.length);
  fs.writeFileSync(path.join(aus, 'log.txt'), log.join('\n')); console.log(log.join('\n'));
})();
