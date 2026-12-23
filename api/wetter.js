// Wettervorhersage für alle Werkzeuge der Seite – ein eigener Server-Baustein statt vieler Abrufe aus dem Browser (seit 23.12.2026).
// Alle Quellen sind frei nutzbar, auch gewerblich, mit Namensnennung:
//   GeoSphere Austria, Alpenmodell C-LAEF AlpeAdria mit 1 km Gitter (CC BY 4.0), alle 3 Stunden neu, bis etwa +60 Stunden
//   GeoSphere Austria, Ensemble aus 17 Modellläufen (CC BY 4.0): Spannen (10. bis 90. Perzentil), nur Obere Firstalm
//   Deutscher Wetterdienst, Punktvorhersage MOSMIX_L (CC BY 4.0): Tag 3 bis 7, Regenwahrscheinlichkeit, Ersatz bei Ausfall von GeoSphere
//   MET Norway, Locationforecast (CC BY 4.0): UV-Index bei klarem Himmel, nur Obere Firstalm
// Aufruf: /api/wetter?ort=firstalm   (auch mehrere: ort=schliersee,firstalm,rotwand)   oder   ?punkt=47.6685,11.9091,1461 (nur rund um den Spitzingsee)
// Antwort: 7 Tage ab heute 0 Uhr, Zeiten in Europe/Berlin. Stundenwerte von Niederschlag, Schnee, Böen und Sonne gelten für die Stunde davor.
const zlib = require('zlib');
const HOEHEN = require('./_modellhoehen.js');
const UA = { 'User-Agent': 'alpenexperte.de/1.0 (https://alpenexperte.de/impressum.html)' };
const GS = 'https://dataset.api.hub.geosphere.at/v1/timeseries/forecast/';
const MOS = 'https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/single_stations/';
// Name, Breite, Länge, Höhe, MOSMIX-Station, Modellhöhe (nur außerhalb des Ausschnitts nötig)
const ORTE = {
  firstalm: ['Obere Firstalm', 47.6701, 11.854, 1375, 'P966'],
  spitzingsee: ['Spitzingsee', 47.662, 11.8906, 1100, 'Z932'],
  brecherspitz: ['Brecherspitz', 47.6785, 11.869, 1625, 'Z931'],
  schliersee: ['Schliersee', 47.736, 11.86, 784, 'K4181'],
  rotwand: ['Rotwand', 47.6497, 11.9283, 1884, '10980'],
  innsbruck: ['Innsbruck', 47.2692, 11.4041, 578, '11120', 545],
  bozen: ['Bozen', 46.4983, 11.3548, 254, '16020', 258]
};
const PAR = '2t,2r,10u,10v,10fg,tp,rain,snowlmt,sund,sy,tcc,cape,msl';
const LA0 = 43.002, DLA = 0.009, LO0 = 5.0317, DLO = 0.0135, STD = 3600e3, TAGE = 7;

async function hole(url, art) {
  const r = await fetch(url, { headers: UA, signal: AbortSignal.timeout(9000) });
  if (!r.ok) throw new Error(url.slice(8, 60) + ' ' + r.status);
  return art === 'buf' ? Buffer.from(await r.arrayBuffer()) : r.json();
}
const rund = (v, d) => (v == null || !isFinite(v) ? null : Math.round(v * 10 ** d) / 10 ** d);
const FMT = new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Berlin', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' });
const lokal = (ms) => FMT.format(new Date(ms)).replace(' ', 'T');

function zelle(la, lo, fest) {
  const i = Math.round((la - LA0) / DLA), j = Math.round((lo - LO0) / DLO), z = HOEHEN.h[i - HOEHEN.i0];
  return { la: (LA0 + i * DLA).toFixed(4), lo: (LO0 + j * DLO).toFixed(4), h: fest != null ? fest : z ? z[j - HOEHEN.j0] : null };
}

