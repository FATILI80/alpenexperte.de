// Wassertemperatur Schliersee (Messstelle 18222008) oder mit ?see=tegernsee Tegernsee (Gmund, 18201303) aus dem Gewässerkundlichen Dienst Bayern.
// Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0). 60 Minuten Cache.
const { abruf, speicher } = require('./_abruf.js');
const SEEN = { schliersee: ['schliersee-18222008', 'Schliersee (Messstelle Schliersee, 18222008)'], tegernsee: ['gmund_tegernsee-18201303', 'Tegernsee (Messstelle Gmund, 18201303)'] };
function lesen(html) {
  const werte = [], re = /(\d{2})\.(\d{2})\.(\d{4})\s+(\d{2}):(\d{2})(?:(?!\d{2}\.\d{2}\.\d{4})[\s\S]){0,250}?<td[^>]*>\s*(-?\d+(?:,\d+)?)\s*</g;
  let m; while ((m = re.exec(html))) werte.push({ zeit: `${m[3]}-${m[2]}-${m[1]}T${m[4]}:${m[5]}`, wert: parseFloat(m[6].replace(',', '.')) });
  return werte;
}
module.exports = async (req, res) => {
  const S = req.query && req.query.see === 'tegernsee' ? SEEN.tegernsee : SEEN.schliersee; let werte = [];
  try { werte = await abruf(`https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/${S[0]}/messwerte`, async (r) => lesen(await r.text())) || []; } catch (e) { werte = []; }
  werte = werte.filter((w) => w.wert > -1 && w.wert < 35);
  speicher(res, werte.length, 3600, 7200);
  res.status(200).json({ see: S[1], quelle: 'Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0)', werte: werte.slice(0, 200) });
};
