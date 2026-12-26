/* Neue Startseite "Heute am Spitzingsee" : Uhrzeit, Lage und Menü. Fahrplan kommt aus js/blick.js (window.LETZTER_BUS). */
(function () {
  try { localStorage.removeItem('look'); } catch (e) {}
  var aa = document.getElementById('alte-ansicht'); if (aa) aa.addEventListener('click', function () { try { localStorage.removeItem('look'); } catch (e) {} });
  function $(i) { return document.getElementById(i); }
  function z(x, d) { return (+x).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }).replace('-', '−'); }
  function hole(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  function zeile(k, a, b) { var e = $('l-' + k); if (!e) return; if (a === null) { e.hidden = true; return; } e.hidden = false; e.querySelector('b').textContent = a; e.querySelector('small').textContent = b; }
  // Alter eines Ortszeitstempels ("2026-12-26T09:00") in Stunden; Vergleich in Ortszeit der Alm
  function alt(t) { return (Date.parse(new Date().toLocaleString('sv-SE', { timeZone: 'Europe/Berlin' }).replace(' ', 'T') + 'Z') - Date.parse(t + ':00Z')) / 36e5; }
  function uhr() { $('jetzt').textContent = new Date().toLocaleString('de-DE', { timeZone: 'Europe/Berlin', weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }).replace(' um ', ', ') + ' Uhr'; }
  uhr(); setInterval(uhr, 2e4);
  // Umschalter Winter/Sommer/Nacht (Vorgabe nach Monat setzt der Kopf der Seite)
  var R = document.documentElement, K = document.querySelectorAll('.modus button');
  function modus(m) { R.dataset.modus = m; K.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.modus === m); }); }
  K.forEach(function (b) { b.addEventListener('click', function () { modus(b.dataset.modus); }); }); modus(R.dataset.modus || 'winter');
  var W = { 0: 'klar', 1: 'meist klar', 2: 'wechselnd bewölkt', 3: 'bedeckt', 45: 'Nebel', 48: 'Nebel mit Reif', 51: 'leichter Niesel', 53: 'Niesel', 55: 'starker Niesel', 61: 'leichter Regen', 63: 'Regen', 65: 'starker Regen', 71: 'leichter Schneefall', 73: 'Schneefall', 75: 'starker Schneefall', 77: 'Schneegriesel', 80: 'Regenschauer', 81: 'Regenschauer', 82: 'kräftige Schauer', 85: 'Schneeschauer', 86: 'kräftige Schneeschauer', 95: 'Gewitter', 96: 'Gewitter mit Hagel', 99: 'Gewitter mit Hagel' };
  hole('/api/jetzt').then(function (d) {
    var L = (d.warnungen || []).slice().sort(function (a, b) { return Date.parse(a.bis) - Date.parse(b.bis); }), w = L[L.length - 1];
    if (!w) return zeile('warnung', null);
    var bis = w.bis ? new Date(w.bis).toLocaleString('de-DE', { timeZone: 'Europe/Berlin', weekday: 'long', hour: 'numeric', minute: '2-digit' }).replace(' um ', ', ') : '';
    var art = String(w.art || 'Wetterwarnung').toLowerCase().replace(/(^|[\s-])\S/g, function (c) { return c.toUpperCase(); });
    zeile('warnung', 'Warnung: ' + art, 'Amtlich vom DWD' + (bis ? ', bis ' + bis + ' Uhr' : '') + (L.length > 1 ? ', insgesamt ' + L.length + ' Warnungen' : ''));
  }).catch(function () { zeile('warnung', 'Warnungen gerade nicht abrufbar', 'Bitte direkt beim DWD nachsehen'); });
  var schnee = '';
  function wetter() { hole('/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m,weather_code,wind_gusts_10m').then(function (d) {
    var c = d.current, t = W[c.weather_code]; zeile('wetter', z(c.temperature_2m) + ' °C' + (t ? ', ' + t : ''), 'An der Alm laut Vorhersage' + (c.wind_gusts_10m >= 30 ? ', Böen bis ' + z(c.wind_gusts_10m) + ' km/h' : '') + schnee);
  }).catch(function () { zeile('wetter', 'Wetter und Webcams', 'Vorhersage gerade nicht abrufbar'); }); }
  hole('/api/brecherspitz').then(function (d) {
    var s = (d.schnee || [])[0], g = (d.temperatur || [])[0], u = g && (d.temp_see || []).filter(function (x) { return x.zeit === g.zeit; })[0];
    if (s && alt(s.zeit) < 6 && s.wert > 0) schnee = '. Schnee am See: ' + z(s.wert) + ' cm gemessen';
    if (g && u && alt(g.zeit) < 4 && g.wert - u.wert > 0.3) zeile('inversion', 'Inversion: oben wärmer', 'Brecherspitz ' + z(g.wert, 1) + ' °C, Spitzingsee ' + z(u.wert, 1) + ' °C, gemessen um ' + (+g.zeit.slice(11, 13)) + ' Uhr'); else zeile('inversion', null);
  }).catch(function () { zeile('inversion', null); }).then(wetter);
  hole('/api/lawine').then(function (d) {
    var S = { low: [1, 'gering'], moderate: [2, 'mäßig'], considerable: [3, 'erheblich'], high: [4, 'groß'], very_high: [5, 'sehr groß'] }, P = { wet_snow: 'Nassschnee', new_snow: 'Neuschnee', wind_slab: 'Triebschnee', persistent_weak_layers: 'Altschnee', gliding_snow: 'Gleitschnee' }, n = Date.now(), m = null, p = [];
    (d.berichte || []).forEach(function (r) { if (!r.validTime || Date.parse(r.validTime.startTime) > n || Date.parse(r.validTime.endTime) < n) return; (r.dangerRatings || []).forEach(function (g) { var s = S[g.mainValue]; if (s && (!m || s[0] > m[0])) m = s; }); (r.avalancheProblems || []).forEach(function (x) { var y = P[x.problemType]; if (y && p.indexOf(y) < 0) p.push(y); }); });
    var mon = +new Date().toLocaleString('en-US', { timeZone: 'Europe/Berlin', month: 'numeric' });
    if (m) zeile('lawine', 'Lawinengefahr Stufe ' + m[0], m[1].charAt(0).toUpperCase() + m[1].slice(1) + (p.length ? ', Problem: ' + p.join(' und ') : '')); else if (mon >= 5 && mon <= 10) zeile('lawine', null); else zeile('lawine', 'Lawinenbericht', 'Gerade kein gültiger Bericht, bitte prüfen');
  }).catch(function () { zeile('lawine', 'Lawinenbericht', 'Gerade nicht abrufbar, bitte prüfen'); });
  hole('/api/rodelstatus').then(function (d) { var s = d.status; if (!s || alt(s.datum + 'T12:00') > 48) return zeile('rodeln', null); zeile('rodeln', s.offen ? 'Rodelbahn ist offen' : 'Rodelbahn ist geschlossen', 'Meldung der Oberen Firstalm vom ' + s.datum.split('-').reverse().slice(0, 2).map(Number).join('.') + '.'); }).catch(function () { zeile('rodeln', null); });
  function bus() { var b = window.LETZTER_BUS && window.LETZTER_BUS(); if (!b) return zeile('bus', 'Heimweg', 'Bus und Taxi ab Spitzingsattel'); if (b.offen.length) zeile('bus', 'Letzter Bus ' + b.letzter + ' Uhr', 'Ab Spitzingsattel' + (b.offen.length > 1 ? ', nächster ' + b.offen[0] : '') + '. Danach Taxi'); else zeile('bus', 'Heute fährt kein Bus mehr', 'Taxi-Nummern zum Antippen'); }
  bus(); setInterval(bus, 6e4);
  var M = $('menue'), auf = $('menue-auf'), zu = $('menue-zu');
  auf.addEventListener('click', function () { var S = M.querySelector('.sprachen'); if (!S.firstChild) document.querySelectorAll('#langPick [role=menu] a').forEach(function (a) { var n = document.createElement('a'); n.href = a.href; n.rel = a.rel; n.lang = a.lang; n.textContent = a.textContent.replace(/^[^\s]+\s/, ''); S.appendChild(n); }); M.showModal(); }); zu.addEventListener('click', function () { M.close(); }); M.addEventListener('click', function (e) { if (e.target === M) M.close(); });
})();
