/* Wie gut war die Prognose? Unsere stündlichen Mitschriften: Modelle gegen Messung. */
WZ.prognose = function (el) {
  el.innerHTML = '<p>Lade unsere Messreihen …</p>';
  WZ.json('/api/messlog').then(function (d) {
    var S = d.schnee || [], T = (d.temp || []).filter(function (z) { return z.mt != null; }), html = '';
    var mit = function (a) { return a.reduce(function (s, x) { return s + x; }, 0) / a.length; };
    if (S.length >= 12) {
      var ds = S.map(function (z) { return z.mod_s - z.ms; }), L = S.slice(-240), W = 420, H = 170, P = 30;
      var hi = Math.max.apply(null, L.map(function (z) { return Math.max(z.ms, z.mod_s); })) + 5;
      var x = function (i) { return P + i / (L.length - 1) * (W - P - 8); }, y = function (v) { return H - 20 - v / hi * (H - 30); };
      var pf = function (k) { return L.map(function (z, i) { return (i ? 'L' : 'M') + x(i).toFixed(1) + ',' + y(z[k]).toFixed(1); }).join(''); };
      html += '<p style="margin:0 0 4px;"><strong>❄️ Schneehöhe am Spitzingsee</strong> &nbsp;<span style="display:inline-block;width:16px;border-top:3px solid #0f172a;vertical-align:middle;"></span> gemessen <span style="display:inline-block;width:16px;border-top:3px dashed #f97316;vertical-align:middle;"></span> Modell</p>' +
        '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;background:#fff;border-radius:10px;" role="img" aria-label="Schneehöhe: Messung gegen Modell"><path d="' + pf('ms') + '" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="' + pf('mod_s') + '" fill="none" stroke="#f97316" stroke-width="2" stroke-dasharray="5 3"/>' +
        '<text x="2" y="' + (y(0) + 4) + '" font-size="10" fill="#64748b">0 cm</text><text x="2" y="' + (y(hi - 5) + 4) + '" font-size="10" fill="#64748b">' + WZ.z(hi - 5) + ' cm</text></svg>' +
        '<p style="margin:6px 0 10px;">Das Modell lag im Schnitt <strong>' + WZ.z(Math.abs(mit(ds))) + ' cm ' + (mit(ds) < 0 ? 'zu niedrig' : 'zu hoch') + '</strong> (' + S.length + ' Stunden seit ' + S[0].t.slice(0, 10).split('-').reverse().join('.') + '). Deshalb zeigen wir Schneehöhen mit Messabgleich.</p>';
    }
    var p = function (k) { return T.filter(function (z) { return z[k] != null; }).map(function (z) { return z[k] - z.mt; }); }, dO = p('om'), dD = p('dwd');
    if (dO.length >= 24 && dD.length >= 24) {
      var M = {}; T.forEach(function (z) { M[z.t] = z; });
      var vor = function (k) { return T.map(function (z) { var t0 = new Date(z.t.replace(' ', 'T') + ':00Z'), a = M[new Date(t0 - 864e5).toISOString().slice(0, 16).replace('T', ' ')]; return a && a[k] != null ? a[k] - z.mt : null; }).filter(function (x) { return x != null; }); }, vO = vor('om24'), vD = vor('dwd24');
      var zeile = function (n, a) { return '<li><strong>' + n + ':</strong> im Mittel ' + WZ.z(mit(a.map(Math.abs)), 1) + ' °C daneben (Tendenz ' + WZ.z(Math.abs(mit(a)), 1) + ' °C ' + (mit(a) > 0 ? 'zu warm' : 'zu kalt') + ')</li>'; };
      html += '<p style="margin:0 0 4px;"><strong>🌡️ Temperatur an der Brecherspitz (ca. 1.625 m)</strong>, ' + T.length + ' Stunden:</p><ul style="margin:0;padding-left:20px;line-height:1.6;">' + zeile('Open-Meteo', dO) + zeile('Deutscher Wetterdienst', dD) + '</ul>' +
        (vO.length >= 12 && vD.length >= 12 ? '<p style="margin:6px 0 0;">24 Stunden im Voraus: Open-Meteo ' + WZ.z(mit(vO.map(Math.abs)), 1) + ' °C, DWD ' + WZ.z(mit(vD.map(Math.abs)), 1) + ' °C mittlere Abweichung.</p>' : '');
    } else {
      html += '<p style="margin:0;"><strong>🌡️ Temperatur:</strong> Seit dem 20.12.2026 schreiben wir die Vorhersagen von Open-Meteo und Deutschem Wetterdienst genau für die Messhöhe an der Brecherspitz mit. Die Auswertung erscheint hier, sobald genug Stunden zusammen sind (ab ' + (24 - Math.min(dO.length, dD.length)) + ' weiteren Stunden).</p>';
    }
    el.innerHTML = html + WZ.quelle('Messung: Lawinenwarndienst / Bayerisches Landesamt für Umwelt (CC BY 4.0) – Schneehöhe Spitzingsee Freiland (1.100 m), Temperatur Brecherspitz. Modelle: Open-Meteo und Deutscher Wetterdienst (MOSMIX, über brightsky.dev). Eigene stündliche Mitschrift.');
  }).catch(function () { WZ.fehler(el); });
};
