/* Prognosegüte auf der Methodenseite: Vorhersage gegen Messung, Temperatur Brecherspitz. Verglichen wird immer dieselbe Stunde (UTC). */
(function () {
  var box = document.getElementById('guete-box'); if (!box) return;
  var MIN = 72, ZIEL = 1500;
  function z(x, d) { return x.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function vz(x) { return (x > 0 ? '+' : x < 0 ? '−' : '±') + z(Math.abs(x), 1); }
  function plus(t, h) { return new Date(Date.parse(t.replace(' ', 'T') + ':00Z') + h * 36e5).toISOString().slice(0, 16).replace('T', ' '); }
  function mittel(a) { return a.reduce(function (s, x) { return s + x; }, 0) / a.length; }
  function zeige(T) {
    var M = {}; T.forEach(function (r) { if (r.mt != null) M[r.t] = r.mt; });
    function reihe(k, h) {
      var f = [], g = [], tage = {};
      T.forEach(function (r) { var ziel = plus(r.t, h); if (r[k] == null || M[ziel] == null) return; f.push(r[k] - M[ziel]); tage[ziel.slice(0, 10)] = 1; if (h && M[plus(ziel, -24)] != null) g.push(M[plus(ziel, -24)] - M[ziel]); });
      return { f: f, g: g, tage: Object.keys(tage).length };
    }
    var Z = [['MOSMIX', '24 Stunden vorher', 'dwd24', 24], ['ICON-D2', '24 Stunden vorher', 'd224', 24], ['MOSMIX', 'für jetzt', 'dwd', 0], ['ICON-D2', 'für jetzt', 'd2', 0]], h = '';
    Z.forEach(function (m) {
      var r = reihe(m[2], m[3]), n = r.f.length, kopf = '<div style="font-weight:700;color:#14532d;">' + m[0] + ' <span style="font-weight:400;color:#1f2933;">· ' + m[1] + '</span></div>', inh;
      if (n < MIN) inh = '<div style="color:#4b5563;">Noch zu wenig Daten: ' + n + ' von ' + MIN + ' Stunden.</div>';
      else {
        var mae = mittel(r.f.map(Math.abs)), rm = Math.sqrt(mittel(r.f.map(function (x) { return x * x; }))), b = mittel(r.f), p = r.g.length >= MIN ? mittel(r.g.map(Math.abs)) : null;
        inh = '<div style="font-size:1.5rem;font-weight:800;color:#14532d;line-height:1.3;">' + z(mae, 1) + ' °C <span style="font-size:.95rem;font-weight:400;color:#1f2933;">daneben im Schnitt</span></div>' +
          '<div>RMSE ' + z(rm, 1) + ' °C · Tendenz ' + vz(b) + ' °C' + (Math.abs(b) >= 0.05 ? ' (' + (b > 0 ? 'zu warm' : 'zu kalt') + ')' : '') + '</div>' +
          (p != null ? '<div>Zum Vergleich „wie gestern“: ' + z(p, 1) + ' °C</div>' : '') +
          '<div style="color:#4b5563;font-size:.88rem;">' + z(n) + ' Stunden an ' + r.tage + ' Tagen · ' + (n < ZIEL ? '<b>vorläufig</b>' : 'belastbar ab ' + z(ZIEL) + ' Stunden: erreicht') + '</div>';
      }
      h += '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:11px 14px;color:#1f2933;line-height:1.55;">' + kopf + inh + '</div>';
    });
    box.innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;">' + h + '</div>';
  }
  function fehler() { box.innerHTML = '<p>Die Messreihen sind gerade nicht erreichbar. Bitte später noch einmal versuchen.</p>'; }
  if (window.GUETE_VORSCHAU) return zeige(window.GUETE_VORSCHAU);
  fetch('/api/messlog').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { zeige(d.temp || []); }).catch(fehler);
})();
