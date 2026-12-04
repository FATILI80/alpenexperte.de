/* "Heute Nacht am Himmel" – berechnet im Browser mit astronomy-engine (MIT, Don Cross)
   für die Obere Firstalm (47.6701 N, 11.8540 E, 1.375 m). Freier Horizont angenommen. */
(function () {
  var box = document.getElementById('himmel-heute');
  if (!box || typeof Astronomy === 'undefined') return;
  var A = Astronomy, O = new A.Observer(47.6701, 11.8540, 1375);
  var TZ = 'Europe/Berlin';
  function zeit(d) { return d ? d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: TZ }) : '–'; }
  function datum(d, wt) { return d.toLocaleDateString('de-DE', { weekday: wt ? 'short' : undefined, day: 'numeric', month: 'long', timeZone: TZ }); }
  function richtung(az) { return ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten'][Math.round(az / 45) % 8]; }
  function rs(body, dir, start, lim) { var r = A.SearchRiseSet(body, O, dir, start, lim || 1); return r ? r.date : null; }
  function alt(dir, start, deg) { var r = A.SearchAltitude('Sun', O, dir, start, 1, deg); return r ? r.date : null; }

  // Bezugsnacht: heute ab 12 Uhr Ortszeit
  var jetzt = new Date(), basis = new Date(jetzt);
  if (basis.getHours() < 12) basis.setDate(basis.getDate() - 1);
  basis.setHours(12, 0, 0, 0);
  var sunset = rs('Sun', -1, basis), sunrise = rs('Sun', +1, sunset || basis);
  var nachtA = alt(-1, basis, -18), nachtE = nachtA ? alt(+1, nachtA, -18) : null;
  var dunkelA = alt(-1, basis, -12) || sunset, dunkelE = alt(+1, dunkelA, -12) || sunrise;

  // Mond
  var ph = A.MoonPhase(jetzt), ill = Math.round(A.Illumination('Moon', jetzt).phase_fraction * 100);
  var phname = ph < 22.5 || ph >= 337.5 ? 'Neumond' : ph < 67.5 ? 'zunehmende Sichel' : ph < 112.5 ? 'zunehmender Halbmond' : ph < 157.5 ? 'zunehmend, fast voll'
    : ph < 202.5 ? 'Vollmond' : ph < 247.5 ? 'abnehmend' : ph < 292.5 ? 'abnehmender Halbmond' : 'abnehmende Sichel';
  var mAuf = rs('Moon', +1, basis), mUnter = rs('Moon', -1, basis);
  var nm = A.SearchMoonPhase(0, jetzt, 40).date, vm = A.SearchMoonPhase(180, jetzt, 40).date;

  // Planeten: über 10° während der Dunkelheit (Sonne < -12°)?
  function sichtbar(body, ra, dec) {
    var best = null, von = null, bis = null;
    for (var t = dunkelA.getTime(); t <= dunkelE.getTime(); t += 10 * 60000) {
      var d = new Date(t), h;
      if (body) { var eq = A.Equator(body, d, O, true, true); h = A.Horizon(d, O, eq.ra, eq.dec, 'normal'); }
      else h = A.Horizon(d, O, ra, dec, 'normal');
      if (h.altitude > 10) { if (!von) von = d; bis = d; if (!best || h.altitude > best.alt) best = { alt: h.altitude, az: h.azimuth, d: d }; }
    }
    return best ? { von: von, bis: bis, best: best } : null;
  }
  var PL = [['Mercury', 'Merkur'], ['Venus', 'Venus'], ['Mars', 'Mars'], ['Jupiter', 'Jupiter'], ['Saturn', 'Saturn']], pz = [];
  PL.forEach(function (p) {
    var s = sichtbar(p[0]);
    if (s) pz.push('<li><b>' + p[1] + '</b>: ' + (s.von.getTime() - dunkelA.getTime() < 11 * 60000 ? 'ab Einbruch der Dunkelheit' : 'ab ' + zeit(s.von))
      + (dunkelE.getTime() - s.bis.getTime() < 11 * 60000 ? ' bis zur Morgendämmerung' : ' bis ' + zeit(s.bis))
      + ', am höchsten gegen ' + zeit(s.best.d) + ' im ' + richtung(s.best.az) + ' (' + Math.round(s.best.alt) + '°)</li>');
  });
  var ms = sichtbar(null, 17.76, -29.0); // Zentrum der Milchstraße (Sgr A*)

  // Meteorströme – typische Daten laut IMO-Meteorstromkalender
  var STR = [['Quadrantiden', [12, 28], [1, 12], [1, 3]], ['Lyriden', [4, 14], [4, 30], [4, 22]], ['Eta-Aquariiden', [4, 19], [5, 28], [5, 6]],
    ['Perseiden', [7, 17], [8, 24], [8, 12]], ['Orioniden', [10, 2], [11, 7], [10, 21]], ['Leoniden', [11, 6], [11, 30], [11, 17]],
    ['Geminiden', [12, 4], [12, 20], [12, 14]], ['Ursiden', [12, 17], [12, 26], [12, 22]]];
  var Y = jetzt.getFullYear(), heute = new Date(Y, jetzt.getMonth(), jetzt.getDate());
  function dt(y, md) { return new Date(y, md[0] - 1, md[1]); }
  var aktiv = [], naechster = null;
  STR.forEach(function (s) {
    [Y - 1, Y, Y + 1].forEach(function (y) {
      var a = dt(y, s[1]), e = dt(s[2][0] < s[1][0] ? y + 1 : y, s[2]), p = dt(s[3][0] < s[1][0] ? y + 1 : y, s[3]);
      if (heute >= a && heute <= e && aktiv.indexOf(s[0]) < 0) aktiv.push(s[0] + ' (Höhepunkt um den ' + datum(p) + ')');
      if (p >= heute && (!naechster || p < naechster.p)) naechster = { n: s[0], p: p };
    });
  });

  var h = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;">';
  function k(t, inhalt) { return '<div style="background:#0f172a;color:#e2e8f0;border:1px solid #334155;border-radius:12px;padding:12px 14px;line-height:1.55;"><div style="color:#93c5fd;font-weight:700;margin-bottom:4px;">' + t + '</div>' + inhalt + '</div>'; }
  h += k('🌙 Mond', phname + ', ' + ill + ' % beleuchtet<br>Aufgang ' + zeit(mAuf) + ' · Untergang ' + zeit(mUnter) + '<br>Neumond: ' + datum(nm, true) + '<br>Vollmond: ' + datum(vm, true));
  h += k('🕰️ Dunkelheit', 'Sonnenuntergang ' + zeit(sunset) + '<br>Astronomische Nacht ' + (nachtA ? zeit(nachtA) + ' bis ' + zeit(nachtE) : 'keine (Sonne sinkt nicht tief genug)') + '<br>Sonnenaufgang ' + zeit(sunrise));
  h += k('🪐 Planeten mit bloßem Auge', pz.length ? '<ul style="margin:0;padding-left:18px;">' + pz.join('') + '</ul>' : 'Heute Nacht steht kein heller Planet hoch genug.');
  h += k('🌠 Sternschnuppen', (aktiv.length ? 'Gerade aktiv: ' + aktiv.join(', ') : 'Gerade kein großer Strom aktiv – einzelne Sternschnuppen gibt es trotzdem jede Nacht.') + (naechster ? '<br>Nächster Höhepunkt: ' + naechster.n + ', um den ' + datum(naechster.p) : ''));
  h += k('✨ Zentrum der Milchstraße', ms ? 'Über 10° von ' + zeit(ms.von) + ' bis ' + zeit(ms.bis) + ', höchstens ' + Math.round(ms.best.alt) + '° im ' + richtung(ms.best.az) + ' – Berge im Süden können es verdecken.' : 'Heute Nacht nicht sichtbar (steht nur im Sommerhalbjahr nachts über dem Horizont). Das schwächere Band der Milchstraße siehst du trotzdem.');
  h += '</div><p style="font-size:.8rem;color:#64748b;margin-top:8px;">Für die Nacht vom ' + datum(basis, true) + ' – live in deinem Browser berechnet für die Obere Firstalm (47,670° N, 11,854° O, 1.375 m) mit der Bibliothek astronomy-engine. Freier Horizont angenommen; Berge verdecken tief stehende Objekte. Meteorstrom-Daten: typische Werte nach IMO, Höhepunkte schwanken um ±1 Tag.</p>';
  box.innerHTML = h;
})();
