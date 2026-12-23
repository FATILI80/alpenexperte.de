/* Werkzeugkasten: gemeinsame Helfer. Jedes Werkzeug lädt erst nach Klick. */
window.WZ = window.WZ || {};
WZ.z = function (n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); };
WZ.hm = function (d) { return d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }); };
WZ.tag = function (d) { return d.toLocaleDateString('de-DE', { weekday: 'short', day: 'numeric', month: 'numeric', timeZone: 'Europe/Berlin' }); };
WZ.json = function (u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); };
WZ.quelle = function (t) { return '<p style="font-size:.78rem;color:#64748b;margin:8px 0 0;">' + t + '</p>'; };
WZ.fehler = function (el, t) { el.innerHTML = '<p style="color:#b91c1c;">' + (t || 'Die Daten konnten gerade nicht geladen werden. Bitte später noch einmal versuchen.') + '</p>'; };
WZ.skript = function (src) { return new Promise(function (ok, nein) { if (document.querySelector('script[data-wz="' + src + '"]')) return ok(); var s = document.createElement('script'); s.src = src; s.setAttribute('data-wz', src); s.onload = ok; s.onerror = nein; document.head.appendChild(s); }); };
WZ.OM = 'Wetterdaten: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (ICON, CC BY 4.0), eigene Auswertung.';
