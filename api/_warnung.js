// Unwetterwarnung für die Obere Firstalm als Push-Nachricht (Fatih, 25.12.2026). Probebetrieb, Seite /content/warnung/ ist nicht verlinkt.
// Aufruf über /api/warnung (Umschreibung in vercel.json auf api/beobachtung.js, weil Vercel Hobby höchstens 12 Funktionen erlaubt).
// Geprüft wird alle paar Minuten durch .github/workflows/warnung.yml. Quellen: DWD KONRAD3D (Gewitterzellen, Hagel, Blitze, Zugbahn für 60 Minuten),
// amtliche Warnungen (über brightsky.dev) und unsere DWD-Vorhersage (Branch "vorhersage").
// Gespeichert werden nur die technische Push-Adresse des Browsers und die letzten Meldungen (Upstash Redis). Anmelden geht nur mit Einladungslink;
// im Code steht davon nur der SHA-256-Wert. Der Schlüssel zum Unterschreiben (VAPID) entsteht beim ersten Aufruf und liegt nur in Redis.
const crypto = require('crypto');
const wetter = require('./wetter.js');
const HASH = '5303a7b514b502ba66cc8178d40e812aa39f946381508ed0538640d6edd17821';
const ALM = { lat: 47.6701, lon: 11.854 }, MAX_ABOS = 10;
const UA = { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' };
const ERLAUBT = /^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|([a-z0-9-]+\.)*push\.apple\.com|([a-z0-9-]+\.)*notify\.windows\.com)$/;
const sha = (s) => crypto.createHash('sha256').update(String(s)).digest('hex');
const b64 = (b) => Buffer.from(b).toString('base64url');

