/* Winter heute am Spitzing: Ampel, 3 Tage, Schneefallgrenze, Neuschnee 7 Tage, Inversions-Check.
   Daten: DWD ICON über /api/wetter (Modellprognose) für Schliersee 784 m, Obere Firstalm 1.375 m, Rotwand 1.884 m.
   Schwellenwerte sind Faustregeln von alpenexperte.de, keine amtliche Einstufung. */
(function () {
  var box = document.getElementById('winter-heute'); if (!box) return;
  var ORTE = [
    { n: 'Schliersee', h: 784, lat: 47.7363, lon: 11.8597 },
    { n: 'Obere Firstalm', h: 1375, lat: 47.6701, lon: 11.854 },
    { n: 'Rotwand', h: 1884, lat: 47.6514, lon: 11.9314 }
  ];
  var TAGE = ['So.', 'Mo.', 'Di.', 'Mi.', 'Do.', 'Fr.', 'Sa.'];
  function $(i) { return document.getElementById(i); }
  function stufe(v) { v = +v || 0; return v < 0.5 ? '–' : v < 2 ? 'wenig' : v < 5 ? '2–5 cm' : v < 10 ? '5–10 cm' : v < 20 ? '10–20 cm' : 'über 20 cm'; }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function E(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function bz(d) { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' }).formatToParts(d).forEach(function (x) { p[x.type] = +x.value; }); return new Date(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); } // Ortszeit der Alm, auch wenn das Geraet in einer anderen Zeitzone laeuft
  function tagName(iso, i) { var d = new Date(iso + 'T12:00:00'); var t = TAGE[d.getDay()] + ', ' + d.getDate() + '.' + (d.getMonth() + 1) + '.'; return i === 0 ? 'Heute (' + t + ')' : i === 1 ? 'Morgen (' + t + ')' : i === 2 ? 'Übermorgen (' + t + ')' : t; }
  var FARBE = { g: ['#dcfce7', '#15803d', '🟢'], y: ['#fef9c3', '#a16207', '🟡'], r: ['#fee2e2', '#b91c1c', '🔴'] };

  var url = '/api/wetter?latitude=' + ORTE.map(function (o) { return o.lat; }).join(',') +
    '&longitude=' + ORTE.map(function (o) { return o.lon; }).join(',') + '&elevation=' + ORTE.map(function (o) { return o.h; }).join(',') +
    '&hourly=temperature_2m,apparent_temperature,precipitation,snowfall,snow_depth,wind_gusts_10m,freezing_level_height,snowfall_height,cloud_cover_low,weather_code' +
    '&daily=snowfall_sum&forecast_days=7&timezone=Europe%2FBerlin';

  var MESS = fetch('/api/brecherspitz').then(function (r) { if (!r.ok) throw 0; return r.json(); }).catch(function () { return null; });
  var BAHN = fetch('/api/rodelstatus').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (x) { return x && x.status; }).catch(function () { return null; });
  var BAHNST = null, MESSCM = null;
  var KORR = 0; // gemessene minus modellierte Schneehöhe (cm), aus der LWD-Station Spitzingsee
  function lade() {
    $('wh-status').textContent = 'Lade Modelldaten …';
    Promise.all([fetch(url).then(function (r) { if (!r.ok) throw 0; return r.json(); }), MESS, BAHN]).then(function (a) {
      var j = a[0], d = a[1]; BAHNST = a[2];
      if (!Array.isArray(j)) j = [j];
      $('wh-status').innerHTML = 'Modellprognose, Datenbasis: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (eigene Auswertung), abgerufen ' + new Date().toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }) + ' Uhr.';
      zeige(j, d);
    }).catch(function () {
      messung(null); $('wh-status').innerHTML = 'Die Wetterdaten konnten gerade nicht geladen werden. Siehe <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>.';
    });
  }

  // Stunden eines Kalendertags (Index 0..6) im Fenster von..bis Uhr
  function fenster(ort, tag, von, bis) {
    var h = ort.hourly, tagIso = ort.daily.time[tag], out = [];
    h.time.forEach(function (t, i) { if (t.slice(0, 10) !== tagIso) return; var s = +t.slice(11, 13); if (s >= von && s <= bis) out.push(i); });
    return out;
  }
  function max(a) { return a.length ? Math.max.apply(null, a) : null; }
  function min(a) { return a.length ? Math.min.apply(null, a) : null; }
  function sum(a) { return a.reduce(function (x, y) { return x + (y || 0); }, 0); }
  function werte(ort, idx, key) { return idx.map(function (i) { return ort.hourly[key][i]; }).filter(function (v) { return typeof v === 'number'; }); }

  function bewerte(j, tag) {
    var fa = j[1], ro = j[2];
    var idx = fenster(fa, tag, 9, 17), idxR = fenster(ro, tag, 9, 17);
    var schnee = max(werte(fa, idx, 'snow_depth')), schneeR = max(werte(ro, idxR, 'snow_depth'));
    var tmax = max(werte(fa, idx, 'temperature_2m')), tmin = min(werte(fa, idx, 'temperature_2m'));
    var gef = min(werte(fa, idx, 'apparent_temperature'));
    var boe = max(werte(fa, idx, 'wind_gusts_10m')), boeR = max(werte(ro, idxR, 'wind_gusts_10m'));
    var nied = sum(werte(fa, idx, 'precipitation')), neu = sum(werte(fa, idx, 'snowfall'));
    var regen = 0; idx.forEach(function (i) { var p = fa.hourly.precipitation[i] || 0, s = fa.hourly.snowfall[i] || 0; if (p > 0.1 && s < 0.1 && fa.hourly.temperature_2m[i] > 0.5) regen += p; });
    var gemessen = tag === 0 && MESSCM != null;
    var cm = gemessen ? MESSCM : (schnee == null ? null : Math.round(schnee * 100 + KORR)), cmR = schneeR == null ? null : Math.round(schneeR * 100 + KORR);
    function stufe(arr) { return arr.indexOf('r') >= 0 ? 'r' : arr.indexOf('y') >= 0 ? 'y' : 'g'; }
    // Rodeln: zuerst der Bahnstatus der Oberen Firstalm (mondscheinrodeln.de), dann Messwerte, Modell nur als Ersatz
    var rg = [], rs = [];
    var bahn = null;
    if (tag === 0 && BAHNST && BAHNST.datum) {
      var alt = (Date.now() - new Date(BAHNST.datum + 'T12:00:00').getTime()) / 864e5;
      if (alt < 2) bahn = BAHNST;
    }
    var stand = bahn ? bahn.datum.slice(8, 10) + '.' + bahn.datum.slice(5, 7) + '.' : '';
    if (bahn && !bahn.offen) { rs.push('r'); rg.push('Rodelbahn Obere Firstalm geschlossen (laut Firstalm, Stand ' + stand + ')'); }
    else if (bahn && bahn.offen) rg.push('Rodelbahn Obere Firstalm geöffnet (laut Firstalm, Stand ' + stand + ')');
    var schneeTxt = gemessen ? ' cm Schnee gemessen (Spitzingsee, 1.100 m)' : (KORR >= 3 ? ' cm Schnee (Modell, nach Messung korrigiert)' : ' cm Schnee laut Modell');
    if (!bahn) {
      if (cm == null || cm < 10) { rs.push('r'); rg.push('kaum Schnee (' + (cm == null ? '–' : cm) + (gemessen ? ' cm gemessen)' : ' cm laut Modell)')); }
      else if (cm < 20) { rs.push('y'); rg.push('dünne Schneedecke (' + cm + schneeTxt.replace(' cm Schnee', ' cm') + ')'); } else rg.push(cm + schneeTxt);
    } else if (cm != null) rg.push(cm + schneeTxt);
    if (regen >= 1) { rs.push('y'); rg.push('Regen ' + z(regen, 1) + ' mm – Bahn wird nass'); }
    if (tmax != null && tmax >= 5) { rs.push('y'); rg.push('bis ' + z(tmax) + ' °C – weich, sulzig'); }
    if (boe >= 60) { rs.push('y'); rg.push('Böen bis ' + z(boe) + ' km/h'); }
    // Winterwandern & Schneeschuh
    var wg = [], ws = [];
    if (boe >= 70) { ws.push('r'); wg.push('Sturmböen bis ' + z(boe) + ' km/h'); } else if (boe >= 50) { ws.push('y'); wg.push('Böen bis ' + z(boe) + ' km/h'); }
    if (regen >= 3) { ws.push('y'); wg.push('Regen ' + z(regen, 1) + ' mm'); }
    if (neu >= 15) { ws.push('y'); wg.push(z(neu) + ' cm Neuschnee – Wege oft ungespurt'); }
    if (gef != null && gef <= -15) { ws.push('y'); wg.push('gefühlt bis ' + z(gef) + ' °C'); }
    if (tmin != null && tmin > -1 && tmax < 4 && nied < 0.5 && cm > 0) wg.push('um 0 °C: Wege oft vereist – Grödel einpacken');
    if (!wg.length) wg.push('Wind und Niederschlag unauffällig');
    // Skitour (Gipfelwind Rotwand)
    var sg = [], ss = [];
    if (cmR == null || cmR < 30) { ss.push('r'); sg.push('zu wenig Schnee am Gipfel laut Modell (' + (cmR == null ? '–' : cmR) + ' cm)'); }
    else if (cmR < 50) { ss.push('y'); sg.push('dünne Schneedecke am Gipfel (' + cmR + ' cm) – Steine'); } else sg.push(cmR + (KORR >= 3 ? ' cm Schnee am Gipfel (Modell, nach Messung korrigiert)' : ' cm Schnee am Gipfel laut Modell'));
    if (boeR >= 70) { ss.push('r'); sg.push('Gipfelböen bis ' + z(boeR) + ' km/h'); } else if (boeR >= 50) { ss.push('y'); sg.push('Gipfelböen bis ' + z(boeR) + ' km/h – Triebschnee möglich'); }
    if (neu >= 20) { ss.push('y'); sg.push(z(neu) + ' cm Neuschnee'); }
    ss.push('y'); sg.push('Lawinenlagebericht entscheidet – diese Ampel bewertet nur das Wetter');
    return {
      tmin: tmin, tmax: tmax, cm: cm, neu: neu,
      rodeln: [stufe(rs), rg], wandern: [stufe(ws), wg], ski: [stufe(ss), sg]
    };
  }

  function karte(titel, icon, b) {
    var f = FARBE[b[0]];
    return '<div style="background:' + f[0] + ';border:2px solid ' + f[1] + ';border-radius:14px;padding:14px 16px;">' +
      '<div style="font-size:1.6rem;line-height:1;">' + icon + ' ' + f[2] + '</div>' +
      '<h3 style="margin:8px 0 6px;color:' + f[1] + ';font-size:1.05rem;">' + titel + '</h3>' +
      '<ul style="margin:0;padding-left:18px;font-size:.88rem;line-height:1.5;color:#1f2933;">' + b[1].map(function (x) { return '<li>' + E(x) + '</li>'; }).join('') + '</ul></div>';
  }

  // Geländeprofil Schliersee → Firstalm → Rotwand als SVG
  var W = 420, H = 250, YMIN = 500, YMAX = 2400;
  function y(h) { return H - 24 - (h - YMIN) / (YMAX - YMIN) * (H - 44); }
  var XS = [46, 217, 368];
  function X(v) { return v * W / 640; }
  function profil(inhalt) {
    var P = [[0,760],[40,780,'C'],[50,790],[70,784],[180,900,'S'],[240,1090],[300,1300,'S'],[330,1375],[420,1500,'S'],[470,1650],[540,1880,'S'],[560,1884],[620,1700,'S'],[640,1600]];
    var berg = 'M0,' + (H - 24);
    P.forEach(function (p, k) { berg += (k === 0 ? ' L' : p[2] ? ' ' + p[2] : ' ') + X(p[0]) + ',' + y(p[1]); });
    berg += ' L' + W + ',' + (H - 24) + ' Z';
    var gitter = '';
    for (var h = 500; h <= 2400; h += 500) gitter += '<line x1="0" x2="' + W + '" y1="' + y(h) + '" y2="' + y(h) + '" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 4"/><text x="4" y="' + (y(h) - 3) + '" font-size="10" fill="#64748b">' + z(h) + ' m</text>';
    return '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;" role="img">' +
      '<defs><linearGradient id="whHimmel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfdbfe"/><stop offset="1" stop-color="#eff6ff"/></linearGradient>' +
      '<linearGradient id="whBerg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#475569"/><stop offset="1" stop-color="#1e293b"/></linearGradient>' +
      '<clipPath id="whClip"><path d="' + berg + '"/></clipPath></defs>' +
      '<rect width="' + W + '" height="' + H + '" fill="url(#whHimmel)" rx="12"/>' + gitter +
      '<path d="' + berg + '" fill="url(#whBerg)"/>' + inhalt + '</svg>';
  }
  function ortMarken(farben, texte) {
    return ORTE.map(function (o, i) {
      var cx = XS[i], cy = y(o.h);
      return '<circle cx="' + cx + '" cy="' + cy + '" r="7" fill="' + farben[i] + '" stroke="#fff" stroke-width="2"/>' +
        '<text x="' + cx + '" y="' + (cy - 14) + '" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#fff" stroke-width="3">' + texte[i] + '</text>' +
        '<text x="' + cx + '" y="' + (cy + 22) + '" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#fff" stroke-width="3">' + o.n + ' ' + z(o.h) + ' m</text>';
    }).join('');
  }

  function schneegrenze(j) {
    var fa = j[1], idx = fenster(fa, 0, 6, 22);
    var nullg = werte(fa, idx, 'freezing_level_height'), sfh = werte(fa, idx, 'snowfall_height');
    if (!nullg.length) { $('wh-grenze').innerHTML = '<p>Keine Daten zur Nullgradgrenze.</p>'; return; }
    nullg.sort(function (a, b) { return a - b; });
    var ng = nullg[Math.floor(nullg.length / 2)], quelle;
    var sg;
    if (sfh.length) { sfh.sort(function (a, b) { return a - b; }); sg = sfh[Math.floor(sfh.length / 2)]; quelle = 'Schneefallgrenze direkt aus dem Wettermodell'; }
    else { sg = ng - 250; quelle = 'Schneefallgrenze geschätzt: Nullgradgrenze minus 250 m (Faustregel)'; }
    var nied = sum(werte(fa, idx, 'precipitation'));
    var ngY = y(Math.max(YMIN, Math.min(YMAX, ng))), sgY = y(Math.max(YMIN, Math.min(YMAX, sg)));
    var schneeFlaeche = '<rect x="0" y="0" width="' + W + '" height="' + sgY + '" fill="#ffffff" opacity=".85" clip-path="url(#whClip)"/>';
    var linien = '<line x1="0" x2="' + W + '" y1="' + ngY + '" y2="' + ngY + '" stroke="#2563eb" stroke-width="2.5" stroke-dasharray="8 5"/>' +
      '<text x="' + (W - 6) + '" y="' + (ngY - 5) + '" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#fff" stroke-width="3">0 °C-Grenze ca. ' + z(Math.round(ng / 50) * 50) + ' m</text>' +
      '<line x1="0" x2="' + W + '" y1="' + sgY + '" y2="' + sgY + '" stroke="#7c3aed" stroke-width="2.5"/>' +
      '<text x="' + (W - 6) + '" y="' + (sgY + 15) + '" text-anchor="end" font-size="12" font-weight="700" fill="#6d28d9" paint-order="stroke" stroke="#fff" stroke-width="3">Schneefallgrenze ca. ' + z(Math.round(sg / 50) * 50) + ' m</text>';
    var art = ORTE.map(function (o) { return o.h >= sg + 100 ? '❄️ Schnee' : o.h >= sg - 100 ? '🌨️ Schneeregen' : '🌧️ Regen'; });
    $('wh-grenze').innerHTML = profil(schneeFlaeche + linien + ortMarken(['#7c3aed', '#7c3aed', '#7c3aed'], art)) +
      '<p style="font-size:.9rem;margin:8px 0 0;">' + (nied >= 0.5 ? 'Heute fallen an der Firstalm laut Modell <strong>ca. ' + z(Math.max(1, Math.round(nied))) + ' mm</strong> Niederschlag. ' : 'Heute ist an der Firstalm kaum Niederschlag gemeldet – die Linien zeigen, was fallen <em>würde</em>. ') +
      'Werte: Median 6–22 Uhr. ' + quelle + '.</p>';
  }

  function neuschnee(j) {
    var fa = j[1], sl = j[0], tage = fa.daily.time, a = fa.daily.snowfall_sum, b = sl.daily.snowfall_sum;
    var m = Math.max(10, max(a.concat(b).map(function (v) { return v || 0; })));
    var bw = 420 / tage.length, hh = 180, svg = '';
    tage.forEach(function (t, i) {
      var va = a[i] || 0, vb = b[i] || 0, ha = va / m * hh, hb = vb / m * hh, x = i * bw;
      svg += '<rect x="' + (x + bw * .18) + '" y="' + (hh + 20 - ha) + '" width="' + (bw * .32) + '" height="' + ha + '" rx="4" fill="#0ea5e9"><title>Firstalm ' + stufe(va) + '</title></rect>' +
        '<rect x="' + (x + bw * .52) + '" y="' + (hh + 20 - hb) + '" width="' + (bw * .25) + '" height="' + hb + '" rx="4" fill="#94a3b8"><title>Schliersee ' + stufe(vb) + '</title></rect>' +
        (va >= 0.5 ? '<text x="' + (x + bw / 2) + '" y="' + (hh + 14 - Math.max(ha, hb)) + '" text-anchor="middle" font-size="11" font-weight="700" fill="#0369a1">' + stufe(va).replace(' cm', '') + '</text>' : '') +
        '<text x="' + (x + bw / 2) + '" y="' + (hh + 38) + '" text-anchor="middle" font-size="11" fill="#334155">' + (i === 0 ? 'Heute' : tagName(t, 9).split(',')[0]) + '</text>';
    });
    var gesamt = sum(a), gesamtT = sum(b);
    $('wh-neuschnee').innerHTML = '<svg viewBox="0 0 420 232" style="width:100%;height:auto;display:block;background:#f8fafc;border-radius:12px;" role="img" aria-label="Neuschnee in den nächsten 7 Tagen">' + svg + '</svg>' +
      '<p style="font-size:.9rem;margin:8px 0 0;"><span style="color:#0284c7;font-weight:700;">■ Obere Firstalm</span> · <span style="color:#64748b;font-weight:700;">■ Schliersee</span> · Summe 7 Tage: <strong>' + stufe(gesamt) + '</strong> an der Alm, ' + stufe(gesamtT) + ' im Tal. ' +
      'Modellwerte in groben Stufen (cm). Bei Nordstau fällt an der Alm oft deutlich mehr als vorhergesagt.</p>';
  }

  function invMess(d) {
    // Gemessene Schichtung: Spitzingsee Freiland 1 (1.100 m) gegen Brecherspitz (1.625 m), gleiche Messstunde
    var A = d && d.temp_see || [], B = d && d.temperatur || [], a = null, b = null;
    for (var i = 0; i < A.length && !b; i++) for (var k = 0; k < B.length; k++) if (B[k].zeit === A[i].zeit) { a = A[i]; b = B[k]; break; }
    if (!a || Date.now() - new Date(a.zeit + ':00+01:00').getTime() > 4 * 3600e3) return '';
    var diff = b.wert - a.wert, txt;
    if (diff > 0.3) txt = '🔁 <strong>Inversion gemessen:</strong> Am Brecherspitz ist es ' + z(diff, 1) + ' °C <em>wärmer</em> als am Spitzingsee. Normal wäre es oben rund 3,4 °C kälter.';
    else if (diff > -1.5) txt = '➖ <strong>Kaum Abkühlung nach oben</strong> (' + z(diff, 1).replace('-', '−') + ' °C auf 525 m): stabile Luft, normal wären rund −3,4 °C.';
    else txt = '↘️ <strong>Normale Schichtung gemessen:</strong> oben ' + z(-diff, 1) + ' °C kälter (normal rund 3,4 °C auf 525 m).';
    return '<p style="font-size:.95rem;margin:0 0 10px;background:#ecfeff;border:1px solid #a5f3fc;border-radius:10px;padding:8px 12px;">📡 Gemessen um ' + a.zeit.slice(11) + ' Uhr: Spitzingsee (1.100 m) <strong>' + z(a.wert, 1) + ' °C</strong> · Brecherspitz (1.625 m) <strong>' + z(b.wert, 1) + ' °C</strong>.<br>' + txt + '</p>';
  }
  function inversion(j, d) {
    var jetzt = bz(new Date()), key = jetzt.getFullYear() + '-' + String(jetzt.getMonth() + 1).padStart(2, '0') + '-' + String(jetzt.getDate()).padStart(2, '0') + 'T' + String(jetzt.getHours()).padStart(2, '0') + ':00';
    var i = j[1].hourly.time.indexOf(key); if (i < 0) i = 0;
    var T = j.map(function (o) { return o.hourly.temperature_2m[i]; }), L = j.map(function (o) { return o.hourly.cloud_cover_low[i]; });
    var soll1 = T[0] - 0.65 * (1375 - 784) / 100, inv = T[1] > T[0] + 0.3 || T[2] > T[0] + 0.3;
    var nebel = L[0] >= 70 && L[1] <= 30;
    function farbe(t) { return t <= -10 ? '#1e3a8a' : t <= -3 ? '#2563eb' : t <= 0 ? '#60a5fa' : t <= 5 ? '#f59e0b' : '#dc2626'; }
    var nebelBand = nebel ? '<rect x="0" y="' + y(1150) + '" width="' + W + '" height="' + (y(700) - y(1150)) + '" fill="#e5e7eb" opacity=".8"/><text x="150" y="' + (y(950)) + '" font-size="13" fill="#475569" font-weight="700">Nebel / Hochnebel im Tal</text>' : '';
    var sonne = inv || nebel ? '<circle cx="300" cy="38" r="18" fill="#facc15"/><g stroke="#facc15" stroke-width="3">' +
      [0, 45, 90, 135, 180, 225, 270, 315].map(function (a) { var r = a * Math.PI / 180; return '<line x1="' + (300 + Math.cos(r) * 24) + '" y1="' + (38 + Math.sin(r) * 24) + '" x2="' + (300 + Math.cos(r) * 32) + '" y2="' + (38 + Math.sin(r) * 32) + '"/>'; }).join('') + '</g>' : '';
    $('wh-inversion').innerHTML = invMess(d) + profil(sonne + nebelBand + ortMarken(T.map(farbe), T.map(function (t) { return z(t, 1) + ' °C'; }))) +
      '<p style="font-size:.95rem;margin:8px 0 0;">' + (inv ? '🔁 <strong>Inversion:</strong> Oben ist es gerade wärmer als im Tal. Normal wäre an der Firstalm etwa ' + z(soll1, 1) + ' °C (0,65 °C kälter je 100 m) – gemeldet sind ' + z(T[1], 1) + ' °C.' :
        '↘️ <strong>Normale Schichtung:</strong> Es wird nach oben kälter, wie üblich (rund 0,65 °C je 100 m).') +
      (nebel ? ' ☁️ Im Tal tiefe Wolken (' + z(L[0]) + ' %), an der Alm kaum (' + z(L[1]) + ' %) – gute Chance auf <strong>Sonne über dem Nebelmeer</strong>.' : '') +
      ' <span style="color:#64748b;">Grafik: Stand ' + j[1].hourly.time[i].slice(11) + ' Uhr, Modellwerte für Schliersee, Firstalm und Rotwand.</span></p>';
  }

  function schneeMess(d) {
    var S = d && d.schnee || []; if (!S.length) return null;
    var v = S.map(function (x) { return x.wert; }).slice(0, 4);
    for (var i = 1; i < v.length; i++) if (Math.abs(v[i] - v[i - 1]) > 30) return null; // Sprung = Messstörung
    return v[0] >= 0 && v[0] < 500 ? S[0] : null;
  }
  function zeige(j, d) {
    var sm = schneeMess(d); MESSCM = sm ? Math.round(sm.wert) : null;
    if (sm) { var i = j[1].hourly.time.indexOf(sm.zeit); if (i < 0 && sm.zeit < j[1].hourly.time[0]) i = 0; var mod = i >= 0 ? (j[1].hourly.snow_depth[i] || 0) * 100 : null; if (mod != null) KORR = Math.max(0, sm.wert - mod); }
    var heute = bewerte(j, 0);
    $('wh-ampel').innerHTML = karte('Rodeln', '🛷', heute.rodeln) + karte('Winterwandern &amp; Schneeschuh', '👣', heute.wandern) + karte('Skitour', '🎿', heute.ski);
    if (BAHNST) $('wh-ampel').insertAdjacentHTML('beforeend', '<p style="grid-column:1/-1;font-size:.8rem;color:#4b5563;margin:4px 0 0;">Bahnstatus der Rodelbahn: <a href="https://www.mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a> (Obere Firstalm), einmal täglich übernommen.</p>');
    var zeilen = '';
    for (var t = 0; t < 3; t++) {
      var b = bewerte(j, t);
      zeilen += '<tr><th style="text-align:left;padding:8px;border-bottom:1px solid #e5e7eb;">' + tagName(j[1].daily.time[t], t) + '</th>' +
        '<td style="padding:8px;border-bottom:1px solid #e5e7eb;">' + (b.tmin == null ? '–' : z(b.tmin) + ' bis ' + z(b.tmax) + ' °C') + '</td>' +
        '<td style="padding:8px;border-bottom:1px solid #e5e7eb;">' + (b.cm == null ? '–' : b.cm + ' cm') + (b.neu >= 2 ? ' (+' + stufe(b.neu) + ')' : '') + '</td>' +
        ['rodeln', 'wandern', 'ski'].map(function (k) { return '<td style="padding:8px;border-bottom:1px solid #e5e7eb;text-align:center;" title="' + E(b[k][1].join(' · ')) + '">' + FARBE[b[k][0]][2] + '</td>'; }).join('') + '</tr>';
    }
    $('wh-drei').innerHTML = '<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:.92rem;min-width:520px;"><thead><tr style="background:#e0f2fe;">' +
      '<th style="text-align:left;padding:8px;">Tag (9–17 Uhr)</th><th style="text-align:left;padding:8px;">Temperatur Alm</th><th style="text-align:left;padding:8px;">Schnee (Neuschnee)</th><th style="padding:8px;">🛷</th><th style="padding:8px;">👣</th><th style="padding:8px;">🎿</th></tr></thead><tbody>' + zeilen + '</tbody></table></div>';
    schneegrenze(j); neuschnee(j); inversion(j, d); messung(j, d, sm);
    var schneit = (j[1].hourly.snowfall || []).some(function (v, i) { return v > 0.2 && j[1].hourly.time[i].slice(0, 10) === j[1].daily.time[0]; });
    if (schneit) flocken();
  }


  /* ---------- Gemessen am Brecherspitz (LWD-Station, über /api/brecherspitz) ---------- */
  function messung(j, vorab, sm) {
    var box = $('wh-mess'); if (!box) return;
    (vorab ? Promise.resolve(vorab) : MESS).then(function (d) {
      if (!d) throw 0;
      var T = d.temperatur || [], W = d.wind || [], F = d.feuchte || [];
      if (!T.length && !W.length) throw 0;
      var t0 = T[0], w0 = W[0], f0 = F[0];
      // Windmesser vereist? 0 m/s bei Frost (≤ 0,5 °C) und ≥ 95 % Feuchte zur selben Stunde
      var TZ = {}, FZ = {};
      T.forEach(function (x) { TZ[x.zeit] = x.wert; }); F.forEach(function (x) { FZ[x.zeit] = x.wert; });
      function eis(x) { return x.wert === 0 && TZ[x.zeit] != null && TZ[x.zeit] <= 0.5 && FZ[x.zeit] != null && FZ[x.zeit] >= 95; }
      function spark(arr, farbe, einheit, faktor, luecke) {
        if (arr.length < 2) return '';
        var a = arr.slice().reverse(), v = a.map(function (x) { return luecke && luecke(x) ? null : x.wert * (faktor || 1); });
        var ok = v.filter(function (x) { return x !== null; }); if (!ok.length) return '';
        var mn = Math.min.apply(null, ok), mx = Math.max.apply(null, ok), sp = (mx - mn) || 1, d = '', neu = true;
        v.forEach(function (x, i) { if (x === null) { neu = true; return; } d += (neu ? 'M' : 'L') + (i / (v.length - 1) * 150).toFixed(1) + ' ' + (34 - (x - mn) / sp * 28).toFixed(1) + ' '; neu = false; });
        var anzL = v.length - ok.length;
        return '<svg viewBox="0 0 150 40" style="width:100%;height:40px;display:block;"><path d="' + d + '" fill="none" stroke="' + farbe + '" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/></svg>' +
          (anzL ? '<div style="font-size:.7rem;color:#92400e;">Lücke: ' + anzL + ' Std. mit 0 m/s bei Frost – Messer vermutlich vereist</div>' : '') +
          '<div style="display:flex;justify-content:space-between;font-size:.7rem;color:#64748b;"><span>' + a[0].zeit.slice(11) + '</span><span>' + a[a.length - 1].zeit.slice(11) + ' Uhr</span></div>';
      }
      function kachel(t, wert, sub, sp) { return '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:10px 12px;"><div style="font-size:.8rem;color:#475569;">' + t + '</div><div style="font-size:1.6rem;font-weight:800;color:#0f172a;">' + wert + '</div><div style="font-size:.78rem;color:#64748b;">' + sub + '</div>' + sp + '</div>'; }
      var vereist = W.length >= 3 && W.slice(0, 3).every(function (x) { return x.wert === 0; }) && f0 && f0.wert >= 95 && t0 && t0.wert <= 0;
      var modell = '';
      if (j && t0) {
        var i = j[2].hourly.time.indexOf(t0.zeit); // Rotwand-Modell 1.884 m, auf 1.625 m umrechnen
        if (i >= 0) { var m = j[2].hourly.temperature_2m[i] + 0.65 * (1884 - 1625) / 100; modell = ' · Modell dazu ' + z(m, 1) + ' °C'; }
      }
      box.innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;">' +
        (t0 ? kachel('🌡️ Temperatur', z(t0.wert, 1) + ' °C', 'um ' + t0.zeit.slice(11) + ' Uhr' + modell, spark(T, '#dc2626')) : '') +
        (w0 ? kachel('💨 Wind am Brecherspitz-Grat (1.625 m)', eis(w0) ? '–' : z(w0.wert * 3.6) + ' km/h', (eis(w0) ? 'Messer vermutlich vereist' : z(w0.wert, 1) + ' m/s') + ' · Gipfelwert – an der Alm meist schwächer', spark(W, '#2563eb', '', 3.6, eis)) : '') +
        (sm ? kachel('❄️ Schneehöhe Spitzingsee', z(sm.wert) + ' cm', 'gemessen auf 1.100 m, ' + sm.zeit.slice(11) + ' Uhr', spark(d.schnee, '#0284c7')) : '') +
        (f0 ? kachel('💧 Luftfeuchte', z(f0.wert) + ' %', f0.wert >= 97 ? 'Gipfel vermutlich in Wolken oder Nebel' : 'relative Feuchte', spark(F, '#0891b2')) : '') + '</div>' +
        (vereist ? '<p style="font-size:.85rem;background:#fef3c7;border-radius:8px;padding:6px 10px;margin:8px 0 0;">⚠️ Seit Stunden 0 km/h bei Frost und fast 100 % Feuchte: Der Windmesser ist dann oft vereist – der echte Wind kann stärker sein.</p>' : '') +
        (KORR >= 3 ? '<p style="font-size:.85rem;background:#e0f2fe;border-radius:8px;padding:6px 10px;margin:8px 0 0;">📏 Das Wettermodell zeigt ' + z(KORR) + ' cm weniger Schnee, als am Spitzingsee gemessen wird. Ampel und 3-Tage-Tabelle sind darum um diesen Wert nach oben korrigiert.</p>' : '') +
        '<p style="font-size:.78rem;color:#64748b;margin:6px 0 0;">Echte Messwerte des Lawinenwarndienstes: Station Brecherspitz (ca. 1.625 m, nahe dem Westgipfel) und Schneehöhe Spitzingsee Freiland (1.100 m), stündlich. ' +
        'Datenquelle: Bayerisches Landesamt für Umwelt, <a href="https://www.gkd.bayern.de/de/meteo/wind/bayern/brecherspitz-42711000/messwerte" target="_blank" rel="noopener">www.lfu.bayern.de / Gewässerkundlicher Dienst</a> (CC BY 4.0). Ungeprüfte Rohdaten.</p>';
    }).catch(function () { box.innerHTML = '<p style="font-size:.9rem;">Die Messwerte vom Brecherspitz sind gerade nicht abrufbar. <a href="https://www.gkd.bayern.de/de/meteo/wind/bayern/brecherspitz-42711000/messwerte" target="_blank" rel="noopener">Direkt beim Gewässerkundlichen Dienst ansehen</a>.</p>'; });
  }

  // Schneeflocken im Kopf des Kastens, nur wenn heute Schnee gemeldet ist
  function flocken() {
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var c = $('wh-flocken'); if (!c || !c.getContext) return;
    var x = c.getContext('2d'), f = [], w, h;
    function groesse() { w = c.width = c.offsetWidth; h = c.height = c.offsetHeight; }
    groesse(); window.addEventListener('resize', groesse);
    for (var i = 0; i < 70; i++) f.push({ x: Math.random() * w, y: Math.random() * h, r: 1 + Math.random() * 2.5, v: .3 + Math.random() * .8, s: Math.random() * 6 });
    (function los() {
      x.clearRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,.9)';
      f.forEach(function (p) { p.y += p.v; p.s += .02; p.x += Math.sin(p.s) * .4; if (p.y > h) { p.y = -4; p.x = Math.random() * w; } x.beginPath(); x.arc(p.x, p.y, p.r, 0, 6.283); x.fill(); });
      requestAnimationFrame(los);
    })();
  }

  lade();
})();
