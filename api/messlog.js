// Unsere stündlichen Mitschriften aus dem öffentlichen Branch "messlog":
// messlog.csv   – Open-Meteo gegen LfU-Messung (Schneehöhe Spitzingsee Freiland, 1.100 m) und Modell-Niederschlag Obere Firstalm
// modelllog.csv – seit 23.12.2026: unsere Vorhersage aus DWD ICON-D2 für Spitzingsee, Obere Firstalm und Brecherspitz (davor stand das Modell von Open-Meteo in messlog.csv/dwdlog.csv)
// dwdlog.csv    – seit 20.12.2026: DWD-Vorhersage (MOSMIX) und Open-Meteo in Messhöhe Brecherspitz, gemessener Niederschlag DWD 04617 Obere Firstalm (Spalte am 31.12.2026 berichtigt: bis dahin stand dort die Vorhersage)
// inversion.csv – seit 20.12.2026: gemessene Temperatur Spitzingsee (1.100 m) und Brecherspitz (ca. 1.625 m), stündlich
// lawine.csv    – Gefahrenstufe Lawinenwarndienst Bayern, Region DE-BY-42, je Tag
// 30 Minuten Cache.
const RAW = 'https://raw.githubusercontent.com/FATILI80/alpenexperte.de/messlog/';
async function csv(name) {
  const r = await fetch(RAW + name); if (!r.ok) return [];
  const t = (await r.text()).trim().split('\n'), k = t[0].split(',');
  return t.slice(1).map((l) => { const v = l.split(','), o = {}; k.forEach((n, i) => { o[n] = v[i] === '' ? null : v[i]; }); return o; });
}
const n = (x) => (x == null || x === '' || isNaN(+x) ? null : +x);
const sicher = async (f) => { try { return await f(); } catch (e) { return []; } };
// ?reihe=<name>: unsere Messreihen als CSV, auch zum Herunterladen auf der Methodenseite (über unseren Server, damit Besucher GitHub nicht direkt aufrufen).
// Bewusst hier und nicht als eigene Datei: Vercel erlaubt im Hobby-Tarif höchstens 12 Funktionen im Ordner api.
const REIHEN = { schneegrenze: 'schneegrenze/schneegrenze.csv', seeeis: 'seeeis/seeeis.csv', seetemp: 'seetemp/seetemp.csv',
  messlog: 'messlog/messlog.csv', modelllog: 'messlog/modelllog.csv', dwdlog: 'messlog/dwdlog.csv', inversion: 'messlog/inversion.csv', sonne: 'messlog/sonne.csv', staub: 'messlog/staub.csv', spanne: 'messlog/spanne.csv', schneewasser: 'messlog/schneewasser.csv' };
async function reihe(name, res) {
  if (!REIHEN[name]) return res.status(404).json({ fehler: 'unbekannte Reihe' });
  try {
    const r = await fetch('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/' + REIHEN[name]); if (!r.ok) throw new Error(r.status);
    const t = await r.text(); res.setHeader('Content-Type', 'text/csv; charset=utf-8'); res.setHeader('Content-Disposition', `inline; filename="alpenexperte-${name}.csv"`); res.setHeader('Cache-Control', 'public, s-maxage=3600, stale-while-revalidate=86400'); return res.status(200).send(t);
  } catch (e) { res.setHeader('Cache-Control', 'no-store'); return res.status(503).json({ fehler: 'gerade nicht erreichbar' }); }
}
module.exports = async (req, res) => {
  if (req.query && req.query.reihe) return reihe(req.query.reihe, res);
  const [ml, dl, iv, lw, md] = await Promise.all(['messlog.csv', 'dwdlog.csv', 'inversion.csv', 'lawine.csv', 'modelllog.csv'].map((d) => sicher(() => csv(d))));
  const D2 = {}; md.forEach((o) => { D2[o.abruf_utc] = o; });
  const d2 = (o, k) => (D2[o.abruf_utc] ? n(D2[o.abruf_utc][k]) : null), oder = (a, b) => (a != null ? a : b);
  // Schneefall aus dem DWD-Modell kommt als Wasserwert (mm); 1 mm entspricht bei frischem Schnee grob 1 cm
  const schnee = ml.map((o) => ({ t: o.abruf_utc, ms: n(o.mess_schnee), mod_s: oder(d2(o, 'spitzingsee_schneehoehe_cm'), n(o.spitzingsee_modell_schneehoehe_cm)), sf: oder(d2(o, 'spitzingsee_schnee_1h_mm'), n(o.spitzingsee_modell_schnee_letzte_std_cm)) })).filter((o) => o.ms != null && o.mod_s != null);
  // Gemessen wird in MEZ (ganzjährig UTC+1), vorhergesagt in UTC: Messung der gleichen Stunde heraussuchen (bis 25.12.2026 war der Vergleich um eine Stunde versetzt)
  const MESS = {}; iv.forEach((o) => { MESS[o.zeit_mez] = n(o.brecherspitz_temp); });
  dl.forEach((o) => { const z = o.mess_brecherspitz_temp_zeit; if (z && MESS[z] == null) MESS[z] = n(o.mess_brecherspitz_temp); });
  const gemessen = (utc) => { const w = MESS[new Date(Date.parse(utc.replace(' ', 'T') + ':00Z') + 36e5).toISOString().slice(0, 16)]; return w == null ? null : w; };
  const temp = dl.map((o) => ({ t: o.abruf_utc, mt: gemessen(o.abruf_utc), dwd: n(o.dwd_brecherspitze_temp), om: n(o.om_brecherspitze_temp), dwd24: n(o.dwd_brecherspitze_temp_24h), om24: n(o.om_brecherspitze_temp_24h), d2: d2(o, 'brecherspitz_temp'), d224: d2(o, 'brecherspitz_temp_24h') }));
  const modN = {}; ml.forEach((o) => { modN[o.abruf_utc] = n(o.firstalm_modell_niederschlag_letzte_std_mm); });
  const nied = dl.map((o) => ({ t: o.abruf_utc, mess: n(o.mess_firstalm_nied_1h), mod: oder(d2(o, 'firstalm_nied_1h_mm'), modN[o.abruf_utc]) })).filter((o) => o.mess != null && o.mod != null);
  const inv = iv.map((o) => ({ t: o.zeit_mez, see: n(o.spitzingsee_temp), gip: n(o.brecherspitz_temp) })).filter((o) => o.see != null && o.gip != null);
  const lawine = lw.map((o) => ({ d: o.datum, max: n(o.stufe_max), min: n(o.stufe_min) })).filter((o) => o.max != null);
  res.setHeader('Cache-Control', iv.length && dl.length && ml.length && lw.length ? 'public, s-maxage=1800, stale-while-revalidate=3600' : 'public, s-maxage=60'); // Abruf misslungen: nur kurz speichern
  res.status(200).json({ quelle: 'Messung: Bayerisches Landesamt für Umwelt (CC BY 4.0), Deutscher Wetterdienst (CC BY 4.0); Lawinenwarndienst Bayern; Modelle: Deutscher Wetterdienst (ICON-D2; MOSMIX über brightsky.dev), bis 23.12.2026 zusätzlich Open-Meteo', schnee, temp, nied, inv, lawine });
};
