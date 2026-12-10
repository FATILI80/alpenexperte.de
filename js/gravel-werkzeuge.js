/* Tour-Finder und Fahrzeit-Rechner für gravel.html. Rechnet nur im Browser, keine Abrufe nach außen. */
(function () {
  var T = window.GRAVEL_TOUREN; if (!T) return;
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return n.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function dauer(min) { var h = Math.floor(min / 60), m = Math.round(min % 60); if (m === 60) { h++; m = 0; } return h + ' h ' + (m < 10 ? '0' : '') + m + ' min'; }
  function bereich(v, s) { if (!s) return true; var a = s.split('-'); return v >= +a[0] && v < +a[1]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var FARBE = { 'Runde': '#2e7d32', 'Zieltour': '#0277bd', 'Grenzgänger': '#c2410c' };

  function finder() {
    var typ = $('gf-typ').value, km = $('gf-km').value, hm = $('gf-hm').value, ub = +$('gf-ub').value, selbst = $('gf-selbst').checked, so = $('gf-sort').value;
    $('gf-ub-w').textContent = ub + ' %';
    var L = T.filter(function (t) { return (!typ || t.typ === typ) && bereich(t.km, km) && bereich(t.hm, hm) && t.ub >= ub && (!selbst || t.selbst); });
    L.sort(function (a, b) { return so === 'ub' ? b.ub - a.ub : a[so] - b[so]; });
    $('gf-anzahl').textContent = L.length + ' von ' + T.length + ' Touren';
    $('gf-liste').innerHTML = L.length ? L.map(function (t) {
      return '<a href="' + t.url + '" style="display:block;text-decoration:none;background:#fff;border:1px solid #cbd5e1;border-left:5px solid ' + FARBE[t.typ] + ';border-radius:10px;padding:9px 11px;color:#1f2933;">'
        + '<div style="font-size:.74rem;color:#475569;font-weight:700;">' + t.id + ' · ' + t.typ + (t.ab ? ' · ' + esc(t.ab) : '') + (t.selbst ? ' · ✅ selbst gefahren' : '') + '</div>'
        + '<div style="font-weight:700;color:#14532d;margin:2px 0 4px;font-size:.93rem;">' + esc(t.t) + '</div>'
        + '<div style="font-size:.84rem;">📏 ' + z(t.km, 1) + ' km · ⛰️ ' + z(t.hm) + ' Hm · 🪨 ' + t.ub + ' % unbefestigt<br>⏱️ ' + dauer(t.min) + ' (Modell)' + (t.max ? ' · 🔝 ' + z(t.max) + ' m' : '') + '</div></a>';
    }).join('') : '<p style="color:#334155;">Keine Tour passt zu diesen Filtern.</p>';
  }
  ['gf-typ', 'gf-km', 'gf-hm', 'gf-ub', 'gf-sort', 'gf-selbst'].forEach(function (i) { $(i).addEventListener('input', finder); $(i).addEventListener('change', finder); });
  finder();

  // Fahrzeit-Rechner
  var sel = $('fz-tour');
  T.slice().sort(function (a, b) { return a.id.localeCompare(b.id, 'de', { numeric: true }); }).forEach(function (t) {
    var o = document.createElement('option'); o.value = t.id; o.textContent = t.id + ' – ' + t.t + ' (' + z(t.km, 1) + ' km)'; sel.appendChild(o);
  });
  var heute = new Date(); $('fz-datum').value = heute.getFullYear() + '-' + String(heute.getMonth() + 1).padStart(2, '0') + '-' + String(heute.getDate()).padStart(2, '0');
  var STUFE = { '-3': 'deutlich gemütlicher', '-2': 'gemütlicher', '-1': 'etwas gemütlicher', '0': 'wie Modell', '1': 'etwas sportlicher', '2': 'sportlicher', '3': 'deutlich sportlicher' };
  function hhmm(d) { return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); }
  function sonnenuntergang(datum) {
    if (typeof Astronomy === 'undefined') return null;
    try {
      var obs = new Astronomy.Observer(47.6701, 11.854, 1375);
      var r = Astronomy.SearchRiseSet(Astronomy.Body.Sun, obs, -1, new Date(datum.getFullYear(), datum.getMonth(), datum.getDate(), 6, 0), 1);
      return r ? r.date : null;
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
    if (t.typ !== 'Runde') h += '<div style="font-size:.85rem;color:#475569;margin-top:4px;">Zieltour: Rückweg mit Bahn oder Bus kommt noch dazu.</div>';
    h += '<div style="margin-top:6px;"><a href="' + t.url + '">Zur Tour →</a></div>';
    var box = $('fz-ergebnis'); box.innerHTML = h; box.style.borderColor = rahmen;
  }
  ['fz-tour', 'fz-datum', 'fz-start', 'fz-pause', 'fz-faktor'].forEach(function (i) { $(i).addEventListener('input', rechne); $(i).addEventListener('change', rechne); });
  if (typeof Astronomy === 'undefined') window.addEventListener('load', rechne);
  rechne();
})();
