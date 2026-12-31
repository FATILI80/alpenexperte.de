// Radarbilder für die Regen- und Schneekarte: Radarkomposit RV des Deutschen Wetterdienstes (1 km, 5 Minuten) über Bright Sky.
// Letzte 2 Stunden gemessen, 2 Stunden Kurzfristvorhersage, jedes zweite Bild. Ausschnitt und Größe wie scripts/karte.py und js/niederschlag.js.
const zlib = require('zlib');
const W = 440, H = 391, X0 = 9.4, X1 = 14.6, Y0 = 46.35, Y1 = 49.45, ALM = [11.854, 47.6701];
const STUFEN = [0.2, 0.5, 1, 2.5, 5, 10], FARBEN = ['c5e6e2', '8accc6', '45a6a3', '1f7781', '5a4a9e', 'a32c68'];
const UA = { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } };
// Gitter DE1200: polarstereografisch auf dem Ellipsoid WGS84, Bildpunkt [Zeile, Spalte] zu Länge und Breite
const A = 6378137, B = 6356752.3142451802, E = Math.sqrt(1 - (B / A) ** 2), rad = (g) => g * Math.PI / 180;
const tf = (f) => Math.tan(Math.PI / 4 - f / 2) / ((1 - E * Math.sin(f)) / (1 + E * Math.sin(f))) ** (E / 2);
const FC = rad(60), K = A * Math.cos(FC) / Math.sqrt(1 - (E * Math.sin(FC)) ** 2) / tf(FC);
function gitter(lon, lat) {
  const r = K * tf(rad(lat)), l = rad(lon - 10);
  return [(r * Math.cos(l) - 3622588.8619310018) / 1000, (r * Math.sin(l) + 543196.83521776402) / 1000];
}
const merk = (f) => Math.log(Math.tan(Math.PI / 4 + rad(f) / 2));
let TAFEL = null;
function tafel() { // je Bildpunkt die Stelle im Radarausschnitt
  if (TAFEL) return TAFEL;
  const z = new Float64Array(W * H), s = new Float64Array(W * H); let a = 1e9, b = 1e9, c = 0, d = 0;
  for (let y = 0; y < H; y++) {
    const lat = (2 * Math.atan(Math.exp(merk(Y1) - (y + 0.5) / H * (merk(Y1) - merk(Y0)))) - Math.PI / 2) * 180 / Math.PI;
    for (let x = 0; x < W; x++) {
      const [p, q] = gitter(X0 + (x + 0.5) / W * (X1 - X0), lat), i = y * W + x; z[i] = p; s[i] = q;
      a = Math.min(a, p); c = Math.max(c, p); b = Math.min(b, q); d = Math.max(d, q);
    }
  }
  const box = [Math.floor(a), Math.floor(b), Math.ceil(c), Math.ceil(d)], breit = box[3] - box[1] + 1, idx = new Uint32Array(W * H);
  for (let i = 0; i < idx.length; i++) idx[i] = (Math.round(z[i]) - box[0]) * breit + Math.round(s[i]) - box[1];
  const [p, q] = gitter(...ALM);
  return (TAFEL = { box, breit, idx, alm: (Math.round(p) - box[0]) * breit + Math.round(q) - box[1] });
}
const CRC = Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n >>> 0; });
function stueck(art, daten) {
  const k = Buffer.concat([Buffer.from(art, 'latin1'), daten]), l = Buffer.alloc(4), c = Buffer.alloc(4); let s = 0xffffffff;
  for (const x of k) s = CRC[(s ^ x) & 255] ^ (s >>> 8);
  l.writeUInt32BE(daten.length); c.writeUInt32BE((s ^ 0xffffffff) >>> 0); return Buffer.concat([l, k, c]);
}
const KOPF = (() => { const b = Buffer.alloc(13); b.writeUInt32BE(W, 0); b.writeUInt32BE(H, 4); b[8] = 4; b[9] = 3; return stueck('IHDR', b); })();
const PALETTE = stueck('PLTE', Buffer.from('000000' + FARBEN.join(''), 'hex')), KLAR = stueck('tRNS', Buffer.from([0]));
const STUFE = (v) => { const mm = v * 0.12; let k = 0; while (k < 6 && mm >= STUFEN[k]) k++; return k; }; // 0,01 mm in 5 Minuten -> mm in der Stunde
function png(werte, idx) {
  const zl = Math.ceil(W / 2) + 1, roh = Buffer.alloc(zl * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const k = STUFE(werte[idx[y * W + x]]); if (k) roh[y * zl + 1 + (x >> 1)] |= x & 1 ? k : k << 4; }
  return Buffer.concat([Buffer.from('89504e470d0a1a0a', 'hex'), KOPF, PALETTE, KLAR, stueck('IDAT', zlib.deflateSync(roh, { level: 9 })), stueck('IEND', Buffer.alloc(0))]).toString('base64');
}
async function radarbilder(jetzt = Date.now(), abruf = fetch) {
  const t = tafel(), iso = (ms) => new Date(ms).toISOString();
  const r = await abruf(`https://api.brightsky.dev/radar?bbox=${t.box.join(',')}&format=compressed&date=${iso(jetzt - 75e5)}&last_date=${iso(jetzt + 75e5)}`, UA);
  if (!r.ok) throw new Error('Radar ' + r.status);
  const L = (await r.json()).radar.map((x) => ({ t: Date.parse(x.timestamp), lauf: Date.parse(String(x.source).split('::').pop()), p: x.precipitation_5 }));
  if (L.length < 20) throw new Error('Radar unvollständig');
  const letzte = Math.max(...L.map((x) => x.lauf).filter(isFinite)); // Zeitpunkt der jüngsten Messung
  if (!isFinite(letzte) || jetzt - letzte > 45 * 6e4) throw new Error('Radar veraltet');
  const F = L.filter((x) => (x.t - letzte) % 6e5 === 0 && Math.abs(x.t - letzte) <= 72e5).sort((a, b) => a.t - b.t);
  const aus = { gemessen_bis: letzte / 1000, zeiten: [], bilder: [], alm: [] };
  for (const x of F) {
    const b = zlib.inflateSync(Buffer.from(x.p, 'base64')), v = new Uint16Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length));
    aus.zeiten.push(x.t / 1000); aus.bilder.push(png(v, t.idx)); aus.alm.push(Math.round(v[t.alm] * 1.2) / 10);
  }
  return aus;
}
module.exports = { radarbilder, gitter };
