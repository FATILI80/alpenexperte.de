// Datenblick auf /content/klima/region.html: Thema antippen, Kurve ansehen, Punkt antippen.
(function () {
  var F = document.getElementById('blick-feld'); if (!F) return; var nr = 0, akt, Z = [], NS = 'http://www.w3.org/2000/svg';
  var el = function (t, a, k) { var e = document.createElement(t); Object.keys(a || {}).forEach(function (n) { if (n === 'text') e.textContent = a[n]; else e.setAttribute(n, a[n]); }); (k || []).forEach(function (c) { e.appendChild(c); }); return e; };
  var sv = function (t, a, s) { var e = document.createElementNS(NS, t); Object.keys(a).forEach(function (n) { e.setAttribute(n, a[n]); }); if (s != null) e.textContent = s; return e; };
  var zahl = function (x, d) { return x.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−'); };
  var chips = el('div', { class: 'db-c', role: 'group', 'aria-label': 'Thema wählen' }), gw = el('select', { 'aria-label': 'Auswahl' }), h = el('h2', { style: 'margin:18px 0 4px' }), satz = el('p', { style: 'margin:0 0 10px;line-height:1.5' }), bild = el('div', {}), wert = el('p', { class: 'kd-w', role: 'status', 'aria-live': 'polite' });
  function zeit(s) { if (/^\d{4}-/.test(s)) { var p = s.slice(0, 10).split('-'); return +p[2] + '.' + +p[1] + '.' + (s.length > 10 ? ', ' + s.slice(11, 13) + ' Uhr' : p[0]); } return s; }
  function malen() {
    bild.textContent = ''; var L = Z.filter(function (z) { return !akt.gruppe || z[akt.gruppe] === gw.value; }), W = [], n = L.length; akt.werte.forEach(function (k) { L.forEach(function (z) { if (z[k.s] !== '' && isFinite(z[k.s])) W.push(+z[k.s]); }); });
    if (!W.length) { wert.textContent = 'Gerade keine Werte.'; return; }
    var lo = Math.min.apply(0, W), hi = Math.max.apply(0, W); if (akt.null0) lo = Math.min(0, lo); var sp = hi - lo || 1, st = [1, 2, 5, 10, 20, 50, 100].filter(function (s) { return sp / s <= 5; })[0] || 200; lo = Math.floor(lo / st) * st; hi = Math.ceil(hi / st) * st;
    var x = function (i) { return 40 + (n < 2 ? 150 : i * 308 / (n - 1)); }, y = function (v) { return 196 - (v - lo) / (hi - lo) * 176; }, s = sv('svg', { viewBox: '0 0 360 222', role: 'img', 'aria-label': akt.titel });
    for (var v = lo; v <= hi + 1e-9; v += st) { s.appendChild(sv('line', { x1: 40, x2: 352, y1: y(v), y2: y(v), stroke: v === 0 ? '#8a9a90' : '#dfe6dd' })); s.appendChild(sv('text', { x: 34, y: y(v) + 4, 'text-anchor': 'end', 'font-size': 12, fill: '#46584c' }, zahl(v, 0))); }
    [0, Math.floor((n - 1) / 2), n - 1].forEach(function (i, j) { s.appendChild(sv('text', { x: x(i), y: 215, 'text-anchor': ['start', 'middle', 'end'][j], 'font-size': 12, fill: '#46584c' }, zeit(L[i][akt.zeit]).replace(/, \d+ Uhr/, ''))); });
    akt.werte.forEach(function (k) {
      if (akt.art === 'linie') { var d = '', neu = true; L.forEach(function (z, i) { if (z[k.s] === '' || !isFinite(z[k.s])) { neu = true; return; } d += (neu ? 'M' : 'L') + x(i).toFixed(1) + ' ' + y(+z[k.s]).toFixed(1); neu = false; }); s.appendChild(sv('path', { d: d, fill: 'none', stroke: k.f, 'stroke-width': 2 })); }
      else L.forEach(function (z, i) { if (z[k.s] !== '') s.appendChild(sv('circle', { cx: x(i), cy: y(+z[k.s]), r: 3.2, fill: k.f })); });
      if (akt.mittel && n >= 60) [[0, 30], [n - 30, n]].forEach(function (g) { var m = L.slice(g[0], g[1]).reduce(function (a, z) { return a + +z[k.s]; }, 0) / 30; s.appendChild(sv('line', { x1: x(g[0]), x2: x(g[1] - 1), y1: y(m), y2: y(m), stroke: '#b4532a', 'stroke-width': 2.5 })); });
    });
    var strich = sv('line', { y1: 16, y2: 196, x1: -9, x2: -9, stroke: '#17352a' }); s.appendChild(strich);
    var zeig = function (e) { var r = s.getBoundingClientRect(), i = Math.max(0, Math.min(n - 1, Math.round(((e.clientX - r.left) / r.width * 360 - 40) / 308 * (n - 1)))); strich.setAttribute('x1', x(i)); strich.setAttribute('x2', x(i)); wert.textContent = zeit(L[i][akt.zeit]) + ': ' + akt.werte.map(function (k) { return (k.n ? k.n + ' ' : '') + (L[i][k.s] === '' ? 'kein Wert' : zahl(+L[i][k.s], akt.stellen) + ' ' + akt.einheit); }).join(' · '); };
    s.addEventListener('click', zeig); s.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') zeig(e); });
    if (akt.werte.length > 1) bild.appendChild(el('p', { class: 'kd-l' }, akt.werte.map(function (k) { return el('span', {}, [el('i', { style: 'background:' + k.f }), document.createTextNode(k.n)]); })));
    else if (akt.mittel && n >= 60) bild.appendChild(el('p', { class: 'kd-l' }, [el('span', {}, [el('i', { style: 'background:#b4532a' }), document.createTextNode('Mittel der ersten und letzten 30 Werte')])]));
    bild.appendChild(s); wert.textContent = 'In die Grafik tippen zeigt den Wert.';
  }
  function laden(t, b) {
    akt = t; var n = ++nr; chips.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); h.textContent = t.titel; satz.textContent = t.satz; bild.textContent = ''; gw.style.display = 'none'; wert.textContent = 'Wird geladen …';
    if (t.svg) { bild.innerHTML = t.svg; wert.textContent = ''; return; } // fertige Zeichnung aus der eigenen Datei
    fetch(t.url).then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (x) {
      if (n !== nr) return; var A = x.replace(/^\uFEFF/, '').trim().split(/\r?\n/).map(function (z) { return z.split(','); }), K = A[0]; Z = A.slice(1).map(function (z) { var o = {}; K.forEach(function (k, i) { o[k] = z[i] == null ? '' : z[i]; }); return o; }); if (t.letzte) Z = Z.slice(-t.letzte);
      if (t.gruppe) { gw.textContent = ''; Z.map(function (z) { return z[t.gruppe]; }).filter(function (g, i, a) { return a.indexOf(g) === i; }).forEach(function (g) { gw.appendChild(el('option', { value: g, text: g })); }); if (t.start) gw.value = t.start; gw.style.display = ''; }
      malen();
    }).catch(function () { if (n === nr) wert.textContent = 'Gerade nicht erreichbar. Bitte später noch einmal versuchen.'; });
  }
  fetch('/data/klima-themen.json').then(function (r) { return r.json(); }).then(function (T) { F.textContent = ''; T.forEach(function (t) { var b = el('button', { type: 'button', text: t.kurz }); b.addEventListener('click', function () { laden(t, b); }); chips.appendChild(b); }); [chips, h, satz, gw, el('div', { class: 'kd' }, [bild, wert])].forEach(function (e) { F.appendChild(e); }); gw.addEventListener('change', malen); laden(T[0], chips.firstChild); }).catch(function () {});
})();
