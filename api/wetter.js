// Eigene Wetter-Schnittstelle (seit 23.12.2026, ersetzt Open-Meteo): Vorhersage aus den offenen Modelldaten des Deutschen Wetterdienstes.
// scripts/vorhersage.py rechnet alle paar Stunden ICON-D2, ICON-EU, MOSMIX und UV-Index für unsere Punkte aus (Branch "vorhersage").
// Parameter und Antwortform wie bisher: latitude, longitude, elevation (mehrere mit Komma), hourly, daily, current, forecast_days, past_days, forecast_hours, past_hours.
// ?spanne=1: Spanne aus 20 Vorhersagen (ICON-D2-EPS) und Schneewasser (SNOW4) für die Obere Firstalm.
// ?karte=1: Bilder der Regen- und Schneekarte, Stunde für Stunde.
// Antworten nur für unsere Punkte (nächster Punkt höchstens 3 km entfernt). Zeiten in Ortszeit (Europe/Berlin), mit timezone=GMT in UTC.
const RAW = 'https://raw.githubusercontent.com/FATILI80/alpenexperte.de/vorhersage/vorhersage.json';
let SPEICHER = null, STAND = 0;
async function daten() {
  if (SPEICHER && Date.now() - STAND < 300e3) return SPEICHER;
  try { const r = await fetch(RAW); if (!r.ok) throw new Error(r.status); SPEICHER = await r.json(); STAND = Date.now(); }
  catch (e) { if (!SPEICHER) throw e; }
  return SPEICHER;
}
const rund = (x, n = 1) => (x == null || !isFinite(x) ? null : Math.round(x * 10 ** n) / 10 ** n);
const FMT = {};
function lokal(std, zone) { // Epochstunde -> "2026-12-23T14:00"
  const f = FMT[zone] || (FMT[zone] = new Intl.DateTimeFormat('sv-SE', { timeZone: zone, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }));
  return f.format(new Date(std * 3600e3)).replace(' ', 'T');
}
// Neuschnee in cm aus dem Wasserwert (mm): Dichte von frischem Schnee nach Hedstrom & Pomeroy (1998), bei 0 °C rund 119, bei −10 °C rund 69 kg/m³
const schneeCm = (mm, t) => (mm == null ? null : mm * 100 / (67.92 + 51.25 * Math.exp(Math.min(0, t == null ? 0 : t) / 2.59)));
// Dampfdruck (hPa) nach Magnus
const dampf = (t) => 6.112 * Math.exp(17.62 * t / (243.12 + t));
function code(ww, cc) { // Wettercode auf die auf der Seite verwendeten WMO-Codes abbilden; ohne Wettererscheinung zählt die Bewölkung
  if (ww != null && ww >= 45) {
    if (ww < 50) return ww >= 48 ? 48 : 45;
    if (ww === 68 || ww === 83) return ww === 68 ? 71 : 85; if (ww === 69 || ww === 84) return ww === 69 ? 73 : 86;
    if (ww === 58) return 51; if (ww === 59) return 53; if (ww === 79 || ww === 76 || ww === 78) return 77;
    if (ww >= 87 && ww <= 90) return ww % 2 ? 85 : 86; if (ww >= 91 && ww <= 94) return 95; if (ww >= 97) return 99;
    const Z = { 50: 51, 52: 53, 54: 55, 60: 61, 62: 63, 64: 65, 70: 71, 72: 73, 74: 75, 98: 99 }; return Z[ww] || ww;
  }
  return cc == null ? null : cc < 13 ? 0 : cc < 38 ? 1 : cc < 88 ? 2 : 3;
}
function werteFuer(p, elev) {
  const dz = elev != null && isFinite(elev) ? (p.modellhoehe - elev) * 0.0065 : 0; // 0,65 °C je 100 m
  const T = (i) => (p.t[i] == null ? null : p.t[i] + dz), TD = (i) => (p.td[i] == null ? null : Math.min(p.td[i] + dz, T(i)));
  const rh = (i) => (T(i) == null || TD(i) == null ? null : Math.min(100, 100 * dampf(TD(i)) / dampf(T(i))));
  return {
    temperature_2m: (i) => rund(T(i)), relative_humidity_2m: (i) => rund(rh(i), 0), dew_point_2m: (i) => rund(TD(i)),
    apparent_temperature: (i) => (T(i) == null || p.ws[i] == null || TD(i) == null ? null : rund(T(i) + 0.33 * dampf(TD(i)) - 0.7 * p.ws[i] / 3.6 - 4)), // Steadman, im Schatten
    precipitation: (i) => rund(p.rr[i], 2), snowfall: (i) => rund(schneeCm(p.sn[i], T(i)), 2), rain: (i) => (p.rr[i] == null || p.sn[i] == null ? null : rund(Math.max(0, p.rr[i] - p.sn[i]), 2)),
    snow_depth: (i) => rund(p.sh[i], 2), snowfall_height: (i) => p.sg[i], freezing_level_height: (i) => p.ng[i], wind_gusts_10m: (i) => rund(p.bo[i]), wind_speed_10m: (i) => rund(p.ws[i]),
    cloud_cover: (i) => p.cc[i], cloud_cover_low: (i) => p.cl[i], cape: (i) => p.ca[i], pressure_msl: (i) => p.p[i], weather_code: (i) => code(p.ww[i], p.cc[i]),
    precipitation_probability: (i) => p.rp[i], sunshine_duration: (i) => (p.so[i] == null ? null : p.so[i] * 60),
  };
}
const TAG = { max: (a) => Math.max(...a), min: (a) => Math.min(...a), sum: (a) => a.reduce((x, y) => x + y, 0) };
const TAGWERT = {
  temperature_2m_max: ['temperature_2m', 'max', 1], temperature_2m_min: ['temperature_2m', 'min', 1], apparent_temperature_min: ['apparent_temperature', 'min', 1], weather_code: ['weather_code', 'max', 0],
  wind_speed_10m_max: ['wind_speed_10m', 'max', 1], wind_gusts_10m_max: ['wind_gusts_10m', 'max', 1], snowfall_sum: ['snowfall', 'sum', 1], precipitation_sum: ['precipitation', 'sum', 1],
  rain_sum: ['rain', 'sum', 1], sunshine_duration: ['sunshine_duration', 'sum', 0], precipitation_probability_max: ['precipitation_probability', 'max', 0],
};
module.exports = async (req, res) => {
  const q = req.query || Object.fromEntries(new URL(req.url, 'http://x').searchParams);
  if (q.karte) { // Bilder der Regen- und Schneekarte (scripts/karte.py)
    try {
      const r = await fetch(RAW.replace('vorhersage.json', 'karte.json')); if (!r.ok) throw new Error(r.status); const k = await r.json();
      if (Date.now() / 1000 - k.erste > 20 * 3600) throw new Error('veraltet');
      res.setHeader('Cache-Control', 'public, s-maxage=600, stale-while-revalidate=1800'); return res.status(200).json(k);
    } catch (e) { res.setHeader('Cache-Control', 'no-store'); return res.status(503).json({ fehler: 'Karte gerade nicht verfügbar' }); }
  }
  const liste = (k) => String(q[k] || '').split(',').map((s) => s.trim()).filter(Boolean), zahl = (k, v) => (q[k] == null || !isFinite(+q[k]) ? v : +q[k]);
  let D; try { D = await daten(); } catch (e) { res.setHeader('Cache-Control', 'no-store'); return res.status(503).json({ fehler: 'Vorhersage gerade nicht verfügbar' }); }
  if (Date.now() - new Date(D.erzeugt) > 30 * 3600e3) { res.setHeader('Cache-Control', 'no-store'); return res.status(503).json({ fehler: 'Vorhersage veraltet', erzeugt: D.erzeugt }); } // lieber keine als eine alte Vorhersage
  if (q.spanne) { res.setHeader('Cache-Control', 'public, s-maxage=600, stale-while-revalidate=1800'); return res.status(200).json({ erzeugt: D.erzeugt, eps: D.eps || null, snow4: D.snow4 || null }); }
  const la = liste('latitude').map(Number), lo = liste('longitude').map(Number), el = liste('elevation').map(Number);
  if (!la.length || la.length !== lo.length || la.length > 10) return res.status(400).json({ fehler: 'latitude und longitude angeben (höchstens 10 Orte)' });
  const zone = /^(gmt|utc)$/i.test(q.timezone || '') ? 'UTC' : 'Europe/Berlin', jetzt = Math.floor(Date.now() / 3600e3);
  const heute = lokal(jetzt, zone).slice(0, 10), aus = [];
  for (let k = 0; k < la.length; k++) {
    let p = null, best = 3;
    for (const x of Object.values(D.punkte)) { const d = Math.hypot((x.lat - la[k]) * 111.2, (x.lon - lo[k]) * 111.2 * Math.cos(la[k] * Math.PI / 180)); if (d < best) { best = d; p = x; } }
    if (!p) return res.status(404).json({ fehler: 'Für diesen Ort rechnen wir keine Vorhersage' });
    const W = werteFuer(p, el[k]), n = p.t.length, std = [];
    for (let i = 0; i < n; i++) std.push({ i, t: D.t0 + i, z: lokal(D.t0 + i, zone) });
    const o = { latitude: p.lat, longitude: p.lon, elevation: isFinite(el[k]) ? el[k] : p.modellhoehe, modellhoehe: p.modellhoehe, ort: p.name, erzeugt: D.erzeugt, laeufe: D.laeufe, quelle: D.quelle };
    const tage = [...new Set(std.map((s) => s.z.slice(0, 10)))], h0 = tage.indexOf(heute), T = tage.slice(Math.max(0, h0 - zahl('past_days', 0)), h0 + Math.min(8, Math.max(1, zahl('forecast_days', 7))));
    const hv = liste('hourly').filter((v) => W[v]), dv = liste('daily').filter((v) => TAGWERT[v] || v === 'uv_index_max'), cv = liste('current').filter((v) => W[v]);
    if (hv.length) {
      const L = q.forecast_hours != null || q.past_hours != null ? std.filter((s) => s.t >= jetzt - zahl('past_hours', 0) && s.t < jetzt + zahl('forecast_hours', 24)) : std.filter((s) => T.includes(s.z.slice(0, 10)));
      o.hourly = { time: L.map((s) => s.z) }; for (const v of hv) o.hourly[v] = L.map((s) => W[v](s.i));
    }
    if (dv.length) {
      o.daily = { time: T };
      for (const v of dv) o.daily[v] = T.map((tag) => {
        if (v === 'uv_index_max') return D.uv && D.uv[tag] != null ? D.uv[tag] : null;
        const [f, art, st] = TAGWERT[v], a = std.filter((s) => s.z.startsWith(tag)).map((s) => W[f](s.i)).filter((x) => x != null);
        return a.length >= (v === 'precipitation_probability_max' ? 3 : 18) ? rund(TAG[art](a), st) : null; // angebrochene Tage nicht als ganzen Tag ausgeben
      });
    }
    if (cv.length) { const s = std.find((x) => x.t === jetzt); o.current = { time: s ? s.z : null }; for (const v of cv) o.current[v] = s ? W[v](s.i) : null; }
    aus.push(o);
  }
  res.setHeader('Cache-Control', 'public, s-maxage=600, stale-while-revalidate=1800');
  res.status(200).json(aus.length === 1 ? aus[0] : aus);
};
module.exports.daten = daten;
module.exports.schneeCm = schneeCm;
