/* Tour-Finder und Gehzeit-Rechner (DIN 33466 / DAV) für die Wanderseite. Rechnet nur im Browser. */
(function () {
  var T = window.WANDER_TOUREN; if (!T) return;
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return n.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function dauer(h) { var m = Math.round(h * 60); return Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0') + ' h'; }
  function bereich(v, s) { if (!s) return true; var a = s.split('-'); return v >= +a[0] && v < +a[1]; }
  function finder() {
    var sw = $('wf-sw').value, hm = $('wf-hm').value, km = $('wf-km').value, so = $('wf-sort').value;
    var L = T.filter(function (t) { return (!sw || (sw === '-' ? !t.sw : t.sw.indexOf(sw) === 0)) && bereich(t.hm, hm) && bereich(t.km, km); });
    L.sort(function (a, b) { return (a[so] || 0) - (b[so] || 0); });
    $('wf-anzahl').textContent = L.length + ' von ' + T.length + ' Touren';
    $('wf-liste').innerHTML = L.length ? L.map(function (t) {
      return '<a href="' + t.url + '" style="display:block;text-decoration:none;background:#fff;border:1px solid #cbd5e1;border-left:5px solid #2e7d32;border-radius:10px;padding:9px 11px;color:#1f2933;">'
        + '<div style="font-size:.74rem;color:#475569;font-weight:700;">' + (t.sw || 'Schwierigkeit ohne Angabe') + (t.runde ? ' · Runde' : '') + '</div>'
        + '<div style="font-weight:700;color:#14532d;margin:2px 0 4px;font-size:.93rem;">' + esc(t.t) + '</div>'
        + '<div style="font-size:.84rem;">📏 ' + z(t.km, 1) + ' km · ⛰️ ' + z(t.hm) + ' Hm' + (t.max ? ' · 🔝 ' + z(t.max) + ' m' : '') + (t.gz ? '<br>⏱️ ca. ' + t.gz + ' h' : '') + '</div></a>';
    }).join('') : '<p>Keine Tour passt zu diesen Filtern.</p>';
  }
  ['wf-sw', 'wf-hm', 'wf-km', 'wf-sort'].forEach(function (i) { $(i).addEventListener('change', finder); });
  finder();

  var sel = $('gz-tour');
  T.forEach(function (t) { var o = document.createElement('option'); o.value = t.id; o.textContent = t.t + ' (' + z(t.km, 1) + ' km, ' + z(t.hm) + ' Hm)'; sel.appendChild(o); });
  var d0 = bz(new Date()); $('gz-datum').value = d0.getFullYear() + '-' + String(d0.getMonth() + 1).padStart(2, '0') + '-' + String(d0.getDate()).padStart(2, '0');
  sel.addEventListener('change', function () {
    var t = T.filter(function (x) { return x.id === sel.value; })[0]; if (!t) return;
    $('gz-km').value = t.km; $('gz-auf').value = t.hm; $('gz-ab').value = t.runde ? t.hm : t.hm; rechne();
  });
  function bz(d) { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' }).formatToParts(d).forEach(function (x) { p[x.type] = +x.value; }); return new Date(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); } // Ortszeit der Alm, auch wenn das Geraet in einer anderen Zeitzone laeuft
  function hhmm(d) { return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); }
  function sonne(dt) {
    if (typeof Astronomy === 'undefined') return null;
    try { var r = Astronomy.SearchRiseSet(Astronomy.Body.Sun, new Astronomy.Observer(47.6701, 11.854, 1375), -1, new Date(Date.UTC(dt.getFullYear(), dt.getMonth(), dt.getDate(), 6)), 1); return r ? bz(r.date) : null; } catch (e) { return null; }
  }
  function rechne() {
    var km = +$('gz-km').value || 0, auf = +$('gz-auf').value || 0, ab = +$('gz-ab').value || 0;
    var va = +$('gz-vauf').value || 300, vb = +$('gz-vab').value || 500, vk = +$('gz-vkm').value || 4, pause = +$('gz-pause').value || 0;
    var hv = auf / va + ab / vb, hh = km / vk, h = Math.max(hv, hh) + Math.min(hv, hh) / 2;
    var d = $('gz-datum').value.split('-'), s = ($('gz-start').value || '09:00').split(':');
    var start = new Date(+d[0], +d[1] - 1, +d[2], +s[0], +s[1]), an = new Date(start.getTime() + (h * 60 + pause) * 60000), su = sonne(start);
    var t = T.filter(function (x) { return x.id === sel.value; })[0];
    var out = '<div>Höhe: ' + dauer(hv) + ' · Strecke: ' + dauer(hh) + ' → reine Gehzeit <strong>' + dauer(h) + '</strong>' + (t && t.gz ? ' <span style="color:#475569;font-size:.85rem;">(Tourseite: ca. ' + t.gz + ' h)</span>' : '') + '</div>'
      + '<div style="font-size:1.2rem;margin-top:4px;">Mit ' + pause + ' min Pause zurück ca. <strong>' + hhmm(an) + ' Uhr</strong>' + (an.getDate() !== start.getDate() ? ' (Folgetag)' : '') + '</div>', rand = '#14532d';
    if (su) {
      var p = (su - an) / 60000;
      out += '<div>Sonnenuntergang an der Oberen Firstalm: <strong>' + hhmm(su) + ' Uhr</strong></div>';
      if (p >= 60) out += '<div style="color:#166534;">✅ Gut ' + dauer(p / 60) + ' Puffer.</div>';
      else if (p >= 0) { out += '<div style="color:#92400e;">⚠️ Knapp. Stirnlampe einpacken oder früher starten.</div>'; rand = '#b45309'; }
      else { out += '<div style="color:#991b1b;">❌ Rückkehr nach Sonnenuntergang. Früher starten oder kürzere Tour wählen.</div>'; rand = '#991b1b'; }
    }
    if (t && !t.runde) out += '<div style="font-size:.85rem;color:#475569;">Streckentour: Bitte die Höhenmeter bergab selbst prüfen.</div>';
    if (t) out += '<div><a href="' + t.url + '">Zur Tour →</a></div>';
    var b = $('gz-ergebnis'); b.innerHTML = out; b.style.borderColor = rand;
  }
  ['gz-km', 'gz-auf', 'gz-ab', 'gz-vauf', 'gz-vab', 'gz-vkm', 'gz-datum', 'gz-start', 'gz-pause'].forEach(function (i) { $(i).addEventListener('input', rechne); });
  if (typeof Astronomy === 'undefined') window.addEventListener('load', rechne);
  rechne();
})();
