// Eigene Beobachtungen an der Oberen Firstalm (Fatih, ab 21.12.2026): Nebel, geschätzter Neuschnee, Zustand der Rodelbahn, kurze Notiz.
// Ein Eintrag pro Tag (überschreibbar). Lesen ist öffentlich (keine personenbezogenen Daten), Schreiben nur mit Schlüssel.
// Im Code steht nur der SHA-256-Wert des Schlüssels. Speicher: Upstash Redis (wie api/like.js). Die stündliche Mitschrift
// (scripts/zusatzlog.py) sichert alle Einträge zusätzlich als beobachtung.csv im Branch "messlog".
const crypto = require('crypto');
const HASH = 'f44ffec6cd20be0fbfc4cf135ad0f47656cc82ed56661e85ef18225b343329f8';
const NEBEL = ['nein', 'teilweise', 'ja'], RODEL = ['', 'gut', 'mittel', 'schlecht', 'geschlossen'];
const warnung = require('./_warnung.js'); // /api/warnung läuft hier mit (höchstens 12 Funktionen bei Vercel Hobby)
module.exports = async (req, res) => {
  if ((req.query || {}).modul === 'warnung') return warnung(req, res);
  res.setHeader('Cache-Control', 'no-store');
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!url || !token) return res.status(503).json({ fehler: 'Speicher nicht eingerichtet' });
  const redis = (cmd) => fetch(url, { method: 'POST', headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) }).then((r) => r.json());
  try {
    if (req.method === 'POST') {
      let b = req.body; if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } } b = b || {};
      if (crypto.createHash('sha256').update(String(b.schluessel || '')).digest('hex') !== HASH) return res.status(403).json({ fehler: 'Schlüssel falsch' });
      const datum = String(b.datum || ''), ns = Number(b.neuschnee);
      if (!/^20\d\d-\d\d-\d\d$/.test(datum)) return res.status(400).json({ fehler: 'Datum fehlt' });
      if (!NEBEL.includes(b.nebel)) return res.status(400).json({ fehler: 'Nebel fehlt' });
      if (!(ns >= 0 && ns <= 150)) return res.status(400).json({ fehler: 'Neuschnee 0–150 cm' });
      const eintrag = { datum, nebel: b.nebel, neuschnee: Math.round(ns), rodel: RODEL.includes(b.rodel) ? b.rodel : '', notiz: String(b.notiz || '').replace(/[\r\n,;<>]/g, ' ').slice(0, 160), erfasst: new Date().toISOString() };
      await redis(['HSET', 'beob', datum, JSON.stringify(eintrag)]);
      return res.status(200).json({ ok: true, eintrag });
    }
    const r = await redis(['HGETALL', 'beob']), a = r.result || [], liste = [];
    for (let i = 0; i < a.length; i += 2) { try { liste.push(JSON.parse(a[i + 1])); } catch (e) { /* überspringen */ } }
    liste.sort((x, y) => (x.datum < y.datum ? -1 : 1));
    return res.status(200).json({ quelle: 'Eigene Beobachtungen an der Oberen Firstalm (1.375 m), Fatih Özhan', beobachtungen: liste });
  } catch (e) { return res.status(502).json({ fehler: 'Speicher nicht erreichbar' }); }
};
