// Auswertung unserer stündlichen Mitschriften aus dem öffentlichen Branch "messlog" (Zeiten UTC, Messwerte richtig der Stunde zugeordnet):
// messlog.csv   – Schneehöhe Spitzingsee Freiland (1.100 m, LfU) und Modell-Neuschnee; Modell laut Spalte "modell" (bis 23.12.2026 Open-Meteo, danach GeoSphere C-LAEF)
// dwdlog.csv    – Vorhersagen (GeoSphere C-LAEF, GeoSphere INCA, DWD MOSMIX, bis 23.12.2026 Open-Meteo) gegen Messung: Temperatur Brecherspitz und Spitzingsee, Niederschlag DWD 04617 Obere Firstalm
// inversion.csv – gemessene Temperatur Spitzingsee (1.100 m) und Brecherspitz (ca. 1.625 m)
// lawine.csv    – Gefahrenstufe Lawinenwarndienst Bayern, Region DE-BY-42, je Tag
// 30 Minuten Cache.
const RAW = 'https://raw.githubusercontent.com/FATILI80/alpenexperte.de/messlog/';
async function csv(name) {
  const r = await fetch(RAW + name); if (!r.ok) return [];
  const t = (await r.text()).trim().split(/\r?\n/), k = t[0].split(',');
  return t.slice(1).map((l) => { const v = l.split(','), o = {}; k.forEach((n, i) => { o[n] = v[i] === '' || v[i] === undefined ? null : v[i]; }); return o; });
}
const n = (x) => (x == null || x === '' || isNaN(+x) ? null : +x);
const sicher = async (f) => { try { return await f(); } catch (e) { return []; } };
const ms = (s) => Date.parse(s.replace(' ', 'T') + ':00Z');
const r2 = (x) => Math.round(x * 100) / 100;
const guete = (e) => (e.length ? { n: e.length, mae: r2(e.reduce((s, x) => s + Math.abs(x), 0) / e.length), bias: r2(e.reduce((s, x) => s + x, 0) / e.length) } : null);

module.exports = async (req, res) => {
  const [ml, dl, iv, lw] = await Promise.all(['messlog.csv', 'dwdlog.csv', 'inversion.csv', 'lawine.csv'].map((d) => sicher(() => csv(d))));
  const Z = new Map(dl.map((o) => [ms(o.abruf_utc), o])), STD = 3600e3;
  // Temperatur: Vergleich nur über Stunden, für die alle genannten Quellen und die Messung vorliegen
  const temp = [['Brecherspitz (1.625 m)', 'mess_brecherspitz_temp', 'brecherspitz', 'brecherspitze'], ['Spitzingsee (1.100 m)', 'mess_spitzingsee_temp', 'spitzingsee', 'spitzingsee']].map(([ort, mess, g, d]) => {
    const reihe = (felder, versatz) => { const E = felder.map(() => []), T = [];
      for (const [t, o] of Z) { const m = n(o[mess]), v = Z.get(t - versatz * STD); if (m == null || !v) continue; const w = felder.map((f) => n(v[f])); if (w.some((x) => x == null)) continue; T.push(t); w.forEach((x, i) => E[i].push(x - m)); }
      return { von: T.length ? new Date(Math.min(...T)).toISOString().slice(0, 10) : null, werte: E.map(guete) }; };
    const a = reihe([`gs_${g}_temp`, `dwd_${d}_temp`], 0), b = reihe([`gs_${g}_temp_24h`, `dwd_${d}_temp_24h`], 24), c = reihe([`inca_${g}_temp_1h`], 1);
    return { ort, von: a.von, geosphere: a.werte[0], dwd: a.werte[1], geosphere_24h: b.werte[0], dwd_24h: b.werte[1], inca_1h: c.werte[0] };
  });
  const omB = [], omD = []; for (const o of Z.values()) { const m = n(o.mess_brecherspitz_temp), a = n(o.om_brecherspitze_temp), b = n(o.dwd_brecherspitze_temp); if (m != null && a != null && b != null) { omB.push(a - m); omD.push(b - m); } }
  // Niederschlag Obere Firstalm: gemeinsame Stunden
  const N = { n: 0, von: null, mess: 0, geosphere: 0, dwd: 0 }, A = { n: 0, mess: 0, openmeteo: 0, dwd: 0 };
  for (const o of dl) { const m = n(o.mess_firstalm_nied_1h), g = n(o.gs_firstalm_nied_1h), d = n(o.dwd_firstalm_nied_1h), om = n(o.om_firstalm_nied_1h);
    if (m != null && g != null && d != null) { N.n++; N.von = N.von || o.abruf_utc.slice(0, 10); N.mess += m; N.geosphere += g; N.dwd += d; }
    if (m != null && om != null && d != null) { A.n++; A.mess += m; A.openmeteo += om; A.dwd += d; } }
  ['mess', 'geosphere', 'dwd'].forEach((k) => { N[k] = Math.round(N[k] * 10) / 10; }); ['mess', 'openmeteo', 'dwd'].forEach((k) => { A[k] = Math.round(A[k] * 10) / 10; });
  // Neuschnee je Tag (UTC): Modellsumme gegen Zuwachs der gemessenen Schneehöhe
  const T = {}; ml.forEach((o) => { const h = n(o.mess_schnee), s = n(o.spitzingsee_modell_schnee_letzte_std_cm); if (h == null || s == null) return; const k = o.abruf_utc.slice(0, 10), m = o.modell || 'Open-Meteo', e = T[k] || (T[k] = { d: k, mod: 0, a: h, b: h, n: 0, m: {} }); e.mod += s; e.b = h; e.n++; e.m[m] = 1; });
  const neuschnee = Object.values(T).filter((e) => e.n >= 20).map((e) => ({ d: e.d, mod: Math.round(e.mod * 10) / 10, mess: Math.max(0, e.b - e.a), modell: Object.keys(e.m).join(' / ') })).filter((e) => e.mod >= 2 || e.mess >= 2).slice(-12);
  const schnee = ml.map((o) => ({ t: o.abruf_utc, ms: n(o.mess_schnee) })).filter((o) => o.ms != null).slice(-240);
  const inv = iv.map((o) => ({ t: o.zeit_mez, see: n(o.spitzingsee_temp), gip: n(o.brecherspitz_temp) })).filter((o) => o.see != null && o.gip != null);
  const lawine = lw.map((o) => ({ d: o.datum, max: n(o.stufe_max), min: n(o.stufe_min) })).filter((o) => o.max != null);
  res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=3600');
  res.status(200).json({ quelle: 'Messung: Bayerisches Landesamt für Umwelt (CC BY 4.0), Deutscher Wetterdienst (CC BY 4.0), Lawinenwarndienst Bayern. Vorhersagen: GeoSphere Austria (CC BY 4.0), Deutscher Wetterdienst (MOSMIX, über brightsky.dev), bis 23.12.2026 Open-Meteo.',
    schnee, temp, vorher: { ort: 'Brecherspitz (1.625 m)', openmeteo: guete(omB), dwd: guete(omD), niederschlag: A }, nied: N, neuschnee, inv, lawine });
};
