/* Wie gut war die Prognose? Unsere stündliche Mitschrift: Wettermodell gegen LfU-Messung am Spitzingsee. */
WZ.prognose = function (el) {
  el.innerHTML = '<p>Lade unsere Messreihe …</p>';
  WZ.json('/api/messlog').then(function (d) {
    var Z = d.zeilen || []; if (Z.length < 12) return WZ.fehler(el, 'Noch zu wenige Messungen für einen Vergleich.');
    var dt = Z.map(function (z) { return z.mod_t - z.mt; }), ds = Z.filter(function (z) { return !isNaN(z.ms) && !isNaN(z.mod_s); }).map(function (z) { return z.mod_s - z.ms; });
    var mit = function (a) { return a.reduce(function (s, x) { return s + x; }, 0) / a.length; };
    var mae = mit(dt.map(Math.abs)), bias = mit(dt), ueber2 = dt.filter(function (x) { return Math.abs(x) > 2; }).length / dt.length * 100;
    var sb = ds.length ? mit(ds) : null;
    var L = Z.slice(-168), W = 420, H = 190, P = 30, ts = L.map(function (z) { return [z.mt, z.mod_t]; }), lo = Math.floor(Math.min.apply(null, [].concat.apply([], ts))) - 1, hi = Math.ceil(Math.max.apply(null, [].concat.apply([], ts))) + 1;
    var x = function (i) { return P + i / (L.length - 1) * (W - P - 8); }, y = function (v) { return H - 22 - (v - lo) / (hi - lo) * (H - 34); };
    var pfad = function (k) { return L.map(function (z, i) { return (i ? 'L' : 'M') + x(i).toFixed(1) + ',' + y(z[k]).toFixed(1); }).join(''); };
    var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;background:#fff;border-radius:10px;" role="img" aria-label="Temperatur: Messung gegen Modell">' +
      '<line x1="' + P + '" x2="' + (W - 8) + '" y1="' + y(0) + '" y2="' + y(0) + '" stroke="#cbd5e1" stroke-dasharray="4 4"/><text x="4" y="' + (y(0) + 4) + '" font-size="10" fill="#64748b">0 °C</text>' +
      '<path d="' + pfad('mt') + '" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="' + pfad('mod_t') + '" fill="none" stroke="#f97316" stroke-width="2" stroke-dasharray="5 3"/>' +
      '<text x="' + P + '" y="' + (H - 6) + '" font-size="10" fill="#64748b">' + L[0].t.slice(5, 10).split('-').reverse().join('.') + '</text><text x="' + (W - 8) + '" y="' + (H - 6) + '" font-size="10" fill="#64748b" text-anchor="end">' + L[L.length - 1].t.slice(5, 10).split('-').reverse().join('.') + '</text></svg>';
    el.innerHTML = '<p style="margin:0 0 6px;"><span style="display:inline-block;width:18px;border-top:3px solid #0f172a;vertical-align:middle;"></span> gemessen &nbsp; <span style="display:inline-block;width:18px;border-top:3px dashed #f97316;vertical-align:middle;"></span> Modell</p>' + svg +
      '<ul style="margin:10px 0 0;padding-left:20px;line-height:1.6;"><li><strong>Temperatur:</strong> im Schnitt ' + WZ.z(Math.abs(bias), 1) + ' °C ' + (bias > 0 ? 'zu warm' : 'zu kalt') + ', einzelne Stunden im Mittel ' + WZ.z(mae, 1) + ' °C daneben; in ' + Math.round(ueber2) + ' % der Stunden mehr als 2 °C.</li>' +
      (sb != null ? '<li><strong>Schneehöhe:</strong> das Modell lag im Schnitt ' + WZ.z(Math.abs(sb)) + ' cm ' + (sb < 0 ? 'zu niedrig' : 'zu hoch') + '.</li>' : '') +
      '<li>Grundlage: ' + Z.length + ' Stunden seit ' + Z[0].t.slice(0, 10).split('-').reverse().join('.') + '.</li></ul>' +
      '<p style="margin:8px 0 0;">Deshalb zeigen wir Schneehöhen mit Messabgleich und Prognosen als Spannen.</p>' +
      WZ.quelle('Messung: LfU-Messstelle Spitzingsee (Bayerisches Landesamt für Umwelt, CC BY 4.0). Modell: Open-Meteo, Punkt Spitzingsee. Eigene stündliche Mitschrift seit 12.12.2026.');
  }).catch(function () { WZ.fehler(el); });
};
