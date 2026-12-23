// Messwerte der DWD-Station 04617 "Obere Firstalm/Schlierseer Berge" (1.373 m) aus dem DWD Climate Data Center:
// 10-Minuten-Niederschlag (aktuell, "now") und Tageswerte (Niederschlag, Schneehöhe, Neuschnee).
// Quelle: Deutscher Wetterdienst (CC BY 4.0). 15 Minuten Cache.
const zlib = require('zlib');
const B = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/';
function produkt(buf) { // kleine ZIP-Lesefunktion über das zentrale Verzeichnis
  const eocd = buf.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06])); if (eocd < 0) return null;
  let p = buf.readUInt32LE(eocd + 16); const n = buf.readUInt16LE(eocd + 10);
  for (let i = 0; i < n; i++) {
    const meth = buf.readUInt16LE(p + 10), csize = buf.readUInt32LE(p + 20), fl = buf.readUInt16LE(p + 28), el = buf.readUInt16LE(p + 30), cl = buf.readUInt16LE(p + 32), off = buf.readUInt32LE(p + 42);
    const name = buf.slice(p + 46, p + 46 + fl).toString('latin1'); p += 46 + fl + el + cl;
    if (!name.startsWith('produkt')) continue;
    const lfl = buf.readUInt16LE(off + 26), lel = buf.readUInt16LE(off + 28), d = buf.slice(off + 30 + lfl + lel, off + 30 + lfl + lel + csize);
    return (meth === 8 ? zlib.inflateRawSync(d) : d).toString('latin1');
  }
  return null;
}
async function hole(pfad) { const r = await fetch(B + pfad, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } }); if (!r.ok) throw new Error(r.status); return produkt(Buffer.from(await r.arrayBuffer())); }
const zeilen = (t) => t.trim().split('\n').slice(1).map((l) => l.split(';').map((x) => x.trim()));
module.exports = async (req, res) => {
  const out = { station: 'Obere Firstalm/Schlierseer Berge (DWD 04617, 1.373 m)', quelle: 'Deutscher Wetterdienst (DWD), Climate Data Center, CC BY 4.0', zehn: [], tage: [] };
  try {
    const t = await hole('10_minutes/precipitation/now/10minutenwerte_nieder_04617_now.zip');
    // MESS_DATUM in UTC (DWD 10-Minuten-Werte), RWS_10 = Niederschlag in mm je 10 Minuten
    out.zehn = zeilen(t).map((r) => ({ t: `${r[1].slice(0, 4)}-${r[1].slice(4, 6)}-${r[1].slice(6, 8)}T${r[1].slice(8, 10)}:${r[1].slice(10, 12)}:00Z`, mm: +r[4] })).filter((x) => x.mm >= 0).slice(-144);
  } catch (e) { out.fehler_zehn = String(e.message || e); }
  try {
    const t = await hole('daily/more_precip/recent/tageswerte_RR_04617_akt.zip');
    out.tage = zeilen(t).map((r) => ({ d: `${r[1].slice(0, 4)}-${r[1].slice(4, 6)}-${r[1].slice(6, 8)}`, rs: +r[3] >= 0 ? +r[3] : null, sh: +r[5] >= 0 ? +r[5] : null, nsh: +r[6] >= 0 ? +r[6] : null })).slice(-30);
  } catch (e) { out.fehler_tage = String(e.message || e); }
  res.setHeader('Cache-Control', 'public, s-maxage=900, stale-while-revalidate=1800');
  res.status(200).json(out);
};
// Für /api/jetzt: letzte 10-Minuten-Werte
module.exports.zehn = async () => zeilen(await hole('10_minutes/precipitation/now/10minutenwerte_nieder_04617_now.zip')).map((r) => ({ t: `${r[1].slice(0, 4)}-${r[1].slice(4, 6)}-${r[1].slice(6, 8)}T${r[1].slice(8, 10)}:${r[1].slice(10, 12)}:00Z`, mm: +r[4] })).filter((x) => x.mm >= 0).slice(-6);
