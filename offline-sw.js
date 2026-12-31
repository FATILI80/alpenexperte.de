// Gespeicherte Seiten ohne Netz zeigen (31.12.2026). Wird erst eingerichtet, wenn jemand auf „Offline speichern“ tippt (js/offline.js).
// Regeln: Mit Netz kommt immer die aktuelle Seite. Ohne Netz nur ausdrücklich gespeicherte Seiten, mit Hinweis auf den Zeitpunkt.
// Messwerte, Wetter und Lawinenlage (/api/ und fremde Server) werden NIE gespeichert.
// Abschalten für alle: Inhalt ersetzen durch self.registration.unregister() im activate-Ereignis.
const SEITEN = 'offline-seiten-1', TEILE = 'offline-teile-1', NOTFALL = '/offline-hinweis.html';
const ART = /^\/(css|js|fonts|images|vendor)\//;
self.addEventListener('install', (e) => e.waitUntil(caches.open(TEILE).then((c) => c.add(NOTFALL)).then(() => self.skipWaiting())));
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
const ohne = (u) => { const x = new URL(u); x.search = ''; x.hash = ''; x.pathname = x.pathname.replace(/\/index\.html$/, '/'); return x.href; };
const HINWEIS = {
  de: (z) => `Kein Netz. Gespeicherte Fassung vom ${z}. Wetter, Lawinenlage, Fahrpläne und Öffnungszeiten können veraltet sein.`,
  tr: (z) => `Bağlantı yok. Bu sayfa ${z} tarihinde kaydedildi. Hava, çığ, otobüs ve açılış bilgileri eskimiş olabilir.`,
  en: (z) => `No connection. Copy saved on ${z}. Weather, avalanche, bus and opening information may be out of date.`
};
async function ausSpeicher(url) {
  const r = await (await caches.open(SEITEN)).match(ohne(url)); if (!r) return null;
  const text = await r.text(), s = (/<html[^>]*lang="(tr|en)/.exec(text) || [0, 'de'])[1];
  const z = new Date(r.headers.get('x-gespeichert')).toLocaleString({ de: 'de-DE', tr: 'tr-TR', en: 'en-GB' }[s], { timeZone: 'Europe/Berlin', day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' });
  const b = `<div role="status" style="position:sticky;top:0;z-index:9999;background:#7f1d1d;color:#fff;padding:12px 16px;font:600 16px/1.45 system-ui,sans-serif">${HINWEIS[s](z)}</div>`;
  return new Response(text.replace(/<body[^>]*>/, (m) => m + b), { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}
async function sichern(url, antwort) {
  const h = new Headers({ 'Content-Type': 'text/html; charset=utf-8', 'x-gespeichert': new Date().toISOString() });
  await (await caches.open(SEITEN)).put(ohne(url), new Response(await antwort.text(), { headers: h }));
}
async function seite(e) {
  const stopp = new AbortController(), uhr = setTimeout(() => stopp.abort(), 8000); // schwaches Netz: nach 8 Sekunden die gespeicherte Fassung
  try {
    const da = await (await caches.open(SEITEN)).match(ohne(e.request.url));
    const r = await fetch(e.request, da ? { signal: stopp.signal } : undefined); clearTimeout(uhr);
    if (da && r.ok && !r.redirected) e.waitUntil(sichern(e.request.url, r.clone())); // gespeicherte Seite auffrischen
    return r;
  } catch (f) { clearTimeout(uhr); return (await ausSpeicher(e.request.url)) || (await caches.match(NOTFALL)) || Response.error(); }
}
self.addEventListener('fetch', (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.startsWith('/_vercel/')) return;
  if (e.request.mode === 'navigate') return e.respondWith(seite(e));
  if (ART.test(u.pathname)) e.respondWith(fetch(e.request).catch(async (f) => { const c = await (await caches.open(TEILE)).match(e.request); if (c) return c; throw f; }));
});
self.addEventListener('message', (e) => {
  const d = e.data || {}, port = e.ports[0], fertig = (x) => port && port.postMessage(x);
  if (d.was === 'speichern') e.waitUntil((async () => {
    const r = await fetch(d.url, { cache: 'no-cache' }); if (!r.ok) throw new Error('HTTP ' + r.status);
    const c = await caches.open(TEILE), teile = (d.teile || []).filter((t) => { const u = new URL(t); return u.origin === location.origin && ART.test(u.pathname); }).slice(0, 120);
    await Promise.all(teile.map((t) => c.match(t).then((x) => x || c.add(t)).catch(() => {})));
    await sichern(d.url, r); fertig({ ok: true });
  })().catch((f) => fertig({ ok: false, fehler: String(f.message || f) })));
  if (d.was === 'loeschen') e.waitUntil((async () => {
    const c = await caches.open(SEITEN); await c.delete(ohne(d.url));
    if (!(await c.keys()).length) { await caches.delete(SEITEN); await caches.delete(TEILE); await self.registration.unregister(); } // nichts mehr gespeichert: alles weg
    fertig({ ok: true });
  })().catch(() => fertig({ ok: false })));
});
