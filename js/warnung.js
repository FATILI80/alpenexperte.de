// Bedienung der Seite /content/warnung/: Warnungen einmalig erlauben, testen, abmelden, letzte Meldungen an WhatsApp weitergeben.
(function () {
  var $ = function (i) { return document.getElementById(i); }, SW = '/warnung-sw.js', BEREICH = '/content/warnung/';
  var code = location.hash.slice(1).trim(); try { if (code) localStorage.setItem('warn-code', code); else code = localStorage.getItem('warn-code') || ''; } catch (e) {}
  if (code) $('w-codefeld').hidden = true;
  function sag(t, art) { var m = $('w-msg'); m.textContent = t; m.style.color = art === 'gut' ? '#14532d' : art === 'schlecht' ? '#b91c1c' : '#334155'; }
  function post(d) { return fetch('/api/warnung', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) }).then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.fehler || 'Fehler ' + r.status); return j; }); }); }
  function bytes(s) { var r = atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), a = new Uint8Array(r.length); for (var i = 0; i < r.length; i++) a[i] = r.charCodeAt(i); return a; }
  function zeige(an) { $('w-an').hidden = an; $('w-aktiv').hidden = !an; if (an) $('w-codefeld').hidden = true; }
  var apple = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var geht = 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window;
  if (!geht) { $('w-an').hidden = true; $('w-codefeld').hidden = true; if (apple) $('w-iphone').open = true; sag(apple ? 'Auf dem iPhone zuerst zum Home-Bildschirm hinzufügen, siehe unten.' : 'Dieser Browser kann keine Push-Nachrichten. Bitte Chrome nehmen.', 'schlecht'); }
  else navigator.serviceWorker.getRegistration(BEREICH).then(function (r) { return r && r.pushManager.getSubscription(); }).then(function (a) {
    zeige(!!a && Notification.permission === 'granted');
    if (a && code) post({ aktion: 'an', code: code, abo: a.toJSON() }).catch(function () {}); // Adresse auffrischen
  });
  $('w-an').addEventListener('click', function () {
    var c = code || $('w-code').value.trim(); if (!c) return sag('Bitte den Code aus dem Einladungslink eintragen.', 'schlecht');
    sag('Einen Moment …');
    Notification.requestPermission().then(function (p) {
      if (p !== 'granted') throw new Error('Nicht erlaubt. Tippe oben neben der Adresse auf das Symbol, dann auf Berechtigungen, und erlaube Benachrichtigungen.');
      return navigator.serviceWorker.register(SW, { scope: BEREICH });
    }).then(function (r) { return new Promise(function (ok) { if (r.active) return ok(r); var w = r.installing || r.waiting; w.addEventListener('statechange', function () { if (w.state === 'activated') ok(r); }); }); })
      .then(function (r) { return fetch('/api/warnung?aktion=schluessel').then(function (x) { return x.json(); }).then(function (k) { if (!k.schluessel) throw new Error('Der Server antwortet nicht. Bitte später nochmal.'); return r.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: bytes(k.schluessel) }); }); })
      .then(function (a) { return post({ aktion: 'an', code: c, abo: a.toJSON() }).catch(function (e) { return a.unsubscribe().then(function () { throw e; }); }); })
      .then(function () { code = c; try { localStorage.setItem('warn-code', c); } catch (e) {} zeige(true); sag('✅ Fertig. Tippe jetzt auf „Testnachricht schicken“.', 'gut'); })
      .catch(function (e) { sag(e.message || 'Das hat nicht geklappt.', 'schlecht'); });
  });
  function abo() { return navigator.serviceWorker.getRegistration(BEREICH).then(function (r) { return r && r.pushManager.getSubscription(); }); }
  $('w-test').addEventListener('click', function () { sag('Schicke …'); abo().then(function (a) { return post({ aktion: 'test', abo: { endpoint: a.endpoint } }); }).then(function () { sag('Verschickt. Sie sollte in wenigen Sekunden oben am Handy erscheinen.', 'gut'); }).catch(function (e) { sag(e.message, 'schlecht'); }); });
  $('w-aus').addEventListener('click', function () { abo().then(function (a) { return a && post({ aktion: 'aus', abo: { endpoint: a.endpoint } }).then(function () { return a.unsubscribe(); }); }).then(function () { zeige(false); sag('Abgemeldet. Deine Push-Adresse ist gelöscht.', 'gut'); }).catch(function (e) { sag(e.message, 'schlecht'); }); });

  var zeit = function (s) { return new Date(s).toLocaleString('de-DE', { timeZone: 'Europe/Berlin', weekday: 'short', day: 'numeric', month: 'numeric', hour: '2-digit', minute: '2-digit' }) + ' Uhr'; };
  function karte(m, wann) {
    var d = document.createElement('div'), h = document.createElement('div'), p = document.createElement('p'), a = document.createElement('a');
    d.style.cssText = 'background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:12px 14px;margin:10px 0;color:#1f2933;line-height:1.5;'; h.style.cssText = 'font-weight:700;color:#14532d;'; h.textContent = m.titel; p.style.margin = '4px 0 8px'; p.textContent = m.text;
    d.appendChild(h); if (wann) { var z = document.createElement('div'); z.style.cssText = 'font-size:.88rem;color:#475569;'; z.textContent = wann; d.appendChild(z); }
    a.href = 'https://wa.me/?text=' + encodeURIComponent('*' + m.titel + '*\n' + m.text + '\n\n(Automatischer Hinweis von alpenexperte.de, ohne Gewähr)'); a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'An WhatsApp senden';
    a.style.cssText = 'display:block;background:#14532d;color:#fff;text-align:center;font-weight:700;padding:11px;border-radius:8px;text-decoration:none;'; d.appendChild(p); d.appendChild(a); return d;
  }
  var steht = false;
  $('w-terrasse').addEventListener('click', function () { var an = !steht; abo().then(function (a) { return post({ aktion: 'terrasse', an: an, abo: { endpoint: a.endpoint } }); }).then(function () { sag(an ? 'Terrasse steht. Vor Regen bekommen alle angemeldeten Handys eine Nachricht.' : 'Regenwarnung für heute aus.', 'gut'); lade(); }).catch(function (e) { sag(e.message, 'schlecht'); }); });
  function terrasse(bis) { steht = !!bis; var k = $('w-terrasse'); k.textContent = steht ? 'Terrasse ist abgeräumt' : 'Terrasse steht'; k.setAttribute('aria-pressed', steht); $('w-terrasse-text').textContent = steht ? 'Eingeschaltet bis ' + new Date(bis).toLocaleTimeString('de-DE', { timeZone: 'Europe/Berlin', hour: '2-digit', minute: '2-digit' }) + ' Uhr. Zieht Regen heran, kommt eine Nachricht.' : 'Ausgeschaltet. Morgens antippen, wenn draußen eingedeckt ist. Dann kommt vor Regen eine Nachricht, damit Besteck, Felle und Menüs trocken bleiben.'; }
  function lade() {
    fetch('/api/warnung').then(function (r) { return r.json(); }).then(function (j) {
      terrasse(j.terrasse); var s = j.stand, st = $('w-stand'), min = s ? Math.round((Date.now() - new Date(s.zeit)) / 6e4) : null, N = { zellen: 'Gewitterradar', alarme: 'amtliche Warnungen', vorhersage: 'Vorhersage', radar: 'Regenradar' }, f = s ? Object.keys(s.fehler || {}).map(function (k) { return N[k] || k; }) : [];
      st.textContent = !s ? 'Noch keine Prüfung gelaufen.' : min > 25 ? '🔴 Letzte Prüfung vor ' + (min > 120 ? Math.round(min / 60) + ' Stunden' : min + ' Minuten') + '. Im Moment kommen keine Warnungen.' : f.length ? '🟡 Geprüft vor ' + min + ' Min., aber nicht erreichbar: ' + f.join(', ') + '.' : '🟢 Läuft. Zuletzt geprüft vor ' + min + ' Min.';
      var A = $('w-jetzt'), L = $('w-log'); A.textContent = ''; L.textContent = '';
      if (s && min <= 25 && s.aktuell.length) s.aktuell.forEach(function (m) { A.appendChild(karte(m)); }); else A.textContent = s && min <= 25 && !f.length ? 'Keine Gefahr erkannt.' : 'Keine Angabe möglich.';
      if ((j.meldungen || []).length) j.meldungen.forEach(function (m) { L.appendChild(karte(m, 'Verschickt ' + zeit(m.zeit))); }); else L.textContent = 'Noch keine verschickt.';
    }).catch(function () { $('w-stand').textContent = 'Stand gerade nicht abrufbar.'; });
  }
  lade(); setInterval(lade, 120000); document.addEventListener('visibilitychange', function () { if (!document.hidden) lade(); });
})();
