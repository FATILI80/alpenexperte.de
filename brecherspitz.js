// Messwerte der Station Brecherspitz (Lawinenwarndienst Bayern, ca. 1.625 m) aus dem
// Gewässerkundlichen Dienst Bayern. Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0).
// Liest die öffentlichen Tabellen "Aktuelle Messwerte" und gibt sie als JSON zurück. 30 Minuten Cache.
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

module.exports = async (req, res) => {
  const out = { station: 'Brecherspitz (Lawinenwarndienst Bayern), ca. 1.625 m; Schnee und temp_see: Spitzingsee Freiland 1, 1.100 m', quelle: 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0)', abgerufen: new Date().toISOString() };
  await Promise.all(Object.entries(REIHEN).map(async ([k, pfad]) => {
    try {
      const r = await fetch(`${BASIS}${pfad}/messwerte`, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } });
      const t = r.ok ? await r.text() : '';
      out[k] = lesen(t);
      if (req.query && req.query.debug) { const i = t.search(/\d{2}\.\d{2}\.\d{4} \d{2}:\d{2}/); out['debug_' + k] = { status: r.status, laenge: t.length, ausschnitt: i >= 0 ? t.slice(i - 80, i + 160) : t.slice(0, 300) }; }
    } catch (e) { out[k] = []; if (req.query && req.query.debug) out['fehler_' + k] = String(e); }
  }));
  try {
    const ende = new Date(), beginn = new Date(Date.now() - 14 * 864e5);
    const r = await fetch(`${BASIS}${REIHEN.schnee}/jahreswerte/tabelle?beginn=${d2(beginn)}&ende=${d2(ende)}`, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } });
    const t = r.ok ? await r.text() : '';
    const seen = {};
    out.tage = tageswerte(t).filter((w) => !seen[w.datum] && (seen[w.datum] = 1) && w.wert >= 0 && w.wert < 500);
  } catch (e) { out.tage = []; }
  res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=3600');
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.status(200).json(out);
};
