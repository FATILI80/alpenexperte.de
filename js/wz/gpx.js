/* Eigene GPX-Aufzeichnung neben eine unserer Touren legen. Die Datei bleibt auf dem Gerät. */
WZ.gpx = function (el) {
  el.innerHTML = '<label style="display:block;font-weight:700;margin-bottom:4px;" for="gx-f">Deine GPX-Datei</label><input type="file" id="gx-f" accept=".gpx,application/gpx+xml" style="max-width:100%;">' +
    '<label style="display:block;font-weight:700;margin:10px 0 4px;" for="gx-t">Vergleichen mit</label><select id="gx-t" style="width:100%;padding:8px;border:1px solid #94a3b8;border-radius:8px;font-size:1rem;"><option value="">– Tour wählen –</option></select><div id="gx-o" style="margin-top:10px;"></div>' +
    WZ.quelle('Die Datei wird nur in deinem Browser gelesen – nichts wird hochgeladen. Höhenmeter mit 5-m-Schwelle gegen GPS-Zittern; Werte können von deiner Uhr abweichen.');
  var q = function (s) { return el.querySelector(s); }, mein = null, ihre = null, T = [];
  function dist(a, b) { var R = 6371000, p1 = a[1] * Math.PI / 180, p2 = b[1] * Math.PI / 180, dl = (b[0] - a[0]) * Math.PI / 180; return 2 * R * Math.asin(Math.sqrt(Math.pow(Math.sin((p2 - p1) / 2), 2) + Math.cos(p1) * Math.cos(p2) * Math.pow(Math.sin(dl / 2), 2))); }
  function werte(P) { var km = 0, auf = 0, ab = 0, ref = null, prof = []; P.forEach(function (p, i) { if (i) km += dist(P[i - 1], p); if (p[2] != null) { if (ref == null) ref = p[2]; else if (p[2] - ref >= 5) { auf += p[2] - ref; ref = p[2]; } else if (ref - p[2] >= 5) { ab += ref - p[2]; ref = p[2]; } prof.push([km / 1000, p[2]]); } }); return { km: km / 1000, auf: auf, ab: ab, prof: prof }; }
  function zeig() {
    if (!mein && !ihre) return;
    var L = [mein && ['Deine Aufzeichnung', mein, '#dc2626'], ihre && [ihre.name, ihre.w, '#2563eb']].filter(Boolean), all = [].concat.apply([], L.map(function (x) { return x[1].prof; }));
    var html = '<div style="display:grid;gap:6px;">' + L.map(function (x) { return '<div><span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:' + x[2] + ';vertical-align:middle;"></span> <strong>' + x[0] + '</strong>: ' + WZ.z(x[1].km, 1) + ' km · ↑ ' + WZ.z(x[1].auf) + ' Hm · ↓ ' + WZ.z(x[1].ab) + ' Hm</div>'; }).join('') + '</div>';
    if (all.length > 1) {
      var W = 420, H = 180, P = 34, mk = Math.max.apply(null, all.map(function (p) { return p[0]; })), lo = Math.min.apply(null, all.map(function (p) { return p[1]; })), hi = Math.max.apply(null, all.map(function (p) { return p[1]; }));
      var x = function (k) { return P + k / mk * (W - P - 8); }, y = function (h) { return H - 20 - (h - lo) / Math.max(1, hi - lo) * (H - 32); };
      html += '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;margin-top:8px;background:#fff;border-radius:10px;" role="img" aria-label="Höhenprofile">' + L.map(function (l) { var pr = l[1].prof, st = Math.max(1, Math.floor(pr.length / 600)); return '<path d="' + pr.filter(function (_, i) { return i % st === 0; }).map(function (p, i) { return (i ? 'L' : 'M') + x(p[0]).toFixed(1) + ',' + y(p[1]).toFixed(1); }).join('') + '" fill="none" stroke="' + l[2] + '" stroke-width="2"/>'; }).join('') +
        '<text x="2" y="' + (y(hi) + 4) + '" font-size="10" fill="#64748b">' + WZ.z(hi) + ' m</text><text x="2" y="' + (y(lo) + 4) + '" font-size="10" fill="#64748b">' + WZ.z(lo) + ' m</text><text x="' + (W - 8) + '" y="' + (H - 4) + '" font-size="10" text-anchor="end" fill="#64748b">' + WZ.z(mk, 1) + ' km</text></svg>';
    }
    q('#gx-o').innerHTML = html;
  }
  WZ.json('/js/wz/touren.json?v=36').then(function (t) { T = t; q('#gx-t').innerHTML += t.map(function (x, i) { return '<option value="' + i + '">' + x[0] + '</option>'; }).join(''); });
  q('#gx-t').addEventListener('change', function () { var t = T[this.value]; if (!t) { ihre = null; zeig(); return; } WZ.json(t[1]).then(function (g) { var f = g.features ? g.features[0] : g, c = f.geometry.coordinates; ihre = { name: t[0], w: werte(c.map(function (p) { return [p[0], p[1], p[2] != null ? p[2] : null]; })) }; zeig(); }); });
  q('#gx-f').addEventListener('change', function () {
    var f = this.files && this.files[0]; if (!f) return;
    var r = new FileReader(); r.onload = function () {
      var d = new DOMParser().parseFromString(r.result, 'application/xml'), pts = [].slice.call(d.getElementsByTagName('trkpt')); if (!pts.length) pts = [].slice.call(d.getElementsByTagName('rtept'));
      if (!pts.length) { q('#gx-o').innerHTML = '<p style="color:#b91c1c;">In der Datei wurden keine Wegpunkte gefunden.</p>'; return; }
      mein = werte(pts.map(function (p) { var e = p.getElementsByTagName('ele')[0]; return [+p.getAttribute('lon'), +p.getAttribute('lat'), e ? +e.textContent : null]; })); zeig();
    }; r.readAsText(f);
  });
};
