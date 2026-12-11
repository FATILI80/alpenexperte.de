/* Winter-Werkzeuge Paket 3: Hangneigung, Schneedecke, Spuren-Bestimmer, Sternenhimmel über dem Panorama. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }

  /* ---------- Hangneigung (Schaubild, kein Entscheidungs-Werkzeug) ---------- */
  function hang() {
    if (!$('hn-w')) return;
    var g = +$('hn-w').value, rad = g * Math.PI / 180;
    var st = g < 30 ? ['unter 30°', '#16a34a', 'Weniger steil. Schneebrettlawinen sind hier seltener – aber Hänge darüber können bis hierher abgehen.'] :
      g < 35 ? ['steil (30–35°)', '#ea580c', 'Ab etwa 30° ist besondere Vorsicht nötig – hier passieren die meisten Lawinenunfälle.'] :
      g < 40 ? ['sehr steil (35–40°)', '#dc2626', 'Je steiler, desto leichter löst sich ein Schneebrett.'] : ['extrem steil (über 40°)', '#7f1d1d', 'Extremes Gelände.'];
    var L = 300, x0 = 60, y0 = 210, x1 = x0 + L * Math.cos(rad), y1 = y0 - L * Math.sin(rad);
    var m = [(x0 + x1) / 2, (y0 + y1) / 2], nx = -Math.sin(rad), ny = -Math.cos(rad);
    var person = '<g transform="translate(' + (m[0] + nx * 4) + ',' + (m[1] + ny * 4) + ') rotate(' + (-g) + ')"><line x1="-16" y1="0" x2="16" y2="0" stroke="#0f172a" stroke-width="4"/></g>' +
      '<line x1="' + m[0] + '" y1="' + m[1] + '" x2="' + m[0] + '" y2="' + (m[1] - 36) + '" stroke="#1d4ed8" stroke-width="8" stroke-linecap="round"/><circle cx="' + m[0] + '" cy="' + (m[1] - 46) + '" r="9" fill="#fbbf24"/>';
    var bogen = '<path d="M' + (x0 + 70) + ',' + y0 + ' A70,70 0 0 0 ' + (x0 + 70 * Math.cos(rad)) + ',' + (y0 - 70 * Math.sin(rad)) + '" fill="none" stroke="' + st[1] + '" stroke-width="3"/>' +
      '<text x="' + (x0 + 80) + '" y="' + (y0 - 12) + '" font-size="16" font-weight="800" fill="' + st[1] + '">' + g + '°</text>';
    $('hn-grafik').innerHTML = '<svg viewBox="0 0 420 230" style="width:100%;height:auto;display:block;background:linear-gradient(#e0f2fe,#fff);border-radius:10px;" role="img" aria-label="Hangneigung ' + g + ' Grad">' +
      '<polygon points="' + x0 + ',' + y0 + ' ' + x1 + ',' + y1 + ' ' + x1 + ',' + y0 + '" fill="#f1f5f9" stroke="#94a3b8"/><line x1="' + x0 + '" y1="' + y0 + '" x2="' + x1 + '" y2="' + y1 + '" stroke="' + st[1] + '" stroke-width="5"/>' +
      '<line x1="20" x2="410" y1="' + y0 + '" y2="' + y0 + '" stroke="#64748b"/>' + bogen + person + '</svg>';
    $('hn-out').innerHTML = '<div style="font-size:1.25rem;font-weight:800;color:' + st[1] + ';">' + st[0] + '</div><p style="margin:4px 0 0;">' + st[2] + ' Zum Vergleich: ' + g + '° sind ' + z(Math.tan(rad) * 100) + ' % Gefälle.</p>';
  }
  if ($('hn-w')) { $('hn-w').addEventListener('input', hang); hang(); }

  /* ---------- Schneedecke zum Durchklicken ---------- */
  var SCHICHTEN = [
    ['Neuschnee', '#ffffff', 30, 'Frisch gefallener, lockerer Schnee. Problem sind große Neuschneemengen in kurzer Zeit: Sie verbinden sich noch schlecht mit der Unterlage.'],
    ['Triebschnee', '#e0f2fe', 26, 'Vom Wind verfrachteter, gebundener Schnee – oft hinter Graten und in Rinnen. Frischer Triebschnee ist besonders leicht auslösbar; meist während der Verfrachtung und 1–3 Tage danach. Umgehen.'],
    ['Oberflächenreif', '#fde68a', 8, 'Dünne, federartige Kristalle, die in klaren Nächten wachsen. Eingeschneit bilden sie eine sehr schwache Schicht, auf der ein Schneebrett abgleiten kann.'],
    ['Harschdeckel', '#cbd5e1', 10, 'Gefrorene Kruste nach Tauwetter oder Regen. Darauf haftet neuer Schnee oft schlecht.'],
    ['Altschnee', '#bfdbfe', 40, 'Ältere, gesetzte Schneedecke. Schwache Schichten tief darin sind schwer zu erkennen und halten sich lange.'],
    ['Schwimmschnee', '#93c5fd', 18, 'Grobe, kantige Körner am Boden, die bei großer Kälte und dünner Schneedecke entstehen – wie Zucker, kaum Halt.'],
    ['Boden', '#78716c', 14, 'Auf glattem Untergrund (Gras, Fels) kann die ganze Schneedecke als Gleitschneelawine abgleiten. Gleitschneerisse meiden – das Problem kann Tage bis Monate bestehen.']
  ];
  function decke(akt) {
    if (!$('sd-grafik')) return;
    var y = 10, svg = '';
    SCHICHTEN.forEach(function (s, i) {
      var h = s[2] * 1.6, a = i === akt;
      svg += '<g class="sd-s" data-i="' + i + '" style="cursor:pointer;"><rect x="20" y="' + y + '" width="230" height="' + h + '" fill="' + s[1] + '" stroke="' + (a ? '#dc2626' : '#94a3b8') + '" stroke-width="' + (a ? 4 : 1) + '"/>' +
        '<text x="262" y="' + (y + h / 2 + 4) + '" font-size="12" font-weight="' + (a ? 800 : 500) + '" fill="#0f172a">' + s[0] + '</text></g>';
      y += h;
    });
    $('sd-grafik').innerHTML = '<svg viewBox="0 0 420 ' + (y + 10) + '" style="width:100%;height:auto;display:block;" role="img" aria-label="Schneedecke im Querschnitt">' + svg + '</svg>';
    $('sd-out').innerHTML = '<strong>' + SCHICHTEN[akt][0] + ':</strong> ' + SCHICHTEN[akt][3];
    [].forEach.call($('sd-grafik').querySelectorAll('.sd-s'), function (g) { g.addEventListener('click', function () { decke(+g.dataset.i); }); });
  }
  decke(1);

  /* ---------- Spuren-Bestimmer ---------- */
  function pfote(r, krallen) {
    var s = '<ellipse cx="0" cy="8" rx="' + r * .5 + '" ry="' + r * .42 + '" fill="#334155"/>';
    [[-.55, -.35], [-.2, -.7], [.2, -.7], [.55, -.35]].forEach(function (p) { s += '<ellipse cx="' + p[0] * r + '" cy="' + p[1] * r + '" rx="' + r * .2 + '" ry="' + r * .26 + '" fill="#334155"/>' + (krallen ? '<circle cx="' + p[0] * r * 1.1 + '" cy="' + (p[1] * r - r * .38) + '" r="2" fill="#334155"/>' : ''); });
    return s;
  }
  function huf(r) { return '<path d="M-2,' + (-r) + ' Q-' + r * .6 + ',0 -' + r * .3 + ',' + r * .6 + ' L-2,' + r * .5 + ' Z" fill="#334155"/><path d="M2,' + (-r) + ' Q' + r * .6 + ',0 ' + r * .3 + ',' + r * .6 + ' L2,' + r * .5 + ' Z" fill="#334155"/>'; }
  var TIERE = [
    { n: 'Rotfuchs', typ: 'pfote', cm: [4, 6], kr: true, bild: 'schnuert', t: 'Ovaler Abdruck, Krallen sichtbar. Im Trab tritt der Fuchs mit den Hinter- in die Vorderpfoten – die Spur läuft wie auf einer Schnur („schnüren“).' },
    { n: 'Hund', typ: 'pfote', cm: [4, 10], kr: true, bild: 'zickzack', t: 'Größe je nach Rasse sehr verschieden, Ballen breiter als beim Fuchs. Spur meist kreuz und quer, nicht in einer Linie.' },
    { n: 'Hauskatze', typ: 'pfote', cm: [2.5, 3.5], kr: false, bild: 'schnuert', t: 'Rund, etwa 3 cm, meist keine Krallenabdrücke (Katzen ziehen sie ein).' },
    { n: 'Steinmarder', typ: 'pfote', cm: [3, 4], kr: true, bild: 'paar', t: 'Etwa 3,5 cm, fünf Zehen; im Sprung liegen die Abdrücke paarweise schräg nebeneinander („Paarsprung“).' },
    { n: 'Feldhase', typ: 'pfote', cm: [4, 6], kr: false, bild: 'hase', t: 'Typisches Y: Die langen Hinterläufe landen beim Hoppeln vor den beiden hintereinander liegenden Vorderläufen.' },
    { n: 'Eichhörnchen', typ: 'pfote', cm: [2, 4.5], kr: true, bild: 'vierer', t: 'Viererspur: die Hinterpfoten nebeneinander vor den Vorderpfoten; endet oft an einem Baum.' },
    { n: 'Reh', typ: 'huf', cm: [4, 5], kr: false, bild: 'huf', t: 'Zwei schmale, spitz zulaufende Schalen, etwa 4–5 cm lang und 3 cm breit. Häufigste Huftierspur.' },
    { n: 'Rothirsch', typ: 'huf', cm: [6, 10], kr: false, bild: 'huf', t: 'Wie beim Reh, aber deutlich größer und runder. Am Spitzingsee etwa im Umfeld des Wintergatters.' }
  ];
  function spurbild(art, dick) {
    var s = '', i;
    if (art === 'schnuert') for (i = 0; i < 6; i++) s += '<circle cx="' + (20 + i * 55) + '" cy="30" r="' + dick + '" fill="#475569"/>';
    if (art === 'zickzack') for (i = 0; i < 6; i++) s += '<circle cx="' + (20 + i * 50) + '" cy="' + (i % 2 ? 18 : 42) + '" r="' + dick + '" fill="#475569"/>';
    if (art === 'paar') for (i = 0; i < 4; i++) s += '<circle cx="' + (30 + i * 80) + '" cy="24" r="' + dick + '" fill="#475569"/><circle cx="' + (42 + i * 80) + '" cy="38" r="' + dick + '" fill="#475569"/>';
    if (art === 'hase') for (i = 0; i < 3; i++) { var x = 20 + i * 110; s += '<circle cx="' + x + '" cy="30" r="' + dick + '" fill="#475569"/><circle cx="' + (x + 16) + '" cy="30" r="' + dick + '" fill="#475569"/><ellipse cx="' + (x + 44) + '" cy="16" rx="' + (dick * 1.8) + '" ry="' + dick + '" fill="#475569"/><ellipse cx="' + (x + 44) + '" cy="44" rx="' + (dick * 1.8) + '" ry="' + dick + '" fill="#475569"/>'; }
    if (art === 'vierer') for (i = 0; i < 3; i++) { var x2 = 20 + i * 110; s += '<circle cx="' + x2 + '" cy="26" r="' + dick + '" fill="#475569"/><circle cx="' + x2 + '" cy="34" r="' + dick + '" fill="#475569"/><circle cx="' + (x2 + 26) + '" cy="18" r="' + (dick * 1.2) + '" fill="#475569"/><circle cx="' + (x2 + 26) + '" cy="42" r="' + (dick * 1.2) + '" fill="#475569"/>'; }
    if (art === 'huf') for (i = 0; i < 6; i++) s += '<g transform="translate(' + (20 + i * 55) + ',' + (i % 2 ? 22 : 38) + ') rotate(90)">' + huf(dick * 1.3) + '</g>';
    return '<svg viewBox="0 0 340 60" style="width:100%;height:46px;display:block;background:#f8fafc;border-radius:8px;">' + s + '</svg>';
  }
  function spuren() {
    if (!$('sp-liste')) return;
    var cm = +$('sp-cm').value, typ = $('sp-typ').value, kr = $('sp-kr').value;
    $('sp-cm-w').textContent = cm ? 'ca. ' + z(cm, 1) + ' cm' : 'egal';
    var l = TIERE.filter(function (t) { return (!typ || t.typ === typ) && (!cm || (cm >= t.cm[0] - .5 && cm <= t.cm[1] + .5)) && (!kr || (kr === 'ja') === t.kr || t.typ === 'huf'); });
    $('sp-liste').innerHTML = l.length ? l.map(function (t) {
      var r = 10 + t.cm[1] * 1.6;
      return '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:10px;display:grid;grid-template-columns:70px 1fr;gap:10px;align-items:start;">' +
        '<svg viewBox="-35 -35 70 70" style="width:70px;height:70px;background:#f1f5f9;border-radius:10px;">' + (t.typ === 'huf' ? huf(r * .9) : pfote(r, t.kr)) + '</svg>' +
        '<div><div style="font-weight:800;color:#0f172a;">' + t.n + ' <span style="font-weight:400;color:#64748b;font-size:.82rem;">' + z(t.cm[0], 1) + '–' + z(t.cm[1], 1) + ' cm</span></div><div style="font-size:.86rem;margin:2px 0 6px;">' + t.t + '</div>' + spurbild(t.bild, t.typ === 'huf' ? 4 : 4.5) + '</div></div>';
    }).join('') : '<p>Kein Treffer – Filter lockern.</p>';
  }
  ['sp-cm', 'sp-typ', 'sp-kr'].forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', spuren); e.addEventListener('change', spuren); } });
  spuren();

  /* ---------- Sternenhimmel über dem Panorama ---------- */
  var STERNE = [['Sirius', 6.752, -16.72, -1.46], ['Capella', 5.278, 46.0, .08], ['Wega', 18.616, 38.78, .03], ['Arktur', 14.261, 19.18, -.05], ['Rigel', 5.242, -8.2, .13], ['Beteigeuze', 5.919, 7.41, .5],
    ['Aldebaran', 4.599, 16.51, .87], ['Prokyon', 7.655, 5.22, .34], ['Pollux', 7.755, 28.03, 1.14], ['Deneb', 20.69, 45.28, 1.25], ['Altair', 19.846, 8.87, .76], ['Regulus', 10.139, 11.97, 1.35], ['Spica', 13.42, -11.16, .97], ['Polarstern', 2.53, 89.26, 1.98]];
  function himmel() {
    if (!$('hp-grafik') || typeof Astronomy === 'undefined') return;
    var std = +$('hp-std').value, d = new Date(); d.setMinutes(0, 0, 0); d.setHours(d.getHours() + std);
    $('hp-std-w').textContent = d.toLocaleString('de-DE', { weekday: 'short', hour: '2-digit', minute: '2-digit' }) + ' Uhr';
    var obs = new Astronomy.Observer(47.6701, 11.854, 1375), W = 420, H = 210;
    function px(az, alt) { var a = ((az - 90) % 360 + 360) % 360; return [10 + a / 360 * (W - 20), H - 40 - alt / 90 * (H - 60)]; } // links Osten, Mitte Süden
    var sonne = Astronomy.Horizon(d, obs, Astronomy.Equator(Astronomy.Body.Sun, d, obs, true, true).ra, Astronomy.Equator(Astronomy.Body.Sun, d, obs, true, true).dec, 'normal').altitude;
    var hell = sonne > -6 ? (sonne > 0 ? '#7dd3fc' : '#1e3a8a') : sonne > -12 ? '#172554' : '#020617';
    var svg = '<rect width="' + W + '" height="' + H + '" fill="' + hell + '"/>', namen = [];
    STERNE.forEach(function (s) {
      var h = Astronomy.Horizon(d, obs, s[1], s[2], 'normal'); if (h.altitude < 2) return;
      var p = px(h.azimuth, h.altitude), r = Math.max(1.2, 3.4 - s[3]);
      svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + r + '" fill="#fff"><title>' + s[0] + '</title></circle>';
      if (s[3] < 1) svg += '<text x="' + (p[0] + 5) + '" y="' + (p[1] - 4) + '" font-size="9" fill="#cbd5e1">' + s[0] + '</text>';
    });
    [['Mond', Astronomy.Body.Moon, '#fde68a', 7], ['Venus', Astronomy.Body.Venus, '#fef9c3', 4], ['Mars', Astronomy.Body.Mars, '#fca5a5', 3.5], ['Jupiter', Astronomy.Body.Jupiter, '#fde68a', 4], ['Saturn', Astronomy.Body.Saturn, '#fcd34d', 3.5]].forEach(function (k) {
      var e = Astronomy.Equator(k[1], d, obs, true, true), h = Astronomy.Horizon(d, obs, e.ra, e.dec, 'normal'); if (h.altitude < 1) return;
      var p = px(h.azimuth, h.altitude); svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + k[3] + '" fill="' + k[2] + '"/><text x="' + (p[0] + 7) + '" y="' + (p[1] + 4) + '" font-size="11" font-weight="700" fill="' + k[2] + '">' + k[0] + '</text>'; namen.push(k[0]);
    });
    // stilisierte Bergsilhouette (nicht maßstäblich)
    var berg = 'M0,' + H + ' L0,' + (H - 48);
    for (var x = 0; x <= W; x += 12) berg += ' L' + x + ',' + (H - 44 - 18 * Math.abs(Math.sin(x / 37)) - 10 * Math.abs(Math.sin(x / 13 + 1)));
    berg += ' L' + W + ',' + H + ' Z';
    svg += '<path d="' + berg + '" fill="#0b1120"/>' + [['O', 90], ['SO', 135], ['S', 180], ['SW', 225], ['W', 270], ['NW', 315], ['N', 0], ['NO', 45]].map(function (r) { var p = px(r[1], 0); return '<text x="' + p[0] + '" y="' + (H - 8) + '" text-anchor="middle" font-size="10" fill="#94a3b8">' + r[0] + '</text>'; }).join('');
    $('hp-grafik').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;border-radius:12px;" role="img" aria-label="Himmel über der Oberen Firstalm">' + svg + '</svg>';
    $('hp-out').textContent = sonne > -6 ? 'Zu dieser Zeit ist es noch zu hell für Sterne – Regler auf den Abend schieben.' : (namen.length ? 'Gut zu sehen: ' + namen.join(', ') + ' und die hellsten Sterne.' : 'Die hellsten Sterne über dem Horizont.');
  }
  if ($('hp-std')) { $('hp-std').addEventListener('input', himmel); if (typeof Astronomy === 'undefined') window.addEventListener('load', himmel); else himmel(); }
})();
