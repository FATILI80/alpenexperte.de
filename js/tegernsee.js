/* Ein Tag am Tegernsee: Wassertemperatur (Messung) sowie Schiff und Wallbergbahn nach Fahrplan. Zeiten einmal im Jahr prüfen, siehe routing/tegernsee_build.py. */
(function () {
  var $ = function (i) { return document.getElementById(i); }, z2 = function (n) { return (n < 10 ? '0' : '') + n; };
  // Abfahrten am Bräustüberl: [von, bis, [Minutenstand, erste Stunde, letzte Stunde], …]
  var SCHIFF = [['2026-12-25', '2027-01-10', [44, 11, 16]], ['2027-03-20', '2027-04-30', [44, 9, 16], [17, 10, 17]]];
  var WALLBERG = ['2026-12-05', '2027-03-29', 525, 990];
  function jetzt() { var t = {}; new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Berlin', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).forEach(function (p) { t[p.type] = p.value; }); return { d: t.year + '-' + t.month + '-' + t.day, m: +t.hour * 60 + +t.minute }; }
  function uhr(m) { return Math.floor(m / 60) + ':' + z2(m % 60); }
  function setz(a, k, t) { $('ts-' + a).textContent = k; $('ts-' + a + '2').innerHTML = t; }
  function plan() {
    var n = jetzt(), S = SCHIFF.filter(function (s) { return n.d >= s[0] && n.d <= s[1]; })[0], W = SCHIFF.filter(function (s) { return s[0] > n.d; })[0], q = ' <a href="#schiff">Alle Zeiten</a>';
    if (S) {
      var L = []; S.slice(2).forEach(function (r) { for (var h = r[1]; h <= r[2]; h++) L.push(h * 60 + r[0]); }); L.sort(function (a, b) { return a - b; });
      var N = L.filter(function (m) { return m >= n.m; });
      if (!N.length) setz('s', 'heute keins mehr', (n.d < S[1] ? 'Morgen ab ' + uhr(L[0]) + ' Uhr.' : W ? 'Wieder ab ' + (+W[0].slice(8)) + '.' + (+W[0].slice(5, 7)) + '.' : 'Das war der letzte Tag dieser Saison.') + q);
      else setz('s', N[0] === n.m ? 'jetzt' : uhr(N[0]) + ' Uhr', (N.length > 1 ? 'Danach ' + N.slice(1, 3).map(uhr).join(' und ') + ' Uhr.' : 'Das letzte für heute, es endet in Abwinkl.') + ' Laut Fahrplan, bei Sturm oder Eis nicht.' + q);
    } else {
      if (W) setz('s', 'macht Pause', 'Wieder ab ' + (+W[0].slice(8)) + '.' + (+W[0].slice(5, 7)) + '.' + q); else setz('s', 'Fahrplan', '<a href="https://www.seenschifffahrt.de/" target="_blank" rel="noopener">Aktuelle Zeiten beim Betreiber</a>');
    }
    var w = WALLBERG, link = ' <a href="https://www.wallbergbahn.de/" target="_blank" rel="noopener">Rodelbahn offen?</a>';
    if (n.d >= w[0] && n.d <= w[1]) {
      var kurz = n.d.slice(5) === '12-24' ? 930 : w[3];
      setz('b', n.m < w[2] ? 'ab ' + uhr(w[2]) + ' Uhr' : n.m < kurz ? 'bis ' + uhr(kurz) + ' Uhr' : 'morgen ab ' + uhr(w[2]), 'Laut Betriebszeiten, bei Sturm vorher nachsehen.' + link);
    } else setz('b', 'nachsehen', '<a href="https://www.wallbergbahn.de/" target="_blank" rel="noopener">Betriebszeiten beim Betreiber</a>');
  }
  plan(); setInterval(plan, 30000);
  fetch('/api/seetemp?see=tegernsee').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    var j = (d.werte || [])[0], n = jetzt(); if (!j) throw 0; var h = j.zeit.slice(0, 10) === n.d;
    setz('w', j.wert.toFixed(1).replace('.', ',') + '\u00a0°C', 'Gemessen ' + (h ? 'heute' : 'am ' + (+j.zeit.slice(8, 10)) + '.' + (+j.zeit.slice(5, 7)) + '.') + ' um ' + j.zeit.slice(11, 16) + ' Uhr.');
    window.seeWasser = j; document.dispatchEvent(new CustomEvent('seewasser', { detail: j }));
  }).catch(function () { setz('w', '–', 'Der Messwert ist gerade nicht da. <a href="https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/gmund_tegernsee-18201303/messwerte" target="_blank" rel="noopener">Beim Landesamt nachsehen</a>'); });
})();
