// Aktuelle Messwerte des Deutschen Wetterdienstes (über Bright Sky, brightsky.dev) für die Obere Firstalm: Luftdruck (reduziert auf Meereshöhe) und Sichtweite.
// Quelle: Deutscher Wetterdienst (DWD), CC BY 4.0. 20 Minuten Cache.
module.exports = async (req, res) => {
  let out = { quelle: 'Deutscher Wetterdienst (DWD), über brightsky.dev' };
  try {
    const r = await fetch('https://api.brightsky.dev/current_weather?lat=47.6705&lon=11.8544&max_dist=40000', { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } });
    const j = r.ok ? await r.json() : null;
    if (j && j.weather) {
      const w = j.weather, src = {}; (j.sources || []).forEach((s) => { src[s.id] = s; });
      const st = (id) => id && src[id] ? { name: src[id].station_name, hoehe: src[id].height, abstand_km: src[id].distance != null ? Math.round(src[id].distance / 100) / 10 : null } : null;
      out = Object.assign(out, { zeit: w.timestamp, druck_msl: w.pressure_msl, sicht_m: w.visibility, temperatur: w.temperature, station: st(w.source_id), stationen: (w.fallback_source_ids ? Object.entries(w.fallback_source_ids).map(([k, id]) => ({ wert: k, station: st(id) })) : []) });
    }
  } catch (e) { out.fehler = 'nicht erreichbar'; }
  res.setHeader('Cache-Control', 'public, s-maxage=1200, stale-while-revalidate=3600');
  res.status(200).json(out);
};
