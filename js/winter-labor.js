/* Winter-Labor: Beschneiung (Feuchtkugel), Carving-Kräfte, Schneeschuh-Druck, Schneekristall, Rodelbahnen-Vergleich, Schneewinter-Archiv. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function v(id) { var x = parseFloat(String($(id).value).replace(',', '.')); return isNaN(x) ? 0 : x; }
  function on(ids, f) { ids.forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', f); e.addEventListener('change', f); } }); }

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
})();