// GeoSphere: Zeitreihe für mehrere Gitterzellen, Rückgabe je Zelle eine Map Zeit(ms) -> Werte
async function geosphere(satz, par, zellen, extra) {
  const q = 'parameters=' + par + '&output_format=geojson' + (extra || '') + zellen.map((z) => '&lat_lon=' + z.la + ',' + z.lo).join('');
  const j = await hole(GS + satz + '?' + q), zeit = j.timestamps.map((t) => Date.parse(t));
  return { lauf: j.reference_time, reihen: j.features.map((f) => {
    const p = f.properties.parameters, m = new Map();
    zeit.forEach((t, i) => { const o = {}; for (const k in p) o[k] = p[k].data[i]; m.set(t, o); });
    return m;
  }) };
}

// DWD MOSMIX: KMZ (ZIP mit einer KML-Datei) lesen
function entpacke(b) {
  const e = b.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06])); if (e < 0) throw new Error('kein ZIP');
  const p = b.readUInt32LE(e + 16), meth = b.readUInt16LE(p + 10), cs = b.readUInt32LE(p + 20), off = b.readUInt32LE(p + 42);
  const a = off + 30 + b.readUInt16LE(off + 26) + b.readUInt16LE(off + 28), d = b.subarray(a, a + cs);
  return (meth === 8 ? zlib.inflateRawSync(d) : d).toString('latin1');
}
async function mosmix(id) {
  const x = entpacke(await hole(MOS + id + '/kml/MOSMIX_L_LATEST_' + id + '.kmz', 'buf'));
  const zeit = [...x.matchAll(/<dwd:TimeStep>([^<]+)</g)].map((m) => Date.parse(m[1])), w = {}, m = new Map();
  const brauche = { TTT: 1, Td: 1, FF: 1, DD: 1, FX1: 1, N: 1, RR1c: 1, RRS1c: 1, SunD1: 1, ww: 1, PPPP: 1, R101: 1 };
  for (const f of x.matchAll(/<dwd:Forecast dwd:elementName="([^"]+)">\s*<dwd:value>([\s\S]*?)<\/dwd:value>/g)) if (brauche[f[1]]) w[f[1]] = f[2].trim().split(/\s+/).map((v) => (v === '-' ? null : +v));
  zeit.forEach((t, i) => { const o = {}; for (const k in w) o[k] = w[k][i]; m.set(t, o); });
  const c = x.match(/<kml:coordinates>([^<]+)</), n = x.match(/<kml:description>([^<]+)</);
  return { hoehe: c ? +c[1].split(',')[2] : null, name: n ? n[1].trim() : id, reihe: m };
}

// Wettersymbol GeoSphere (sy) -> WMO-Code; 68/69 und 83/84 stehen für Schneeregen
const SY = { 1: 0, 2: 1, 3: 2, 4: 3, 5: 3, 6: 45, 7: 3, 8: 61, 9: 63, 10: 65, 11: 68, 12: 68, 13: 69, 14: 71, 15: 73, 16: 75, 17: 80, 18: 81, 19: 82, 20: 83, 21: 83, 22: 84, 23: 85, 24: 85, 25: 86, 26: 95, 27: 95, 28: 97, 29: 95, 30: 97, 31: 95, 32: 97 };
function wmoDwd(ww, n) {
  if (ww != null && ww >= 45) return ww;
  return n == null ? null : n < 15 ? 0 : n < 40 ? 1 : n < 80 ? 2 : 3;
}
const gefuehlt = (t, rh, ms) => (t == null || rh == null || ms == null ? null : t + 0.33 * (rh / 100) * 6.105 * Math.exp((17.27 * t) / (237.7 + t)) - 0.7 * ms - 4);
const erst = (...a) => { for (const v of a) if (v != null && isFinite(v)) return v; return null; };

