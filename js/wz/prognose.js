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
    // Niederschlag an der Oberen Firstalm: Modell (Open-Meteo, 1.375 m) gegen DWD-Station 04617, Stunde für Stunde
    var N = d.nied || [];
    if (N.length >= 48) {
      var sm = N.reduce(function (a, z) { return a + z.mod; }, 0), sg = N.reduce(function (a, z) { return a + z.mess; }, 0);
      html += '<p style="margin:14px 0 4px;"><strong>🌧️ Niederschlag an der Oberen Firstalm</strong>, ' + N.length + ' Stunden:</p><p style="margin:0;">Gemessen ' + WZ.z(sg, 1) + ' mm, vorhergesagt ' + WZ.z(sm, 1) + ' mm' +
        (sm > 0.5 ? ' – das Modell lag bei rund <strong>' + WZ.z(sg / sm * 100) + ' %</strong> der Messung.' : '.') +
        ' <span style="color:#475569;">Bei Schnee und Wind fängt jedes Messgefäß etwas zu wenig auf; der echte Wert liegt eher noch höher.</span></p>';
    } else {
      html += '<p style="margin:14px 0 0;"><strong>🌧️ Niederschlag an der Oberen Firstalm:</strong> Seit dem 20.12.2026 vergleichen wir Stunde für Stunde die Vorhersage mit der DWD-Station an der Alm. Die Auswertung erscheint ab 48 Stunden (noch ' + (48 - N.length) + ').</p>';
    }
    // Neuschnee: Modell-Schneefall am Spitzingsee gegen Zuwachs der gemessenen Schneehöhe, je Kalendertag (UTC)
    var tage = {};
    S.forEach(function (z) { if (z.sf == null) return; var k = z.t.slice(0, 10), e = tage[k] || (tage[k] = { sf: 0, a: z.ms, b: z.ms, n: 0 }); e.sf += z.sf; e.b = z.ms; e.n++; });
    var TG = Object.keys(tage).sort().map(function (k) { var e = tage[k]; return { k: k, mod: e.sf, mess: Math.max(0, e.b - e.a), n: e.n }; }).filter(function (e) { return e.n >= 20 && (e.mod >= 2 || e.mess >= 2); });
    if (TG.length) {
      html += '<p style="margin:14px 0 4px;"><strong>🌨️ Neuschnee am Spitzingsee</strong> (Tage mit mindestens 2 cm):</p><table style="border-collapse:collapse;font-size:.92rem;"><tr><th style="text-align:left;padding:2px 10px 2px 0;">Tag</th><th style="text-align:right;padding:2px 10px;">Modell</th><th style="text-align:right;padding:2px 0 2px 10px;">Schneehöhe +</th></tr>' +
        TG.slice(-10).map(function (e) { return '<tr><td style="padding:2px 10px 2px 0;">' + e.k.slice(8, 10) + '.' + e.k.slice(5, 7) + '.</td><td style="text-align:right;padding:2px 10px;">' + WZ.z(e.mod, 1) + ' cm</td><td style="text-align:right;padding:2px 0 2px 10px;">' + WZ.z(e.mess) + ' cm</td></tr>'; }).join('') +
        '</table><p style="margin:4px 0 0;color:#475569;font-size:.9rem;">Der Zuwachs der Schneehöhe ist eine Untergrenze: Neuschnee setzt sich schon beim Fallen.</p>';
    }
    // Inversion: gemessene Stunden, in denen es am Gipfel wärmer war als am See
    var I = d.inv || [];
    if (I.length >= 24) {
      var hoch = I.filter(function (z) { return z.gip > z.see; }).length, td = {};
      I.forEach(function (z) { if (z.gip > z.see) td[z.t.slice(0, 10)] = 1; });
      html += '<p style="margin:14px 0 0;"><strong>🔁 Inversion gemessen</strong>: In ' + hoch + ' von ' + I.length + ' Stunden (' + WZ.z(hoch / I.length * 100) + ' %) war es an der Brecherspitz wärmer als am 525 m tieferen Spitzingsee – an ' + Object.keys(td).length + ' Tagen mindestens einmal.</p>';
    } else {
      html += '<p style="margin:14px 0 0;"><strong>🔁 Inversion:</strong> Seit dem 20.12.2026 schreiben wir die Temperatur am See und am Gipfel stündlich mit. Auswertung ab 24 Stunden.</p>';
    }
    // Lawinengefahr: Tage je Stufe in dieser Saison
    var LW = d.lawine || [];
    if (LW.length) {
      var zl = [0, 0, 0, 0, 0, 0]; LW.forEach(function (z) { zl[z.max]++; });
      var FB = ['', '#ccff66', '#ffff00', '#ff9900', '#ff0000', '#9b0000'];
      html += '<p style="margin:14px 0 4px;"><strong>⚠️ Lawinengefahr in unserer Region</strong> seit ' + LW[0].d.split('-').reverse().join('.') + ' (' + LW.length + ' Tage mit Lagebericht, höchste Stufe des Tages):</p><p style="margin:0;">' +
        [1, 2, 3, 4, 5].filter(function (k) { return zl[k]; }).map(function (k) { return '<span style="display:inline-block;margin:2px 8px 2px 0;"><span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:' + FB[k] + ';border:1px solid #64748b;vertical-align:-1px;"></span> Stufe ' + k + ': <strong>' + zl[k] + '</strong> Tage</span>'; }).join('') + '</p>';
    }
    el.innerHTML = html + WZ.quelle('Messung: Lawinenwarndienst / Bayerisches Landesamt für Umwelt (CC BY 4.0) – Schneehöhe und Temperatur Spitzingsee Freiland (1.100 m), Temperatur Brecherspitz; Niederschlag: Deutscher Wetterdienst, Station 04617 Obere Firstalm (CC BY 4.0); Lawinengefahr: Lawinenwarndienst Bayern, Region Bayerische Voralpen Mitte. Modelle: Open-Meteo und Deutscher Wetterdienst (MOSMIX, über brightsky.dev). Eigene stündliche Mitschrift.');
  }).catch(function () { WZ.fehler(el); });
};
