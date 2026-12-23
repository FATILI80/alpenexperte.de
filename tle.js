// Aktuelle Bahndaten der ISS (TLE) von CelesTrak. 6 Stunden Cache.
module.exports = async (req, res) => {
  let tle = null;
  try { const r = await fetch('https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE', { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } }); if (r.ok) { const z = (await r.text()).trim().split(/\r?\n/); if (z.length >= 3) tle = { name: z[0].trim(), l1: z[1].trim(), l2: z[2].trim() }; } } catch (e) { tle = null; }
  res.setHeader('Cache-Control', 'public, s-maxage=21600, stale-while-revalidate=43200');
  res.status(200).json({ quelle: 'CelesTrak (celestrak.org)', tle });
};