function baue(o, start, jetzt, g1, g0, dwd, ens, uv) {
  const [name, la, lo, h, , fest] = o, zh = zelle(la, lo, fest).h, kg = zh == null ? 0 : 0.0065 * (zh - h), kd = dwd && dwd.hoehe != null ? 0.0065 * (dwd.hoehe - h) : 0;
  const H = { time: [], temperature_2m: [], relative_humidity_2m: [], apparent_temperature: [], precipitation: [], precipitation_probability: [], rain: [], snowfall: [], snowfall_height: [], weather_code: [], cloud_cover: [], wind_speed_10m: [], wind_direction_10m: [], wind_gusts_10m: [], sunshine_duration: [], cape: [], pressure_msl: [], quelle: [] };
  const ms = [];
  for (let k = 0; k < TAGE * 24 + 2; k++) {
    const t = start + k * STD, zeit = lokal(t); if (k >= TAGE * 24 - 2 && zeit.slice(0, 10) >= lokal(start + (TAGE * 24 + 3) * STD).slice(0, 10)) break;
    const a = (g1 && g1.get(t)) || {}, b = (g0 && g0.get(t)) || {}, d = (dwd && dwd.reihe.get(t)) || {}, G = (p) => erst(a[p], b[p]);
    const tg = G('2t'), td = d.TTT != null ? d.TTT - 273.15 : null, T = tg != null ? tg + kg : td != null ? td + kd : null;
    const rh = erst(G('2r'), td != null && d.Td != null ? 100 * Math.exp((17.625 * (d.Td - 273.15)) / (243.04 + d.Td - 273.15) - (17.625 * td) / (243.04 + td)) : null);
    const u = G('10u'), v = G('10v'), ff = u != null && v != null ? Math.hypot(u, v) : erst(d.FF), dd = u != null && v != null ? (270 - (Math.atan2(v, u) * 180) / Math.PI + 360) % 360 : erst(d.DD);
    // Fester Niederschlag = Gesamtniederschlag minus Regen (das Modell führt Schnee und Graupel getrennt). Über +2 °C bleibt nichts liegen (Graupel und Hagel im Sommer).
    const nied = erst(G('tp'), d.RR1c), rg = G('rain'), fest = G('tp') != null && rg != null ? Math.max(0, G('tp') - rg) : d.RRS1c, sfw = T != null && T > 2 && nied != null ? 0 : fest, rn = erst(rg, d.RR1c != null && d.RRS1c != null ? Math.max(0, d.RR1c - d.RRS1c) : null);
    ms.push(t); H.time.push(zeit); H.temperature_2m.push(rund(T, 1)); H.relative_humidity_2m.push(rund(rh != null ? Math.min(100, rh) : null, 0)); H.apparent_temperature.push(rund(gefuehlt(T, rh, ff), 1));
    H.precipitation.push(rund(nied, 2)); H.precipitation_probability.push(rund(d.R101, 0)); H.rain.push(rund(rn, 2)); H.snowfall.push(rund(sfw != null ? sfw * 0.7 : null, 2)); // 1 mm Schneewasser ~ 0,7 cm Neuschnee
    H.snowfall_height.push(rund(G('snowlmt'), 0)); H.weather_code.push(erst(SY[G('sy')], wmoDwd(d.ww, d.N))); H.cloud_cover.push(rund(erst(G('tcc'), d.N), 0));
    H.wind_speed_10m.push(rund(ff != null ? ff * 3.6 : null, 1)); H.wind_direction_10m.push(rund(dd, 0)); const bo = erst(G('10fg'), d.FX1); H.wind_gusts_10m.push(rund(bo != null ? bo * 3.6 : null, 1));
    H.sunshine_duration.push(rund(erst(G('sund'), d.SunD1), 0)); H.cape.push(rund(G('cape'), 0)); const p = erst(G('msl'), d.PPPP); H.pressure_msl.push(rund(p != null ? p / 100 : null, 1));
    H.quelle.push(tg != null ? 'g' : td != null ? 'd' : null);
  }
  // Tageswerte
  const tage = [...new Set(H.time.map((t) => t.slice(0, 10)))].slice(0, TAGE), D = { time: tage };
  const je = (feld, art, d) => tage.map((tag) => { const w = []; H.time.forEach((t, i) => { if (t.slice(0, 10) === tag && H[feld][i] != null) w.push(H[feld][i]); }); return w.length ? rund(art === 'max' ? Math.max(...w) : art === 'min' ? Math.min(...w) : w.reduce((x, y) => x + y, 0), d) : null; });
  D.temperature_2m_max = je('temperature_2m', 'max', 1); D.temperature_2m_min = je('temperature_2m', 'min', 1);
  D.precipitation_sum = je('precipitation', 'sum', 1); D.rain_sum = je('rain', 'sum', 1); D.snowfall_sum = je('snowfall', 'sum', 1);
  D.precipitation_probability_max = je('precipitation_probability', 'max', 0);
  // Tagessymbol: Gewitter zuerst; ab 1 mm die Niederschlagsart mit der größten Menge; sonst die mittlere Bewölkung von 8 bis 18 Uhr
  D.weather_code = tage.map((tag, k) => {
    const I = H.time.map((t, i) => i).filter((i) => H.time[i].slice(0, 10) === tag && H.weather_code[i] != null); if (!I.length) return null;
    const gew = Math.max(...I.map((i) => H.weather_code[i])); if (gew >= 95) return gew;
    const art = (c) => (c < 51 ? null : c <= 67 || (c >= 80 && c <= 82) ? 'regen' : c === 68 || c === 69 || c === 83 || c === 84 ? 'schneeregen' : 'schnee'), M = {};
    I.forEach((i) => { const a = art(H.weather_code[i]); if (a) M[a] = (M[a] || 0) + (H.precipitation[i] || 0); });
    if ((D.precipitation_sum[k] || 0) >= 1 && Object.keys(M).length) { const a = Object.keys(M).sort((x, y) => M[y] - M[x])[0]; return Math.max(...I.filter((i) => art(H.weather_code[i]) === a).map((i) => H.weather_code[i])); }
    const w = I.filter((i) => +H.time[i].slice(11, 13) >= 8 && +H.time[i].slice(11, 13) <= 18).map((i) => H.cloud_cover[i]).filter((v) => v != null), m = w.length ? w.reduce((x, y) => x + y, 0) / w.length : null;
    return m == null ? gew : m < 15 ? 0 : m < 40 ? 1 : m < 80 ? 2 : 3;
  });
  D.wind_speed_10m_max = je('wind_speed_10m', 'max', 1); D.wind_gusts_10m_max = je('wind_gusts_10m', 'max', 1); D.sunshine_duration = je('sunshine_duration', 'sum', 0);
  D.quelle = tage.map((tag) => { const q = H.quelle.filter((_, i) => H.time[i].slice(0, 10) === tag); return q.length && q.every((x) => x === 'g') ? 'g' : q.some((x) => x === 'g') ? 'gd' : q.some((x) => x === 'd') ? 'd' : null; });
  if (uv) D.uv_index_clear_sky_max = tage.map((tag) => { const w = uv.filter((x) => x[0].slice(0, 10) === tag); return w.some((x) => +x[0].slice(11, 13) >= 11 && +x[0].slice(11, 13) <= 14 && x[1] > 0) ? rund(Math.max(...w.map((x) => x[1])), 1) : null; });
  // Wolken des Vorabends ab 17 Uhr, damit die Nachtanzeige auch nach Mitternacht vollständig ist
  const VA = { time: [], cloud_cover: [] }; for (let k = 7; k > 0; k--) { const t = start - k * STD, c = g0 && g0.get(t) ? g0.get(t).tcc : null; if (c != null) { VA.time.push(lokal(t)); VA.cloud_cover.push(rund(c, 0)); } }
  // jetzt = nächstgelegene volle Stunde
  let n = 0; ms.forEach((t, i) => { if (Math.abs(t - jetzt) < Math.abs(ms[n] - jetzt)) n = i; });
  const C = { time: H.time[n] }; ['temperature_2m', 'relative_humidity_2m', 'apparent_temperature', 'precipitation', 'weather_code', 'cloud_cover', 'wind_speed_10m', 'wind_direction_10m', 'wind_gusts_10m', 'pressure_msl'].forEach((k) => { C[k] = H[k][n]; });
  const aus = { ort: name, latitude: la, longitude: lo, elevation: h, current: C, hourly: H, daily: D };
  if (VA.time.length) aus.vorabend = VA;
  // Spannen aus 17 Modellläufen. Schnee = Niederschlag mal Anteil nach der Schneefallgrenze (100 m unter dem Ort alles Schnee, 100 m darüber alles Regen).
  // Stundenwerte aufaddiert: die Spanne ist dadurch eher zu weit als zu eng.
  if (ens) {
    const teil = (g) => (g == null ? 0 : Math.max(0, Math.min(1, (h + 100 - g) / 200))), idx = new Map(ms.map((t, i) => [t, i]));
    const su = (von, bis) => { const s = { s: [0, 0, 0], n: [0, 0, 0], m: 0, tmin: null, tmax: null, boe: 0, k: 0 };
      for (let t = von; t < bis; t += STD) { const e = ens.get(t); if (!e || e.tp_p50 == null) continue; s.k++;
        [['p10', 'p90'], ['p50', 'p50'], ['p90', 'p10']].forEach((q, i) => { const n = e['tp_' + q[0]] || 0; s.n[i] += n; s.s[i] += n * teil(e['snowlmt_' + q[1]]) * 0.7; });
        if (idx.has(t)) s.m += H.snowfall[idx.get(t)] || 0;
        s.tmin = s.tmin == null ? e['2t_p10'] : Math.min(s.tmin, e['2t_p10']); s.tmax = s.tmax == null ? e['2t_p90'] : Math.max(s.tmax, e['2t_p90']); s.boe = Math.max(s.boe, e['10fg_p90'] || 0); }
      if (s.k < (bis - von) / STD - 1) return null;
      return { schnee_cm: [rund(Math.min(s.s[0], s.m), 1), rund(s.m, 1), rund(Math.max(s.s[2], s.m), 1)], niederschlag_mm: s.n.map((x) => rund(x, 1)), temperatur: [rund(s.tmin + kg, 1), rund(s.tmax + kg, 1)], boeen_bis: rund(s.boe * 3.6, 0) }; };
    const st = Math.floor(jetzt / STD) * STD + STD;
    aus.spannen = { hinweis: '10. bis 90. Perzentil aus 17 Modellläufen, Stundenwerte aufaddiert (Spanne eher zu weit als zu eng). schnee_cm: unten, Hauptlauf, oben', naechste_24h: su(st, st + 24 * STD),
      tage: tage.slice(0, 3).map((tag, k) => { const i = H.time.findIndex((t) => t.slice(0, 10) === tag), e = H.time.map((t) => t.slice(0, 10)).lastIndexOf(tag); return Object.assign({ tag }, su(k ? ms[i] + STD : Math.max(ms[i] + STD, st), ms[e] + 2 * STD) || {}); }) };
  }
  return aus;
}

