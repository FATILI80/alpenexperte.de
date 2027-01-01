/* Spanne aus 20 Vorhersagen (ICON-D2-EPS) und Schneewasser (SNOW4). Daten: /api/wetter?spanne=1 */
(function () {
  var el = document.getElementById('spanne-box'); if (!el) return;
  function z(n, d) { return (+n).toLocaleString('de-DE', { maximumFractionDigits: d || 0 }); }
  function tag(t) { return new Date(t + 'T12:00').toLocaleDateString('de-DE', { weekday: 'long', day: 'numeric', month: 'numeric' }); }
  function ber(a, e) { var u = Math.round(a[0]), o = Math.round(a[2]); return u === o ? u + ' ' + e : u + ' bis ' + o + ' ' + e; }
  // Wasser im Schnee: Der Tageswert des DWD springt manchmal um über 100 Liter, ohne dass so viel fiel oder taute (28. und 31.12.2026). Dann die Spanne der letzten Tage zeigen.
  function wasser(L) {
    var l = L[L.length - 1], W = L.map(function (x) { return +x.wasser_mm; }), H = L.map(function (x) { return +x.hoehe_cm; }), sprung = W.some(function (x, i) { return i && Math.abs(x - W[i - 1]) > 40; });
    function sp(A) { return z(Math.min.apply(null, A)) + ' bis ' + z(Math.max.apply(null, A)); }
    return '<strong>💧 Wasser im Schnee:</strong> ' + (sprung ? sp(W) + ' Liter je m² bei ' + sp(H) + ' cm Schnee <span style="color:#475569;">(Tageswerte vom ' : 'rund ' + z(l.wasser_mm) + ' Liter je m² bei etwa ' + z(l.hoehe_cm) + ' cm Schnee <span style="color:#475569;">(Stand ') +
      (sprung ? L[0].datum.split('-').reverse().slice(0, 2).join('.') + '. bis ' : '') + l.datum.split('-').reverse().join('.') + ')</span><br><span style="font-size:.9rem;">' +
      (sprung ? '<strong>Vorsicht:</strong> Der berechnete Wert sprang in diesen Tagen stark, ohne dass so viel Schnee fiel oder taute. Ein einzelner Tag ist deshalb nicht verlässlich. ' : 'So viel Wasser steckt in der Schneedecke und kann bei Tauwetter und Regen abfließen. ') +
      'Der DWD berechnet ihn aus Messungen für ein Feld von 1 km Größe neben der Alm (1.360 m). Die Messstation Spitzingsee liegt rund 260 m tiefer; die beiden Schneehöhen lassen sich nicht direkt vergleichen.</span>';
  }
  fetch('/api/wetter?spanne=1').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (o) {
    var e = o.eps, w = o.snow4, h = '', heute = new Date(Date.now() + 36e5).toISOString().slice(0, 10);
    if (e && Date.now() - new Date(e.lauf + 'Z') < 36 * 36e5) {
      var T = e.tage.filter(function (t) { return t.tag >= heute; }), mx = Math.max.apply(null, T.map(function (t) { return t.schnee_alle[e.n - 1]; }).concat([10]));
      h += T.map(function (t) {
        var s = t.schnee_cm, x = function (v) { return 10 + v / mx * 400; };
        var svg = '<svg viewBox="0 0 420 58" style="width:100%;height:auto;display:block;" role="img" aria-label="Neuschnee ' + ber(s, 'cm') + ', Mitte ' + Math.round(s[1]) + ' cm"><rect x="10" y="20" width="400" height="12" rx="6" fill="#e2e8f0"/><rect x="' + x(s[0]) + '" y="20" width="' + Math.max(4, x(s[2]) - x(s[0])) + '" height="12" rx="6" fill="#93c5fd"/>' +
          t.schnee_alle.map(function (v) { return '<circle cx="' + x(v).toFixed(1) + '" cy="26" r="4" fill="#1d4ed8" fill-opacity=".45"/>'; }).join('') + '<rect x="' + (x(s[1]) - 1.5) + '" y="13" width="3" height="26" fill="#0f172a"/>' +
          [0, .5, 1].map(function (q) { return '<text x="' + (10 + q * 400) + '" y="53" font-size="11" fill="#475569" text-anchor="' + (q === 0 ? 'start' : q === 1 ? 'end' : 'middle') + '">' + Math.round(q * mx) + ' cm</text>'; }).join('') + '</svg>';
        return '<div style="margin:0 0 16px;"><div style="font-weight:700;">' + tag(t.tag) + '</div><div style="font-size:1.2rem;font-weight:800;color:#0f172a;">❄️ ' + ber(s, 'cm') + ' Neuschnee <span style="font-weight:400;font-size:.95rem;">(Mitte ' + Math.round(s[1]) + ')</span></div>' + (mx > 10 || s[2] >= 1 ? svg : '') +
          '<div style="font-size:.92rem;">Mindestens 10 cm: in <strong>' + t.schnee_ab10 + ' von ' + e.n + '</strong> Vorhersagen · mindestens 20 cm: in ' + t.schnee_ab20 + '<br>Niederschlag ' + ber(t.nied_mm, 'mm') + ' · tagsüber höchstens ' + ber(t.tmax, '°C') + '</div></div>'; }).join('') || '<p>Für die nächsten Tage liegt gerade keine Spanne vor.</p>';
      h += '<p style="font-size:.88rem;color:#334155;margin:0 0 12px;">Der DWD rechnet das gleiche Modell 20-mal mit leicht verschiedenem Start. Jeder Punkt ist eine Vorhersage. Das helle Band umfasst die mittleren 80 %, der Strich ist die Mitte. Liegen die Punkte weit auseinander, ist die Vorhersage unsicher. Dass der wahre Wert im Band liegt, ist nicht garantiert – wie oft es stimmt, <a href="/content/methodik/index.html#fragen">wird diesen Winter geprüft</a>.</p>';
    } else h += '<p>Die Spanne ist gerade nicht verfügbar.</p>';
    if (w && w.wasser_mm != null) h += '<div id="sw-box" style="border-top:1px solid #e2e8f0;padding-top:12px;">' + wasser([w]) + '</div>';
    el.innerHTML = h + '<p style="font-size:.78rem;color:#4b5563;margin:10px 0 0;">Datenbasis: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (ICON-D2-EPS, SNOW4), CC BY 4.0, eigene Auswertung für die Obere Firstalm.' + (e ? ' Modell-Lauf ' + e.lauf.slice(8, 10) + '.' + e.lauf.slice(5, 7) + '., ' + e.lauf.slice(11, 13) + ' Uhr UTC.' : '') + '</p>';
    if (document.getElementById('sw-box')) fetch('/api/messlog?reihe=schneewasser').then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (t) {
      var L = t.trim().split(/\r?\n/).slice(1).map(function (x) { x = x.split(','); return { datum: x[0], hoehe_cm: x[1], wasser_mm: x[2] }; }).filter(function (x) { return x.hoehe_cm !== '' && x.wasser_mm !== ''; }).slice(-7);
      if (L.length > 1) document.getElementById('sw-box').innerHTML = wasser(L);
    }).catch(function () {});
  }).catch(function () { el.innerHTML = '<p>Die Spanne ist gerade nicht abrufbar.</p>'; });
})();
