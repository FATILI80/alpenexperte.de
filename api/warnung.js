// Amtliche Warnungen des Deutschen Wetterdienstes für die Gemeinde an der Oberen Firstalm (Schliersee), über Bright Sky (brightsky.dev).
// Texte werden unverändert weitergegeben. Quelle: Deutscher Wetterdienst (DWD), CC BY 4.0. 5 Minuten Cache.
module.exports = async (req, res) => {
  const out = { quelle: 'Deutscher Wetterdienst (DWD)', abgerufen: new Date().toISOString(), gemeinde: null, warnungen: [] };
  try {
    const r = await fetch('https://api.brightsky.dev/alerts?lat=47.6701&lon=11.854&tz=Europe/Berlin', { headers: { 'User-Agent': 'alpenexperte.de/1.0 (https://alpenexperte.de/impressum.html)' }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) throw new Error(r.status);
    const j = await r.json(), R = { minor: 1, moderate: 2, severe: 3, extreme: 4 }, jetzt = Date.now();
    out.gemeinde = (j.location && (j.location.name_short || j.location.name)) || null;
    out.warnungen = (j.alerts || []).filter((a) => a.status !== 'test' && a.response_type !== 'allclear' && (!a.expires || Date.parse(a.expires) > jetzt))
      .map((a) => ({ stufe: R[a.severity] || 1, ereignis: a.event_de, titel: a.headline_de, text: a.description_de, hinweis: a.instruction_de || null, von: a.onset, bis: a.expires, stand: a.effective }))
      .sort((a, b) => b.stufe - a.stufe || Date.parse(a.von) - Date.parse(b.von));
    res.setHeader('Cache-Control', 'public, s-maxage=300, stale-while-revalidate=600');
  } catch (e) { out.fehler = 'nicht erreichbar'; res.setHeader('Cache-Control', 'public, s-maxage=60'); }
  res.status(200).json(out);
};
