// Unsere eigenen Satelliten-Messreihen (CSV) von GitHub, über unseren Server ausgeliefert, damit der Browser der Besucher GitHub nicht direkt aufruft. 1 Stunde Cache.
const REIHEN = { schneegrenze: 'schneegrenze/schneegrenze.csv', seeeis: 'seeeis/seeeis.csv', seetemp: 'seetemp/seetemp.csv' };
module.exports = async (req, res) => {
  const p = REIHEN[(req.query && req.query.name) || '']; if (!p) return res.status(404).json({ fehler: 'unbekannte Reihe' });
  try {
    const r = await fetch('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/' + p); if (!r.ok) throw new Error(r.status);
    const t = await r.text(); res.setHeader('Content-Type', 'text/csv; charset=utf-8'); res.setHeader('Cache-Control', 'public, s-maxage=3600, stale-while-revalidate=86400'); res.status(200).send(t);
  } catch (e) { res.setHeader('Cache-Control', 'no-store'); res.status(503).json({ fehler: 'gerade nicht erreichbar' }); }
};
