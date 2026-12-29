/* Ein Tag am See (Tegernsee und Schliersee): Wetter, Sonne am Ufer, Zeit bis Sonnenuntergang, Karte, Wassertemperatur übers Jahr.
   Die Daten stehen im JSON-Block #see-daten der Seite, gebaut mit routing/seen_teile.py. */
(function () {
  var $ = function (i) { return document.getElementById(i); }, D = JSON.parse($('see-daten').textContent), R = Math.PI / 180;
  var WT = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'], MO = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
  var F = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Berlin', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' });
  function orts(ms) { var t = {}; F.formatToParts(new Date(ms)).forEach(function (p) { t[p.type] = p.value; }); return { d: t.year + '-' + t.month + '-' + t.day, m: +t.hour * 60 + +t.minute, u: Date.UTC(t.year, t.month - 1, t.day, t.hour, t.minute) }; }
  function mitternacht(d) { var g = Date.parse(d + 'T00:00:00Z'); return g - (orts(g + 12 * 36e5).u - (g + 12 * 36e5)); } // Beginn des Tages in Ortszeit, gerechnet mit dem Zeitunterschied am Mittag
  function uhr(m) { m = Math.round(m); return Math.floor(m / 60) + ':' + (m % 60 < 10 ? '0' : '') + m % 60; }
  function dauer(m) { return m < 60 ? m + ' Minuten' : Math.floor(m / 60) + ':' + (m % 60 < 10 ? '0' : '') + m % 60 + ' Stunden'; }
  function plus(d, n) { return new Date(Date.parse(d + 'T12:00:00Z') + n * 864e5).toISOString().slice(0, 10); }

  /* Sonnenstand (Azimut, Höhe mit Lichtbrechung), auf 0,02° gegen PyEphem geprüft */
  function sonne(ms, la, lo) {
    var d = ms / 864e5 - 10957.5, g = (357.529 + .98560028 * d) * R, q = 280.459 + .98564736 * d, L = (q + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) * R, e = (23.439 - 36e-8 * d) * R;
    var ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), de = Math.asin(Math.sin(e) * Math.sin(L)), H = ((18.697374558 + 24.06570982441908 * d) % 24) * 15 * R + lo * R - ra, p = la * R;
    var h = Math.asin(Math.sin(p) * Math.sin(de) + Math.cos(p) * Math.cos(de) * Math.cos(H)) / R, a = Math.atan2(-Math.sin(H), Math.tan(de) * Math.cos(p) - Math.sin(p) * Math.cos(H)) / R;
    return [(a + 360) % 360, h > -1 ? h + 1.02 / Math.tan((h + 10.3 / (h + 5.11)) * R) / 60 * .91 : h];
  }
  D.sonne.forEach(function (o) { o.w = []; for (var i = 0; i < o.h.length; i += 2) o.w.push(parseInt(o.h.substr(i, 2), 36) / 10); });
  function berg(o, az) { var i = (az - 45) * 2; if (i < 0 || i >= o.w.length - 1) return 30; var k = Math.floor(i), f = i - k; return o.w[k] * (1 - f) + o.w[k + 1] * f; }
  function fenster(o, tag) { var t0 = mitternacht(tag), L = [], an = null; for (var m = 240; m <= 1320; m++) { var s = sonne(t0 + m * 6e4, o.la, o.lo), hell = s[1] > 0 && s[1] > berg(o, s[0]); if (hell && an === null) an = m; if (!hell && an !== null) { if (m - an >= 8) L.push([an, m]); an = null; } } return L; }
  function untergang(tag) { var t0 = mitternacht(tag); for (var m = 1380; m > 720; m--) if (sonne(t0 + m * 6e4, D.la, D.lo)[1] > -.27) return m; return 960; } // flacher Horizont, oberer Sonnenrand
  function warte(f) { try { f(); } catch (e) { if (window.console) console.error(e); } }

  var wolken = null, folge = 'abend', wahl = null, offen = false;
  /* Uhrzeiten nur aus Abschnitten ab 30 Minuten: ein kurzer Lichtstrahl zwischen zwei Gipfeln zählt nicht als Anfang oder Ende */
  function plaetze(tag) { return D.sonne.map(function (o) { var L = fenster(o, tag), G = L.filter(function (l) { return l[1] - l[0] >= 30; }); if (!G.length) G = L; return { n: o.n, L: L, a: G.length ? G[0][0] : 9999, e: G.length ? G[G.length - 1][1] : 0 }; }); }
  function sonneHeute() {
    var n = orts(Date.now()), P = plaetze(n.d).sort(function (a, b) { return b.e - a.e; }), S = P.filter(function (p) { return p.a <= n.m; }), b = $('ts-so'), t = $('ts-so2'), l = ' <a href="#sonne">Alle Plätze</a>';
    if (!P[0].e) return;
    if (n.m < Math.min.apply(null, P.map(function (p) { return p.a; }))) { var f = P.slice().sort(function (a, c) { return a.a - c.a; })[0]; b.textContent = 'ab ' + uhr(f.a) + ' Uhr'; t.innerHTML = 'Zuerst hier: ' + f.n + '. Am längsten bis ' + uhr(P[0].e) + ' Uhr: ' + P[0].n + '.' + l; }
    else if (n.m >= P[0].e) { var M = plaetze(plus(n.d, 1)).sort(function (a, c) { return a.a - c.a; })[0]; b.textContent = 'heute vorbei'; t.innerHTML = 'Morgen zuerst ab ' + uhr(M.a) + ' Uhr: ' + M.n + '.' + l; }
    else { b.textContent = 'bis ' + uhr(P[0].e) + ' Uhr'; t.innerHTML = 'Am längsten hier: ' + P[0].n + '.' + (wolken !== null && wolken > 80 ? ' Laut Vorhersage ist es aber meist bewölkt.' : '') + l; }
  }
  function sonneListe() {
    var n = orts(Date.now()), tag = wahl || n.d, heute = tag === n.d, P = plaetze(tag).filter(function (p) { return p.e; }), box = $('so'); if (!box || !P.length) return;
    P.sort(function (a, b) { return folge === 'abend' ? b.e - a.e : a.a - b.a; });
    var von = Math.floor(Math.min.apply(null, P.map(function (p) { return p.a; })) / 60), bis = Math.ceil(Math.max.apply(null, P.map(function (p) { return p.e; })) / 60), x = function (m) { return (100 * (m / 60 - von) / (bis - von)).toFixed(1); };
    var Z = P.map(function (p) {
      return '<div class="so-r"><p><strong>' + p.n + '</strong><span>' + uhr(p.a) + ' bis ' + uhr(p.e) + ' Uhr</span></p><div class="so-b">' + p.L.map(function (l) { return '<i style="left:' + x(l[0]) + '%;width:' + (x(l[1]) - x(l[0])).toFixed(1) + '%"></i>'; }).join('') + (heute && n.m > von * 60 && n.m < bis * 60 ? '<u style="left:' + x(n.m) + '%"></u>' : '') + '</div></div>';
    });
    var schritt = bis - von > 9 ? 3 : 2, u = ''; for (var k = von + 1; k < bis; k++) if (k % schritt === 0) u += '<span style="left:' + x(k * 60) + '%">' + k + ' Uhr</span>';
    u = '<div class="so-u" aria-hidden="true">' + u + '</div>'; // die ersten vier offen, der Rest zum Aufklappen
    box.innerHTML = Z.slice(0, 4).join('') + u + (Z.length > 4 ? '<details class="mehr"' + (offen ? ' open' : '') + '><summary>' + (Z.length === 5 ? 'Noch ein Platz' : (Z.length - 4) + ' weitere Plätze') + '</summary>' + Z.slice(4).join('') + u + '</details>' : '');
    var dt = box.querySelector('details'); if (dt) dt.addEventListener('toggle', function () { offen = dt.open; });
    var s = $('so-satz'), A = P.slice().sort(function (a, b) { return b.e - a.e; }), z = A[A.length - 1], d = A[0].e - z.e;
    if (s) s.textContent = 'Am längsten scheint sie ' + (heute ? 'heute' : 'am ' + (+tag.slice(8)) + '. ' + MO[+tag.slice(5, 7) - 1]) + ' hier: ' + A[0].n + ', bis ' + uhr(A[0].e) + ' Uhr. Zuerst weg ist sie hier: ' + z.n + ', um ' + uhr(z.e) + ' Uhr.' + (d >= 60 ? ' Das sind ' + dauer(d) + ' Unterschied.' : '');
  }

  function ausgeht() {
    var n = orts(Date.now()), L = $('st'); if (!L) return; var su = untergang(n.d), spaet = n.m > su - 75, tag = spaet ? plus(n.d, 1) : n.d; if (spaet) su = untergang(tag);
    var wt = new Date(tag + 'T12:00:00Z').getUTCDay(), sommer = +tag.slice(5, 7) >= 5 && +tag.slice(5, 7) <= 10;
    $('st-satz').textContent = (spaet ? (n.m > untergang(n.d) ? 'Für heute ist es zu spät' : 'Für heute wird es knapp') + ', hier steht der Plan für morgen. ' : '') + 'Die Sonne geht um ' + uhr(su) + ' Uhr unter. Eine halbe Stunde Reserve ist eingerechnet, eine Einkehr nicht.';
    [].forEach.call(L.children, function (li) {
      var b = li.querySelector('b'), z = li.getAttribute('data-min'), f = li.getAttribute('data-bis'), ende, alt = li.querySelector('.zu'); if (alt) alt.remove();
      if (z) ende = Math.floor((su - 30 - z) / 5) * 5; else { f = f.split(','); f = (f[sommer ? 1 : 0] || f[0]).split(':'); ende = f[0] * 60 + +f[1]; }
      b.className = ''; if (li.getAttribute('data-ende') && tag > li.getAttribute('data-ende')) { b.textContent = 'nach Fahrplan'; b.className = 'aus'; return; }
      if (!spaet && n.m > ende) { b.textContent = 'heute zu spät'; b.className = 'aus'; } else if (!spaet && ende - n.m < 45) { b.textContent = 'jetzt los'; b.className = 'eng'; } else b.textContent = 'los bis ' + uhr(ende);
      var ruhe = (li.getAttribute('data-zu') || '').split(','); if (ruhe.indexOf(String(wt)) >= 0) { var s = document.createElement('span'); s.className = 'zu'; s.textContent = WT[wt] + ' ist dort Ruhetag'; li.querySelector('div').appendChild(s); }
    });
  }

  function wetter() {
    fetch('/api/wetter?latitude=' + D.la + '&longitude=' + D.lo + '&elevation=' + D.h + '&hourly=temperature_2m,precipitation,snowfall,weather_code,cloud_cover,wind_gusts_10m&forecast_days=2').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
      var o = (Array.isArray(j) ? j[0] : j).hourly, n = orts(Date.now()), jetzt = n.d + 'T' + ('0' + Math.floor(n.m / 60)).slice(-2) + ':00', i = o.time.indexOf(jetzt); if (i < 0 || o.temperature_2m[i] == null) throw 0;
      // ab 20 Uhr gilt der Blick dem nächsten Tag (8 bis 21 Uhr), ab 17 Uhr dem Abend (bis 23 Uhr), sonst dem Rest des Tages (bis 21 Uhr)
      var morgen = n.m >= 1200, spaet = !morgen && n.m >= 1020, tag = morgen ? plus(n.d, 1) : n.d, von = morgen ? 8 : Math.floor(n.m / 60), bis = spaet ? 23 : 21, st = function (k) { return +o.time[k].slice(11, 13); }, A = [], N = [];
      o.time.forEach(function (t, k) { if (t.slice(0, 10) !== tag || o.temperature_2m[k] == null) return; if (st(k) >= von && st(k) <= bis - 1) A.push(k); if (st(k) > von && st(k) <= bis) N.push(k); }); // Niederschlag zählt für die Stunde vor dem Zeitstempel
      var mm = function (k) { return o.precipitation[k] || 0; }, cc = 0, c = 0, bo = 0, max = -99, min = 99; A.forEach(function (k) { if (o.cloud_cover[k] != null) { cc += o.cloud_cover[k]; c++; } bo = Math.max(bo, o.wind_gusts_10m[k] || 0); max = Math.max(max, o.temperature_2m[k]); min = Math.min(min, o.temperature_2m[k]); });
      wolken = c ? cc / c : null;
      var nacht = spaet && n.m > untergang(n.d), himmel = wolken === null ? '' : wolken < 25 ? (nacht ? 'Klar' : 'Sonnig') : wolken < 65 ? (nacht ? 'Teils bewölkt' : 'Mal Sonne, mal Wolken') : wolken < 88 ? 'Viele Wolken' : 'Bedeckt';
      var nass = N.filter(function (k) { return mm(k) >= .2; }), summe = nass.reduce(function (s, k) { return s + mm(k); }, 0), anteil = summe ? nass.reduce(function (s, k) { return s + (o.snowfall[k] || 0); }, 0) / summe : 0, art = anteil > .5 ? 'Schnee' : anteil > .15 ? 'Schneeregen' : 'Regen', satz;
      if (!nass.length) satz = morgen ? 'trocken' : spaet ? 'am Abend trocken' : 'bis zum Abend trocken';
      else if (nass[0] === N[0]) { var fr = N.filter(function (k, x) { return x > 0 && mm(k) < .2 && (x === N.length - 1 || mm(N[x + 1]) < .2); })[0]; satz = art + (fr ? ' bis etwa ' + st(fr - 1) + ' Uhr' : spaet ? ' am ganzen Abend' : morgen ? ' den ganzen Tag' : ' bis zum Abend'); }
      else satz = art + ' ab etwa ' + st(nass[0] - 1) + ' Uhr';
      var gr = function (x) { return String(Math.round(x)).replace('-0', '0').replace('-', '−'); }; // auch „-0“ wird zu „0“
      $('ts-wx').textContent = gr(o.temperature_2m[i]) + '\u00a0°C';
      $('ts-wx2').innerHTML = (morgen ? 'Morgen: ' : '') + (himmel ? himmel + ', ' : '') + satz + '. ' + (morgen ? (gr(min) === gr(max) ? 'Um ' : gr(min) + ' bis ') + gr(max) + '\u00a0°C.' : spaet ? '' : 'Höchstens ' + gr(max) + '\u00a0°C.') + (bo >= 45 ? ' Böen bis ' + Math.round(bo / 5) * 5 + ' km/h.' : '') + ' <a href="/wetter-webcams.html">Mehr Wetter</a>';
      warte(sonneHeute);
    }).catch(function () { $('ts-wx').textContent = '–'; $('ts-wx2').innerHTML = 'Die Vorhersage ist gerade nicht da. <a href="/wetter-webcams.html">Zur Wetterseite</a>'; });
  }

  function karte() {
    var K = $('ka-k'), I = $('ka-i'), M = [].slice.call(document.querySelectorAll('.ka-m')); if (!K) return;
    function zeig(g) { M.forEach(function (m) { var a = m.getAttribute('data-g') === g; m.classList.remove('an'); if (a) m.removeAttribute('hidden'); else m.setAttribute('hidden', ''); }); [].forEach.call(K.children, function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-g') === g ? 'true' : 'false'); }); I.textContent = 'Tippe auf ein Zeichen in der Karte.'; }
    K.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) zeig(b.getAttribute('data-g')); });
    function wahl(m) { M.forEach(function (x) { x.classList.toggle('an', x === m); }); I.textContent = ''; var s = document.createElement('strong'); s.textContent = m.getAttribute('data-t'); I.appendChild(s); if (m.getAttribute('data-x')) I.appendChild(document.createTextNode(': ' + m.getAttribute('data-x'))); I.appendChild(document.createTextNode('. ')); var a = document.createElement('a'); a.href = 'https://www.google.com/maps/search/?api=1&query=' + m.getAttribute('data-o'); a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'In der Karten-App öffnen'; I.appendChild(a); }
    M.forEach(function (m) { m.addEventListener('click', function () { wahl(m); }); m.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); wahl(m); } }); });
  }

  /* Der Messwert kommt aus tegernsee.js oder schliersee.js: hier der Vergleich mit dem üblichen Wert der Woche */
  function wasser(e) {
    var j = e.detail, d = j.zeit.slice(0, 10), t = Math.min(364, Math.round((Date.parse(d + 'T00:00:00Z') - Date.parse(d.slice(0, 4) + '-01-01T00:00:00Z')) / 864e5)), w = D.wasser[Math.min(52, Math.round(t / 7))], z = function (n) { return n.toFixed(1).replace('.', ','); };
    var p = $('wa-p'); if (p) { p.setAttribute('transform', 'translate(' + (26 + t / 365 * 328).toFixed(1) + ' ' + (178 - j.wert * 6.5).toFixed(1) + ')'); p.removeAttribute('hidden'); }
    var T = $('ts-w2'), s = document.createElement('span'), tm = +d.slice(8), lage = tm <= 10 ? 'Anfang' : tm <= 20 ? 'Mitte' : 'Ende'; s.style.cssText = 'color:inherit;font-size:inherit';
    s.textContent = ' Üblich ' + lage + ' ' + MO[+d.slice(5, 7) - 1] + ': ' + z(w[0]) + ' bis ' + z(w[2]) + '\u00a0°C.'; T.appendChild(s);
  }
  document.addEventListener('seewasser', function (e) { warte(function () { wasser(e); }); }); if (window.seeWasser) warte(function () { wasser({ detail: window.seeWasser }); });

  warte(sonneHeute); warte(sonneListe); warte(ausgeht); warte(karte); warte(wetter);
  var k = $('so-k'), t = $('so-t');
  if (k) k.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; folge = b.getAttribute('data-s'); [].forEach.call(k.children, function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); sonneListe(); });
  if (t) { t.value = orts(Date.now()).d; t.addEventListener('change', function () { wahl = /^\d{4}-\d\d-\d\d$/.test(t.value) ? t.value : null; sonneListe(); }); }
  setInterval(function () { warte(sonneHeute); if (!wahl) warte(sonneListe); warte(ausgeht); }, 60000);
})();
