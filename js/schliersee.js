/* Ein Tag am Schliersee: Wassertemperatur (Messung), Schliersbergbahn und Schiff nach den üblichen Zeiten. Einmal im Jahr prüfen, siehe routing/schliersee_build.py. */
(function () {
  var $ = function (i) { return document.getElementById(i); };
  function jetzt() { var t = {}; new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Berlin', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).forEach(function (p) { t[p.type] = p.value; }); return { d: t.year + '-' + t.month + '-' + t.day, mo: +t.month, m: +t.hour * 60 + +t.minute }; }
  function setz(a, k, t) { $('ts-' + a).textContent = k; $('ts-' + a + '2').innerHTML = t; }
  function plan() {
    var n = jetzt(), sommer = n.mo >= 5 && n.mo <= 10, ende = sommer ? 22 : 18, link = ' <a href="https://schliersbergalm.com/" target="_blank" rel="noopener">Heutiger Stand</a>';
    setz('b', n.m < 510 ? 'ab 8:30 Uhr' : n.m < ende * 60 ? 'bis ' + ende + ' Uhr' : 'morgen ab 8:30', 'Übliche Zeiten. Einmal im Jahr ist Revision, meist im November.' + link);
    var q = ' <a href="#schiff">Mehr dazu</a>';
    if (n.mo >= 5 && n.mo <= 9) {
      if (n.m > 17 * 60) setz('s', 'heute keins mehr', (n.d.slice(5) === '09-30' ? 'Im Oktober nur bei schönem Wetter.' : 'Morgen wieder ab 11 Uhr.') + q);
      else setz('s', Math.max(11, Math.ceil(n.m / 60)) + ' Uhr', 'Jede Stunde bis 17 Uhr, ab 10 Personen, bei Sturm nicht.' + q);
    } else if (n.mo === 4 || n.mo === 10) setz('s', 'bei schönem Wetter', '11 bis 17 Uhr, ab 10 Personen.' + q);
    else setz('s', 'Winterpause', 'Im April bei schönem Wetter, ab Mai täglich.' + q);
  }
  plan(); setInterval(plan, 30000);
  fetch('/api/seetemp').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    var j = (d.werte || [])[0], n = jetzt(); if (!j) throw 0;
    setz('w', j.wert.toFixed(1).replace('.', ',') + '\u00a0°C', 'Gemessen ' + (j.zeit.slice(0, 10) === n.d ? 'heute' : 'am ' + (+j.zeit.slice(8, 10)) + '.' + (+j.zeit.slice(5, 7)) + '.') + ' um ' + j.zeit.slice(11, 16) + ' Uhr.');
    window.seeWasser = j; document.dispatchEvent(new CustomEvent('seewasser', { detail: j }));
  }).catch(function () { setz('w', '–', 'Der Messwert ist gerade nicht da. <a href="https://www.gkd.bayern.de/de/seen/wassertemperatur/bayern/schliersee-18222008/messwerte" target="_blank" rel="noopener">Beim Landesamt nachsehen</a>'); });
})();
