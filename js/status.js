/* Datenstatus: fragt unsere Schnittstellen ab und zeigt, von wann der neueste Wert ist. */
(function () {
  var box = document.getElementById('status-box'); if (!box) return;
  var MEZ = function (s) { return s ? Date.parse(s + ':00+01:00') : NaN; }, UTC = function (s) { return s ? Date.parse(/Z$|[+-]\d\d:\d\d$/.test(s) ? s : s.replace(' ', 'T') + (s.length < 17 ? ':00Z' : 'Z')) : NaN; };
  var W = '/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m';
  // Name, Art, Quelle, Adresse, Zeitpunkt des neuesten Werts, erlaubtes Alter in Stunden
  var L = [
    ['Temperatur Brecherspitz', 'Messung', 'Lawinenwarndienst Bayern', '/api/brecherspitz', function (d) { return MEZ(((d.temperatur || [])[0] || {}).zeit); }, 4],
    ['Wind Brecherspitz', 'Messung', 'Lawinenwarndienst Bayern', '/api/brecherspitz', function (d) { return MEZ(((d.wind || [])[0] || {}).zeit); }, 4],
    ['Schneehöhe Spitzingsee', 'Messung', 'Lawinenwarndienst Bayern', '/api/brecherspitz', function (d) { return MEZ(((d.schnee || [])[0] || {}).zeit); }, 6],
    ['Niederschlag Obere Firstalm', 'Messung', 'Deutscher Wetterdienst', '/api/firstalm', function (d) { var z = d.zehn || []; return z.length ? UTC(z[z.length - 1].t) : NaN; }, 6],
    ['Wassertemperatur Schliersee', 'Messung', 'Landesamt für Umwelt', '/api/seetemp', function (d) { return MEZ(((d.werte || [])[0] || {}).zeit); }, 4],
    ['Wettervorhersage', 'Modell', 'Deutscher Wetterdienst, eigene Auswertung', W, function (d) { return UTC(d.laeufe && d.laeufe.icon_d2); }, 12],
    ['Neuschnee mit Spanne', 'Modell', 'Deutscher Wetterdienst, eigene Auswertung', '/api/wetter?spanne=1', function (d) { return UTC(d.eps && d.eps.lauf); }, 24],
    ['Lawinenlagebericht', 'Bericht', 'Lawinenwarndienst Bayern', '/api/lawine', function (d) { var a = (d.berichte || []).map(function (b) { return Date.parse(b.publicationTime); }).filter(function (x) { return x; }); return a.length ? Math.max.apply(null, a) : NaN; }, 30],
    ['Unsere Mitschrift', 'Messung und Modell', 'alpenexperte.de', '/api/messlog', function (d) { var t = d.temp || []; return t.length ? UTC(t[t.length - 1].t) : NaN; }, 4]
  ];
  var F = { ok: ['aktuell', '#166534', '#dcfce7'], alt: ['verzögert', '#92400e', '#fef3c7'], weg: ['nicht erreichbar', '#991b1b', '#fee2e2'], leer: ['kein Wert', '#374151', '#e5e7eb'] };
  function vor(ms) { var m = Math.max(0, Math.round(ms / 6e4)); return m < 90 ? 'vor ' + m + ' Minuten' : m < 2880 ? 'vor ' + Math.round(m / 60) + ' Stunden' : 'vor ' + Math.round(m / 1440) + ' Tagen'; }
  function karte(l, st, t) {
    var f = F[st], w = t ? new Date(t).toLocaleString('de-DE', { day: 'numeric', month: 'numeric', hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }) + ' Uhr, ' + vor(Date.now() - t) : '';
    return '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:11px 14px;color:#1f2933;line-height:1.5;"><span style="display:inline-block;background:' + f[2] + ';color:' + f[1] + ';font-weight:700;border-radius:999px;padding:2px 10px;font-size:.85rem;">' + f[0] + '</span><div style="font-weight:700;color:#14532d;margin-top:4px;">' + l[0] + '</div><div>' + (w ? 'Stand: ' + w : st === 'leer' ? 'Die Quelle antwortet, liefert aber gerade keinen Wert.' : 'Bitte später noch einmal versuchen.') + '</div><div style="color:#4b5563;font-size:.88rem;">' + l[1] + ' · ' + l[2] + '</div></div>';
  }
  var C = {};
  Promise.all(L.map(function (l) {
    var p = C[l[3]] || (C[l[3]] = fetch(l[3]).then(function (r) { if (!r.ok) throw 0; return r.json(); }));
    return p.then(function (d) { var t = l[4](d); return isNaN(t) ? ['leer'] : [Date.now() - t > l[5] * 36e5 ? 'alt' : 'ok', t]; }).catch(function () { return ['weg']; });
  })).then(function (E) {
    var n = E.filter(function (e) { return e[0] === 'ok'; }).length;
    box.innerHTML = '<p style="font-size:1.15rem;font-weight:700;color:#14532d;margin:0 0 10px;">' + n + ' von ' + L.length + ' Quellen sind gerade aktuell.</p><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;">' + E.map(function (e, i) { return karte(L[i], e[0], e[1]); }).join('') + '</div>';
  });
})();
