// Unsere stündlichen Mitschriften aus dem öffentlichen Branch "messlog":
// messlog.csv – Open-Meteo gegen LfU-Messung (Schneehöhe Spitzingsee Freiland, 1.100 m)
// dwdlog.csv  – seit 20.12.2026: DWD-Vorhersage (MOSMIX) und Open-Meteo genau in Messhöhe Brecherspitz (ca. 1.625 m), jetzt und 24 h voraus
// 30 Minuten Cache.
const RAW = 'https://raw.githubusercontent.com/FATILI80/alpenexperte.de/messlog/';
async function csv(name) {
  const r = await fetch(RAW + name); if (!r.ok) return [];
  const t = (await r.text()).trim().split('\n'), k = t[0].split(',');
  return t.slice(1).map((l) => { const v = l.split(','), o = {}; k.forEach((n, i) => { o[n] = v[i] === '' ? null : v[i]; }); return o; });
}
const n = (x) => (x == null || x === '' || isNaN(+x) ? null : +x);
module.exports = async (req, res) => {
  let schnee = [], temp = [];
  try { schnee = (await csv('messlog.csv')).map((o) => ({ t: o.abruf_utc, ms: n(o.mess_schnee), mod_s: n(o.spitzingsee_modell_schneehoehe_cm) })).filter((o) => o.ms != null && o.mod_s != null); } catch (e) { schnee = []; }
  try { temp = (await csv('dwdlog.csv')).map((o) => ({ t: o.abruf_utc, mt: n(o.mess_brecherspitz_temp), dwd: n(o.dwd_brecherspitze_temp), om: n(o.om_brecherspitze_temp), dwd24: n(o.dwd_brecherspitze_temp_24h), om24: n(o.om_brecherspitze_temp_24h) })); } catch (e) { temp = []; }
  res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=3600');
  res.status(200).json({ quelle: 'Messung: Bayerisches Landesamt für Umwelt (CC BY 4.0); Modelle: Open-Meteo und Deutscher Wetterdienst (MOSMIX, über brightsky.dev)', schnee, temp });
};
