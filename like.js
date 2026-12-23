// Like-Zähler für eingereichte Touren (Vercel Function).
// Speichert nur eine Zahl pro Tour – keine IP, keine Cookies, keine personenbezogenen Daten.
// Benötigt eine Upstash-Redis-Datenbank (Vercel Marketplace), die KV_REST_API_URL/KV_REST_API_TOKEN setzt.
const ID = /^[a-z0-9-]{3,60}$/;

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!url || !token) return res.status(503).json({ error: 'nicht eingerichtet' });

  const q = req.query || {};
  const ids = String(q.ids || q.id || '').split(',').filter((x) => ID.test(x)).slice(0, 60);
  if (!ids.length) return res.status(400).json({ error: 'id fehlt' });
  const redis = (pfad) => fetch(`${url}/${pfad}`, { headers: { Authorization: `Bearer ${token}` } }).then((r) => r.json());

  try {
    if (req.method === 'POST') {
      const id = ids[0];
      const minus = q.aktion === 'weg';
      let r = await redis(`${minus ? 'decr' : 'incr'}/like:${id}`);
      if (minus && r.result < 0) r = await redis(`set/like:${id}/0`).then(() => ({ result: 0 }));
      return res.status(200).json({ [id]: Number(r.result) || 0 });
    }
    const r = await redis(`mget/${ids.map((i) => 'like:' + i).join('/')}`);
    const out = {};
    ids.forEach((i, n) => { out[i] = Number((r.result || [])[n]) || 0; });
    return res.status(200).json(out);
  } catch (e) {
    return res.status(502).json({ error: 'Speicher nicht erreichbar' });
  }
};
