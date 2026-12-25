// Nur für /content/warnung/: zeigt Push-Warnungen an. Speichert nichts und greift nicht in den Rest der Seite ein.
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
self.addEventListener('push', function (e) {
  var d = {}; try { d = e.data.json(); } catch (x) { d = { titel: 'Warnung für die Alm', text: 'Bitte die Seite öffnen.' }; }
  e.waitUntil(self.registration.showNotification(d.titel, { body: d.text, tag: d.id || 'warnung', renotify: true, requireInteraction: true, icon: '/images/push-192.png', badge: '/images/push-badge.png', vibrate: [300, 150, 300], lang: 'de', data: d, actions: [{ action: 'wa', title: 'An WhatsApp senden' }] }));
});
self.addEventListener('notificationclick', function (e) {
  var d = e.notification.data || {}; e.notification.close();
  var ziel = e.action === 'wa' ? 'https://wa.me/?text=' + encodeURIComponent('*' + d.titel + '*\n' + d.text + '\n\n(Automatischer Hinweis von alpenexperte.de, ohne Gewähr)') : '/content/warnung/index.html';
  e.waitUntil(self.clients.openWindow(ziel));
});
