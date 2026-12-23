// Aktuelle Bahndaten (TLE) von CelesTrak. 6 Stunden Cache.
// ohne Parameter: ISS · ?gruppe=hell: die hellsten Satelliten (CelesTrak "visual") · ?gruppe=neu: frisch gestartete Starlink-Ketten
// Neue Satelliten haben sechsstellige Katalognummern und fehlen deshalb im alten TLE-Format; Starlink kommt darum als JSON (OMM) und wird hier umgerechnet.
const GRUPPEN = { hell: 'visual', neu: 'starlink' };
const expo = (x) => { if (!x) return ' 00000+0'; const e = Math.floor(Math.log10(Math.abs(x))) + 1, m = Math.round(Math.abs(x) / 10 ** e * 1e5); return (x < 0 ? '-' : ' ') + String(m).padStart(5, '0').slice(0, 5) + (e < 0 ? '-' : '+') + Math.abs(e); };
function omm(o) { // Bahnelemente (OMM) -> zwei TLE-Zeilen mit Ersatz-Katalognummer
  const d = new Date(o.EPOCH + 'Z'), tag = (d - Date.UTC(d.getUTCFullYear(), 0, 1)) / 864e5 + 1, w = (x) => (+x).toFixed(4).padStart(8);
  const nd = (o.MEAN_MOTION_DOT < 0 ? '-' : ' ') + Math.abs(o.MEAN_MOTION_DOT).toFixed(8).slice(1);
  return { l1: `1 99999U ${o.OBJECT_ID.slice(2, 4)}${o.OBJECT_ID.slice(5).padEnd(6)} ${String(d.getUTCFullYear()).slice(2)}${tag.toFixed(8).padStart(12, '0')} ${nd} ${expo(o.MEAN_MOTION_DDOT)} ${expo(o.BSTAR)} 0  9990`,
    l2: `2 99999 ${w(o.INCLINATION)} ${w(o.RA_OF_ASC_NODE)} ${(+o.ECCENTRICITY).toFixed(7).slice(2)} ${w(o.ARG_OF_PERICENTER)} ${w(o.MEAN_ANOMALY)} ${(+o.MEAN_MOTION).toFixed(8).padStart(11)}    10` };
}
function ketten(alle) { // je Start: tief (unter 400 km), mindestens 10 Satelliten und noch dicht beieinander
  const S = {}, hoehe = (n) => Math.cbrt(398600.4418 / (n * 2 * Math.PI / 86400) ** 2) - 6378.1;
  for (const o of alle) (S[o.OBJECT_ID.slice(0, 8)] = S[o.OBJECT_ID.slice(0, 8)] || []).push(o);
  const jung = Object.keys(S).sort().slice(-15), out = [];
  for (const k of jung) {
    const jetzt = Date.now(), L = S[k].map((o) => ({ o, h: hoehe(o.MEAN_MOTION), u: (o.ARG_OF_PERICENTER + o.MEAN_ANOMALY + (jetzt - new Date(o.EPOCH + 'Z')) / 864e5 * o.MEAN_MOTION * 360) % 360 })).filter((x) => x.h < 400);
    if (L.length < 10) continue;
    L.sort((a, b) => a.u - b.u); let gr = 0, ab = 0; // größte Lücke auf der Bahn -> Rest ist die Länge der Kette
    L.forEach((x, i) => { const n = L[(i + 1) % L.length].u + (i === L.length - 1 ? 360 : 0), l = n - x.u; if (l > gr) { gr = l; ab = i + 1; } });
    const laenge = 360 - gr, m = L[(ab + (L.length >> 1)) % L.length];
    if (laenge <= 40) out.push({ name: 'STARLINK ' + k, n: L.length, hoehe: Math.round(m.h), laenge: Math.round(laenge), ...omm(m.o) });
  }
  return { out, jung: jung.map((k) => k + ':' + S[k].length + '@' + Math.round(hoehe(S[k][S[k].length >> 1].MEAN_MOTION))) };
}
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
    let liste = [], info, ok = false;
    try {
      const r = await fetch(`https://celestrak.org/NORAD/elements/gp.php?GROUP=${g}&FORMAT=${g === 'starlink' ? 'JSON' : 'TLE'}`, ua);
      if (r.ok) { if (g === 'starlink') { const k = ketten(await r.json()); liste = k.out; info = k.jung; } else liste = zerlege(await r.text()); ok = true; }
    } catch (e) { ok = false; }
    if (!ok) res.setHeader('Cache-Control', 'public, s-maxage=900'); // Abruf misslungen: nicht 6 Stunden lang leer bleiben
    return res.status(200).json({ quelle: 'CelesTrak (celestrak.org)', gruppe: g, ok, anzahl: liste.length, starts: info, tle: liste });
  }
  let tle = null;
  try { const r = await fetch('https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE', ua); if (r.ok) { const z = (await r.text()).trim().split(/\r?\n/); if (z.length >= 3) tle = { name: z[0].trim(), l1: z[1].trim(), l2: z[2].trim() }; } } catch (e) { tle = null; }
  if (!tle) res.setHeader('Cache-Control', 'public, s-maxage=900');
  res.status(200).json({ quelle: 'CelesTrak (celestrak.org)', tle });
};