// ---------- Auswertung (reine Rechnung, wird in routing/warnung_test.js geprüft) ----------
const km = (p) => [(p.lon - ALM.lon) * 111.32 * Math.cos(ALM.lat * Math.PI / 180), (p.lat - ALM.lat) * 111.2]; // Lage zur Alm in km
function abstand(a, b) { // kleinster Abstand der Strecke a–b zur Alm
  const dx = b[0] - a[0], dy = b[1] - a[1], l = dx * dx + dy * dy, s = l ? Math.max(0, Math.min(1, -(a[0] * dx + a[1] * dy) / l)) : 0;
  return Math.hypot(a[0] + s * dx, a[1] + s * dy);
}
const feld = (x, n) => { const m = x.match(new RegExp('<' + n + '\\b[^>]*>([^<]*)</' + n + '>')); return m ? +m[1] : null; };
function zellen(xml) {
  return (xml.match(/<feature\b[\s\S]*?<\/feature>/g) || []).map((f) => {
    const zeit = f.match(/<reference_time\b[^>]*>([^<]+)</), g = f.match(/<centroid_3d>[\s\S]*?<\/centroid_3d>/);
    if (!zeit || !g) return null;
    const bahn = [{ t: Date.parse(zeit[1]), lat: feld(g[0], 'latitude'), lon: feld(g[0], 'longitude') }];
    for (const c of f.match(/<centroid_forecast\b[\s\S]*?<\/centroid_forecast>/g) || []) bahn.push({ t: Date.parse(c.match(/forecast_time="([^"]+)"/)[1]), lat: feld(c, 'latitude'), lon: feld(c, 'longitude') });
    return { bahn, flaeche: feld(f, 'covered_area') || 0, stufe: feld(f, 'severity') || 0, hagel: (feld(f, 'hail_flag') || 0) > 0 || (feld(f, 'area_hail_total') || 0) > 0, blitze: feld(f, 'lightning_rate') || 0 };
  }).filter(Boolean);
}
function ankunft(z) { // Zeitpunkt, zu dem die Zelle der Alm nahe genug kommt, sonst null. Umkreis: halbe Zellengröße plus 4 km Sicherheit
  const r = Math.max(2, Math.min(10, Math.sqrt(z.flaeche / Math.PI))) + 4, p = z.bahn.map(km);
  if (Math.hypot(...p[0]) <= r) return z.bahn[0].t;
  for (let i = 1; i < p.length; i++) if (abstand(p[i - 1], p[i]) <= r) return z.bahn[i].t;
  return null;
}
const uhr = (t) => new Intl.DateTimeFormat('de-DE', { timeZone: 'Europe/Berlin', weekday: 'short', hour: '2-digit', minute: '2-digit' }).format(new Date(t)).replace(',', '');
const stunde = (t) => +new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', hour: '2-digit', hourCycle: 'h23' }).format(new Date(t));
const dauer = (t, jetzt) => { const m = Math.round((t - jetzt) / 6e4 / 5) * 5; return m <= 5 ? 'Es kann jeden Moment da sein.' : `Voraussichtlich in etwa ${m} Minuten an der Alm.`; };
// q = { zellen, alarme, vorhersage: { t0, bo, sn, t } }; Ergebnis: Meldungen mit Sperrzeit in Sekunden, damit dieselbe Lage nur einmal gemeldet wird
function lage(jetzt, q) {
  const aus = [], treffer = (q.zellen || []).map((z) => ({ z, an: ankunft(z) })).filter((x) => x.an != null && (x.z.hagel || x.z.blitze > 0 || x.z.stufe >= 2)).sort((a, b) => a.an - b.an);
  const h = treffer.find((x) => x.z.hagel);
  if (h) aus.push({ id: 'zelle-hagel', auch: ['zelle-gewitter'], sperre: 5400, eilig: true, titel: '🧊 Hagelgefahr an der Alm', text: `Eine Gewitterzelle mit Hagel zieht auf die Alm zu. ${dauer(h.an, jetzt)} Schirme und Polster rein.` });
  else if (treffer.length) aus.push({ id: 'zelle-gewitter', sperre: 5400, eilig: true, titel: '⚡ Gewitter zieht zur Alm', text: `${dauer(treffer[0].an, jetzt)} Schirme zu und Gäste auf der Terrasse informieren.` });
  const amt = (q.alarme || []).filter((a) => a.status !== 'test' && /^(moderate|severe|extreme)$/i.test(a.severity || '') && Date.parse(a.expires || a.ends || 0) > jetzt);
  for (const a of amt) {
    const bis = Date.parse(a.expires || a.ends), von = Date.parse(a.onset || a.effective || 0);
    const id = 'amt-' + sha(a.event_de + '|' + a.severity).slice(0, 12);
    const alt = aus.find((x) => x.id === id), text = String(a.description_de || '').replace(/\s+/g, ' ').trim(), sperre = Math.round((bis - jetzt) / 1000) + 6 * 3600;
    if (alt) { alt.sperre = Math.max(alt.sperre, sperre); continue; }
    aus.push({ id, amtlich: true, verlaengern: true, sperre, eilig: /gewitter|orkan|hagel/i.test(a.event_de || ''), titel: '⚠️ ' + (a.headline_de || 'Amtliche Warnung').replace(/^Amtliche (WARNUNG|UNWETTERWARNUNG)/, (_, w) => (w === 'WARNUNG' ? 'Amtliche Warnung' : 'Amtliche Unwetterwarnung')),
      text: `${von > jetzt ? 'Von ' + uhr(von) + ' bis ' : 'Bis '}${uhr(bis)} Uhr. ${text.length > 260 ? text.slice(0, 257).replace(/\s\S*$/, '') + ' …' : text}` });
  }
  const v = q.vorhersage, hat = (re) => amt.some((a) => re.test(a.event_de || '')), tags = stunde(jetzt) >= 6 && stunde(jetzt) < 22;
  if (v && tags) { // eigene Vorhersage nur tagsüber und nur, wenn der DWD noch nicht amtlich warnt
    const i0 = Math.floor(jetzt / 3600e3) - v.t0, nur = (a, n) => a.slice(i0, i0 + n).map((x) => (x == null ? 0 : x));
    const b = nur(v.bo, 6), bm = Math.max(0, ...b);
    if (bm >= 80 && !hat(/wind|sturm|böen|orkan/i)) aus.push({ id: 'vor-sturm', sperre: 12 * 3600, titel: '💨 Sturm an der Alm möglich', text: `Laut Vorhersage gegen ${uhr((v.t0 + i0 + b.indexOf(bm)) * 3600e3)} Uhr Böen um ${Math.round(bm / 10) * 10} km/h. Alles Lose auf der Terrasse sichern.` });
    let cm = 0; for (let k = 0; k < 12; k++) cm += wetter.schneeCm(v.sn[i0 + k], v.t[i0 + k]) || 0;
    if (cm >= 10 && !hat(/schnee/i)) aus.push({ id: 'vor-schnee', sperre: 12 * 3600, titel: '❄️ Viel Schnee erwartet', text: `Laut Vorhersage fallen an der Alm in den nächsten 12 Stunden rund ${Math.round(cm / 5) * 5} cm. Es kann auch mehr werden.` });
  }
  return aus;
}

// Regen für die Terrasse (Idee einer Kollegin, 25.12.2026): nur wenn jemand „Terrasse steht“ angetippt hat. radar = [{t, mm, umkreis}] in mm je 5 Minuten
// Flächigen Bergregen sieht das Radar oft kaum (25.12.2026: rund ein Zehntel der Stationswerte), darum als zweite Quelle die Vorhersage v (Stundensummen rr, jeweils bis zur vollen Stunde)
function regen(jetzt, radar, v) {
  const nass = (r) => r.mm >= 0.03 || r.umkreis >= 0.1, t = (r) => Date.parse(r.t);
  const k = (radar || []).find((r) => t(r) > jetzt - 6e5 && t(r) <= jetzt + 6e6 && nass(r));
  if (!k) {
    const i0 = Math.floor(jetzt / 3600e3) - (v ? v.t0 : 0), n = v && v.rr ? [1, 2].find((x) => (v.rr[i0 + x] || 0) >= 0.3) : 0;
    return n ? { id: 'vor-regen', sperre: 3 * 3600, titel: n === 1 ? '🌧️ Regen in der nächsten Stunde möglich' : '🌧️ Regen in ein bis zwei Stunden möglich', text: 'So steht es in der Vorhersage, auf dem Radar ist noch nichts zu sehen. Kurz zum Himmel schauen.' } : null;
  }
  const min = Math.round((t(k) - jetzt) / 6e4 / 5) * 5;
  return { id: 'regen', auch: ['vor-regen'], sperre: 5400, eilig: true, titel: min <= 5 ? '🌧️ Regen ist da' : `🌧️ Regen in etwa ${min} Minuten`, text: 'Besteck, Felle und Menüs rein, dann die Polster.' };
}
const bisAbend = (jetzt) => { const [h, m] = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(new Date(jetzt)).split(':').map(Number), s = (22 * 60 - h * 60 - m) * 60; return s > 1800 ? s : 7200; }; // schaltet sich um 22 Uhr ab

// ---------- Wächter: meldet, wenn die Prüfung selbst stillsteht (31.12.2026) ----------
// stand = letzter gespeicherter Prüfstand; aus = seit wann die Störung schon gemeldet ist (null = keine). Ergebnis: null, eine Störungs- oder eine Entwarnungsmeldung
const STILL = 45; // Minuten ohne Prüfung bis zur Meldung (normal sind 5)
function wache(jetzt, stand, aus) {
  const min = stand ? Math.round((jetzt - Date.parse(stand.zeit)) / 6e4) : Infinity, f = (stand && stand.fehler) || {}, blind = !!(f.zellen && f.alarme);
  if (min <= STILL && !blind) return aus ? { id: 'system', art: 'wieder', titel: '✅ Warnsystem läuft wieder', text: 'Ab jetzt kommen wieder Warnungen aufs Handy.' } : null;
  if (aus) return null; // schon gemeldet
  return { id: 'system', art: 'aus', eilig: true, titel: '🔴 Warnsystem steht still', text: (min > STILL ? 'Seit mehr als ' + STILL + ' Minuten wurde nicht geprüft.' : 'Gewitterradar und amtliche Warnungen sind nicht erreichbar.') + ' Im Moment kommen keine Unwetterwarnungen. Bitte selbst zum Himmel und auf dwd.de schauen.' };
}

// ---------- Quellen ----------
async function hole(url, art) { const r = await fetch(url, { headers: UA, signal: AbortSignal.timeout(8000) }); if (!r.ok) throw new Error('HTTP ' + r.status); return art === 'text' ? r.text() : r.json(); }
async function konrad(jetzt) { // neueste Datei: alle 5 Minuten, erscheint rund 5 Minuten später
  for (let k = 0; k < 5; k++) {
    const n = new Date(Math.floor(jetzt / 3e5) * 3e5 - k * 3e5).toISOString().slice(0, 16).replace(/[-:]/g, '') + '00';
    try { return zellen(await hole(`https://opendata.dwd.de/weather/radar/konrad3d/KONRAD3D_${n}.xml`, 'text')); } catch (e) { if (!/HTTP 404/.test(e.message)) throw e; }
  }
  throw new Error('keine aktuelle Datei');
}
async function radar(jetzt) {
  const j = await hole(`https://api.brightsky.dev/radar?lat=${ALM.lat}&lon=${ALM.lon}&distance=2000&format=plain&date=${new Date(Math.floor(jetzt / 3e5) * 3e5 - 9e5).toISOString()}&last_date=${new Date(jetzt + 72e5).toISOString()}`), m = j.latlon_position;
  return (j.radar || []).map((r) => { const P = r.precipitation_5, y = m ? Math.min(P.length - 1, Math.max(0, Math.round(m.y))) : P.length >> 1, x = m ? Math.min(P[0].length - 1, Math.max(0, Math.round(m.x))) : P[0].length >> 1; return { t: r.timestamp, mm: P[y][x] / 100, umkreis: Math.max(...P.flat()) / 100 }; });
}
async function sammle(jetzt, terrasse) {
  const q = {}, fehler = {}, f = (n, p) => p.then((x) => { q[n] = x; }).catch((e) => { fehler[n] = String(e.message || e).slice(0, 80); });
  await Promise.all([terrasse ? f('radar', radar(jetzt)) : null, f('zellen', konrad(jetzt)), f('alarme', hole(`https://api.brightsky.dev/alerts?lat=${ALM.lat}&lon=${ALM.lon}`).then((j) => j.alerts || [])),
    f('vorhersage', wetter.daten().then((d) => { if (jetzt - Date.parse(d.erzeugt) > 12 * 3600e3) throw new Error('veraltet'); const p = d.punkte.firstalm; return { t0: d.t0, bo: p.bo, sn: p.sn, rr: p.rr, t: p.t }; }))]);
  return { q, fehler };
}

// ---------- Web Push (RFC 8291 Verschlüsselung, RFC 8292 VAPID) ohne Zusatzpaket ----------
const hkdf = (salt, ikm, info, n) => Buffer.from(crypto.hkdfSync('sha256', ikm, salt, info, n));
function verschluesseln(abo, klartext) {
  const ua = Buffer.from(abo.keys.p256dh, 'base64url'), auth = Buffer.from(abo.keys.auth, 'base64url'), e = crypto.createECDH('prime256v1'), as = e.generateKeys(), salt = crypto.randomBytes(16);
  const ikm = hkdf(auth, e.computeSecret(ua), Buffer.concat([Buffer.from('WebPush: info\0'), ua, as]), 32);
  const c = crypto.createCipheriv('aes-128-gcm', hkdf(salt, ikm, Buffer.from('Content-Encoding: aes128gcm\0'), 16), hkdf(salt, ikm, Buffer.from('Content-Encoding: nonce\0'), 12));
  const rs = Buffer.alloc(4); rs.writeUInt32BE(4096);
  return Buffer.concat([salt, rs, Buffer.from([as.length]), as, c.update(Buffer.concat([Buffer.from(klartext), Buffer.from([2])])), c.final(), c.getAuthTag()]);
}
function vapid(jwk, endpoint) {
  const kopf = b64(JSON.stringify({ typ: 'JWT', alg: 'ES256' })) + '.' + b64(JSON.stringify({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: 'mailto:oezhanfatih@gmail.com' }));
  return `vapid t=${kopf}.${b64(crypto.sign('sha256', Buffer.from(kopf), { key: crypto.createPrivateKey({ key: jwk, format: 'jwk' }), dsaEncoding: 'ieee-p1363' }))}, k=${oeffentlich(jwk)}`;
}
const oeffentlich = (jwk) => b64(Buffer.concat([Buffer.from([4]), Buffer.from(jwk.x, 'base64url'), Buffer.from(jwk.y, 'base64url')]));
async function sende(jwk, abo, m) {
  const daten = JSON.stringify({ titel: m.titel, text: m.text, id: m.id });
  const r = await fetch(abo.endpoint, { method: 'POST', signal: AbortSignal.timeout(8000), body: verschluesseln(abo, daten), headers: { Authorization: vapid(jwk, abo.endpoint), 'Content-Encoding': 'aes128gcm', 'Content-Type': 'application/octet-stream', TTL: m.eilig ? '1800' : '14400', Urgency: 'high' } });
  return r.status;
}

// ---------- Schnittstelle ----------
async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL, token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
  if (!url || !token) return res.status(503).json({ fehler: 'Speicher nicht eingerichtet' });
  const redis = async (...cmd) => { const r = await fetch(url, { method: 'POST', headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) }), j = await r.json(); if (j.error) throw new Error('Speicher'); return j.result; };
  const schluessel = async () => {
    let s = await redis('GET', 'warn:vapid');
    if (!s) { await redis('SET', 'warn:vapid', JSON.stringify(crypto.generateKeyPairSync('ec', { namedCurve: 'P-256' }).privateKey.export({ format: 'jwk' })), 'NX'); s = await redis('GET', 'warn:vapid'); }
    return JSON.parse(s);
  };
  const abos = async () => { const a = (await redis('HGETALL', 'warn:abos')) || [], l = []; for (let i = 0; i < a.length; i += 2) l.push([a[i], JSON.parse(a[i + 1])]); return l; };
  try {
    if (req.method === 'POST') {
      let b = req.body; if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = {}; } } b = b || {};
      const abo = b.abo || {}, id = sha(abo.endpoint || '');
      if (b.aktion === 'an') {
        if (sha(b.code || '') !== HASH) return res.status(403).json({ fehler: 'Der Einladungslink stimmt nicht.' });
        let u; try { u = new URL(abo.endpoint); } catch (e) { return res.status(400).json({ fehler: 'Push-Adresse fehlt' }); }
        const k = abo.keys || {};
        if (u.protocol !== 'https:' || u.port || !ERLAUBT.test(u.hostname) || abo.endpoint.length > 1000 || Buffer.from(String(k.p256dh || ''), 'base64url').length !== 65 || Buffer.from(String(k.auth || ''), 'base64url').length !== 16) return res.status(400).json({ fehler: 'Dieser Browser wird nicht unterstützt.' });
        if (!(await redis('HEXISTS', 'warn:abos', id)) && (await redis('HLEN', 'warn:abos')) >= MAX_ABOS) return res.status(409).json({ fehler: 'Es sind schon ' + MAX_ABOS + ' Geräte angemeldet.' });
        await redis('HSET', 'warn:abos', id, JSON.stringify({ endpoint: abo.endpoint, keys: { p256dh: k.p256dh, auth: k.auth } }));
        return res.status(200).json({ ok: true });
      }
      if (b.aktion === 'aus') { await redis('HDEL', 'warn:abos', id); return res.status(200).json({ ok: true }); }
      if (b.aktion === 'terrasse') {
        if (!(await redis('HEXISTS', 'warn:abos', id))) return res.status(404).json({ fehler: 'Dieses Gerät ist nicht angemeldet.' });
        if (b.an) { const s = bisAbend(Date.now()); await redis('SET', 'warn:terrasse', new Date(Date.now() + s * 1000).toISOString(), 'EX', s); await redis('DEL', 'warn:sperre:regen', 'warn:sperre:vor-regen'); } else await redis('DEL', 'warn:terrasse');
        return res.status(200).json({ ok: true });
      }
      if (b.aktion === 'test') {
        const s = await redis('HGET', 'warn:abos', id); if (!s) return res.status(404).json({ fehler: 'Dieses Gerät ist nicht angemeldet.' });
        if (!(await redis('SET', 'warn:test:' + id, '1', 'NX', 'EX', 10))) return res.status(429).json({ fehler: 'Bitte kurz warten.' });
        const st = await sende(await schluessel(), JSON.parse(s), { id: 'test', titel: '✅ Test von alpenexperte.de', text: 'So sieht eine Warnung aus. Mit dem Knopf unten schickst du sie in die WhatsApp-Gruppe.', eilig: true });
        return res.status(st < 300 ? 200 : 502).json(st < 300 ? { ok: true } : { fehler: 'Der Push-Dienst hat abgelehnt (' + st + ').' });
      }
      return res.status(400).json({ fehler: 'unbekannt' });
    }
    const was = (req.query || {}).aktion;
    if (was === 'schluessel') return res.status(200).json({ schluessel: oeffentlich(await schluessel()) });
    if (was === 'pruefen') {
      if (!(await redis('SET', 'warn:takt', '1', 'NX', 'EX', 150))) return res.status(200).json({ ok: true, uebersprungen: true });
      const jetzt = Date.now(), terrasse = await redis('GET', 'warn:terrasse'), { q, fehler } = await sammle(jetzt, terrasse), nass = terrasse ? regen(jetzt, q.radar, q.vorhersage) : null, M = lage(jetzt, q).concat(nass || []), L = await abos(), neu = [];
      if (L.length) {
        const jwk = await schluessel();
        for (const m of M) {
          if (!(await redis('SET', 'warn:sperre:' + m.id, '1', 'NX', 'EX', m.sperre))) { if (m.verlaengern) await redis('EXPIRE', 'warn:sperre:' + m.id, m.sperre); continue; }
          const st = await Promise.all(L.map(([, a]) => sende(jwk, a, m).catch(() => 0)));
          await Promise.all(st.map((s, i) => (s === 404 || s === 410 ? redis('HDEL', 'warn:abos', L[i][0]) : null))); // Gerät hat sich abgemeldet
          const an = st.filter((s) => s >= 200 && s < 300).length;
          if (!an) { await redis('DEL', 'warn:sperre:' + m.id); continue; } // beim nächsten Mal erneut versuchen
          for (const x of m.auch || []) await redis('SET', 'warn:sperre:' + x, '1', 'EX', m.sperre);
          await redis('LPUSH', 'warn:log', JSON.stringify({ zeit: new Date(jetzt).toISOString(), id: m.id, titel: m.titel, text: m.text, empfaenger: an })); await redis('LTRIM', 'warn:log', 0, 499); neu.push(m.titel);
        }
      }
      await redis('SET', 'warn:stand', JSON.stringify({ zeit: new Date(jetzt).toISOString(), fehler, zellen: (q.zellen || []).length, aktuell: M.map((m) => ({ titel: m.titel, text: m.text })) }));
      return res.status(200).json({ ok: true, geraete: L.length, gesendet: neu, aktuell: M.length, fehler });
    }
    if (was === 'wache') { // unabhängig vom 5-Minuten-Takt: stündlich aus messlog.yml und täglich über Vercel Cron
      const roh = await redis('GET', 'warn:stand'), aus = await redis('GET', 'warn:stoerung'), m = wache(Date.now(), roh ? JSON.parse(roh) : null, aus);
      if (!m) return res.status(200).json({ ok: true, stoerung: aus || null });
      const std = +new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', hour: '2-digit', hourCycle: 'h23' }).format(new Date());
      if (std < 6 || std >= 23) return res.status(200).json({ ok: true, nachts: m.titel }); // nachts niemanden wegen Technik wecken, der erste Aufruf ab 6 Uhr meldet es
      if (!(await redis('SET', 'warn:wache', '1', 'NX', 'EX', 60))) return res.status(200).json({ ok: true, uebersprungen: true }); // zwei gleichzeitige Aufrufe melden nur einmal
      const L = await abos(), jwk = L.length ? await schluessel() : null, st = await Promise.all(L.map(([, a]) => sende(jwk, a, m).catch(() => 0))), an = st.filter((x) => x >= 200 && x < 300).length;
      if (L.length && !an) return res.status(502).json({ fehler: 'Meldung nicht zugestellt' }); // Zustand bleibt, nächster Aufruf versucht es erneut
      if (m.art === 'aus') await redis('SET', 'warn:stoerung', new Date().toISOString()); else await redis('DEL', 'warn:stoerung');
      return res.status(200).json({ ok: true, gemeldet: m.titel, geraete: an });
    }
    const s = await redis('GET', 'warn:stand'), log = (await redis('LRANGE', 'warn:log', 0, 19)) || [];
    return res.status(200).json({ terrasse: await redis('GET', 'warn:terrasse'), stand: s ? JSON.parse(s) : null, meldungen: log.map((x) => JSON.parse(x)) });
  } catch (e) { return res.status(502).json({ fehler: 'Speicher nicht erreichbar' }); }
}
module.exports = handler;
Object.assign(module.exports, { lage, wache, regen, bisAbend, zellen, ankunft, verschluesseln, vapid, oeffentlich });
