// Messwerte der Station Brecherspitz (Lawinenwarndienst Bayern, ca. 1.625 m) aus dem
// Gewässerkundlichen Dienst Bayern. Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0).
// Liest die öffentlichen Tabellen "Aktuelle Messwerte" und gibt sie als JSON zurück. 15 Minuten Cache, bei Ausfall eine Minute.
const { abruf, speicher } = require('./_abruf.js');
const BASIS = 'https://www.gkd.bayern.de/de/meteo/';
const REIHEN = { wind: 'wind/bayern/brecherspitz-42711000', temperatur: 'lufttemperatur/bayern/brecherspitz-42711000', feuchte: 'luftfeuchte/bayern/brecherspitz-42711000', schnee: 'schnee/bayern/spitzingsee-freiland-1-42712000', temp_see: 'lufttemperatur/bayern/spitzingsee-freiland-1-42712000' };

function lesen(html) {
  const werte = [];
  const re = /(\d{2})\.(\d{2})\.(\d{4})\s+(\d{2}):(\d{2})(?:(?!\d{2}\.\d{2}\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*</g;
  let m;
  while ((m = re.exec(html))) werte.push({ zeit: `${m[3]}-${m[2]}-${m[1]}T${m[4]}:${m[5]}`, wert: parseFloat(m[6].replace(',', '.')) });
  return werte;
}

function tageswerte(html) {
  const werte = [];
  const re = /(\d{2})\.(\d{2})\.(\d{4})(?!\s+\d{2}:\d{2})(?:(?!\d{2}\.\d{2}\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*</g;
  let m;
  while ((m = re.exec(html))) werte.push({ datum: `${m[3]}-${m[2]}-${m[1]}`, wert: parseFloat(m[4].replace(',', '.')) });
  return werte;
}
const d2 = (d) => `${String(d.getUTCDate()).padStart(2, '0')}.${String(d.getUTCMonth() + 1).padStart(2, '0')}.${d.getUTCFullYear()}`;

const LOG = 'https://raw.githubusercontent.com/FATILI80/alpenexperte.de/messlog/';
// Zeiten der Tabellen sind MEZ (UTC+1, auch im Sommer)
function auszug(text, zeitfeld, wertfeld) {
  const z = text.trim().split('\n').map((l) => l.trim().split(',')), a = z[0].indexOf(zeitfeld), b = z[0].indexOf(wertfeld), da = {}, L = [];
  z.slice(-14).reverse().forEach((r) => { const t = r[a], w = r[b]; if (!/^\d{4}-\d\d-\d\dT\d\d:\d\d$/.test(t || '') || w === '' || w == null || isNaN(+w) || da[t]) return; const alt = Date.now() - Date.parse(t + ':00+01:00'); if (alt < 0 || alt > 6 * 3600e3) return; da[t] = 1; L.push({ zeit: t, wert: +w }); });
  return L.sort((x, y) => (x.zeit < y.zeit ? 1 : -1));
}
async function ersatz() {
  const [m, i] = await Promise.all(['messlog.csv', 'inversion.csv'].map((n) => abruf(LOG + n, (r) => r.text(), { ms: 2500, versuche: 1 }))), E = {};
  for (const k of ['wind', 'temperatur', 'feuchte', 'schnee']) E[k] = auszug(m, `mess_${k}_zeit`, `mess_${k}`);
  E.temp_see = auszug(i, 'zeit_mez', 'spitzingsee_temp'); return E;
}

module.exports = async (req, res) => {
  const out = { station: 'Brecherspitz (Lawinenwarndienst Bayern), ca. 1.625 m; Schnee und temp_see: Spitzingsee Freiland 1, 1.100 m', quelle: 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0)', abgerufen: new Date().toISOString() };
  await Promise.all(Object.entries(REIHEN).map(async ([k, pfad]) => {
    try { out[k] = await abruf(`${BASIS}${pfad}/messwerte`, async (r) => lesen(await r.text())) || []; } catch (e) { out[k] = []; if (req.query && req.query.debug) out['fehler_' + k] = String(e); }
  }).concat((async () => {
    const ende = new Date(), beginn = new Date(Date.now() - 14 * 864e5), seen = {};
    try { out.tage = (await abruf(`${BASIS}${REIHEN.schnee}/jahreswerte/tabelle?beginn=${d2(beginn)}&ende=${d2(ende)}`, async (r) => tageswerte(await r.text())) || []).filter((w) => !seen[w.datum] && (seen[w.datum] = 1) && w.wert >= 0 && w.wert < 500); } catch (e) { out.tage = []; }
  })()));
  const fehlt = Object.keys(REIHEN).filter((k) => !out[k].length);
  if (fehlt.length) { // Landesamt antwortet nicht: letzte eigene Aufzeichnung, höchstens sechs Stunden alt, mit ihrer echten Messzeit
    try { const E = await ersatz(); fehlt.forEach((k) => { if (E[k].length) { out[k] = E[k]; (out.aus_aufzeichnung = out.aus_aufzeichnung || []).push(k); } }); } catch (e) { /* dann bleibt es leer */ }
  }
  speicher(res, !fehlt.length, 900, 1800);
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.status(200).json(out);
};
