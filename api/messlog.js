// Unsere stündliche Mitschrift: Wettermodell (Open-Meteo) gegen Messung (LfU-Messstelle Spitzingsee), aus dem öffentlichen Branch "messlog".
// 30 Minuten Cache.
module.exports = async (req, res) => {
  let zeilen = [];
  try {
    const r = await fetch('https://raw.githubusercontent.com/FATILI80/alpenexperte.de/messlog/messlog.csv');
    if (r.ok) {
      const t = (await r.text()).trim().split('\n'), k = t[0].split(',');
      zeilen = t.slice(1).map((l) => { const v = l.split(','), o = {}; k.forEach((n, i) => { o[n] = v[i]; }); return o; })
        .map((o) => ({ t: o.abruf_utc, mt: +o.mess_temperatur, ms: +o.mess_schnee, mod_t: +o.spitzingsee_modell_temp, mod_s: +o.spitzingsee_modell_schneehoehe_cm }))
        .filter((o) => !isNaN(o.mt) && !isNaN(o.mod_t));
    }
  } catch (e) { zeilen = []; }
  res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=3600');
  res.status(200).json({ quelle: 'Messung: LfU-Messstelle Spitzingsee (Bayerisches Landesamt für Umwelt, CC BY 4.0); Modell: Open-Meteo', zeilen });
};
