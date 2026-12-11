// Messwerte der Station Brecherspitz (Lawinenwarndienst Bayern, ca. 1.625 m) aus dem
// Gewässerkundlichen Dienst Bayern. Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0).
// Liest die öffentlichen Tabellen "Aktuelle Messwerte" und gibt sie als JSON zurück. 30 Minuten Cache.
const BASIS = 'https://www.gkd.bayern.de/de/meteo/';
const REIHEN = { wind: 'wind', temperatur: 'lufttemperatur', feuchte: 'luftfeuchte' };

function lesen(html) {
  const werte = [];
  const re = /(\d{2})\.(\d{2})\.(\d{4})\s+(\d{2}):(\d{2})\s*<\/td>\s*<td[^>]*>\s*(-?\d+(?:,\d+)?)/g;
  let m;
  while ((m = re.exec(html))) werte.push({ zeit: `${m[3]}-${m[2]}-${m[1]}T${m[4]}:${m[5]}`, wert: parseFloat(m[6].replace(',', '.')) });
  return werte;
}

module.exports = async (req, res) => {
  const out = { station: 'Brecherspitz (Lawinenwarndienst Bayern), ca. 1.625 m', quelle: 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0)', abgerufen: new Date().toISOString() };
  await Promise.all(Object.entries(REIHEN).map(async ([k, pfad]) => {
    try {
      const r = await fetch(`${BASIS}${pfad}/bayern/brecherspitz-42711000/messwerte`, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } });
      out[k] = r.ok ? lesen(await r.text()) : [];
    } catch (e) { out[k] = []; }
  }));
  res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=3600');
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.status(out.wind.length || out.temperatur.length ? 200 : 502).json(out);
};
