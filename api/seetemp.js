// Wassertemperatur Schliersee (Messstelle 18222008) aus dem Gewässerkundlichen Dienst Bayern.
// Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0). 60 Minuten Cache.
const URL = 'https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/schliersee-18222008/messwerte';
function lesen(html) {
  const werte = [], re = /(\d{2})\.(\d{2})\.(\d{4})\s+(\d{2}):(\d{2})(?:(?!\d{2}\.\d{2}\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*</g;
  let m; while ((m = re.exec(html))) werte.push({ zeit: `${m[3]}-${m[2]}-${m[1]}T${m[4]}:${m[5]}`, wert: parseFloat(m[6].replace(',', '.')) });
  return werte;
}
module.exports = async (req, res) => {
  let werte = [];
  try { const r = await fetch(URL, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } }); werte = r.ok ? lesen(await r.text()) : []; } catch (e) { werte = []; }
  werte = werte.filter((w) => w.wert > -1 && w.wert < 35);
  res.setHeader('Cache-Control', 'public, s-maxage=3600, stale-while-revalidate=7200');
  res.status(200).json({ see: 'Schliersee (Messstelle Schliersee, 18222008)', quelle: 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0)', werte: werte.slice(0, 200) });
};
