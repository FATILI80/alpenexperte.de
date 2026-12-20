/* Winter-Werkzeuge Paket 2: Föhn-Check, bester Wintertag der Woche, Tauwetter/Dachlawinen, Schneehöhen im Vergleich, Wildtier-Ruhezeiten.
   Daten: Open-Meteo (Modellprognose), Sonnenzeiten: astronomy-engine. Schwellen: siehe Text auf der Seite. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  var TAGE = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
  function tag(iso) { var d = new Date(iso + 'T12:00:00'); return TAGE[d.getDay()] + ' ' + d.getDate() + '.' + (d.getMonth() + 1) + '.'; }
  function hol(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  var OM = 'https://api.open-meteo.com/v1/forecast?';
  var FEHL = '<p style="font-size:.9rem;">Wetterdaten gerade nicht erreichbar. <a href="/wetter-webcams.html">Wetter &amp; Webcams</a></p>';

  /* ---------- Föhn-Check: Druckdifferenz Bozen – Innsbruck ---------- */
  if ($('fo-box')) hol(OM + 'latitude=46.4983,47.2692&longitude=11.3548,11.4041&hourly=pressure_msl&forecast_days=4&timezone=Europe%2FBerlin').then(function (j) {
    var bz = j[0].hourly, ib = j[1].hourly, t = bz.time, d = t.map(function (_, i) { return bz.pressure_msl[i] - ib.pressure_msl[i]; });
    var jetzt = new Date(), k = jetzt.getFullYear() + '-' + String(jetzt.getMonth() + 1).padStart(2, '0') + '-' + String(jetzt.getDate()).padStart(2, '0') + 'T' + String(jetzt.getHours()).padStart(2, '0') + ':00';
    var i0 = Math.max(0, t.indexOf(k)), dj = d[i0], mx = Math.max.apply(null, d.slice(i0)), imx = d.indexOf(mx, i0);
    var W = 420, H = 200, mn = Math.min(-4, Math.min.apply(null, d)), mxs = Math.max(10, mx + 1);
    function x(i) { return 30 + i / (t.length - 1) * (W - 40); }
    function y(v) { return 170 - (v - mn) / (mxs - mn) * 150; }
    var bander = '<rect x="30" y="' + y(mxs) + '" width="' + (W - 40) + '" height="' + (y(8) - y(mxs)) + '" fill="#fee2e2"/>' +
      '<rect x="30" y="' + y(8) + '" width="' + (W - 40) + '" height="' + (y(4) - y(8)) + '" fill="#fef3c7"/>' +
      '<text x="' + (W - 12) + '" y="' + (y(8) - 4) + '" text-anchor="end" font-size="10" fill="#b91c1c">ab 8 hPa: kräftiger Föhn</text><text x="' + (W - 12) + '" y="' + (y(4) - 4) + '" text-anchor="end" font-size="10" fill="#a16207">ab 4 hPa: Föhn möglich</text>';
    var linie = d.map(function (v, i) { return (i ? 'L' : 'M') + x(i).toFixed(1) + ',' + y(v).toFixed(1); }).join(' ');
    var tage = '';
    t.forEach(function (s, i) { if (s.slice(11, 13) === '00') tage += '<line x1="' + x(i) + '" x2="' + x(i) + '" y1="20" y2="170" stroke="#e2e8f0"/><text x="' + (x(i) + 3) + '" y="186" font-size="10" fill="#475569">' + tag(s.slice(0, 10)) + '</text>'; });
    $('fo-grafik').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;background:#f8fafc;border-radius:10px;" role="img" aria-label="Druckdifferenz Bozen – Innsbruck">' + bander + tage +
      '<line x1="30" x2="' + (W - 10) + '" y1="' + y(0) + '" y2="' + y(0) + '" stroke="#94a3b8"/><path d="' + linie + '" fill="none" stroke="#7c3aed" stroke-width="2.5"/>' +
      '<circle cx="' + x(i0) + '" cy="' + y(dj) + '" r="5" fill="#7c3aed"/><text x="4" y="' + (y(0) + 4) + '" font-size="10" fill="#475569">0</text></svg>';
    var st = dj >= 8 ? ['🔴 Kräftiger Föhn wahrscheinlich', '#b91c1c'] : dj >= 4 ? ['🟠 Föhn möglich', '#c2410c'] : dj >= 2 ? ['🟡 Leicht föhnig', '#a16207'] : dj <= -2 ? ['🔵 Nordstau – oft trüb und Niederschlag auf unserer Seite', '#1d4ed8'] : ['🟢 Kein Föhn', '#15803d'];
    $('fo-out').innerHTML = '<div style="font-size:1.3rem;font-weight:800;color:' + st[1] + ';">' + st[0] + '</div><p style="margin:4px 0 0;">Bozen liegt gerade ' + z(dj, 1) + ' hPa ' + (dj >= 0 ? 'über' : 'unter') + ' Innsbruck. ' +
      (mx >= 4 && imx > i0 ? 'Höchstwert der nächsten Tage: ' + z(mx, 1) + ' hPa am ' + tag(t[imx].slice(0, 10)) + ' um ' + t[imx].slice(11) + ' Uhr. ' : '') +
      'Bei Föhn: warm, trocken, sehr klare Sicht – aber Sturmböen am Grat und schneller Schneeumbau.</p>';
  }).catch(function () { $('fo-out').innerHTML = FEHL; });

  /* ---------- Messabgleich Schneehöhe (LfU-Messstelle Spitzingsee, 1.100 m) ---------- */
  var MESS = ($('bt-box') || $('tw-box') || $('sh-box')) ? fetch('/api/brecherspitz').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    var S = d && d.schnee || []; if (!S.length) return null;
    var v = S.map(function (x) { return x.wert; }).slice(0, 4);
    for (var i = 1; i < v.length; i++) if (Math.abs(v[i] - v[i - 1]) > 30) return null; // Sprung = Messstörung
    return v[0] >= 0 && v[0] < 500 ? S[0] : null;
  }).catch(function () { return null; }) : Promise.resolve(null);
  var QS = '<div style="font-size:.8rem;color:#64748b;margin-top:6px;">';

  /* ---------- Firstalm 7 Tage: bester Tag + Tauwetter ---------- */
  if ($('bt-box') || $('tw-box')) hol(OM + 'latitude=47.6701&longitude=11.854&elevation=1375&daily=sunshine_duration,wind_gusts_10m_max,snowfall_sum,rain_sum,temperature_2m_max,temperature_2m_min&hourly=snow_depth&forecast_days=7&timezone=Europe%2FBerlin').then(function (j) { return MESS.then(function (sm) { return [j, sm]; }); }).then(function (a) {
    var j = a[0], sm = a[1], d = j.daily, n = d.time.length, sd = j.hourly.snow_depth, korr = 0;
    if (sm) { var ki = j.hourly.time.indexOf(sm.zeit); if (ki < 0) ki = 0; korr = Math.max(0, sm.wert - (sd[ki] || 0) * 100); }
    var schnee = d.time.map(function (_, i) { var a = sd.slice(i * 24, i * 24 + 24).filter(function (v) { return v != null; }); return (a.length ? Math.max.apply(null, a) * 100 : 0) + korr; });
    window.__wwKorr = sm ? korr : null;
    // bester Tag (eigene Punkte-Regel)
    var pkt = d.time.map(function (_, i) {
      var sonne = (d.sunshine_duration[i] || 0) / 3600, p = Math.min(40, sonne * 5);
      p -= Math.max(0, (d.wind_gusts_10m_max[i] - 30)) * 0.6;
      p -= (d.rain_sum[i] || 0) * 6;
      p -= Math.max(0, (d.snowfall_sum[i] || 0) - 2) * 1.5;            // Schneefall am Tag selbst: schlechte Sicht
      if (i > 0 && (d.snowfall_sum[i - 1] || 0) >= 5) p += 15;          // Neuschnee vom Vortag
      var tmax = d.temperature_2m_max[i]; if (tmax > 4) p -= (tmax - 4) * 3; if (tmax < -12) p -= 10;
      if (schnee[i] < 10) p -= 15;
      return Math.round(Math.max(0, Math.min(60, p + 20)));
    });
    if ($('bt-box')) {
      var best = pkt.indexOf(Math.max.apply(null, pkt)), html = '';
      pkt.forEach(function (p, i) {
        var b = p / 60 * 100, f = p >= 40 ? '#16a34a' : p >= 25 ? '#eab308' : '#94a3b8';
        html += '<div style="display:grid;grid-template-columns:86px 1fr 46px;gap:8px;align-items:center;margin:4px 0;"><span style="font-weight:700;">' + (i === best ? '🏆 ' : '') + tag(d.time[i]) + '</span>' +
          '<div style="background:#e2e8f0;border-radius:8px;height:16px;"><div style="height:16px;border-radius:8px;background:' + f + ';width:' + b + '%;"></div></div>' +
          '<span style="font-size:.78rem;color:#475569;">☀️' + z((d.sunshine_duration[i] || 0) / 3600) + 'h</span></div>';
      });
      var gr = [];
      if ((d.sunshine_duration[best] || 0) / 3600 >= 5) gr.push('viel Sonne');
      if (best > 0 && d.snowfall_sum[best - 1] >= 5) gr.push(z(d.snowfall_sum[best - 1]) + ' cm Neuschnee vom Vortag');
      if (d.wind_gusts_10m_max[best] < 40) gr.push('wenig Wind');
      $('bt-liste').innerHTML = html;
      $('bt-out').innerHTML = '🏆 <strong>' + tag(d.time[best]) + '</strong> sieht nach dem besten Wintertag der Woche aus' + (gr.length ? ': ' + gr.join(', ') : '') + '.' + (window.__wwKorr != null ? QS + 'Schneehöhe mit Messabgleich (LfU-Messstelle Spitzingsee, 1.100 m); Prognose vom Modell.</div>' : '');
    }
    if ($('tw-box')) {
      var warn = [];
      d.time.forEach(function (s, i) {
        var g = [];
        if (schnee[i] >= 5 && d.temperature_2m_max[i] > 2) g.push('bis ' + z(d.temperature_2m_max[i]) + ' °C bei Schnee am Boden');
        if (schnee[i] >= 5 && d.rain_sum[i] >= 2) g.push('ca. ' + z(d.rain_sum[i]) + ' mm Regen auf Schnee');
        if (i > 0 && d.temperature_2m_min[i] < -2 && d.temperature_2m_max[i - 1] > 1) g.push('Nachtfrost nach Tauwetter: Wege werden eisig');
        if (g.length) warn.push('<li><strong>' + tag(s) + ':</strong> ' + g.join(' · ') + '</li>');
      });
      $('tw-out').innerHTML = warn.length ? '<ul style="margin:0;padding-left:18px;line-height:1.6;">' + warn.join('') + '</ul><p style="margin:6px 0 0;">An diesen Tagen: Abstand von Dachkanten, Dachlawinen und Eiszapfen beachten, Grödel einpacken.</p>' :
        '<p style="margin:0;">✅ Die nächsten 7 Tage kein Tauwetter auf Schnee in Sicht.</p>';
    }
  }).catch(function () { if ($('bt-out')) $('bt-out').innerHTML = FEHL; if ($('tw-out')) $('tw-out').innerHTML = FEHL; });

  /* ---------- Schneehöhen im Vergleich (Modell) ---------- */
  var ORTE = [['Obere Firstalm', 47.6701, 11.854, 1375], ['Stümpfling', 47.6567, 11.8556, 1500], ['Sudelfeld', 47.6747, 12.0472, 1450], ['Brauneck', 47.6638, 11.5240, 1550], ['Garmisch Kreuzeck', 47.4570, 11.0870, 1650], ['Kitzbühel Hahnenkamm', 47.4250, 12.3630, 1660], ['Zugspitzplatt', 47.4100, 10.9800, 2600]];
  if ($('sh-box')) hol(OM + 'latitude=' + ORTE.map(function (o) { return o[1]; }).join(',') + '&longitude=' + ORTE.map(function (o) { return o[2]; }).join(',') + '&elevation=' + ORTE.map(function (o) { return o[3]; }).join(',') + '&current=snow_depth&timezone=Europe%2FBerlin').then(function (j) { return MESS.then(function (sm) { return [j, sm]; }); }).then(function (a) {
    var j = a[0], sm = a[1];
    if (!Array.isArray(j)) j = [j];
    var v = j.map(function (o) { return Math.round((o.current.snow_depth || 0) * 100); });
    var mod0 = v[0]; if (sm) v[0] = Math.max(v[0], Math.round(sm.wert));
    var mx = Math.max(50, Math.max.apply(null, v));
    $('sh-grafik').innerHTML = ORTE.map(function (o, i) {
      var eig = i === 0;
      return '<div style="display:grid;grid-template-columns:minmax(110px,1fr) 2fr 52px;gap:8px;align-items:center;margin:5px 0;' + (eig ? 'font-weight:800;' : '') + '"><span style="font-size:.88rem;">' + (eig ? '⭐ ' : '') + o[0] + ' <span style="color:#64748b;font-weight:400;font-size:.75rem;">' + z(o[3]) + ' m</span></span>' +
        '<div style="background:#e2e8f0;border-radius:8px;height:18px;"><div style="height:18px;border-radius:8px;background:linear-gradient(90deg,#bae6fd,#0284c7);width:' + (v[i] / mx * 100) + '%;"></div></div><span style="text-align:right;">' + v[i] + ' cm</span></div>';
    }).join('') + QS + (sm ? '⭐ Obere Firstalm: gemessen an der LfU-Messstelle Spitzingsee (1.100 m, ' + sm.zeit.slice(11, 16) + ' Uhr: ' + Math.round(sm.wert) + ' cm; das Modell allein sagt ' + mod0 + ' cm). Alle anderen Orte: Modellwerte ohne Messabgleich – das Modell liegt bei Schneehöhen oft deutlich zu niedrig.' : 'Alle Werte vom Modell, ohne Messabgleich (Messwert gerade nicht verfügbar).') + ' Quelle Messung: Bayerisches Landesamt für Umwelt (CC BY 4.0).</div>';
  }).catch(function () { $('sh-grafik').innerHTML = FEHL; });

  /* ---------- Wildtier-Ruhezeiten (Dämmerung) ---------- */
  function ruhe() {
    if (!$('wr-box') || typeof Astronomy === 'undefined') return;
    var obs = new Astronomy.Observer(47.6701, 11.854, 1375), h = new Date(), s0 = new Date(h); s0.setHours(0, 0, 0, 0);
    var auf = Astronomy.SearchRiseSet(Astronomy.Body.Sun, obs, +1, s0, 1).date, unt = Astronomy.SearchRiseSet(Astronomy.Body.Sun, obs, -1, s0, 1).date;
    var fM = [new Date(auf - 90 * 6e4), new Date(+auf + 90 * 6e4)], fA = [new Date(unt - 90 * 6e4), new Date(+unt + 90 * 6e4)];
    function px(d) { return 10 + (d - s0) / 864e5 * 400; }
    function uhr(d) { return d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' }); }
    var jetztIn = (h >= fM[0] && h <= fM[1]) || (h >= fA[0] && h <= fA[1]), nacht = h < fM[0] || h > fA[1];
    var svg = '<svg viewBox="0 0 420 70" style="width:100%;height:auto;display:block;" role="img" aria-label="Ruhezeiten heute">' +
      '<rect x="10" y="20" width="400" height="22" rx="6" fill="#1e293b"/><rect x="' + px(fM[1]) + '" y="20" width="' + (px(fA[0]) - px(fM[1])) + '" height="22" fill="#fde68a"/>' +
      '<rect x="' + px(fM[0]) + '" y="20" width="' + (px(fM[1]) - px(fM[0])) + '" height="22" fill="#f97316"/><rect x="' + px(fA[0]) + '" y="20" width="' + (px(fA[1]) - px(fA[0])) + '" height="22" fill="#f97316"/>' +
      '<line x1="' + px(h) + '" x2="' + px(h) + '" y1="12" y2="50" stroke="#dc2626" stroke-width="3"/><text x="' + px(h) + '" y="10" text-anchor="middle" font-size="10" fill="#dc2626">jetzt</text>' +
      [0, 6, 12, 18, 24].map(function (s) { return '<text x="' + (10 + s / 24 * 400) + '" y="60" text-anchor="middle" font-size="10" fill="#475569">' + s + ' Uhr</text>'; }).join('') + '</svg>';
    $('wr-grafik').innerHTML = svg;
    $('wr-out').innerHTML = (jetztIn ? '<strong style="color:#c2410c;">🟠 Jetzt ist Dämmerung</strong> – Wildtiere fressen und sind besonders störungsempfindlich. Bitte auf Wegen bleiben, leise sein, Hunde anleinen.' :
      nacht ? '<strong style="color:#1e293b;">🌙 Nacht</strong> – Ruhezeit für Wildtiere. Auf Wegen und Rodelbahn bleiben, Stirnlampe nicht in den Wald richten.' :
      '<strong style="color:#15803d;">🟢 Tagsüber</strong> – trotzdem auf den Routen bleiben.') +
      '<br>Heute besonders ruhig verhalten: <strong>' + uhr(fM[0]) + '–' + uhr(fM[1]) + '</strong> und <strong>' + uhr(fA[0]) + '–' + uhr(fA[1]) + ' Uhr</strong>.';
  }
  if (typeof Astronomy === 'undefined') window.addEventListener('load', ruhe); else ruhe();
})();
