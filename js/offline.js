// Knopf „Offline speichern“ unter der Überschrift (Touren, Sicherheit, Anreise, Heimweg, türkische und englische Seiten). Speichert erst auf Antippen, siehe /offline-sw.js.
(function () {
  if (!('serviceWorker' in navigator) || !window.caches || /translate\.goog$/.test(location.hostname)) return;
  var T = { de: ['Offline speichern', 'Speichere …', 'Offline gespeichert. Entfernen?', 'Das hat nicht geklappt. Bitte mit Netz nochmal versuchen.', 'Karten und Live-Werte brauchen trotzdem Netz.'],
    tr: ['Çevrimdışı kaydet', 'Kaydediliyor …', 'Çevrimdışı kayıtlı. Kaldırılsın mı?', 'Olmadı. Bağlantı varken tekrar dene.', 'Harita ve canlı veriler yine internet ister.'],
    en: ['Save for offline use', 'Saving …', 'Saved for offline use. Remove?', 'That did not work. Please try again with a connection.', 'Maps and live data still need a connection.'] }[document.documentElement.lang] ;
  var h1 = document.querySelector('main h1'); if (!T || !h1) return;
  var url = location.origin + location.pathname, schl = url.replace(/\/index\.html$/, '/'), da = false;
  var box = document.createElement('div'), k = document.createElement('button'), i = document.createElement('span');
  box.style.cssText = 'display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;margin:12px 0'; i.style.cssText = 'font-size:.92rem;color:#374151'; i.setAttribute('aria-live', 'polite');
  k.type = 'button'; k.id = 'offline-knopf'; k.style.cssText = 'min-height:44px;padding:9px 14px;border:1px solid #14532d;border-radius:8px;background:#fff;color:#14532d;font:inherit;font-weight:700;cursor:pointer';
  box.appendChild(k); box.appendChild(i);
  var nach = h1.nextElementSibling && h1.nextElementSibling.tagName === 'P' ? h1.nextElementSibling : h1; nach.parentNode.insertBefore(box, nach.nextSibling);
  function zeige(x) { da = x; k.disabled = false; k.textContent = x ? T[2] : T[0]; i.textContent = x ? T[4] : ''; }
  function schick(m) { return navigator.serviceWorker.ready.then(function (r) { return new Promise(function (ok, nein) { var c = new MessageChannel(), w = setTimeout(function () { nein(new Error('Zeit')); }, 40000); c.port1.onmessage = function (e) { clearTimeout(w); e.data.ok ? ok() : nein(new Error(e.data.fehler)); }; r.active.postMessage(m, [c.port2]); }); }); }
  zeige(false);
  caches.has('offline-seiten-1').then(function (x) { return x && caches.open('offline-seiten-1').then(function (c) { return c.match(schl); }); }).then(function (r) { if (r) zeige(true); }).catch(function () {});
  k.addEventListener('click', function () {
    var weg = da; k.disabled = true; if (!weg) k.textContent = T[1];
    var teile = performance.getEntriesByType('resource').map(function (e) { return e.name; }).filter(function (n) { return n.indexOf(location.origin) === 0; });
    document.querySelectorAll('main img').forEach(function (b) { if (b.currentSrc) teile.push(b.currentSrc); });
    (weg ? schick({ was: 'loeschen', url: url }) : navigator.serviceWorker.register('/offline-sw.js', { scope: '/' }).then(function () { return schick({ was: 'speichern', url: url, teile: teile }); }))
      .then(function () { zeige(!weg); }).catch(function () { zeige(weg); i.textContent = T[3]; });
  });
})();
