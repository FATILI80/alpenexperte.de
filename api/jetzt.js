// Regenradar für die Obere Firstalm (letzte Stunde und 2 Stunden Vorhersage, 5-Minuten-Schritte, 1 km²) und amtliche Warnungen des Deutschen Wetterdienstes,
// beides über Bright Sky (brightsky.dev, frei nutzbar). Dazu Saharastaub aus unserer DWD-Auswertung (Branch "vorhersage"). 5 Minuten Cache.
const wetter = require('./wetter.js'), alm = require('./firstalm.js'), { radarbilder } = require('./_radarbild.js');
const LAT = 47.6701, LON = 11.854, UA = { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } };
const hole = async (p) => { const r = await fetch('https://api.brightsky.dev/' + p, UA); if (!r.ok) throw new Error(r.status); return r.json(); };
module.exports = async (req, res) => {
  const q = req.query || Object.fromEntries(new URL(req.url, 'http://x').searchParams);
  if (q.karte) { // Radarbilder für die Regen- und Schneekarte
    try { const k = await radarbilder(); res.setHeader('Cache-Control', 'public, s-maxage=240, stale-while-revalidate=300'); return res.status(200).json(k); }
    catch (e) { res.setHeader('Cache-Control', 'no-store'); return res.status(503).json({ fehler: 'Radar gerade nicht verfügbar' }); }
  }
  const o = { quelle: 'Deutscher Wetterdienst (Radarkomposit RV, Warnungen, ICON-ART), CC BY 4.0; Radar und Warnungen über brightsky.dev' };
  const von = new Date(Math.floor(Date.now() / 3e5) * 3e5 - 3600e3).toISOString();
  const bis = new Date(Date.now() + 2 * 3600e3).toISOString();
  await Promise.all([
    hole(`radar?lat=${LAT}&lon=${LON}&distance=2000&format=plain&date=${von}&last_date=${bis}`).then((j) => {
      const m = j.latlon_position ? [Math.round(j.latlon_position.y), Math.round(j.latlon_position.x)] : null;
      o.radar = j.radar.map((r) => { const P = r.precipitation_5, a = P.flat(), y = m ? Math.min(P.length - 1, Math.max(0, m[0])) : P.length >> 1, x = m ? Math.min(P[0].length - 1, Math.max(0, m[1])) : P[0].length >> 1;
        return { t: r.timestamp, mm: P[y][x] / 100, umkreis: Math.max(...a) / 100 }; }); // mm je 5 Minuten: Kilometer der Alm und höchster Wert im 2-km-Umkreis
    }).catch((e) => { o.radar_fehler = String(e.message || e); }),
    hole(`alerts?lat=${LAT}&lon=${LON}`).then((j) => { o.warnungen = (j.alerts || []).filter((a) => a.status !== 'test' && new Date(a.expires || a.ends || 8e15) > Date.now()).map((a) => ({ art: a.event_de, titel: a.headline_de, text: a.description_de, rat: a.instruction_de, von: a.onset, bis: a.expires, stufe: a.severity })); })
      .catch((e) => { o.warnungen_fehler = String(e.message || e); }),
    // Das Radar übersieht flachen Schneefall hinter den Bergen; die DWD-Station an der Alm misst, was wirklich ankommt (letzte Stunde)
    alm.zehn().then((z) => { if (z.length) o.station = { bis: z[z.length - 1].t, mm: Math.round(z.reduce((s, x) => s + x.mm, 0) * 10) / 10, letzte20: Math.round((z.slice(-2).reduce((s, x) => s + x.mm, 0)) * 100) / 100 }; }).catch(() => {}),
    wetter.daten().then((d) => { o.staub = d.staub; const p = d.punkte.firstalm, i = Math.floor(Date.now() / 3600e3) - d.t0; o.grenze = p.sg[i]; }).catch(() => {}),
  ]);
  res.setHeader('Cache-Control', o.radar && o.warnungen ? 'public, s-maxage=240, stale-while-revalidate=300' : 'no-store');
  res.status(200).json(o);
};