async function wetter(liste, jetzt) {
  let start = Math.floor(jetzt / STD) * STD; while (lokal(start).slice(11, 13) !== '00') start -= STD;
  const zellen = liste.map((o) => zelle(o[1], o[2], o[5])), ab = '&start=' + new Date(start).toISOString().slice(0, 16), alm = liste.length === 1 && liste[0] === ORTE.firstalm;
  const st = [...new Set(liste.map((o) => o[4]).filter(Boolean))], ok = (p) => p.then((v) => v, (e) => { fehler.push(String(e.message || e)); return null; }), fehler = [];
  const [g1, g0, mos, ens, uv] = await Promise.all([
    ok(geosphere('nwp-v2-1h-1km', PAR, zellen, ab)),
    ok(geosphere('nwp-v2-1h-1km', PAR, zellen, '&start=' + new Date(start - 7 * STD).toISOString().slice(0, 16) + '&forecast_offset=5')),
    Promise.all(st.map((id) => ok(mosmix(id).then((m) => [id, m])))),
    alm ? ok(geosphere('ensemble-v2-1h-1km', ['snowlmt', 'tp', '2t'].map((p) => p + '_p10,' + p + '_p50,' + p + '_p90').join(',') + ',10fg_p90', zellen)) : null,
    alm ? ok(hole('https://api.met.no/weatherapi/locationforecast/2.0/complete?lat=47.6701&lon=11.854&altitude=1375').then((j) => j.properties.timeseries.map((x) => [lokal(Date.parse(x.time)), x.data.instant.details.ultraviolet_index_clear_sky]).filter((x) => x[1] != null))) : null
  ]);
  const M = Object.fromEntries(mos.filter(Boolean));
  if (!g1 && !g0 && !Object.keys(M).length) throw new Error('keine Quelle erreichbar: ' + fehler.join('; '));
  const aus = liste.map((o, i) => baue(o, start, jetzt, g1 && g1.reihen[i], g0 && g0.reihen[i], M[o[4]], ens && ens.reihen[0], uv));
  aus.forEach((a) => { a.lauf = g1 ? g1.lauf : null; a.abgerufen = new Date(jetzt).toISOString(); a.quellen = QUELLEN; if (fehler.length) a.hinweis = 'Nicht alle Quellen erreichbar'; });
  return { aus, fehler };
}
const QUELLEN = { g: 'GeoSphere Austria, Modell C-LAEF AlpeAdria 1 km (CC BY 4.0), https://data.hub.geosphere.at', d: 'Deutscher Wetterdienst, Punktvorhersage MOSMIX (CC BY 4.0), https://www.dwd.de', uv: 'MET Norway, Locationforecast (CC BY 4.0), https://api.met.no' };

