/* "Aktuelle Verhältnisse" (Skitouren) und "Heute geöffnet?" (Rodelbahn). Messwerte zuerst, Modell als Modell benannt. */
(function () {
  function hole(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  function z(x, d) { return x.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }).replace('-', '−'); }
  function heute() { return new Date().toLocaleDateString('en-CA', { timeZone: 'Europe/Berlin' }); }
  function tagText(iso) { return +iso.slice(8, 10) + '.' + +iso.slice(5, 7) + '.'; }
  var box = document.getElementById('vh-box');
  if (box) {
    var setz = function (k, wert, text) { var e = document.getElementById('vh-' + k); e.querySelector('b').textContent = wert; e.querySelector('small').textContent = text; };
    var frisch = function (L, std) { var w = (L || [])[0]; return w && Date.now() - Date.parse(w.zeit + ':00+01:00') < std * 36e5 ? w : null; };
    var um = function (w) { return 'um ' + w.zeit.slice(11) + ' Uhr'; };
    hole('/api/brecherspitz').then(function (d) {
      var s = frisch(d.schnee, 12), t = frisch(d.temperatur, 6), w = frisch(d.wind, 6), f = frisch(d.feuchte, 6);
      setz('schnee', s ? z(s.wert) + ' cm' : '–', s ? 'Spitzingsee, 1.100 m, gemessen ' + um(s) : 'gerade kein Messwert');
      setz('temp', t ? z(t.wert, 1) + ' °C' : '–', t ? 'Brecherspitz, 1.625 m, gemessen ' + um(t) : 'gerade kein Messwert');
      var eis = w && w.wert === 0 && t && t.wert <= 0.5 && f && f.wert >= 95;
      setz('wind', w && !eis ? z(w.wert * 3.6) + ' km/h' : '–', eis ? 'Windmesser vermutlich vereist' : w ? 'Brecherspitz, 1.625 m, gemessen ' + um(w) : 'gerade kein Messwert');
    }).catch(function () { ['schnee', 'temp', 'wind'].forEach(function (k) { setz(k, '–', 'gerade nicht abrufbar'); }); });
    hole('/api/lawine').then(function (d) {
      var S = { low: [1, 'gering'], moderate: [2, 'mäßig'], considerable: [3, 'erheblich'], high: [4, 'groß'], very_high: [5, 'sehr groß'] }, P = { new_snow: 'Neuschnee', wind_slab: 'Triebschnee', persistent_weak_layers: 'Altschnee', wet_snow: 'Nassschnee', gliding_snow: 'Gleitschnee', cornices: 'Wechten' }, n = Date.now(), m = null, pr = [];
      (d.berichte || []).forEach(function (r) {
        if (!r.validTime || Date.parse(r.validTime.startTime) > n || Date.parse(r.validTime.endTime) < n) return;
        (r.dangerRatings || []).forEach(function (g) { var s = S[g.mainValue]; if (s && (!m || s[0] > m[0])) m = s; });
        (r.avalancheProblems || []).forEach(function (p) { var t = P[p.problemType]; if (t && pr.indexOf(t) < 0) pr.push(t); });
      });
      setz('lawine', m ? 'Stufe ' + m[0] + ', ' + m[1] : '–', m ? 'höchste Stufe im Bericht' + (pr.length ? '. Problem: ' + pr.join(', ') : '') : 'gerade kein gültiger Bericht');
      if (m && m[0] >= 3) document.querySelector('#vh-lawine b').style.color = '#991b1b';
    }).catch(function () { setz('lawine', '–', 'nicht abrufbar, bitte beim Warndienst lesen'); });
    hole('/api/wetter?spanne=1').then(function (d) {
      var s = d.eps && d.eps.gesamt48 && d.eps.gesamt48.schnee_cm; if (!s || Date.now() - Date.parse(d.eps.lauf + ':00Z') > 30 * 36e5) throw 0;
      setz('neu', s[2] < 1 ? 'kaum' : z(s[0]) + ' bis ' + z(s[2]) + ' cm', 'Neuschnee an der Oberen Firstalm in den ersten zwei Vorhersagetagen, Modell');
    }).catch(function () { setz('neu', '–', 'Vorhersage gerade nicht da'); });
  }
  var rb = document.getElementById('rb-status');
  if (rb) hole('/api/rodelstatus').then(function (d) {
    var s = d.status; if (!s) throw 0;
    var h = s.datum === heute(), o = s.offen;
    rb.style.background = h ? (o ? '#166534' : '#991b1b') : '#374151';
    rb.innerHTML = '<div style="font-size:1.35rem;font-weight:800;line-height:1.35;">' + (h ? (o ? 'Heute geöffnet' : 'Heute geschlossen') : 'Letzte Meldung: ' + (o ? 'geöffnet' : 'geschlossen')) + '</div><div>Meldung der Oberen Firstalm vom ' + tagText(s.datum) + (h && o ? (/-(12|01|02)-|-03-(0\d|1[0-5])/.test(s.datum) ? ' Abends bis 22:30 Uhr beleuchtet.' : '') : h ? '' : ' Für heute liegt noch nichts vor.') + '</div>';
  }).catch(function () { });
})();
