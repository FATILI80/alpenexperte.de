/* Handy-Modus für die Blick-Ansicht: Der Lagesensor des Handys (Kompass + Neigung) bestimmt, wohin die Rückseite zeigt;
   die Karte zeigt genau diesen Himmelsausschnitt. Kein Kamerabild, keine Daten verlassen das Gerät.
   Der Kompass ist ungenau (oft 5-15 Grad): Deshalb gibt es eine Eichung auf ein bekanntes Objekt (z. B. Polarstern).
   Sternpositionen: Hipparcos-Daten aus D3-Celestial (BSD-3); Namen und Gruppen von Hand zugeordnet und gegen den Katalog geprüft. */
(function () {
  var box = document.getElementById('ausblick-box'), btn = document.getElementById('handy-start');
  if (!box || !btn || typeof Astronomy === 'undefined') return;
  var RAD = Math.PI / 180, cv = document.getElementById('ausblick-canvas'), txt = document.getElementById('ausblick-text');
  var panel = document.getElementById('handy-panel'), sel = document.getElementById('handy-ziel'), eich = document.getElementById('handy-eichen'), stopp = document.getElementById('handy-stop');
  var STERNE = [["Sirius", 101.2872, -16.7161, -1.44, ""], ["Arktur", 213.9153, 19.1824, -0.05, ""], ["Wega", 279.2347, 38.7837, 0.03, "Sommerdreieck"], ["Capella", 79.1723, 45.998, 0.08, ""], ["Rigel", 78.6345, -8.2016, 0.18, "Orion"], ["Prokyon", 114.8255, 5.225, 0.4, ""], ["Beteigeuze", 88.7929, 7.4071, 0.45, "Orion"], ["Atair", 297.6958, 8.8683, 0.76, "Sommerdreieck"], ["Aldebaran", 68.9802, 16.5093, 0.87, ""], ["Spika", 201.2982, -11.1613, 0.98, ""], ["Antares", 247.3519, -26.432, 1.06, ""], ["Pollux", 116.329, 28.0262, 1.16, "Zwillinge"], ["Kastor", 113.6494, 31.8883, 1.58, "Zwillinge"], ["Fomalhaut", 344.4127, -29.6222, 1.17, ""], ["Deneb", 310.358, 45.2803, 1.25, "Sommerdreieck"], ["Regulus", 152.093, 11.9672, 1.36, ""], ["Polarstern", 37.9545, 89.2641, 1.97, ""], ["Bellatrix", 81.2828, 6.3497, 1.64, "Orion"], ["Mintaka", 83.0017, -0.2991, 2.25, "Gürtel des Orion"], ["Alnilam", 84.0534, -1.2019, 1.69, "Gürtel des Orion"], ["Alnitak", 85.1897, -1.9426, 1.74, "Gürtel des Orion"], ["Saiph", 86.9391, -9.6696, 2.07, "Orion"], ["Dubhe", 165.932, 61.751, 1.81, "Großer Wagen"], ["Merak", 165.4603, 56.3824, 2.34, "Großer Wagen"], ["Phekda", 178.4577, 53.6948, 2.41, "Großer Wagen"], ["Megrez", 183.8565, 57.0326, 3.32, "Großer Wagen"], ["Alioth", 193.5073, 55.9598, 1.76, "Großer Wagen"], ["Mizar", 200.9814, 54.9254, 2.23, "Großer Wagen"], ["Benetnasch", 206.8852, 49.3133, 1.85, "Großer Wagen"], ["Schedir", 10.1268, 56.5373, 2.24, "Kassiopeia"], ["Caph", 2.2945, 59.1498, 2.28, "Kassiopeia"], ["Gamma Cas", 14.1772, 60.7167, 2.15, "Kassiopeia"], ["Ruchbah", 21.454, 60.2353, 2.66, "Kassiopeia"], ["Alcyone", 56.8712, 24.1051, 2.85, "Plejaden"], ["Algol", 47.0422, 40.9556, 2.09, ""], ["Hamal", 31.7934, 23.4624, 2.01, ""], ["Alpheratz", 2.0969, 29.0904, 2.07, ""], ["Mirfak", 51.0807, 49.8612, 1.79, ""], ["Elnath", 81.573, 28.6075, 1.65, ""], ["Menkalinan", 89.8822, 44.9474, 1.9, ""], ["Alhena", 99.4279, 16.3993, 1.93, ""], ["Adhara", 104.6565, -28.9721, 1.5, ""], ["Denebola", 177.2649, 14.5721, 2.14, ""], ["Algieba", 154.9931, 19.8415, 2.01, ""], ["Alphard", 141.8968, -8.6586, 1.99, ""], ["Albireo", 292.6803, 27.9597, 3.05, ""], ["Sadr", 305.5571, 40.2567, 2.23, ""], ["Kochab", 222.6764, 74.1555, 2.07, "Kleiner Wagen"], ["Enif", 326.0465, 9.875, 2.38, ""], ["Markab", 346.1902, 15.2053, 2.49, "Herbstviereck"], ["Scheat", 345.9436, 28.0828, 2.44, "Herbstviereck"], ["Algenib", 3.309, 15.1836, 2.83, "Herbstviereck"], ["Alphekka", 233.672, 26.7147, 2.22, ""]];
  var DSO = [['Plejaden', 56.75, 24.12], ['Orionnebel', 83.82, -5.39], ['Andromeda-Galaxie', 10.68, 41.27]];
  var zeichTimer = null, an = false, v = null, off = 0, letzt = 0, evTimer = null, gesehen = false, aktuell = { az: 0, alt: 30 }, hinweis = '';
  var SEKTOR = ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten'];
  function richtung(az) { return SEKTOR[Math.round(((az % 360) + 360) % 360 / 45) % 8]; }

  // Zeigerichtung der Handy-Rückseite aus alpha/beta/gamma (W3C: x Ost, y Nord, z oben)
  function zeiger(a, b, g) {
    a *= RAD; b *= RAD; g *= RAD;
    var sA = Math.sin(a), cA = Math.cos(a), sB = Math.sin(b), cB = Math.cos(b), sG = Math.sin(g), cG = Math.cos(g);
    return [-(cG * sA * sB + cA * sG), -(sA * sG - cA * cG * sB), -cB * cG];
  }
  function ereignis(e) {
    if (e.alpha == null || e.beta == null || e.gamma == null) return;
    gesehen = true;
    var z = zeiger(e.alpha, e.beta, e.gamma);
    v = v ? [v[0] * 0.8 + z[0] * 0.2, v[1] * 0.8 + z[1] * 0.2, v[2] * 0.8 + z[2] * 0.2] : z;
    var n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) || 1;
    var alt = Math.asin(Math.max(-1, Math.min(1, v[2] / n))) / RAD;
    var az = Math.atan2(v[0], v[1]) / RAD;
    aktuell = { az: ((az + off) % 360 + 360) % 360, alt: alt };
    var t = Date.now();
    if (t - letzt < 90) { if (!zeichTimer) zeichTimer = setTimeout(zeichneAnsicht, 90); return; }
    zeichneAnsicht();
  }
  function zeichneAnsicht() {
    zeichTimer = null; letzt = Date.now();
    if (an) window.ausblickSetView(aktuell.az, Math.max(-10, Math.min(90, aktuell.alt)), 60, true);
  }
  function winkel(alt1, az1, alt2, az2) {
    var a = alt1 * RAD, b = alt2 * RAD, d = (az1 - az2) * RAD;
    return Math.acos(Math.max(-1, Math.min(1, Math.sin(a) * Math.sin(b) + Math.cos(a) * Math.cos(b) * Math.cos(d)))) / RAD;
  }
  function ziele(ctxd) {
    var L = [], lst = (Astronomy.SiderealTime(ctxd.jetzt) * 15 + 11.854) % 360;
    STERNE.forEach(function (s) { var aa = ctxd.altaz(s[1], s[2], lst); L.push({ n: s[0], g: s[4], m: s[3], alt: aa[0], az: aa[1], stern: true }); });
    DSO.forEach(function (d) { var aa = ctxd.altaz(d[1], d[2], lst); L.push({ n: d[0], g: '', m: 99, alt: aa[0], az: aa[1], dso: true }); });
    ctxd.objekte.forEach(function (o) { L.push({ n: o[0], g: '', m: -5, alt: o[1], az: o[2], koerper: true }); });
    return L;
  }
  var cacheZiele = [];
  window.ausblickHook(function (c) {
    var ctx = c.ctx, L = ziele(c); cacheZiele = L;
    // Namen der hellen Sterne im Bild
    ctx.font = '600 11px Helvetica,Arial,sans-serif'; ctx.textAlign = 'left';
    L.forEach(function (o) {
      if (o.alt < 0 || o.koerper) return;
      var p = c.proj(o.alt, o.az); if (!p || p[0] < 4 || p[0] > c.W - 40 || p[1] < 10 || p[1] > c.H - 6) return;
      if (o.dso) { ctx.strokeStyle = 'rgba(160,200,255,0.8)'; ctx.beginPath(); ctx.arc(p[0], p[1], 7, 0, 6.2832); ctx.stroke(); }
      ctx.fillStyle = 'rgba(200,220,255,0.85)'; ctx.fillText(o.n, p[0] + 6, p[1] - 5);
    });
    // Fadenkreuz
    ctx.strokeStyle = 'rgba(255,90,90,0.9)'; ctx.lineWidth = 1.5;
    var x = c.W / 2, y = c.H / 2;
    ctx.beginPath(); ctx.arc(x, y, 14, 0, 6.2832); ctx.moveTo(x - 24, y); ctx.lineTo(x - 8, y); ctx.moveTo(x + 8, y); ctx.lineTo(x + 24, y); ctx.moveTo(x, y - 24); ctx.lineTo(x, y - 8); ctx.moveTo(x, y + 8); ctx.lineTo(x, y + 24); ctx.stroke();
    // nächstes Objekt (Sterne bis Helligkeit 3,5, alle Körper)
    var best = null;
    L.forEach(function (o) {
      if (o.alt < -1 || (o.stern && o.m > 3.6)) return;
      var d = winkel(c.alt0, c.az0, o.alt, o.az); if (best === null || d < best.d) best = { d: d, o: o };
    });
    var t = 'Du zeigst nach ' + richtung(c.az0) + ', ' + Math.round(c.alt0) + '° über dem Horizont.';
    if (c.alt0 < -2) t = 'Das Handy zeigt unter den Horizont. Bitte nach oben halten.';
    else if (best && best.d < 6) t += ' Nächstes Objekt: ' + best.o.n + (best.o.g ? ' (' + best.o.g + ')' : '') + ', ' + best.d.toFixed(1).replace('.', ',') + '° entfernt.';
    else t += ' In der Nähe des Fadenkreuzes ist kein heller Stern.';
    if (c.sunAlt > -6) t += ' Die Sonne steht hoch: Sterne sind jetzt nicht zu sehen.';
    txt.textContent = t + (hinweis ? ' ' + hinweis : '');
  });

  function fuelleZiele() {
    var L = cacheZiele.filter(function (o) { return o.alt > 8 && (o.koerper || (o.stern && o.m < 1.3) || o.n === 'Polarstern'); });
    var vorh = sel.value; sel.innerHTML = '';
    L.forEach(function (o) { var op = document.createElement('option'); op.value = o.n; op.textContent = o.n; sel.appendChild(op); });
    if (vorh) sel.value = vorh;
  }
  function eichen() {
    if (!v) return;
    var o = cacheZiele.filter(function (q) { return q.n === sel.value; })[0]; if (!o) return;
    var n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) || 1, roh = Math.atan2(v[0], v[1]) / RAD;
    off = o.az - roh; hinweis = 'Geeicht auf ' + o.n + '.';
  }
  function ein() {
    if (an) return; an = true; gesehen = false;
    var ev = ('ondeviceorientationabsolute' in window) ? 'deviceorientationabsolute' : 'deviceorientation';
    window.addEventListener(ev, ereignis, true);
    if (ev === 'deviceorientationabsolute') window.addEventListener('deviceorientation', function f(e) { if (!gesehen) { window.removeEventListener('deviceorientation', f, true); window.addEventListener('deviceorientation', ereignis, true); } }, true);
    panel.style.display = 'block'; btn.style.display = 'none';
    window.ausblickStart(); window.ausblickSetView(180, 30, 60, true);
    hinweis = 'Noch nicht geeicht: Richte das Handy auf ein bekanntes Objekt und tippe „Eichen“.';
    box.querySelectorAll('.ausblick-knopf').forEach(function (b) { b.style.display = 'none'; });
    evTimer = setTimeout(function () { if (!gesehen) { txt.textContent = 'Dein Gerät liefert keine Sensordaten. Der Handy-Modus braucht ein Handy mit Kompass und Lagesensor (und eine Erlaubnis im Browser).'; } }, 2500);
    var iv = setInterval(function () { if (!an) { clearInterval(iv); return; } fuelleZiele(); }, 2000); setTimeout(fuelleZiele, 800);
  }
  function aus() {
    an = false; v = null; off = 0; hinweis = '';
    window.removeEventListener('deviceorientationabsolute', ereignis, true); window.removeEventListener('deviceorientation', ereignis, true);
    window.ausblickSetView(180, 30, 100, false); panel.style.display = 'none'; btn.style.display = '';
    box.querySelectorAll('.ausblick-knopf').forEach(function (b) { b.style.display = ''; });
  }
  btn.addEventListener('click', function () {
    var D = window.DeviceOrientationEvent;
    if (D && typeof D.requestPermission === 'function') {
      D.requestPermission().then(function (r) { if (r === 'granted') ein(); else txt.textContent = 'Ohne Erlaubnis für Bewegungssensoren geht der Handy-Modus nicht.'; }).catch(function () { txt.textContent = 'Die Sensor-Erlaubnis konnte nicht angefragt werden.'; });
    } else ein();
  });
  eich.addEventListener('click', eichen); stopp.addEventListener('click', aus);
  window.handyTest = { zeiger: zeiger, ereignis: ereignis };
})();
