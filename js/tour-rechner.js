/* Zeit-Rechner auf einzelnen Tourseiten (Gravel: BRouter-Fahrzeit, Wandern: DIN 33466) mit Teilen-Knopf. */
(function () {
  var box = document.getElementById('tour-rechner'); if (!box) return;
  function $(i) { return document.getElementById(i); }
  var art = box.dataset.art, id = box.dataset.id;
  var T = (art === 'gravel' ? window.GRAVEL_TOUREN : window.WANDER_TOUREN) || [];
  var t = T.filter(function (x) { return x.id === id; })[0];
  if (!t) { box.style.display = 'none'; return; }
  function bz(d) { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' }).formatToParts(d).forEach(function (x) { p[x.type] = +x.value; }); return new Date(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); } // Ortszeit der Alm, auch wenn das Geraet in einer anderen Zeitzone laeuft
  function hhmm(d) { return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); }
  function dauer(m) { m = Math.round(m); return Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0') + ' h'; }
  var d0 = bz(new Date()); $('tr2-datum').value = d0.getFullYear() + '-' + String(d0.getMonth() + 1).padStart(2, '0') + '-' + String(d0.getDate()).padStart(2, '0');
  var letzt = null;
  function rechne() {
    var f = +$('tr2-tempo').value, pause = +$('tr2-pause').value || 0, roh;
    if (art === 'gravel') roh = t.min;
    else { var hv = t.hm / 300 + (t.runde ? t.hm : (t.ab || 0)) / 500, hh = t.km / 4; roh = (Math.max(hv, hh) + Math.min(hv, hh) / 2) * 60; }
    var zeit = roh * f, d = $('tr2-datum').value.split('-'), s = ($('tr2-start').value || '09:00').split(':');
    var st = new Date(+d[0], +d[1] - 1, +d[2], +s[0], +s[1]), an = new Date(st.getTime() + (zeit + pause) * 60000), su = null;
    try { su = Astronomy.SearchRiseSet(Astronomy.Body.Sun, new Astronomy.Observer(47.6701, 11.854, 1375), -1, new Date(Date.UTC(st.getFullYear(), st.getMonth(), st.getDate(), 6)), 1).date; su = bz(su); } catch (e) { }
    var h = (art === 'gravel' ? 'Fahrzeit' : 'Gehzeit') + ' ca. <strong>' + dauer(zeit) + '</strong> + Pausen ' + dauer(pause) + ' → ' + (art === 'wandern' && !t.runde ? 'am Ziel' : 'zurück') + ' ca. <strong>' + hhmm(an) + ' Uhr</strong>';
    if (su) { var p = (su - an) / 60000; h += '<br>Sonnenuntergang ' + hhmm(su) + ' Uhr – ' + (p >= 60 ? '✅ gut Puffer' : p >= 0 ? '⚠️ knapp, Licht einpacken' : '❌ nach Sonnenuntergang, früher starten'); }
    if (art === 'wandern' && !t.runde) h += '<br><small>Streckentour: ' + (t.ab ? 'Abstieg eingerechnet, Rückfahrt nicht.' : 'Abstieg nicht eingerechnet.') + '</small>';
    $('tr2-out').innerHTML = h; letzt = an;
  }
  ['tr2-datum', 'tr2-start', 'tr2-pause', 'tr2-tempo'].forEach(function (i) { $(i).addEventListener('input', rechne); $(i).addEventListener('change', rechne); });
  $('tr2-teilen').addEventListener('click', function () {
    if (!letzt) return;
    var text = 'Ich bin unterwegs: ' + t.t + '. Start ' + $('tr2-start').value + ' Uhr ab Obere Firstalm, geplant ' + (art === 'wandern' && !t.runde ? 'am Ziel' : 'zurück') + ' gegen ' + hhmm(letzt) + ' Uhr. ' + location.href;
    if (navigator.share) navigator.share({ text: text }).catch(function () { });
    else if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { $('tr2-teilen').textContent = '✅ Text kopiert'; });
  });
  if (typeof Astronomy === 'undefined') window.addEventListener('load', rechne); else rechne();
})();
