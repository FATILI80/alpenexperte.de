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
      fetch('/api/wetter?latitude=' + p[0] + '&longitude=' + p[1] + '&elevation=' + p[2] + '&hourly=weather_code,cape,precipitation&forecast_days=2&timezone=Europe%2FBerlin')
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
          }).join('') + '<div style="font-size:.8rem;color:#6b7280;margin-top:4px;">Wetterdaten: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (ICON, CC BY 4.0), eigene Auswertung</div>';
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

  // Naturkalender: was gerade passt (liest die Tabelle „Naturkalender“ der Seite)
  var nj = $('nj-out');
  if (nj && !nj.dataset.ok) {
    nj.dataset.ok = 1;
    var MON = ['januar', 'februar', 'märz', 'april', 'mai', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'dezember'];
    var h2 = Array.prototype.slice.call(document.querySelectorAll('h2')).filter(function (h) { return /Naturkalender/.test(h.textContent); })[0];
    var tab = null, el = h2;
    while (el && !tab) { el = el.nextElementSibling; if (el) tab = el.tagName === 'TABLE' ? el : el.querySelector && el.querySelector('table'); }
    var jetzt = new Date().getMonth(), treffer = [];
    if (tab) Array.prototype.slice.call(tab.querySelectorAll('tbody tr, tr')).forEach(function (tr) {
      var td = tr.querySelectorAll('td'); if (td.length < 2) return;
      var txt = td[0].textContent.toLowerCase(), m = [];
      MON.forEach(function (n, i) { var p = txt.indexOf(n); if (p >= 0) m.push([p, i]); });
      if (m.length < 1) return; m.sort(function (a, b) { return a[0] - b[0]; });
      var a = m[0][1], b = m[m.length - 1][1], drin = a <= b ? (jetzt >= a && jetzt <= b) : (jetzt >= a || jetzt <= b);
      if (drin) { treffer.push('<li><strong>' + td[1].textContent.trim() + '</strong> (' + td[0].textContent.trim() + ')</li>'); tr.style.background = '#ecfdf5'; }
    });
    if (h2 && !h2.id) h2.id = 'naturkalender';
    nj.innerHTML = treffer.length ? '<ul style="margin:0;padding-left:20px;">' + treffer.join('') + '</ul><p style="margin:6px 0 0;"><a href="#' + (h2 ? h2.id : '') + '">Zum ganzen Naturkalender →</a></p>' : 'Für diesen Monat steht im Naturkalender nichts Besonderes. <a href="#' + (h2 ? h2.id : '') + '">Zum Kalender →</a>';
  }

  // Bergwetter-Check: Inversion und Gipfelwind
  var bw = $('bw-laden');
  if (bw && !bw.dataset.ok) {
    bw.dataset.ok = 1;
    bw.addEventListener('click', function () {
      var O = [['Schliersee', 47.736, 11.86, 784], ['Obere Firstalm', 47.6701, 11.854, 1375], ['Rotwand', 47.6497, 11.9283, 1884]], out = $('bw-out');
      out.textContent = 'lädt …';
      Promise.all(O.map(function (o) {
        return fetch('/api/wetter?latitude=' + o[1] + '&longitude=' + o[2] + '&elevation=' + o[3] + '&hourly=temperature_2m,cloud_cover_low,wind_gusts_10m&forecast_hours=24&timezone=Europe%2FBerlin').then(function (r) { if (!r.ok) throw 0; return r.json(); });
      })).then(function (R) {
        var h = R[0].hourly, inv = [], neb = [];
        h.time.forEach(function (t, i) {
          var tal = R[0].hourly.temperature_2m[i], alm = R[1].hourly.temperature_2m[i];
          if (alm > tal + 0.5) inv.push(+t.slice(11, 13));
          if ((R[0].hourly.cloud_cover_low[i] || 0) >= 80 && (R[1].hourly.cloud_cover_low[i] || 0) <= 30) neb.push(+t.slice(11, 13));
        });
        var g = Math.max.apply(null, R[2].hourly.wind_gusts_10m.map(function (x) { return x || 0; }));
        var jetzt = O.map(function (o, k) { return o[0] + ' ' + z(R[k].hourly.temperature_2m[0], 1) + ' °C'; }).join(' · ');
        var txt = '<div>Jetzt: ' + jetzt + '</div>';
        txt += inv.length ? '<div>🌡️ Inversion laut Modell: oben wärmer als im Tal um ' + inv.slice(0, 6).map(function (x) { return x + ' Uhr'; }).join(', ') + (inv.length > 6 ? ' …' : '') + '</div>' : '<div>Keine Inversion im Modell: Es wird nach oben kälter.</div>';
        txt += neb.length ? '<div>☁️ Tiefer Nebel im Tal, auf der Alm frei: um ' + neb.slice(0, 6).map(function (x) { return x + ' Uhr'; }).join(', ') + '</div>' : '';
        txt += '<div>💨 Böen an der Rotwand in den nächsten 24 h bis ' + z(g) + ' km/h' + (g >= 60 ? ' – am Grat ungemütlich bis gefährlich' : '') + '.</div>';
        out.innerHTML = txt + '<div style="font-size:.8rem;color:#6b7280;margin-top:4px;">Wetterdaten: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (ICON, CC BY 4.0), eigene Auswertung</div>';
      }).catch(function () { out.textContent = 'Konnte nicht geladen werden.'; });
    });
  }
})();
