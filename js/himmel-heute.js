/* "Heute Nacht am Himmel" – berechnet im Browser mit astronomy-engine (MIT, Don Cross)
   für die Obere Firstalm (47.6701 N, 11.8540 E, 1.375 m). Planeten und Sterne mit Bergkante, Mond- und Sonnenzeiten mit freiem Horizont. */
(function () {
  var box = document.getElementById('himmel-heute');
  if (!box || typeof Astronomy === 'undefined') return;
  var A = Astronomy, O = new A.Observer(47.6701, 11.8540, 1375);
  var TZ = 'Europe/Berlin';
  function bz(d) { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' }).formatToParts(d).forEach(function (x) { p[x.type] = +x.value; }); return new Date(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); } // Ortszeit der Alm, auch wenn das Geraet in einer anderen Zeitzone laeuft
  function echt(w) { return new Date(2 * w.getTime() - bz(w).getTime()); } // Ortszeit der Alm -> wirklicher Zeitpunkt
  function zeit(d) { return d ? d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: TZ }) : '–'; }
  function datum(d, wt) { return d.toLocaleDateString('de-DE', { weekday: wt ? 'short' : undefined, day: 'numeric', month: 'long', timeZone: TZ }); }
  function richtung(az) { return ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten'][Math.round(az / 45) % 8]; }
  function rs(body, dir, start, lim) { var r = A.SearchRiseSet(body, O, dir, start, lim || 1); return r ? r.date : null; }
  function alt(dir, start, deg) { var r = A.SearchAltitude('Sun', O, dir, start, 1, deg); return r ? r.date : null; }

  // Bezugsnacht: heute ab 12 Uhr Ortszeit
  var jetzt = new Date(), basis = bz(jetzt), hier = bz(jetzt);
  if (basis.getHours() < 7) basis.setDate(basis.getDate() - 1); // bis 7 Uhr gilt die laufende Nacht, danach die kommende
  basis.setHours(12, 0, 0, 0); basis = echt(basis);
  var sunset = rs('Sun', -1, basis), sunrise = rs('Sun', +1, sunset || basis);
  var nachtA = alt(-1, basis, -18), nachtE = nachtA ? alt(+1, nachtA, -18) : null;
  var dunkelA = alt(-1, basis, -12) || sunset, dunkelE = alt(+1, dunkelA, -12) || sunrise;

  // Mond
  var ph = A.MoonPhase(jetzt), ill = Math.round(A.Illumination('Moon', jetzt).phase_fraction * 100);
  var phname = ph < 22.5 || ph >= 337.5 ? 'Neumond' : ph < 67.5 ? 'zunehmende Sichel' : ph < 112.5 ? 'zunehmender Halbmond' : ph < 157.5 ? 'zunehmend, fast voll'
    : ph < 202.5 ? 'Vollmond' : ph < 247.5 ? 'abnehmend' : ph < 292.5 ? 'abnehmender Halbmond' : 'abnehmende Sichel';
  var mAuf = rs('Moon', +1, basis), mUnter = rs('Moon', -1, basis);
  var nm = A.SearchMoonPhase(0, jetzt, 40).date, vm = A.SearchMoonPhase(180, jetzt, 40).date;

  // Bergkante der Oberen Firstalm in 1-Grad-Schritten ab Norden (Copernicus-Höhenmodell, routing/panorama_firstalm.json)
  var BERG = [2.5,2.8,3.2,3.4,3.7,4.0,4.3,4.7,5.0,5.4,5.6,6.0,6.3,6.7,7.2,7.5,7.8,8.0,8.4,8.7,9.0,9.4,9.8,10.1,10.5,11.0,11.4,11.7,12.0,12.3,12.5,12.8,13.0,13.1,13.3,13.5,13.7,13.7,13.9,13.9,14.0,13.9,13.9,13.9,13.8,13.9,14.1,14.3,14.3,14.1,14.3,14.6,14.8,15.0,15.1,15.2,15.1,15.0,15.0,14.7,14.5,14.2,13.8,13.2,12.5,11.8,11.1,10.5,9.9,9.2,8.6,7.8,7.3,6.8,6.2,5.6,4.9,4.2,3.7,3.8,4.1,4.5,4.7,4.6,4.9,5.2,5.2,5.4,5.5,5.1,4.6,4.1,3.6,3.1,3.3,3.4,2.8,2.7,3.0,3.3,3.1,3.8,4.2,4.3,4.2,3.7,3.3,3.3,3.6,4.0,4.2,4.3,4.1,4.3,4.0,3.9,3.7,3.1,2.5,2.4,1.9,1.4,1.1,0.8,0.7,1.0,1.4,1.4,1.7,1.7,1.2,1.4,1.8,2.3,2.3,2.7,2.9,2.9,3.1,3.0,3.0,2.9,2.5,2.8,2.8,2.6,2.9,3.1,3.0,3.0,3.4,3.8,4.2,4.6,4.7,4.9,5.1,5.4,5.7,6.0,6.3,6.4,6.3,6.2,6.0,6.5,6.9,7.1,7.3,7.5,7.7,7.8,7.8,7.8,7.8,7.9,7.9,7.9,7.8,7.8,7.8,7.7,7.5,7.4,7.2,7.0,6.7,6.4,6.1,5.8,5.5,5.2,5.0,4.7,4.5,4.4,4.1,3.9,3.6,3.4,3.0,2.9,2.6,2.6,2.3,2.0,1.9,2.3,2.6,2.5,2.6,2.7,3.0,3.1,2.9,2.9,3.3,3.6,4.0,4.2,4.5,4.9,5.3,5.6,6.0,6.6,6.7,6.5,6.4,6.7,7.4,8.1,8.7,9.1,9.5,9.5,9.8,10.0,10.3,10.7,11.0,11.2,11.4,11.7,12.1,12.3,12.6,12.9,13.2,13.5,13.6,13.9,14.1,14.3,14.3,14.3,14.8,15.1,15.4,15.6,15.8,15.8,15.6,15.0,14.8,14.7,14.8,14.5,14.1,13.5,13.2,13.0,12.9,12.8,12.8,12.8,12.9,14.0,15.2,16.3,17.2,17.6,18.0,18.4,18.7,19.1,19.5,19.1,18.6,18.1,17.6,17.1,16.6,16.1,15.6,15.1,14.7,14.3,13.9,13.5,13.1,12.7,12.2,11.8,11.4,11.0,10.7,10.3,10.0,9.6,9.3,8.9,8.6,8.3,8.0,7.8,7.6,7.4,7.2,7.0,6.8,6.5,6.3,6.1,6.1,6.0,5.9,5.8,5.6,5.4,5.2,5.1,4.9,4.8,4.5,4.1,3.6,3.2,2.7,2.3,2.0,1.6,1.3,1.0,0.7,0.4,0.2,-0.0,-0.2,-0.4,-0.5,-0.6,-0.7,-0.2,0.3,0.7,1.1,1.4,1.8,2.2];
  function berg(az) { az = ((az % 360) + 360) % 360; var i = Math.floor(az), f = az - i; return BERG[i % 360] * (1 - f) + BERG[(i + 1) % 360] * f; }
  // Sichtbar, solange über der Bergkante und Sonne < -12 Grad (dunkelA bis dunkelE)
  function sichtbar(body, ra, dec) {
    var best = null, von = null, bis = null;
    for (var t = dunkelA.getTime(); t <= dunkelE.getTime(); t += 10 * 60000) {
      var d = new Date(t), h;
      if (body) { var eq = A.Equator(body, d, O, true, true); h = A.Horizon(d, O, eq.ra, eq.dec, 'normal'); }
      else h = A.Horizon(d, O, ra, dec, 'normal');
      if (h.altitude > Math.max(berg(h.azimuth), body ? 0 : 10)) { if (!von) von = d; bis = d; if (!best || h.altitude > best.alt) best = { alt: h.altitude, az: h.azimuth, d: d }; }
    }
    return best ? { von: von, bis: bis, best: best } : null;
  }
  // Drehbuch: wann Mond, Planeten und die hellsten Sterne über die Bergkante kommen oder dahinter verschwinden (Sterne: J2000, Präzession rechnet die Bibliothek)
  var DB = [['Moon', 'Mond'], ['Venus', 'Venus'], ['Mars', 'Mars'], ['Jupiter', 'Jupiter'], ['Saturn', 'Saturn'],
    [0, 'Sirius', 6.7525, -16.716], [0, 'Prokyon', 7.655, 5.225], [0, 'Regulus', 10.1395, 11.967], [0, 'Rigel', 5.2423, -8.202], [0, 'Beteigeuze', 5.9195, 7.407], [0, 'Pollux', 7.7553, 28.026],
    [0, 'Aldebaran', 4.5987, 16.509], [0, 'Spica', 13.4199, -11.161], [0, 'Arktur', 14.261, 19.182], [0, 'Wega', 18.6156, 38.784], [0, 'Atair', 19.8464, 8.868], [0, 'Antares', 16.4901, -26.432]];
  function rund5(t) { return new Date(Math.round(t / 300000) * 300000); }
  function drehbuch() {
    var ev = [], da = [], MIN = 60000;
    DB.forEach(function (o) {
      var v = null, l = null;
      if (!o[0]) A.DefineStar('Star1', o[2], o[3], 1000);
      for (var t = dunkelA.getTime(); t <= dunkelE.getTime(); t += 4 * MIN) {
        var d = new Date(t), q = A.Equator(o[0] || 'Star1', d, O, true, true), h = A.Horizon(d, O, q.ra, q.dec, 'normal'), w = h.altitude - berg(h.azimuth);
        if (v === null && w > 0 && o[0]) da.push(o[1] + ' (' + richtung(h.azimuth) + ')');
        if (v !== null && v * w < 0) {
          var x = { t: t - 4 * MIN * w / (w - v), n: o[1], auf: w > 0, az: h.azimuth, p: !!o[0] };
          if (l && x.t - l.t < 20 * MIN) { ev.splice(ev.indexOf(l), 1); l = null; } else { ev.push(x); l = x; } // kurzes Hinter-dem-Gipfel-Verschwinden weglassen
        }
        v = w;
      }
    });
    ev.sort(function (a, b) { return a.t - b.t; });
    return { ev: ev, da: da };
  }
  var DR = drehbuch();
  function drZeile(x) { return '<li style="display:flex;gap:12px;padding:8px 0;border-top:1px solid #334155;"><b style="flex:0 0 3.1em;font-size:1.05rem;">' + zeit(rund5(x.t)) + '</b><span>' + (x.p ? '<b>' + x.n + '</b>' : x.n) + (x.auf ? ' kommt im ' + richtung(x.az) + ' über den Berg' : ' verschwindet im ' + richtung(x.az)) + '</span></li>'; }
  function drListe(L) { return '<ul style="list-style:none;margin:0;padding:0;">' + L.map(drZeile).join('') + '</ul>'; }
  var ms = sichtbar(null, 17.76, -29.0); // Zentrum der Milchstraße (Sgr A*)

  // Meteorströme – typische Daten laut IMO-Meteorstromkalender
  var STR = [['Quadrantiden', [12, 28], [1, 12], [1, 3]], ['Lyriden', [4, 14], [4, 30], [4, 22]], ['Eta-Aquariiden', [4, 19], [5, 28], [5, 6]],
    ['Perseiden', [7, 17], [8, 24], [8, 12]], ['Orioniden', [10, 2], [11, 7], [10, 21]], ['Leoniden', [11, 6], [11, 30], [11, 17]],
    ['Geminiden', [12, 4], [12, 20], [12, 14]], ['Ursiden', [12, 17], [12, 26], [12, 22]]];
  var Y = hier.getFullYear(), heute = echt(new Date(Y, hier.getMonth(), hier.getDate()));
  function dt(y, md) { return echt(new Date(y, md[0] - 1, md[1])); }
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
  var mn = basis.getTime() + 12 * 3600e3, frueh = DR.ev.filter(function (x) { return x.t < mn; }), spaet = DR.ev.filter(function (x) { return x.t >= mn; });
  h += k('⛰️ Wann kommt was über den Berg?', (DR.da.length ? 'Schon da, wenn es dunkel wird (' + zeit(rund5(dunkelA.getTime())) + '): <b>' + DR.da.join(', ') + '</b>' : 'Wenn es dunkel wird (' + zeit(rund5(dunkelA.getTime())) + '), steht noch kein Planet über dem Berg.')
    + '<div style="height:8px;"></div>' + (frueh.length ? drListe(frueh) : 'Bis Mitternacht ändert sich an der Bergkante nichts.')
    + (spaet.length ? '<details style="border-top:1px solid #334155;"><summary style="cursor:pointer;padding:10px 0;font-weight:700;">Nach Mitternacht (' + spaet.length + ')</summary>' + drListe(spaet) + '</details>' : '')
    + '<div style="font-size:.78rem;color:#94a3b8;margin-top:6px;">Mond und Planeten sind fett, dazu die hellsten Sterne. Auf fünf Minuten gerundet, berechnet mit dem Bergprofil der Alm. Bäume, Hausdach und Wolken sind nicht eingerechnet.</div>');
  h += k('🌠 Sternschnuppen', (aktiv.length ? 'Gerade aktiv: ' + aktiv.join(', ') : 'Gerade kein großer Strom aktiv – einzelne Sternschnuppen gibt es trotzdem jede Nacht.') + (naechster ? '<br>Nächster Höhepunkt: ' + naechster.n + ', um den ' + datum(naechster.p) : ''));
  // Band der Milchstraße: [Rektaszension h, Deklination °, Sternbild] alle 10° entlang der galaktischen Ebene; nur in der astronomischen Nacht und möglichst ohne Mond
  var BAND = [[17.79,-28.9,'Schütze'],[18.16,-20.3,'Schütze'],[18.48,-11.5,'Schild'],[18.79,-2.6,'Adler'],[19.09,6.3,'Adler'],[19.41,15.2,'Adler'],[19.75,24.0,'Füchschen'],[20.14,32.5,'Schwan'],[20.61,40.8,'Schwan'],[21.22,48.4,'Schwan'],[22.02,55.2,'Schwan'],[23.09,60.3,'Kepheus'],[0.46,62.9,'Kassiopeia'],[1.9,62.2,'Kassiopeia'],[3.16,58.4,'Kassiopeia'],[4.11,52.5,'Perseus'],[4.82,45.3,'Perseus'],[5.36,37.3,'Fuhrmann'],[5.79,28.9,'Fuhrmann'],[6.16,20.3,'Orion'],[6.48,11.5,'Einhorn'],[6.79,2.6,'Einhorn'],[7.1,-6.3,'Einhorn'],[7.41,-15.2,'Großer Hund'],[7.75,-24.0,'Achterdeck'],[8.14,-32.5,'Achterdeck']], bandT = '';
  if (nachtA && nachtE) {
    var bb = null, frei = null, freiBis = null, hell = A.Illumination('Moon', new Date((nachtA.getTime() + nachtE.getTime()) / 2)).phase_fraction > 0.15;
    for (var bt = nachtA.getTime(); bt <= nachtE.getTime(); bt += 15 * 60000) {
      var bd = new Date(bt), be = A.Equator('Moon', bd, O, true, true), ohne = !hell || A.Horizon(bd, O, be.ra, be.dec, 'normal').altitude < 0;
      if (ohne) { if (!frei) frei = bd; freiBis = bd; }
      BAND.forEach(function (p) { var z = A.Horizon(bd, O, p[0], p[1], 'normal'), w = z.altitude + (ohne ? 1000 : 0); if (!bb || w > bb.w) bb = { w: w, alt: z.altitude, az: z.azimuth, d: bd, n: p[2] }; });
    }
    bandT = 'Das Band ist das ganze Jahr zu sehen, bei klarem Himmel und ohne Mond. ' + (frei ? (hell ? 'Mondfrei und dunkel von ' + zeit(frei) + ' bis ' + zeit(freiBis) + '. ' : 'Der Mond stört heute kaum. ') : 'Heute steht der helle Mond die ganze Nacht am Himmel und überstrahlt es weitgehend. ')
      + 'Am höchsten steht es gegen ' + zeit(bb.d) + ': ' + (bb.alt > 75 ? 'fast senkrecht über dir' : Math.round(bb.alt) + '° hoch im ' + richtung(bb.az)) + ', beim Sternbild ' + bb.n + '.<br>';
  }
  h += k('✨ Milchstraße', bandT + '<b>Helles Zentrum:</b> ' + (ms ? 'Über 10° von ' + zeit(ms.von) + ' bis ' + zeit(ms.bis) + ', höchstens ' + Math.round(ms.best.alt) + '° im ' + richtung(ms.best.az) + ' – Berge im Süden können es verdecken.' : 'heute Nacht unter dem Horizont oder zu tief, es gehört zum Sommerhalbjahr.'));
  // Lohnt es sich heute Nacht? Mond (berechnet) + Wolken (DWD ICON über /api/wetter)
  var mondUeber = 0, nProben = 0;
  for (var tt = dunkelA.getTime(); tt <= dunkelE.getTime(); tt += 10 * 60000) {
    var dd = new Date(tt), me = A.Equator('Moon', dd, O, true, true), mh = A.Horizon(dd, O, me.ra, me.dec, 'normal');
    nProben++; if (mh.altitude > 0) mondUeber++;
  }
  var mondAnteil = nProben ? mondUeber / nProben : 0;
  var illD = Math.round(A.Illumination('Moon', new Date((dunkelA.getTime() + dunkelE.getTime()) / 2)).phase_fraction * 100);
  var mondStoert = mondAnteil > 0.25 && illD > 25;
  var mondText = mondAnteil === 0 ? 'Der Mond steht während der Dunkelheit unter dem Horizont.' : 'Der Mond ist zu ' + illD + ' % beleuchtet und ' + Math.round(mondAnteil * 100) + ' % der Dunkelheit über dem Horizont' + (mondStoert ? ': er hellt den Himmel merklich auf.' : '.');
  h += k('✅ Lohnt es sich heute Nacht?', '<div id="hn-urteil">Die Wolkenprognose wird geladen …</div><div style="font-size:.78rem;color:#94a3b8;margin-top:6px;">Regel: Ja = im Schnitt unter 30 % Wolken und kein störender Mond; eher nicht = über 60 % Wolken.</div>');
  h += '</div><p style="font-size:.8rem;color:#64748b;margin-top:8px;">Für die Nacht vom ' + datum(basis, true) + ' – live in deinem Browser berechnet für die Obere Firstalm (47,670° N, 11,854° O, 1.375 m) mit der Bibliothek astronomy-engine. Mondaufgang, Untergang und Sonnenzeiten gelten für freien Horizont, „Wann kommt was über den Berg?“ rechnet mit der Bergkante (Copernicus-Höhenmodell). Meteorstrom-Daten: typische Werte nach IMO, Höhepunkte schwanken um ±1 Tag.</p>';
  h += '<div style="margin-top:12px;background:#0f172a;color:#e2e8f0;border:1px solid #334155;border-radius:12px;padding:12px 14px;">'
    + '<div style="color:#93c5fd;font-weight:700;margin-bottom:6px;">⏱️ Die Nacht Stunde für Stunde</div><div id="hn-timeline" style="display:flex;gap:3px;overflow-x:auto;padding-bottom:4px;"></div>'
    + '<div style="font-size:.76rem;color:#94a3b8;margin-top:6px;">Je dunkler das Feld, desto tiefer steht die Sonne (schwarz = astronomische Nacht). 🌙 = Mond über dem Horizont. Zahl = Wolken in % (Modell, Deutscher Wetterdienst).</div></div>'
    + '<div style="margin-top:12px;background:#0f172a;color:#e2e8f0;border:1px solid #334155;border-radius:12px;padding:12px 14px;">'
    + '<div style="color:#93c5fd;font-weight:700;margin-bottom:6px;">📅 Heute, morgen oder übermorgen?</div><div id="hn-drei">Wird berechnet …</div></div>'
    + '<p style="margin:10px 0 0;"><button type="button" id="hn-teilen" style="padding:8px 14px;border-radius:8px;border:0;background:#1d4ed8;color:#fff;font-weight:700;cursor:pointer;">📤 Nachtprognose teilen</button> <span id="hn-teilen-info" style="font-size:.8rem;color:#64748b;"></span></p>';
  box.innerHTML = h;
  // --- Stundenleiste 18–6 Uhr und Drei-Nächte-Vergleich ---
  function sonnenHoehe(d) { var e = A.Equator('Sun', d, O, true, true); return A.Horizon(d, O, e.ra, e.dec, 'normal').altitude; }
  function mondHoehe(d) { var e = A.Equator('Moon', d, O, true, true); return A.Horizon(d, O, e.ra, e.dec, 'normal').altitude; }
  var stunden = [];
  for (var hh = 18; hh <= 30; hh++) { var sd = new Date(basis.getTime() + (hh - 12) * 3600e3); stunden.push({ d: sd, s: sonnenHoehe(sd), m: mondHoehe(sd) }); }
  var illHeute = Math.round(A.Illumination('Moon', stunden[6].d).phase_fraction * 100);
  function zeichneLeiste(idx) {
    var tl = document.getElementById('hn-timeline'); if (!tl) return;
    tl.innerHTML = stunden.map(function (x) {
      var bg = x.s > -6 ? '#64748b' : x.s > -12 ? '#334155' : x.s > -18 ? '#1e293b' : '#020617';
      var w = idx ? idx[schluessel(x.d)] : undefined;
      var wt = typeof w === 'number' ? Math.round(w) + '%' : '–';
      var wf = typeof w === 'number' ? (w < 30 ? '#86efac' : w > 60 ? '#fca5a5' : '#fde68a') : '#94a3b8';
      return '<div style="flex:1 0 34px;min-width:34px;background:' + bg + ';border-radius:6px;padding:4px 2px;text-align:center;font-size:.72rem;line-height:1.3;">'
        + '<div style="color:#cbd5e1;">' + zeit(x.d).slice(0, 2) + '</div><div style="height:16px;">' + (x.m > 0 ? '<span title="Mond ' + illHeute + ' %" style="opacity:' + Math.max(0.35, illHeute / 100) + ';">🌙</span>' : '') + '</div>'
        + '<div style="color:' + wf + ';font-weight:700;">' + wt + '</div></div>';
    }).join('');
  }
  function nacht(offset) {
    var b0 = new Date(basis.getTime() + offset * 864e5);
    var a = alt(-1, b0, -12), e = a ? alt(+1, a, -12) : null;
    if (!a || !e) return null;
    var up = 0, n = 0;
    for (var t = a.getTime(); t <= e.getTime(); t += 15 * 60000) { n++; if (mondHoehe(new Date(t)) > 0) up++; }
    var il = Math.round(A.Illumination('Moon', new Date((a.getTime() + e.getTime()) / 2)).phase_fraction * 100);
    return { b: b0, a: a, e: e, mondAnteil: n ? up / n : 0, ill: il };
  }
  var drei = [nacht(0), nacht(1), nacht(2)];
  var shareText = '';
  function zeichneDrei(idx) {
    var el = document.getElementById('hn-drei'); if (!el) return;
    var namen = ['Heute', 'Morgen', 'Übermorgen'], zeilen = [];
    drei.forEach(function (x, i) {
      if (!x) { zeilen.push('<li>' + namen[i] + ': es wird nicht richtig dunkel.</li>'); return; }
      var sum = 0, k = 0;
      if (idx) for (var t = x.a.getTime(); t <= x.e.getTime(); t += 3600e3) { var v = idx[schluessel(new Date(t))]; if (typeof v === 'number') { sum += v; k++; } }
      var w = k ? sum / k : null, stoert = x.mondAnteil > 0.25 && x.ill > 25;
      var ampel = w === null ? '⚪' : (w < 30 && !stoert) ? '🟢' : w > 60 ? '🔴' : '🟡';
      zeilen.push('<li style="margin:3px 0;">' + ampel + ' <b>' + namen[i] + '</b> (' + datum(x.b, true) + '): Wolken ' + (w === null ? 'unbekannt' : Math.round(w) + ' %')
        + ' · Mond ' + x.ill + ' %, ' + (x.mondAnteil === 0 ? 'unter dem Horizont' : Math.round(x.mondAnteil * 100) + ' % der Dunkelheit am Himmel') + '</li>');
      if (i === 0) shareText = 'Heute Nacht an der Oberen Firstalm: ' + ampel + ' Wolken ' + (w === null ? 'unbekannt' : Math.round(w) + ' %') + ', Mond ' + x.ill + ' % beleuchtet.';
    });
    el.innerHTML = '<ul style="list-style:none;margin:0;padding:0;">' + zeilen.join('') + '</ul><div style="font-size:.76rem;color:#94a3b8;margin-top:4px;">Gleiche Regel wie oben, jeweils für die Zeit, in der die Sonne mehr als 12° unter dem Horizont steht. Prognosen für übermorgen sind deutlich unsicherer.</div>';
  }
  zeichneLeiste(null); zeichneDrei(null);
  var tb = document.getElementById('hn-teilen');
  if (tb) tb.addEventListener('click', function () {
    var url = location.origin + '/content/sternenhimmel/index.html#heute';
    var txt = (shareText || 'Sternenhimmel an der Oberen Firstalm') + ' ' + url;
    var info = document.getElementById('hn-teilen-info');
    if (navigator.share) navigator.share({ title: 'Sternenhimmel heute', text: txt }).catch(function () {});
    else if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { info.textContent = 'Text kopiert.'; }, function () { info.textContent = txt; });
    else info.textContent = txt;
  });
  var urteil = document.getElementById('hn-urteil');
  function zeigeUrteil(wolken) {
    var farbe, kopf, grund = [mondText];
    if (wolken === null) { kopf = '🟡 Wolken unbekannt'; grund.push('Die Wolkenprognose konnte nicht geladen werden: bitte die <a href="/wetter-webcams.html" style="color:#93c5fd;">Wetterseite</a> prüfen.'); }
    else {
      grund.push('Wolken im Schnitt ' + Math.round(wolken) + ' % während der Dunkelheit (Modellprognose, <a href="https://www.dwd.de/" target="_blank" rel="noopener" style="color:#93c5fd;">Deutscher Wetterdienst</a>).');
      if (wolken < 30 && !mondStoert) kopf = '🟢 Ja, es lohnt sich.';
      else if (wolken > 60) kopf = '🔴 Eher nicht: zu viele Wolken.';
      else kopf = '🟡 Bedingt' + (wolken >= 30 ? ' (Wolken)' : '') + (mondStoert ? ' (Mond)' : '') + '.';
    }
    urteil.innerHTML = '<strong>' + kopf + '</strong><br>' + grund.join('<br>') + (MESS_TXT ? '<br><span style="font-size:.92em;">' + MESS_TXT + '</span>' : ''); URTEIL_DA = true;
  }
  var MESS_TXT = '', URTEIL_DA = false;
  // Gemessen vor Modell: steckt der Brecherspitz (1.625 m) gerade in Wolken? (LfU-Station, über /api/brecherspitz)
  if (typeof fetch === 'function' && urteil) fetch('/api/brecherspitz').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    var F = d && d.feuchte || [], f = F[0]; if (!f || Date.now() - new Date(f.zeit + ':00+01:00').getTime() > 3 * 3600e3) return;
    var txt = f.wert >= 97 ? '📡 Gemessen um ' + f.zeit.slice(11) + ' Uhr: Der Brecherspitz steckt gerade in Wolken (Luftfeuchte ' + Math.round(f.wert) + ' %). Ein Blick auf die <a href="/wetter-webcams.html#webcams" style="color:#93c5fd;">Webcam der Firstalm</a> zeigt, ob auch die Alm im Nebel liegt.'
      : f.wert <= 85 ? '📡 Gemessen um ' + f.zeit.slice(11) + ' Uhr: Am Brecherspitz ist die Luft trocken (' + Math.round(f.wert) + ' %) – kein Nebel am Gipfel.' : '';
    MESS_TXT = txt; if (txt && URTEIL_DA) urteil.insertAdjacentHTML('beforeend', '<br><span style="font-size:.92em;">' + txt + '</span>');
  }).catch(function () {});
  var fmt = new Intl.DateTimeFormat('sv-SE', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', hourCycle: 'h23' });
  function schluessel(d) { var s = fmt.format(d); return s.replace(' ', 'T').slice(0, 13) + ':00'; }
  var gesamtDunkel = (dunkelE.getTime() - dunkelA.getTime()) / 3600e3;
  if (!(gesamtDunkel > 0)) { urteil.textContent = 'Heute Nacht wird es nicht richtig dunkel.'; }
  else if (typeof fetch === 'function') {
    fetch('/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&hourly=cloud_cover&timezone=Europe%2FBerlin&past_days=1&forecast_days=4')
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) {
        var idx = {}; (j.hourly.time || []).forEach(function (t, i) { idx[t] = j.hourly.cloud_cover[i]; });
        var sum = 0, n = 0;
        for (var t = dunkelA.getTime(); t <= dunkelE.getTime(); t += 3600e3) { var v = idx[schluessel(new Date(t))]; if (typeof v === 'number') { sum += v; n++; } }
        zeigeUrteil(n ? sum / n : null);
        zeichneLeiste(idx); zeichneDrei(idx);
      }).catch(function () { zeigeUrteil(null); });
  } else zeigeUrteil(null);
})();
