/* Kleine Werkzeuge für Klettern (Gewitter-Check), Layering (Temperatur/Windchill) und Packlisten (Speichern/Drucken). */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return n.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  // Gewitter-Check
  var gc = $('gc-laden');
  if (gc && !gc.dataset.ok) {
    gc.dataset.ok = 1;
    gc.addEventListener('click', function () {
      var p = $('gc-ort').value.split('|'), out = $('gc-out'); out.textContent = 'lädt …';
      fetch('https://api.open-meteo.com/v1/forecast?latitude=' + p[0] + '&longitude=' + p[1] + '&elevation=' + p[2] + '&hourly=weather_code,cape,precipitation&forecast_days=2&timezone=Europe%2FBerlin')
        .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
          var h = d.hourly, tage = {};
          h.time.forEach(function (t, i) {
            var tag = t.slice(0, 10), std = +t.slice(11, 13); if (std < 6 || std > 22) return;
            var g = tage[tag] || (tage[tag] = { gew: [], capeMax: 0 });
            if (h.weather_code[i] >= 95) g.gew.push(std);
            g.capeMax = Math.max(g.capeMax, h.cape[i] || 0);
          });
          out.innerHTML = Object.keys(tage).map(function (tag, n) {
            var g = tage[tag], txt, farbe;
            if (g.gew.length) { txt = '⛈️ Gewitter laut Modell ab etwa ' + g.gew[0] + ' Uhr. Vorher vom Grat und aus der Wand sein.'; farbe = '#991b1b'; }
            else if (g.capeMax >= 800) { txt = '⚠️ Keine Gewitterstunde im Modell, aber labile Luft (CAPE bis ' + z(g.capeMax) + ' J/kg). Himmel beobachten.'; farbe = '#b45309'; }
            else { txt = '✅ Kein Gewitter im Modell (CAPE bis ' + z(g.capeMax) + ' J/kg).'; farbe = '#166534'; }
            var dt = new Date(tag + 'T12:00');
            return '<div style="border-left:5px solid ' + farbe + ';background:#fff;border-radius:8px;padding:8px 10px;margin:6px 0;"><strong>' + (n ? 'Morgen, ' + dt.getDate() + '.' + (dt.getMonth() + 1) + '.' : 'Heute') + ':</strong> ' + txt + '</div>';
          }).join('');
        }).catch(function () { out.innerHTML = 'Konnte nicht geladen werden. <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>'; });
    });
  }
  // Temperatur- und Windchill-Rechner
  if ($('tr-out') && !$('tr-out').dataset.ok) {
    $('tr-out').dataset.ok = 1;
    var rechne = function () {
      var t = +$('tr-t').value, h0 = +$('tr-h0').value, h1 = +$('tr-h1').value, v = +$('tr-v').value;
      var to = t - 0.65 * (h1 - h0) / 100, txt = 'Oben ca. <strong>' + z(to, 1) + ' °C</strong> (' + (h1 >= h0 ? z(h1 - h0) + ' m höher' : z(h0 - h1) + ' m tiefer') + ')';
      if (to <= 10 && v >= 5) { var w = 13.12 + 0.6215 * to - 11.37 * Math.pow(v, 0.16) + 0.3965 * to * Math.pow(v, 0.16); txt += ' · mit ' + z(v) + ' km/h Wind gefühlt ca. <strong>' + z(w, 1) + ' °C</strong>'; }
      else if (to > 10) txt += ' · Windchill gilt erst unter 10 °C';
      $('tr-out').innerHTML = txt + '. Welche Schicht dazugehört, steht weiter unten auf dieser Seite.';
    };
    ['tr-t', 'tr-h0', 'tr-h1', 'tr-v'].forEach(function (i) { $(i).addEventListener('input', rechne); }); rechne();
  }
  // Packlisten: Häkchen speichern
  var pr = $('pk-reset');
  if (pr && !pr.dataset.ok) {
    pr.dataset.ok = 1;
    var boxen = Array.prototype.slice.call(document.querySelectorAll('main input[type="checkbox"]')), KEY = 'ae-packlisten-v1', st = {};
    try { st = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { st = {}; }
    function stand() { var n = boxen.filter(function (b) { return b.checked; }).length; $('pk-stand').textContent = n + ' von ' + boxen.length + ' abgehakt'; }
    boxen.forEach(function (b, i) {
      if (st[i]) b.checked = true;
      b.addEventListener('change', function () { st[i] = b.checked; try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) { } stand(); });
    });
    pr.addEventListener('click', function () { boxen.forEach(function (b) { b.checked = false; }); st = {}; try { localStorage.removeItem(KEY); } catch (e) { } stand(); });
    $('pk-drucken').addEventListener('click', function () { window.print(); });
    stand();
  }
})();
