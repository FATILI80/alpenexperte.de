/* Letzter Bus ab Spitzingsattel (Linie 362, gültig 13.12.2026 bis 31.10.2027) und die Zeile "Auf einen Blick" auf der Startseite. Alle Zeiten in Ortszeit der Alm. */
(function () {
  var ENDE = '2027-10-31', FEIER = ['2026-12-25', '2026-12-26', '2027-01-01', '2027-01-06', '2027-03-26', '2027-03-29', '2027-05-01', '2027-05-06', '2027-05-17', '2027-05-27', '2027-08-15', '2027-10-03'];
  var WERK = ['8:32', '9:32', '10:32', '11:32', '12:32', '13:32', '14:32', '15:32', '16:32', '17:32'];
  var FREI = ['9:02', '9:32', '10:02', '10:32', '11:02', '12:02', '13:02', '14:02', '15:02', '15:32', '16:02', '16:32', '17:02', '17:32', '18:02'];
  function jetzt() { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', weekday: 'short', hourCycle: 'h23' }).formatToParts(window.BLICK_TEST || new Date()).forEach(function (x) { p[x.type] = x.value; }); return { tag: p.year + '-' + p.month + '-' + p.day, wt: p.weekday, min: +p.hour * 60 + +p.minute }; }
  function min(s) { var a = s.split(':'); return +a[0] * 60 + +a[1]; }
  function bus() {
    var j = jetzt(); if (j.tag > ENDE) return null;
    var frei = j.wt === 'Sat' || j.wt === 'Sun' || FEIER.indexOf(j.tag) >= 0, L = frei ? FREI : WERK;
    return { frei: frei, letzter: L[L.length - 1], offen: L.filter(function (s) { return min(s) > j.min; }), min: j.min, sonder: /-12-(24|31)$/.test(j.tag) };
  }
  window.LETZTER_BUS = bus;
  function in_(s, m) { var d = min(s) - m, h = Math.floor(d / 60), r = d % 60, a = []; if (h) a.push(h + (h > 1 ? ' Stunden' : ' Stunde')); if (r) a.push(r + (r > 1 ? ' Minuten' : ' Minute')); return 'in ' + a.join(' und '); }
  var hw = document.getElementById('hw-jetzt');
  if (hw) {
    var B = bus(), h;
    if (!B) h = 'Der Fahrplan auf dieser Seite ist abgelaufen. Bitte in der <a href="https://www.mvv-muenchen.de/" target="_blank" rel="noopener">MVV-Auskunft</a> nachsehen.';
    else if (B.offen.length) h = '<div style="font-size:1.35rem;font-weight:800;line-height:1.35;">Letzter Bus heute: ' + B.letzter + ' Uhr</div><div>ab Spitzingsattel, ' + in_(B.letzter, B.min) + '.' + (B.offen.length > 1 ? ' Der nächste fährt um ' + B.offen[0] + ' Uhr.' : '') + '</div>';
    else h = '<div style="font-size:1.35rem;font-weight:800;line-height:1.35;">Heute fährt kein Bus mehr</div><div>Der letzte ging um ' + B.letzter + ' Uhr. Ruf jetzt ein <a href="#taxi" style="color:inherit;font-weight:700;">Taxi</a> an.</div>';
    if (B && B.sonder) h += '<div style="margin-top:6px;">Am 24. und 31. Dezember können Busse früher enden. Bitte in der MVV-Auskunft prüfen.</div>';
    hw.innerHTML = h;
  }
  var box = document.getElementById('blick'); if (!box) return;
  function setz(k, wert, text) { var e = document.getElementById('bl-' + k); if (!e) return; e.querySelector('b').textContent = wert; e.querySelector('small').textContent = text; }
  function z(x, d) { return x.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−'); }
  function alt(zeit, std) { return Date.now() - Date.parse(zeit + ':00+01:00') > std * 36e5; }
  function hole(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  // Sonnenuntergang bei freiem Horizont (Näherung nach NOAA, auf etwa eine Minute genau)
  (function () {
    var t = jetzt().tag.split('-'), R = Math.PI / 180, d = Date.UTC(+t[0], t[1] - 1, +t[2], 12), T = (d / 864e5 + 2440587.5 - 2451545) / 36525;
    var L = (280.46646 + T * 36000.76983) % 360, M = 357.52911 + T * 35999.05029, e = 0.016708634, C = Math.sin(M * R) * 1.914602 + Math.sin(2 * M * R) * 0.019993, lam = L + C - 0.00569, eps = 23.43929, dek = Math.asin(Math.sin(eps * R) * Math.sin(lam * R)), y = Math.pow(Math.tan(eps * R / 2), 2);
    var eq = 4 / R * (y * Math.sin(2 * L * R) - 2 * e * Math.sin(M * R) + 4 * e * y * Math.sin(M * R) * Math.cos(2 * L * R) - 0.5 * y * y * Math.sin(4 * L * R)), br = 47.6701 * R;
    var H = Math.acos(Math.cos(90.833 * R) / (Math.cos(br) * Math.cos(dek)) - Math.tan(br) * Math.tan(dek)) / R, u = new Date(Date.UTC(+t[0], t[1] - 1, +t[2]) + (719.57 - 4 * 11.854 - eq + 4 * H) * 6e4);
    setz('sonne', u.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }), 'Sonne geht unter');
  })();
  var b = bus(); if (b) setz('bus', b.offen.length ? b.letzter : 'weg', b.offen.length ? 'letzter Bus ab Sattel' : 'kein Bus mehr, Taxi rufen'); else setz('bus', '–', 'Fahrplan prüfen');
  hole('/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m').then(function (d) { setz('temp', z(d.current.temperature_2m, 0) + ' °C', 'an der Alm (Modell)'); }).catch(function () { setz('temp', '–', 'gerade nicht abrufbar'); });
  hole('/api/brecherspitz').then(function (d) { var s = (d.schnee || [])[0]; if (!s || alt(s.zeit, 6)) throw 0; setz('schnee', z(s.wert, 0) + ' cm', 'Schnee am See, gemessen'); }).catch(function () { setz('schnee', '–', 'Schneehöhe gerade nicht da'); });
  hole('/api/lawine').then(function (d) {
    var S = { low: [1, 'gering'], moderate: [2, 'mäßig'], considerable: [3, 'erheblich'], high: [4, 'groß'], very_high: [5, 'sehr groß'] }, n = Date.now(), m = null;
    (d.berichte || []).forEach(function (r) { if (!r.validTime || Date.parse(r.validTime.startTime) > n || Date.parse(r.validTime.endTime) < n) return; (r.dangerRatings || []).forEach(function (g) { var s = S[g.mainValue]; if (s && (!m || s[0] > m[0])) m = s; }); });
    if (m) setz('lawine', 'Stufe ' + m[0], 'Lawinen: ' + m[1]); else setz('lawine', '–', 'kein Lawinenbericht');
  }).catch(function () { setz('lawine', '–', 'Lawinenbericht prüfen'); });
})();
