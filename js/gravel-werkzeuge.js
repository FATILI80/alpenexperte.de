/* Tour-Finder und Fahrzeit-Rechner für gravel.html. Rechnet nur im Browser, keine Abrufe nach außen. */
(function () {
  var T = window.GRAVEL_TOUREN; if (!T) return;
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return n.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function dauer(min) { var h = Math.floor(min / 60), m = Math.round(min % 60); if (m === 60) { h++; m = 0; } return h + ' h ' + (m < 10 ? '0' : '') + m + ' min'; }
  function bereich(v, s) { if (!s) return true; var a = s.split('-'); return v >= +a[0] && v < +a[1]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var CFG = window.TOUREN_CFG || {}; var FARBE = CFG.farben || { 'Runde': '#2e7d32', 'Zieltour': '#0277bd', 'Grenzgänger': '#c2410c' };

  function finder() {
    var typ = $('gf-typ').value, km = $('gf-km').value, hm = $('gf-hm').value, ub = $('gf-ub') ? +$('gf-ub').value : 0, selbst = $('gf-selbst').checked, so = $('gf-sort').value;
    $('gf-ub-w').textContent = ub + ' %';
    var L = T.filter(function (t) { return (!typ || t.typ === typ) && bereich(t.km, km) && bereich(t.hm, hm) && (t.ub == null || t.ub >= ub) && (!selbst || t.selbst); });
    L.sort(function (a, b) { return so === 'ub' ? b.ub - a.ub : a[so] - b[so]; });
    $('gf-anzahl').textContent = L.length + ' von ' + T.length + ' Touren';
    $('gf-liste').innerHTML = L.length ? L.map(function (t) {
      return '<a href="' + t.url + '" style="display:block;text-decoration:none;background:#fff;border:1px solid #cbd5e1;border-left:5px solid ' + FARBE[t.typ] + ';border-radius:10px;padding:9px 11px;color:#1f2933;">'
        + '<div style="font-size:.74rem;color:#475569;font-weight:700;">' + t.id + ' · ' + t.typ + (t.ab && t.ab.indexOf(t.typ) !== 0 ? ' · ' + esc(t.ab) : '') + (t.selbst ? ' · ✅ selbst gefahren' : '') + '</div>'
        + '<div style="font-weight:700;color:#14532d;margin:2px 0 4px;font-size:.93rem;">' + esc(t.t) + '</div>'
        + '<div style="font-size:.84rem;">📏 ' + z(t.km, 1) + ' km · ⛰️ ' + z(t.hm) + ' Hm' + (t.ub != null ? ' · 🪨 ' + t.ub + ' % unbefestigt' : '') + '<br>⏱️ ' + dauer(t.min) + ' (Modell)' + (t.max ? ' · 🔝 ' + z(t.max) + ' m' : '') + '</div></a>';
    }).join('') : '<p style="color:#334155;">Keine Tour passt zu diesen Filtern.</p>';
  }
  ['gf-typ', 'gf-km', 'gf-hm', 'gf-ub', 'gf-sort', 'gf-selbst'].forEach(function (i) { $(i).addEventListener('input', finder); $(i).addEventListener('change', finder); });
  finder();

  // Fahrzeit-Rechner
  var sel = $('fz-tour');
  T.slice().sort(function (a, b) { return a.id.localeCompare(b.id, 'de', { numeric: true }); }).forEach(function (t) {
    var o = document.createElement('option'); o.value = t.id; o.textContent = t.id + ' – ' + t.t + ' (' + z(t.km, 1) + ' km)'; sel.appendChild(o);
  });
  var heute = bz(new Date()); $('fz-datum').value = heute.getFullYear() + '-' + String(heute.getMonth() + 1).padStart(2, '0') + '-' + String(heute.getDate()).padStart(2, '0');
  var STUFE = { '-3': 'deutlich gemütlicher', '-2': 'gemütlicher', '-1': 'etwas gemütlicher', '0': 'wie Modell', '1': 'etwas sportlicher', '2': 'sportlicher', '3': 'deutlich sportlicher' };
  function bz(d) { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' }).formatToParts(d).forEach(function (x) { p[x.type] = +x.value; }); return new Date(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); } // Ortszeit der Alm, auch wenn das Geraet in einer anderen Zeitzone laeuft
  function hhmm(d) { return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); }
  function sonnenuntergang(datum) {
    if (typeof Astronomy === 'undefined') return null;
    try {
      var obs = new Astronomy.Observer(47.6701, 11.854, 1375);
      var r = Astronomy.SearchRiseSet(Astronomy.Body.Sun, obs, -1, new Date(Date.UTC(datum.getFullYear(), datum.getMonth(), datum.getDate(), 6)), 1);
      return r ? bz(r.date) : null;
    } catch (e) { return null; }
  }
  function rechne() {
    var t = T.filter(function (x) { return x.id === sel.value; })[0]; if (!t) return;
    var f = +$('fz-faktor').value; $('fz-faktor-w').textContent = STUFE[String(f)];
    var fahr = t.min * (1 - 0.15 * f), pause = Math.max(0, +$('fz-pause').value || 0);
    var d = $('fz-datum').value.split('-'), s = ($('fz-start').value || '09:00').split(':');
    var start = new Date(+d[0], +d[1] - 1, +d[2], +s[0], +s[1]);
    var an = new Date(start.getTime() + (fahr + pause) * 60000);
    var su = sonnenuntergang(start);
    var h = '<div style="font-size:1.05rem;"><strong>' + esc(t.t) + '</strong></div>'
      + '<div>Fahrzeit ca. <strong>' + dauer(fahr) + '</strong> + Pausen ' + dauer(pause) + ' = unterwegs <strong>' + dauer(fahr + pause) + '</strong></div>'
      + '<div style="font-size:1.2rem;margin-top:4px;">Ankunft ca. <strong>' + hhmm(an) + ' Uhr</strong>' + (an.getDate() !== start.getDate() ? ' (am Folgetag)' : '') + '</div>';
    var rahmen = '#14532d';
    if (su) {
      var puffer = (su - an) / 60000;
      h += '<div>Sonnenuntergang an der Oberen Firstalm: <strong>' + hhmm(su) + ' Uhr</strong></div>';
      if (t.km > 150) { h += '<div style="color:#92400e;margin-top:4px;">Mehrtagestour: Die Zeit verteilt sich auf mehrere Etappen. Plane die Tagesetappen einzeln.</div>'; rahmen = '#b45309'; }
      else if (puffer >= 60) h += '<div style="color:#166534;margin-top:4px;">✅ Gut ' + dauer(puffer) + ' Puffer bis Sonnenuntergang.</div>';
      else if (puffer >= 0) { h += '<div style="color:#92400e;margin-top:4px;">⚠️ Knapp: nur ' + dauer(puffer) + ' bis Sonnenuntergang. Licht einpacken oder früher starten.</div>'; rahmen = '#b45309'; }
      else { h += '<div style="color:#991b1b;margin-top:4px;">❌ Ankunft nach Sonnenuntergang. Früher starten, kürzere Tour wählen oder mit Licht fahren.</div>'; rahmen = '#991b1b'; }
    }
    if (t.typ === 'Zieltour' || t.typ === 'Grenzgänger') h += '<div style="font-size:.85rem;color:#475569;margin-top:4px;">Zieltour: Rückweg mit Bahn oder Bus kommt noch dazu.</div>';
    h += '<div style="margin-top:6px;"><a href="' + t.url + '">Zur Tour →</a></div>';
    var box = $('fz-ergebnis'); box.innerHTML = h; box.style.borderColor = rahmen;
  }
  ['fz-tour', 'fz-datum', 'fz-start', 'fz-pause', 'fz-faktor'].forEach(function (i) { $(i).addEventListener('input', rechne); $(i).addEventListener('change', rechne); });
  if (typeof Astronomy === 'undefined') window.addEventListener('load', rechne);
  rechne();

  // Ampel „Heute fahrbar?“ – DWD ICON am höchsten Punkt der Tour, erst nach Klick
  var am = $('am-tour');
  if (am) {
    T.slice().sort(function (a, b) { return a.id.localeCompare(b.id, 'de', { numeric: true }); }).forEach(function (t) {
      if (t.km > 150) return;
      var o = document.createElement('option'); o.value = t.id; o.textContent = t.id + ' – ' + t.t + ' (höchster Punkt ' + z(t.max) + ' m)'; am.appendChild(o);
    });
    var TAGN = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
    $('am-pruefen').addEventListener('click', function () {
      var t = T.filter(function (x) { return x.id === am.value; })[0]; if (!t) return;
      var box = $('am-ergebnis'); box.innerHTML = '<p>lädt …</p>';
      var u = '/api/wetter?latitude=' + t.hp[0] + '&longitude=' + t.hp[1] + '&elevation=' + t.max
        + '&hourly=temperature_2m,precipitation,snowfall,snow_depth,freezing_level_height&forecast_days=3&timezone=Europe%2FBerlin';
      var mess = fetch('/api/brecherspitz').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (m) {
        var S = m && m.schnee || []; if (!S.length) return null; var v = S.map(function (x) { return x.wert; }).slice(0, 4);
        for (var k = 1; k < v.length; k++) if (Math.abs(v[k] - v[k - 1]) > 30) return null;
        return v[0] >= 0 && v[0] < 500 ? S[0] : null;
      }).catch(function () { return null; });
      Promise.all([fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }), mess]).then(function (a) {
        var d = a[0], sm = a[1], h = d.hourly, tage = {}, korr = 0;
        if (sm) { var ki = h.time.indexOf(sm.zeit); if (ki < 0) ki = 0; korr = Math.max(0, sm.wert - (h.snow_depth[ki] || 0) * 100); }
        h.time.forEach(function (zeit, i) {
          var tag = zeit.slice(0, 10), std = +zeit.slice(11, 13); if (std < 8 || std > 18) return;
          var g = tage[tag] || (tage[tag] = { regen: 0, neu: 0, tief: 99, hoch: -99, schnee: 0, nullMin: 99999 });
          g.regen += h.precipitation[i] || 0; g.neu += h.snowfall[i] || 0; g.tief = Math.min(g.tief, h.temperature_2m[i]); g.hoch = Math.max(g.hoch, h.temperature_2m[i]);
          g.schnee = Math.max(g.schnee, (h.snow_depth[i] || 0) * 100 + korr); if (h.freezing_level_height[i] != null) g.nullMin = Math.min(g.nullMin, h.freezing_level_height[i]);
        });
        var html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;">';
        Object.keys(tage).forEach(function (tag, n) {
          var g = tage[tag], farbe = '🟢', grund = [];
          if (g.schnee >= 2 || g.neu >= 1) { farbe = '🔴'; if (g.schnee >= 2) grund.push('ca. ' + Math.round(g.schnee) + ' cm Schnee am Boden'); if (g.neu >= 1) grund.push(z(g.neu, 1) + ' cm Neuschnee'); }
          else {
            if (g.regen >= 2) { farbe = '🟡'; grund.push(z(g.regen, 1) + ' mm Regen'); }
            if (g.tief < 2) { farbe = '🟡'; grund.push('bis ' + z(g.tief) + ' °C, Glätte möglich'); }
            if (g.nullMin < t.max) { farbe = '🟡'; grund.push('Nullgradgrenze ca. ' + z(Math.round(g.nullMin / 50) * 50) + ' m'); }
          }
          if (!grund.length) grund.push('trocken, ' + z(g.tief) + ' bis ' + z(g.hoch) + ' °C');
          var dt = new Date(tag + 'T12:00');
          html += '<div style="background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:10px 12px;"><div style="font-weight:700;color:#14532d;">' + (n === 0 ? 'Heute' : TAGN[dt.getDay()] + ' ' + dt.getDate() + '.' + (dt.getMonth() + 1) + '.') + ' ' + farbe + '</div><div style="font-size:.88rem;color:#1f2933;">' + grund.join(' · ') + '</div></div>';
        });
        box.innerHTML = html + '</div><p style="font-size:.82rem;color:#475569;margin:6px 0 0;">Höchster Punkt ' + z(t.max) + ' m. <a href="' + t.url + '">Zur Tour →</a></p><p style="font-size:.78rem;color:#64748b;margin:4px 0 0;">' + (sm ? 'Schneehöhe mit Messabgleich: LfU-Messstelle Spitzingsee (1.100 m) zeigt ' + Math.round(sm.wert) + ' cm; Neuschnee und Verlauf vom Modell.' : 'Schneehöhe nur vom Modell, ohne Messabgleich – das Modell liegt oft zu niedrig.') + ' Datenbasis: Deutscher Wetterdienst (ICON, CC BY 4.0), eigene Auswertung.</p>';
      }).catch(function () { box.innerHTML = '<p>Die Wetterdaten konnten gerade nicht geladen werden. Alternativ: <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>.</p>'; });
    });
  }

  // Übersichtskarte, lädt erst nach Klick
  var kl = $('ka-laden');
  if (kl) kl.addEventListener('click', function () {
    if (typeof L === 'undefined') { $('ka-box').textContent = 'Kartensoftware nicht geladen.'; return; }
    var box = $('ka-box'); box.innerHTML = ''; box.style.display = 'block';
    var m = L.map(box).setView([47.62, 11.9], 9); L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 17, attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' }).addTo(m);
    var nachId = {}; T.forEach(function (t) { nachId[t.id] = t; });
    fetch(CFG.geo || '/content/gravel/alle-touren.geojson').then(function (r) { return r.json(); }).then(function (g) {
      var schicht = L.geoJSON(g, {
        style: function (f) { var t = nachId[f.properties.id] || {}; return { color: FARBE[t.typ] || '#555', weight: 3, opacity: 0.8 }; },
        onEachFeature: function (f, l) { var t = nachId[f.properties.id]; if (t) l.bindPopup('<strong>' + t.id + '</strong> ' + esc(t.t) + '<br>' + z(t.km, 1) + ' km · ' + z(t.hm) + ' Hm<br><a href="' + t.url + '">Zur Tour →</a>'); }
      }).addTo(m);
      L.circleMarker([47.6701, 11.854], { radius: 7, color: '#000', fillColor: '#facc15', fillOpacity: 1 }).bindPopup('Obere Firstalm (1.375 m) – Start').addTo(m);
    });
  });
})();