module.exports = async (req, res) => {
  const q = req.query || {}, liste = [];
  if (q.punkt) {
    const p = String(q.punkt).split(',').map(Number);
    if (p.length === 3 && p.every(isFinite) && p[0] > 47.51 && p[0] < 47.85 && p[1] > 11.42 && p[1] < 12.18 && p[2] > 400 && p[2] < 2300) {
      const la = rund(p[0], 3), lo = rund(p[1], 3), h = Math.round(p[2]);
      // nächster Vorhersagepunkt des DWD nach Entfernung und Höhe (nur für Tag 3 bis 7)
      const s = [['P966', 47.67, 11.85, 1369], ['Z931', 47.68, 11.87, 1600], ['Z932', 47.67, 11.88, 1100], ['Z934', 47.7, 12.0, 1580], ['10980', 47.7, 12.02, 1832], ['P0308', 47.667, 11.517, 1545], ['K4179', 47.65, 11.75, 793], ['K4546', 47.683, 12.017, 805]]
        .map((x) => [x[0], Math.hypot((x[1] - la) * 111, (x[2] - lo) * 75) + Math.abs(x[3] - h) * 0.03]).sort((a, b) => a[1] - b[1])[0];
      liste.push(['Punkt', la, lo, h, s[0]]);
    }
  } else String(q.ort || 'firstalm').split(',').slice(0, 4).forEach((k) => { if (ORTE[k]) liste.push(ORTE[k]); });
  if (!liste.length) { res.setHeader('Cache-Control', 'public, s-maxage=86400'); return res.status(400).json({ fehler: 'Unbekannter Ort. Möglich: ' + Object.keys(ORTE).join(', ') }); }
  try {
    const { aus, fehler } = await wetter(liste, Date.now());
    res.setHeader('Cache-Control', fehler.length ? 'public, s-maxage=180, stale-while-revalidate=600' : 'public, s-maxage=1200, stale-while-revalidate=7200');
    res.status(200).json(aus.length === 1 ? aus[0] : aus);
  } catch (e) {
    res.setHeader('Cache-Control', 'public, s-maxage=60');
    res.status(502).json({ fehler: 'Wetterdaten gerade nicht erreichbar' });
  }
};
