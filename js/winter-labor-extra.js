/* Winter-Labor, Teil 2 (lädt erst beim Aufklappen): Feuchtkugel & Kunstschnee, Carving-Kräfte, Schneeschuh-Druck, Rodel-Physik, Schneemann. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function v(id) { var x = parseFloat(String($(id).value).replace(',', '.')); return isNaN(x) ? 0 : x; }
  function on(ids, f) { ids.forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', f); e.addEventListener('change', f); } }); }
  function w(id, t) { var e = $(id + '-w'); if (e) e.textContent = t; }

  /* ---------- 1. Feuchtkugeltemperatur & Beschneiung (Stull 2011) ---------- */
  // Feuchtkugeltemperatur über die Psychrometer-Gleichung (Magnus-Formel, über Eis unter 0 °C), Luftdruck ca. 860 hPa auf 1.375 m
  function es(t) { return t < 0 ? 6.112 * Math.exp(22.46 * t / (272.62 + t)) : 6.112 * Math.exp(17.62 * t / (243.12 + t)); }
  function stull(T, RH) {
    var e = RH / 100 * es(T), lo = -50, hi = T;
    for (var i = 0; i < 50; i++) { var tw = (lo + hi) / 2, f = es(tw) - 0.00066 * 860 * (T - tw) - e; if (f < 0) lo = tw; else hi = tw; }
    return (lo + hi) / 2;
  }
  function beschneiung() {
    if (!$('b-t')) return;
    var T = v('b-t'), RH = v('b-rh'); $('b-t-w').textContent = z(T) + ' °C'; $('b-rh-w').textContent = z(RH) + ' %';
    var Tw = stull(T, RH), st, f;
    if (Tw > -0.5) { st = 'Kein technischer Schnee – die Tropfen gefrieren nicht'; f = '#dc2626'; }
    else if (Tw > -2) { st = 'Grenzbereich – wenn überhaupt, nasser Schnee mit wenig Leistung'; f = '#ea580c'; }
    else if (Tw > -5) { st = 'Beschneiung möglich'; f = '#16a34a'; }
    else { st = 'Sehr gute Bedingungen – viel und trockener Schnee'; f = '#1d4ed8'; }
    // Diagramm: x = Temperatur -15..+6, y = Feuchte 10..100, Linien Tw = 0, -2, -5
    var W = 420, H = 230, L = 40, B = 30;
    function px(t) { return L + (t + 15) / 21 * (W - L - 10); }
    function py(rh) { return H - B - (rh - 10) / 90 * (H - B - 10); }
    var flaechen = '', linien = '';
    for (var tt = -15; tt < 6; tt += 0.5) for (var rr = 10; rr < 100; rr += 5) {
      var w = stull(tt + 0.25, rr + 2.5), c = w > -0.5 ? '#fecaca' : w > -2 ? '#fed7aa' : w > -5 ? '#bbf7d0' : '#bfdbfe';
      flaechen += '<rect x="' + px(tt) + '" y="' + py(rr + 5) + '" width="' + (px(tt + 0.5) - px(tt) + .3) + '" height="' + (py(rr) - py(rr + 5) + .3) + '" fill="' + c + '"/>';
    }
    var achsen = '';
    for (var a = -15; a <= 5; a += 5) achsen += '<text x="' + px(a) + '" y="' + (H - 12) + '" font-size="11" text-anchor="middle" fill="#334155">' + a + ' °C</text>';
    for (var r = 20; r <= 100; r += 20) achsen += '<text x="' + (L - 4) + '" y="' + (py(r) + 4) + '" font-size="11" text-anchor="end" fill="#334155">' + r + '%</text>';
    var punkt = '<circle cx="' + px(Math.max(-15, Math.min(6, T))) + '" cy="' + py(Math.max(10, Math.min(100, RH))) + '" r="8" fill="' + f + '" stroke="#fff" stroke-width="3"/>';
    $('b-grafik').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;border-radius:10px;background:#fff;" role="img" aria-label="Beschneiungs-Diagramm">' + flaechen + achsen + punkt +
      '<text x="' + (W / 2) + '" y="' + (H - 0) + '" font-size="11" text-anchor="middle" fill="#64748b">Lufttemperatur → · ↑ relative Luftfeuchte</text></svg>';
    $('b-out').innerHTML = '<div style="font-size:1.8rem;font-weight:800;color:' + f + ';">Feuchtkugel ' + z(Tw, 1) + ' °C</div><div style="font-weight:700;color:' + f + ';">' + st + '</div>';
  }
  on(['b-t', 'b-rh'], beschneiung);
  beschneiung();

  /* ---------- 2. Carving-Kräfte ---------- */
  function carving() {
    if (!$('c-v')) return;
    var kmh = v('c-v'), r = v('c-r'); $('c-v-w').textContent = z(kmh) + ' km/h'; $('c-r-w').textContent = z(r) + ' m';
    var ms = kmh / 3.6, a = ms * ms / r, g = 9.81, G = Math.sqrt(1 + Math.pow(a / g, 2)), lage = Math.atan(a / g) * 180 / Math.PI;
    var deg = Math.min(80, lage), rad = deg * Math.PI / 180;
    // Skifahrer-Figur: Fuß bei (110,190), Körper geneigt um deg
    var fx = 110, fy = 190, len = 120, kx = fx - Math.sin(rad) * len, ky = fy - Math.cos(rad) * len;
    var hx = fx - Math.sin(rad) * len * 0.55, hy = fy - Math.cos(rad) * len * 0.55;
    var svg = '<svg viewBox="0 0 420 220" style="width:100%;height:auto;display:block;background:linear-gradient(#e0f2fe,#f8fafc);border-radius:10px;" role="img" aria-label="Kurvenlage">' +
      '<path d="M10,200 Q210,150 410,200" fill="none" stroke="#93c5fd" stroke-width="3" stroke-dasharray="6 6"/>' +
      '<line x1="30" y1="200" x2="400" y2="200" stroke="#94a3b8" stroke-width="2"/>' +
      '<line x1="' + fx + '" y1="' + fy + '" x2="' + fx + '" y2="' + (fy - len) + '" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="4 4"/>' +
      '<path d="M' + fx + ',' + (fy - 50) + ' A50,50 0 0 0 ' + (fx - Math.sin(rad) * 50) + ',' + (fy - Math.cos(rad) * 50) + '" fill="none" stroke="#f59e0b" stroke-width="3"/>' +
      '<text x="' + (fx + 8) + '" y="' + (fy - 56) + '" font-size="14" font-weight="700" fill="#b45309">' + z(lage) + '°</text>' +
      '<line x1="' + (fx - 40) + '" y1="' + (fy + 4) + '" x2="' + (fx + 40) + '" y2="' + (fy + 4) + '" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/>' +
      '<line x1="' + fx + '" y1="' + fy + '" x2="' + hx + '" y2="' + hy + '" stroke="#1d4ed8" stroke-width="9" stroke-linecap="round"/>' +
      '<line x1="' + hx + '" y1="' + hy + '" x2="' + kx + '" y2="' + ky + '" stroke="#dc2626" stroke-width="12" stroke-linecap="round"/>' +
      '<circle cx="' + (kx - Math.sin(rad) * 14) + '" cy="' + (ky - Math.cos(rad) * 14) + '" r="11" fill="#fbbf24"/>' +
      '<g font-size="12" fill="#0f172a"><text x="205" y="40" font-weight="700">Querbeschleunigung: ' + z(a, 1) + ' m/s²</text>' +
      '<text x="205" y="64">Belastung: <tspan font-weight="700">' + z(G, 2) + ' g</tspan></text>' +
      '<text x="205" y="88">Kurvenlage: ' + z(lage) + '° aus dem Lot</text>' +
      '<text x="205" y="112">Beine tragen das ' + z(G, 1) + '-Fache</text><text x="205" y="130">des Körpergewichts</text></g></svg>';
    $('c-grafik').innerHTML = svg;
  }
  on(['c-v', 'c-r'], carving); carving();

  /* ---------- 3. Schneeschuh-Druck ---------- */
  function schuh() {
    if (!$('s-kg')) return;
    var kg = v('s-kg'); $('s-kg-w').textContent = z(kg) + ' kg';
    var F = kg * 9.81, typen = [['🥾 Winterschuh', 0.03, '#dc2626'], ['❄️ Schneeschuh', 0.10, '#16a34a'], ['🎿 Tourenski', 0.16, '#2563eb']];
    var maxp = F / 0.03 / 1000;
    var html = '<svg viewBox="0 0 420 200" style="width:100%;height:auto;display:block;border-radius:10px;background:#f8fafc;" role="img" aria-label="Druck auf den Schnee">' +
      '<rect x="0" y="70" width="420" height="130" fill="#e0f2fe"/><rect x="0" y="70" width="420" height="6" fill="#fff"/>';
    typen.forEach(function (t, i) {
      var p = F / t[1] / 1000, tief = 8 + p / maxp * 100, x = 30 + i * 135;
      html += '<rect x="' + x + '" y="70" width="90" height="' + tief + '" fill="#bae6fd" stroke="#7dd3fc"/>' +
        '<rect x="' + (x + 5) + '" y="' + (62 + tief) + '" width="80" height="10" rx="3" fill="' + t[2] + '"/>' +
        '<text x="' + (x + 45) + '" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">' + t[0] + '</text>' +
        '<text x="' + (x + 45) + '" y="44" text-anchor="middle" font-size="13" fill="' + t[2] + '" font-weight="700">' + z(p, 1) + ' kPa</text>' +
        '<text x="' + (x + 45) + '" y="60" text-anchor="middle" font-size="11" fill="#475569">' + z(t[1] * 10000) + ' cm²</text>';
    });
    html += '</svg>';
    $('s-grafik').innerHTML = html;
    $('s-out').innerHTML = 'Ein Schneeschuh verteilt dein Gewicht auf etwa die <strong>' + z(0.10 / 0.03, 1) + '-fache</strong> Fläche – der Druck auf den Schnee sinkt entsprechend. Tourenski schaffen etwa das ' + z(0.16 / 0.03, 1) + '-Fache.';
  }
  on(['s-kg'], schuh); schuh();

  /* ---------- Rodel-Physik ---------- */
  function rodel() {
    if (!$('rp-gef')) return;
    var gef = v('rp-gef'), mu = +$('rp-mu').value, kg = v('rp-kg'), g = 9.81, rho = 1.2, cwA = 0.4;
    w('rp-gef', z(gef) + ' %'); w('rp-kg', z(kg) + ' kg');
    var a = Math.atan(gef / 100), antrieb = Math.sin(a) - mu * Math.cos(a);
    var out = $('rp-out');
    if (antrieb <= 0) { out.innerHTML = '<div style="font-size:1.4rem;font-weight:800;color:#b45309;">Der Rodel bleibt stehen</div><p style="margin:4px 0 0;">Bei ' + z(gef) + ' % Gefälle bremst die Reibung stärker, als die Schwerkraft zieht – anschieben nötig.</p>'; $('rp-grafik').innerHTML = ''; return; }
    var vEnd = Math.sqrt(2 * kg * g * antrieb / (rho * cwA)) * 3.6;
    // Geschwindigkeit nach Strecke (ohne Bremsen) numerisch
    var s = 0, vv = 0, dt = 0.05, pkt = [[0, 0]];
    while (s < 400) { var acc = g * antrieb - 0.5 * rho * cwA * vv * vv / kg; vv += acc * dt; s += vv * dt; if (pkt.length < 400 && Math.round(s) % 5 === 0) pkt.push([s, vv * 3.6]); }
    var vmax = Math.max(vEnd, 10), path = pkt.map(function (p, i) { return (i ? 'L' : 'M') + (30 + p[0] / 400 * 370).toFixed(1) + ',' + (170 - p[1] / vmax * 140).toFixed(1); }).join(' ');
    $('rp-grafik').innerHTML = '<svg viewBox="0 0 420 200" style="width:100%;height:auto;display:block;background:#f8fafc;border-radius:10px;" role="img" aria-label="Geschwindigkeit über die Strecke">' +
      '<line x1="30" y1="170" x2="400" y2="170" stroke="#94a3b8"/><line x1="30" y1="20" x2="30" y2="170" stroke="#94a3b8"/>' +
      '<line x1="30" x2="400" y1="' + (170 - vEnd / vmax * 140) + '" y2="' + (170 - vEnd / vmax * 140) + '" stroke="#dc2626" stroke-dasharray="5 4"/>' +
      '<text x="398" y="' + (164 - vEnd / vmax * 140) + '" text-anchor="end" font-size="11" fill="#dc2626">Endgeschwindigkeit ' + z(vEnd) + ' km/h</text>' +
      '<path d="' + path + '" fill="none" stroke="#2563eb" stroke-width="3"/>' +
      '<text x="215" y="192" text-anchor="middle" font-size="11" fill="#334155">Strecke ohne Bremsen: 0 – 400 m</text><text x="34" y="16" font-size="11" fill="#334155">km/h</text></svg>';
    var s50 = pkt.filter(function (p) { return p[1] >= 50; })[0];
    out.innerHTML = '<div style="font-size:1.6rem;font-weight:800;color:' + (vEnd > 50 ? '#dc2626' : '#0f172a') + ';">bis ' + z(vEnd) + ' km/h</div>' +
      '<p style="margin:4px 0 0;">' + (s50 ? 'Ohne Bremsen wären schon nach rund <strong>' + z(Math.round(s50[0] / 10) * 10) + ' m</strong> 50 km/h erreicht. ' : '') + 'Deshalb in Kurven und auf Eis früh mit den Füßen bremsen.</p>';
  }
  on(['rp-gef', 'rp-mu', 'rp-kg'], rodel);
  if ($('rp-bahn') && window.RODELBAHNEN) {
    $('rp-bahn').innerHTML = '<option value="">– Bahn aus dem Vergleich wählen –</option>' + window.RODELBAHNEN.map(function (b, i) { return '<option value="' + i + '">' + b.name + ' (Ø ' + z(b.hm / b.km / 10) + ' %)</option>'; }).join('');
    $('rp-bahn').addEventListener('change', function () { var b = window.RODELBAHNEN[this.value]; if (b) { $('rp-gef').value = Math.round(b.hm / b.km / 10); rodel(); } });
  }
  rodel();

  /* ---------- Schneemann-Statik ---------- */
  function schneemann() {
    if (!$('sm-d')) return;
    var d = v('sm-d'), rho = +$('sm-art').value; w('sm-d', z(d) + ' cm');
    var r = [d / 2, d / 2 * 0.72, d / 2 * 0.5], vol = r.map(function (x) { return 4 / 3 * Math.PI * Math.pow(x / 100, 3); }), kg = vol.map(function (x) { return x * rho; });
    var ges = kg[0] + kg[1] + kg[2], hoehe = (r[0] + r[1] + r[2]) * 2 * 0.92;
    var sc = 150 / (hoehe), cx = 120, y0 = 190, svg = '';
    var ys = [y0 - r[0] * sc, y0 - (2 * r[0] + r[1]) * sc * 0.96, y0 - (2 * r[0] + 2 * r[1] + r[2]) * sc * 0.93];
    r.forEach(function (x, i) { svg += '<circle cx="' + cx + '" cy="' + ys[i] + '" r="' + x * sc + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>'; });
    var ky = ys[2];
    svg += '<circle cx="' + (cx - r[2] * sc * .35) + '" cy="' + (ky - r[2] * sc * .2) + '" r="3" fill="#0f172a"/><circle cx="' + (cx + r[2] * sc * .35) + '" cy="' + (ky - r[2] * sc * .2) + '" r="3" fill="#0f172a"/>' +
      '<polygon points="' + cx + ',' + ky + ' ' + (cx + r[2] * sc * .9) + ',' + (ky + 4) + ' ' + cx + ',' + (ky + 8) + '" fill="#f97316"/>';
    svg += kg.map(function (k, i) { return '<text x="' + (cx + r[0] * sc + 18) + '" y="' + (ys[i] + 4) + '" font-size="13" font-weight="700" fill="#0f172a">' + z(k) + ' kg</text>'; }).join('');
    $('sm-grafik').innerHTML = '<svg viewBox="0 0 330 200" style="width:100%;max-width:360px;height:auto;display:block;margin:0 auto;" role="img" aria-label="Schneemann">' + svg + '<line x1="40" x2="290" y1="' + y0 + '" y2="' + y0 + '" stroke="#cbd5e1" stroke-width="3"/></svg>';
    $('sm-out').innerHTML = 'Gesamt rund <strong>' + z(ges) + ' kg</strong>, etwa ' + z(hoehe) + ' cm hoch. Den Kopf (' + z(kg[2]) + ' kg) ' + (kg[2] > 25 ? 'nur zu zweit heben!' : 'schafft ein Erwachsener allein.') + ' Die unterste Kugel trägt ' + z(kg[1] + kg[2]) + ' kg.';
  }
  on(['sm-d', 'sm-art'], schneemann); schneemann();

})();
