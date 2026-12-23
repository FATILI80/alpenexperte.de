const fs = require('fs'), path = require('path'), W = require('../api/wetter.js'), N = require('../api/warnung.js');
const aus = process.argv[2]; fs.mkdirSync(aus, { recursive: true });
const ruf = (f, query) => new Promise((ok) => { const h = {}, r = { setHeader: (k, v) => { h[k] = v; }, status(c) { this.c = c; return this; }, json(o) { ok({ code: this.c, h, o }); } }; f({ query }, r); });
(async () => {
  const L = { firstalm: { ort: 'firstalm' }, vier: { ort: 'schliersee,firstalm,rotwand,brecherspitz' }, drei: { ort: 'schliersee,firstalm,rotwand' }, foehn: { ort: 'bozen,innsbruck' }, regen: { ort: 'firstalm,brecherspitz' }, rotwand: { ort: 'rotwand' }, schliersee: { ort: 'schliersee' }, spitzingsee: { ort: 'spitzingsee' }, r23: { punkt: '47.669,11.909,1461' } };
  const log = [];
  for (const k in L) { const t = Date.now(), a = await ruf(W, L[k]); fs.writeFileSync(path.join(aus, k + '.json'), JSON.stringify(a.o)); log.push(k + ' ' + a.code + ' ' + (Date.now() - t) + ' ms ' + JSON.stringify(a.o).length + ' ' + a.h['Cache-Control'] + ' ' + ((a.o[0] || a.o).hinweis || a.o.fehler || 'ok')); }
  fs.writeFileSync(path.join(aus, 'warnung.json'), JSON.stringify((await ruf(N, {})).o));
  for (const n of ['brecherspitz', 'firstalm', 'rodelstatus', 'lawine']) { try { const r = await fetch('https://alpenexperte.de/api/' + n); fs.writeFileSync(path.join(aus, 'alt_' + n + '.json'), await r.text()); } catch (e) { log.push(n + ' ' + e.message); } }
  fs.writeFileSync(path.join(aus, 'log.txt'), log.join('\n')); console.log(log.join('\n'));
})();
