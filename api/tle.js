// Aktuelle Bahndaten (TLE) von CelesTrak. 6 Stunden Cache.
// ohne Parameter: ISS · ?gruppe=hell: die hellsten Satelliten (CelesTrak "visual") · ?gruppe=neu: Starts der letzten 30 Tage (für Starlink-Ketten)
const GRUPPEN = { hell: 'visual', neu: 'last-30-days' };
function zerlege(text) {
  const z = text.trim().split(/\r?\n/), out = [];
  for (let i = 0; i + 2 < z.length + 1; i += 3) { if (z[i + 2] && z[i + 1].startsWith('1 ') && z[i + 2].startsWith('2 ')) out.push({ name: z[i].trim(), l1: z[i + 1].trim(), l2: z[i + 2].trim() }); }
  return out;
}
module.exports = async (req, res) => {
  const ua = { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } };
  const g = GRUPPEN[(req.query && req.query.gruppe) || ''];
  res.setHeader('Cache-Control', 'public, s-maxage=21600, stale-while-revalidate=43200');
  if (g) {
    let liste = [];
    try { const r = await fetch(`https://celestrak.org/NORAD/elements/gp.php?GROUP=${g}&FORMAT=TLE`, ua); if (r.ok) liste = zerlege(await r.text()); } catch (e) { liste = []; }
    if (g === 'last-30-days') liste = liste.filter(s => /STARLINK/i.test(s.name));
    if (!liste.length) res.setHeader('Cache-Control', 'public, s-maxage=900'); // Abruf misslungen: nicht 6 Stunden lang leer bleiben
    return res.status(200).json({ quelle: 'CelesTrak (celestrak.org)', gruppe: g, anzahl: liste.length, tle: liste.slice(0, 400) });
  }
  let tle = null;
  try { const r = await fetch('https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE', ua); if (r.ok) { const z = (await r.text()).trim().split(/\r?\n/); if (z.length >= 3) tle = { name: z[0].trim(), l1: z[1].trim(), l2: z[2].trim() }; } } catch (e) { tle = null; }
  if (!tle) res.setHeader('Cache-Control', 'public, s-maxage=900');
  res.status(200).json({ quelle: 'CelesTrak (celestrak.org)', tle });
};
