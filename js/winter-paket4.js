/* Winter-Werkzeuge Paket 4: Foto-Licht, Winter-Bingo, Winterabend-Planer, Countdown, Notfallkarte drucken. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function uhr(d) { return d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' }); }
  function heuteIso() { var t = new Date(); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); }

  /* ---------- Foto-Licht: goldene und blaue Stunde ---------- */
  function foto() {
    if (!$('fl-datum') || typeof Astronomy === 'undefined') return;
    var obs = new Astronomy.Observer(47.6701, 11.854, 1375), d = new Date(($('fl-datum').value || heuteIso()) + 'T00:00:00');
    function alt(richt, grad, ab) { var r = Astronomy.SearchAltitude(Astronomy.Body.Sun, obs, richt, ab || d, 1, grad); return r ? r.date : null; }
    var mB0 = alt(+1, -8), mB1 = alt(+1, -4), mG1 = alt(+1, 6), aG0 = alt(-1, 6, new Date(+d + 12 * 36e5)), aB0 = alt(-1, -4, new Date(+d + 12 * 36e5)), aB1 = alt(-1, -8, new Date(+d + 12 * 36e5));
    if (!mB0 || !aB1) { $('fl-out').textContent = ''; return; }
    function x(t) { return 10 + (t - d) / 864e5 * 400; }
    var svg = '<svg viewBox="0 0 420 90" style="width:100%;height:auto;display:block;" role="img" aria-label="Licht am Tag">' +
      '<defs><linearGradient id="flT" x1="0" x2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset=".5" stop-color="#7dd3fc"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient></defs>' +
      '<rect x="10" y="20" width="400" height="30" rx="8" fill="#0f172a"/><rect x="' + x(mB1) + '" y="20" width="' + (x(aB0) - x(mB1)) + '" height="30" fill="#bae6fd"/>' +
      [[mB0, mB1, '#3b82f6'], [mB1, mG1, '#f59e0b'], [aG0, aB0, '#f59e0b'], [aB0, aB1, '#3b82f6']].map(function (b) { return '<rect x="' + x(b[0]) + '" y="20" width="' + Math.max(2, x(b[1]) - x(b[0])) + '" height="30" fill="' + b[2] + '"/>'; }).join('') +
      [0, 6, 12, 18, 24].map(function (s) { return '<text x="' + (10 + s / 24 * 400) + '" y="66" text-anchor="middle" font-size="10" fill="#475569">' + s + ' Uhr</text>'; }).join('') +
      '<text x="10" y="84" font-size="10" fill="#3b82f6">■ blaue Stunde</text><text x="110" y="84" font-size="10" fill="#d97706">■ goldene Stunde</text></svg>';
    $('fl-grafik').innerHTML = svg;
    $('fl-out').innerHTML = '🌅 Morgens: blaue Stunde <strong>' + uhr(mB0) + '–' + uhr(mB1) + '</strong>, goldenes Licht bis <strong>' + uhr(mG1) + '</strong><br>🌇 Abends: goldenes Licht ab <strong>' + uhr(aG0) + '</strong>, blaue Stunde <strong>' + uhr(aB0) + '–' + uhr(aB1) + ' Uhr</strong>' +
      '<p style="font-size:.85rem;margin:6px 0 0;">Freier Horizont angenommen – hinter Bergen verschwindet die Sonne früher. Schnee-Tipp: Die Kamera macht Schnee gern grau; Belichtung um +1 bis +2 Stufen korrigieren und auf die hellste Stelle achten.</p>';
  }
  if ($('fl-datum')) { $('fl-datum').value = heuteIso(); $('fl-datum').addEventListener('change', foto); if (typeof Astronomy === 'undefined') window.addEventListener('load', foto); else foto(); }

  /* ---------- Winter-Bingo ---------- */
  var FELDER = ['Spur vom Fuchs', 'Eiszapfen', 'Schneeengel gemacht', 'Rodel bergab', 'Vogel am Futterplatz', 'Schneekristall auf dem Ärmel', 'Atemwolke', 'Gipfelkreuz im Schnee', 'Hasenspur (Y-Form)', 'Pistenraupe', 'Schneeball geworfen', 'Raureif am Zweig', 'Sonnenuntergang', 'Erster Stern am Himmel', 'Kaiserschmarrn', 'Schneemann', 'Spur eines Rehs', 'Eichhörnchen', 'Langläufer', 'Skitourengeher', 'Schneeschuh-Spur', 'Bergdohle', 'Lift oder Bahn', 'Tannenzapfen', 'Heiße Schokolade'];
  var BKEY = 'ae-winter-bingo';
  function lade() { try { return JSON.parse(localStorage.getItem(BKEY) || 'null'); } catch (e) { return null; } }
  function sichere(o) { try { localStorage.setItem(BKEY, JSON.stringify(o)); } catch (e) { } }
  function neu() { var a = FELDER.slice().sort(function () { return Math.random() - .5; }).slice(0, 16); var o = { f: a, an: {} }; sichere(o); return o; }
  function bingo(o) {
    if (!$('bg-feld')) return;
    o = o || lade() || neu();
    var an = o.an, reihen = [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15], [0, 4, 8, 12], [1, 5, 9, 13], [2, 6, 10, 14], [3, 7, 11, 15], [0, 5, 10, 15], [3, 6, 9, 12]];
    var bing = reihen.some(function (r) { return r.every(function (i) { return an[i]; }); });
    $('bg-feld').innerHTML = o.f.map(function (t, i) {
      return '<button type="button" data-i="' + i + '" style="aspect-ratio:1;border-radius:12px;border:2px solid ' + (an[i] ? '#15803d' : '#cbd5e1') + ';background:' + (an[i] ? '#dcfce7' : '#fff') + ';font-size:.72rem;line-height:1.15;font-weight:700;color:#0f172a;padding:3px;cursor:pointer;overflow-wrap:anywhere;hyphens:auto;min-width:0;">' + (an[i] ? '✅<br>' : '') + t + '</button>';
    }).join('');
    $('bg-stand').innerHTML = bing ? '🎉 <strong>BINGO!</strong> Eine Reihe ist voll.' : Object.keys(an).filter(function (k) { return an[k]; }).length + ' von 16 gefunden';
    [].forEach.call($('bg-feld').querySelectorAll('button'), function (b) { b.addEventListener('click', function () { o.an[b.dataset.i] = !o.an[b.dataset.i]; sichere(o); bingo(o); }); });
  }
  if ($('bg-feld')) {
    $('bg-neu').addEventListener('click', function () { bingo(neu()); });
    $('bg-druck').addEventListener('click', function () { document.body.classList.add('nur-bingo'); window.print(); setTimeout(function () { document.body.classList.remove('nur-bingo'); }, 500); });
    bingo();
  }

  /* ---------- Winterabend an der Oberen Firstalm planen ---------- */
  function abend() {
    if (!$('wa-an')) return;
    var p = $('wa-an').value.split(':'), pers = +$('wa-pers').value || 1, leih = +$('wa-leih').value || 0;
    var t = new Date(); t.setHours(+p[0], +p[1], 0, 0);
    function plus(d, m) { return new Date(+d + m * 6e4); }
    var oben = plus(t, 45), essen = plus(oben, 90), kueche = new Date(t); kueche.setHours(21, 0, 0, 0); var licht = new Date(t); licht.setHours(22, 30, 0, 0);
    var warn = [];
    if (oben > kueche) warn.push('Ankunft oben nach 21 Uhr – die Küche hat dann schon zu.');
    else if (plus(oben, 30) > kueche) warn.push('Knapp: Die Küche schließt um 21 Uhr – vorher bestellen.');
    if (essen > licht) warn.push('Die Bahn ist nur bis 22:30 Uhr beleuchtet – Stirnlampe mitnehmen oder früher los.');
    var kosten = 8 + leih * 7;
    function x(d) { var a = new Date(t); a.setHours(16, 0, 0, 0); return 10 + (d - a) / (8 * 36e5) * 400; }
    var svg = '<svg viewBox="0 0 420 80" style="width:100%;height:auto;display:block;" role="img" aria-label="Ablauf des Abends">' +
      '<rect x="10" y="22" width="400" height="26" rx="6" fill="#e2e8f0"/>' +
      [[t, oben, '#0ea5e9', 'Aufstieg'], [oben, essen, '#f59e0b', 'Essen'], [essen, plus(essen, 15), '#16a34a', 'Rodeln']].map(function (b) { return '<rect x="' + x(b[0]) + '" y="22" width="' + Math.max(3, x(b[1]) - x(b[0])) + '" height="26" fill="' + b[2] + '"/><text x="' + ((x(b[0]) + x(b[1])) / 2) + '" y="16" text-anchor="middle" font-size="10" fill="#0f172a">' + b[3] + '</text>'; }).join('') +
      '<line x1="' + x(kueche) + '" x2="' + x(kueche) + '" y1="18" y2="54" stroke="#b91c1c" stroke-dasharray="3 3"/><text x="' + x(kueche) + '" y="66" text-anchor="middle" font-size="9" fill="#b91c1c">Küche zu 21:00</text>' +
      '<line x1="' + x(licht) + '" x2="' + x(licht) + '" y1="18" y2="54" stroke="#7c3aed" stroke-dasharray="3 3"/><text x="' + x(licht) + '" y="76" text-anchor="middle" font-size="9" fill="#7c3aed">Licht aus 22:30</text>' +
      [16, 18, 20, 22, 24].map(function (s) { return '<text x="' + (10 + (s - 16) / 8 * 400) + '" y="60" text-anchor="middle" font-size="9" fill="#475569">' + (s % 24) + ' h</text>'; }).join('') + '</svg>';
    $('wa-grafik').innerHTML = svg;
    $('wa-out').innerHTML = '🥾 Start Spitzingsattel <strong>' + uhr(t) + '</strong> → oben ca. <strong>' + uhr(oben) + '</strong> → Abfahrt ca. <strong>' + uhr(essen) + ' Uhr</strong><br>💶 Parken 8 € pro Auto' + (leih ? ' + ' + leih + ' Leihschlitten à 7 €' : '') + ' = <strong>' + kosten + ' €</strong> (ohne Essen)' +
      (warn.length ? '<p style="margin:6px 0 0;color:#b91c1c;">⚠️ ' + warn.join(' ') + '</p>' : '<p style="margin:6px 0 0;color:#15803d;">✅ Passt – guten Appetit!</p>') +
      (pers >= 8 ? '<p style="margin:4px 0 0;">Ab einer größeren Gruppe bitte vorher reservieren (firstalm.de).</p>' : '');
  }
  ['wa-an', 'wa-pers', 'wa-leih'].forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', abend); e.addEventListener('change', abend); } }); abend();

  /* ---------- Countdown ---------- */
  var TERMINE = [['🌑', 'Längste Nacht (Wintersonnenwende)', '2026-12-21'], ['🦌', 'Start Rotwild-Schaufütterung', '2026-12-22'], ['🎄', 'Heiligabend', '2026-12-24'], ['🎆', 'Silvester', '2026-12-31'],
    ['☄️', 'Quadrantiden-Maximum (Nacht 3./4.1.)', '2027-01-03'], ['🎭', 'Faschingsdienstag', '2027-02-09'], ['🌷', 'Frühlingsanfang', '2027-03-20'], ['⛷️', 'Geplantes Saisonende Skigebiet', '2027-04-04'], ['🐦', 'Ende Betretungsverbot Wildschutzgebiete', '2027-07-14']];
  function countdown() {
    if (!$('cd-liste')) return;
    var h = new Date(); h.setHours(0, 0, 0, 0);
    $('cd-liste').innerHTML = TERMINE.map(function (t) {
      var d = new Date(t[2] + 'T00:00:00'), n = Math.round((d - h) / 864e5), vorbei = n < 0;
      return '<div style="display:flex;gap:10px;align-items:center;background:' + (n === 0 ? '#fef3c7' : '#fff') + ';border:1px solid #e2e8f0;border-radius:12px;padding:8px 12px;' + (vorbei ? 'opacity:.45;' : '') + '">' +
        '<span style="font-size:1.5rem;">' + t[0] + '</span><span style="flex:1;"><strong>' + t[1] + '</strong><br><span style="font-size:.8rem;color:#64748b;">' + d.toLocaleDateString('de-DE', { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }) + '</span></span>' +
        '<span style="font-size:1.3rem;font-weight:800;color:#1e3a8a;min-width:70px;text-align:right;">' + (vorbei ? 'vorbei' : n === 0 ? 'heute!' : n === 1 ? 'morgen' : 'in ' + n + ' T.') + '</span></div>';
    }).join('');
  }
  countdown();

  /* ---------- Notfallkarte drucken ---------- */
  if ($('nk-druck')) $('nk-druck').addEventListener('click', function () { document.body.classList.add('nur-notfall'); window.print(); setTimeout(function () { document.body.classList.remove('nur-notfall'); }, 500); });
})();
