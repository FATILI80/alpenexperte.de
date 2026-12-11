/* Winter-Labor: Beschneiung (Feuchtkugel), Carving-Kräfte, Schneeschuh-Druck, Schneekristall, Rodelbahnen-Vergleich, Schneewinter-Archiv. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function v(id) { var x = parseFloat(String($(id).value).replace(',', '.')); return isNaN(x) ? 0 : x; }
  function on(ids, f) { ids.forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', f); e.addEventListener('change', f); } }); }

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
  if ($('b-jetzt')) $('b-jetzt').addEventListener('click', function () {
    var b = this; b.textContent = 'lädt …';
    fetch('https://api.open-meteo.com/v1/forecast?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m,relative_humidity_2m&timezone=Europe%2FBerlin')
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
        $('b-t').value = Math.round(d.current.temperature_2m); $('b-rh').value = Math.round(d.current.relative_humidity_2m);
        b.textContent = '✓ Werte von der Firstalm'; beschneiung();
      }).catch(function () { b.textContent = 'Wetter nicht erreichbar'; });
  });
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

  /* ---------- 4. Schneekristall-Former (Nakaya-/Libbrecht-Diagramm) ---------- */
  function hexPts(r, rot) { var p = []; for (var i = 0; i < 6; i++) { var a = Math.PI / 3 * i + (rot || 0); p.push((r * Math.cos(a)).toFixed(1) + ',' + (r * Math.sin(a)).toFixed(1)); } return p.join(' '); }
  function arme(f) { var s = ''; for (var i = 0; i < 6; i++) s += '<g transform="rotate(' + (i * 60) + ')">' + f + '</g>'; return s; }
  function kristall(T, S) {
    var typ, text, bild;
    if (T > -4) {
      if (S < 1) { typ = 'Dünnes Plättchen'; bild = '<polygon points="' + hexPts(60) + '" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/>'; }
      else { typ = S < 2 ? 'Sternplättchen' : 'Kleiner Stern'; bild = arme('<rect x="0" y="-9" width="72" height="18" rx="4" fill="url(#eis)" stroke="#e0f2fe"/>') + '<polygon points="' + hexPts(22) + '" fill="url(#eis)"/>'; }
      text = 'Um −2 °C wachsen dünne Plättchen und kleine Sterne.';
    } else if (T > -10) {
      if (S < 1) { typ = 'Säulchen'; bild = '<rect x="-24" y="-60" width="48" height="120" rx="3" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/><polygon points="-24,-60 0,-70 24,-60 0,-50" fill="#f0f9ff"/>'; }
      else if (S < 2) { typ = 'Hohlsäule'; bild = '<rect x="-24" y="-60" width="48" height="120" rx="3" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/><path d="M-12,-56 L0,-20 L12,-56 M-12,56 L0,20 L12,56" stroke="#e0f2fe" stroke-width="3" fill="none"/>'; }
      else { typ = 'Nadel'; bild = '<rect x="-6" y="-80" width="12" height="160" rx="5" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/><rect x="10" y="-60" width="6" height="90" rx="3" fill="url(#eis)" transform="rotate(8)"/>'; }
      text = 'Um −5 °C wachsen Säulen und – bei viel Feuchte – lange, dünne Nadeln.';
    } else if (T > -22) {
      var nahe15 = Math.abs(T + 15) < 3;
      if (S < 1) { typ = 'Sechseck-Plättchen'; bild = '<polygon points="' + hexPts(62) + '" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/>'; }
      else if (S < 2 || !nahe15) { typ = 'Sektorplättchen'; bild = '<polygon points="' + hexPts(66) + '" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/>' + arme('<line x1="0" y1="0" x2="66" y2="0" stroke="#e0f2fe" stroke-width="3"/><line x1="40" y1="0" x2="52" y2="-10" stroke="#e0f2fe" stroke-width="2"/><line x1="40" y1="0" x2="52" y2="10" stroke="#e0f2fe" stroke-width="2"/>'); }
      else {
        typ = 'Sterndendrit – der klassische Schneestern';
        var ast = '<rect x="0" y="-4" width="88" height="8" rx="3" fill="url(#eis)"/>';
        for (var k = 1; k <= 5; k++) { var x = 14 + k * 13, l = 26 - k * 3.6; ast += '<rect x="' + x + '" y="-2.5" width="' + l + '" height="5" rx="2" fill="url(#eis)" transform="rotate(-60 ' + x + ' 0)"/><rect x="' + x + '" y="-2.5" width="' + l + '" height="5" rx="2" fill="url(#eis)" transform="rotate(60 ' + x + ' 0)"/>'; }
        bild = arme(ast) + '<polygon points="' + hexPts(14) + '" fill="url(#eis)"/>';
      }
      text = 'Um −15 °C wachsen wieder Plättchen – bei hoher Feuchte die großen, verzweigten Sterne, aus denen leichter Pulverschnee besteht.';
    } else {
      typ = 'Plättchen und Säulen gemischt'; text = 'Unter etwa −22 °C wachsen Plättchen und Säulen gemischt, oft verwachsen; unter −30 °C vor allem Säulen.';
      bild = '<g transform="translate(-30,0)"><rect x="-18" y="-50" width="36" height="100" rx="3" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/></g><g transform="translate(35,-10)"><polygon points="' + hexPts(36) + '" fill="url(#eis)" stroke="#e0f2fe" stroke-width="2"/></g>';
    }
    return { typ: typ, text: text, bild: bild };
  }
  function kristallZeigen() {
    if (!$('x-t')) return;
    var T = v('x-t'), S = v('x-s'); $('x-t-w').textContent = z(T) + ' °C'; $('x-s-w').textContent = ['wenig', 'mittel', 'viel'][Math.round(S)] + ' Feuchte';
    var k = kristall(T, S);
    $('x-grafik').innerHTML = '<svg viewBox="-110 -110 220 220" style="width:100%;max-width:320px;height:auto;display:block;margin:0 auto;background:radial-gradient(#1e3a8a,#0f172a);border-radius:50%;" role="img" aria-label="' + k.typ + '">' +
      '<defs><linearGradient id="eis" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#bae6fd"/><stop offset="1" stop-color="#7dd3fc"/></linearGradient></defs>' +
      '<g class="x-wachsen">' + k.bild + '</g></svg>';
    $('x-out').innerHTML = '<div style="font-size:1.3rem;font-weight:800;color:#1e3a8a;">' + k.typ + '</div><p style="margin:4px 0 0;">' + k.text + '</p>';
  }
  on(['x-t', 'x-s'], kristallZeigen); kristallZeigen();

  /* ---------- 5. Rodelbahnen-Vergleich ---------- */
  function rodel() {
    var D = window.RODELBAHNEN, box = $('r-liste'); if (!D || !box) return;
    var licht = $('r-licht').checked, lift = $('r-lift').checked, maxAuf = v('r-auf'), sort = $('r-sort').value;
    $('r-auf-w').textContent = maxAuf >= 140 ? 'egal' : 'max. ' + z(maxAuf) + ' min';
    var l = D.filter(function (b) { return (!licht || b.licht) && (!lift || b.lift) && (maxAuf >= 140 || b.auf <= maxAuf || b.lift); });
    l.sort(function (a, b) { return sort === 'gef' ? b.hm / b.km - a.hm / a.km : sort === 'auf' ? a.auf - b.auf : b[sort] - a[sort]; });
    var maxKm = Math.max.apply(null, D.map(function (b) { return b.km; }));
    box.innerHTML = l.length ? l.map(function (b) {
      var gef = b.hm / (b.km * 1000) * 100, eigen = b.name === 'Obere Firstalm';
      return '<div style="display:grid;grid-template-columns:minmax(120px,1.1fr) 2fr;gap:8px;align-items:center;padding:6px 0;border-bottom:1px solid #e2e8f0;' + (eigen ? 'background:#fef9c3;border-radius:8px;padding:6px;' : '') + '">' +
        '<div style="font-size:.88rem;font-weight:700;color:#0f172a;">' + (eigen ? '⭐ ' : '') + b.name + '<div style="font-weight:400;font-size:.76rem;color:#475569;">' + (b.licht ? '💡 ' : '') + (b.lift ? '🚡 ' : '') + (b.huette ? '🏠 ' : '') + (b.auf ? '⬆️ ' + b.auf + ' min' : 'nur Lift') + '</div></div>' +
        '<div><div style="height:16px;border-radius:8px;background:linear-gradient(90deg,#38bdf8,#1d4ed8);width:' + (b.km / maxKm * 100) + '%;min-width:28px;"></div>' +
        '<div style="font-size:.78rem;color:#334155;margin-top:2px;">' + z(b.km, 1) + ' km · ' + z(b.hm) + ' Hm · Ø ' + z(gef, 0) + ' % Gefälle</div></div></div>';
    }).join('') : '<p>Keine Bahn passt zu diesen Filtern.</p>';
    $('r-stand').textContent = l.length + ' von ' + D.length + ' Bahnen';
  }
  on(['r-licht', 'r-lift', 'r-auf', 'r-sort'], rodel); rodel();

  /* ---------- 6. Schneewinter-Archiv (Open-Meteo Historical, ERA5) ---------- */
  if ($('w-laden')) $('w-laden').addEventListener('click', function () {
    var b = this; b.disabled = true; b.textContent = 'lädt Archiv …';
    var bis = new Date(Date.now() - 6 * 864e5), bisS = bis.toISOString().slice(0, 10);
    fetch('https://archive-api.open-meteo.com/v1/archive?latitude=47.6701&longitude=11.854&elevation=1375&start_date=2010-11-01&end_date=' + bisS + '&daily=snowfall_sum,temperature_2m_mean&timezone=Europe%2FBerlin')
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
        var W = {}, d = j.daily;
        d.time.forEach(function (t, i) {
          var y = +t.slice(0, 4), m = +t.slice(5, 7); if (m > 4 && m < 11) return;
          var key = m >= 11 ? y : y - 1; W[key] = W[key] || { s: 0, t: 0, n: 0, tage: 0 };
          W[key].s += d.snowfall_sum[i] || 0; if (m === 12 || m <= 2) { W[key].t += d.temperature_2m_mean[i] || 0; W[key].n++; }
          if ((d.snowfall_sum[i] || 0) >= 1) W[key].tage++;
        });
        var keys = Object.keys(W).map(Number).sort(), max = Math.max.apply(null, keys.map(function (k) { return W[k].s; }));
        var mittel = keys.slice(0, -1).reduce(function (a, k) { return a + W[k].s; }, 0) / Math.max(1, keys.length - 1);
        var bw = 400 / keys.length, svg = '';
        keys.forEach(function (k, i) {
          var w = W[k], h = w.s / max * 170, x = 10 + i * bw, tm = w.n ? w.t / w.n : null, laufend = i === keys.length - 1;
          var farbe = tm == null ? '#94a3b8' : tm < -3 ? '#1d4ed8' : tm < -1.5 ? '#3b82f6' : tm < 0 ? '#60a5fa' : '#f59e0b';
          svg += '<rect x="' + (x + bw * .12) + '" y="' + (200 - h) + '" width="' + (bw * .76) + '" height="' + h + '" rx="3" fill="' + farbe + '"' + (laufend ? ' opacity=".55"' : '') + '><title>Winter ' + k + '/' + String(k + 1).slice(2) + ': ' + z(w.s) + ' cm Neuschnee, ' + w.tage + ' Schneetage' + (tm != null ? ', Ø Dez–Feb ' + z(tm, 1) + ' °C' : '') + '</title></rect>' +
            '<text x="' + (x + bw / 2) + '" y="' + (196 - h) + '" text-anchor="middle" font-size="9" fill="#0f172a">' + z(w.s / 100, 1) + '</text>' +
            '<text x="' + (x + bw / 2) + '" y="214" text-anchor="middle" font-size="9" fill="#334155" transform="rotate(-45 ' + (x + bw / 2) + ' 214)">' + String(k).slice(2) + '/' + String(k + 1).slice(2) + '</text>';
        });
        var my = 200 - mittel / max * 170;
        svg += '<line x1="10" x2="410" y1="' + my + '" y2="' + my + '" stroke="#0f172a" stroke-dasharray="5 4"/><text x="408" y="' + (my - 4) + '" text-anchor="end" font-size="10" fill="#0f172a">Mittel ' + z(mittel / 100, 1) + ' m</text>';
        $('w-grafik').innerHTML = '<svg viewBox="0 0 420 235" style="width:100%;height:auto;display:block;background:#f8fafc;border-radius:10px;" role="img" aria-label="Neuschnee je Winter">' + svg + '</svg>' +
          '<p style="font-size:.85rem;margin:6px 0 0;">Balken: Neuschnee-Summe November bis April in Metern (Modell-Reanalyse ERA5 für die Obere Firstalm). Farbe: mittlere Temperatur Dezember–Februar – <span style="color:#1d4ed8;font-weight:700;">dunkelblau kalt</span>, <span style="color:#f59e0b;font-weight:700;">orange über 0 °C</span>. Der helle letzte Balken ist der laufende Winter bis ' + bis.toLocaleDateString('de-DE') + '.</p>';
        b.textContent = '✓ geladen';
      }).catch(function () { b.disabled = false; b.textContent = 'Archiv nicht erreichbar – nochmal versuchen'; });
  });
})();
