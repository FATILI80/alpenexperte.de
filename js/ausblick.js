/* Ausblick: Blick in eine Himmelsrichtung (Süden, Westen, Norden, Osten) mit Horizont.
   Sterne und Sternbild-Linien: Daten von D3-Celestial (BSD-3, siehe /js/vendor/celestial/LICENSE), Sonne/Mond/Planeten: astronomy-engine (MIT).
   Standort Obere Firstalm (47.6701 N, 11.8540 E). Stereografische Projektion, Höhe der Bildmitte 30°, ca. 100° Blickfeld.
   Alles wird im Browser gerechnet, es werden keine Daten an Dritte gesendet. Präzession der Sterne ist nicht eingerechnet (ca. 0,4°). */
(function () {
  var box = document.getElementById('ausblick-box');
  if (!box || typeof Astronomy === 'undefined') return;
  var A = Astronomy, LAT = 47.6701, LON = 11.8540, RAD = Math.PI / 180;
  var O = new A.Observer(LAT, LON, 1375);
  var cv = document.getElementById('ausblick-canvas'), ctx = cv.getContext('2d'), txt = document.getElementById('ausblick-text');
  var DATA = '/js/vendor/celestial/data/';
  var sterne = null, linien = null, az0 = 180, ALT0 = 30, HFOV = 100, handy = false, hook = null;
  var NAMEN = { 0: 'Norden', 90: 'Osten', 180: 'Süden', 270: 'Westen' };
  var PLAN = [['Mercury', 'Merkur', '#d8c9a8'], ['Venus', 'Venus', '#fff6c8'], ['Mars', 'Mars', '#ff8a5c'], ['Jupiter', 'Jupiter', '#ffe0a0'], ['Saturn', 'Saturn', '#e8d49a']];

  // Rektaszension/Deklination (Grad) -> Höhe/Azimut (Grad, Azimut von Norden über Osten)
  function altaz(ra, dec, lst) {
    var H = (lst - ra) * RAD, d = dec * RAD, p = LAT * RAD;
    var sa = Math.sin(d) * Math.sin(p) + Math.cos(d) * Math.cos(p) * Math.cos(H);
    var alt = Math.asin(Math.max(-1, Math.min(1, sa)));
    var az = Math.atan2(-Math.sin(H) * Math.cos(d), Math.sin(d) * Math.cos(p) - Math.cos(d) * Math.sin(p) * Math.cos(H));
    return [alt / RAD, ((az / RAD) % 360 + 360) % 360];
  }
  window.ausblickSetView = function (a, alt, fov, an) { az0 = a; ALT0 = alt; HFOV = fov; handy = !!an; zeichne(); };
  window.ausblickHook = function (fn) { hook = fn; };
  window.ausblickAltAz = function (raDeg, decDeg, date) { return altaz(raDeg, decDeg, (A.SiderealTime(date) * 15 + LON) % 360); };

  function lade(url) { return fetch(url).then(function (r) { if (!r.ok) throw new Error(url); return r.json(); }); }

  var W, Hh, R;
  function proj(alt, az) {
    var a = alt * RAD, a0 = ALT0 * RAD, dz = (az - az0) * RAD;
    var c = Math.sin(a0) * Math.sin(a) + Math.cos(a0) * Math.cos(a) * Math.cos(dz);
    if (c < -0.8) return null;
    var k = 2 / (1 + c);
    return [W / 2 + R * k * Math.cos(a) * Math.sin(dz), Hh / 2 - R * k * (Math.cos(a0) * Math.sin(a) - Math.sin(a0) * Math.cos(a) * Math.cos(dz))];
  }

  function zeichne() {
    if (!sterne) return;
    var dpr = window.devicePixelRatio || 1, cssW = Math.max(260, Math.min(box.clientWidth || 600, 720));
    var cssH = Math.round(cssW * (cssW < 480 ? 0.95 : 0.62));
    cv.width = Math.round(cssW * dpr); cv.height = Math.round(cssH * dpr); cv.style.height = cssH + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    W = cssW; Hh = cssH; R = (W / 2) / (2 * Math.tan(HFOV / 4 * RAD));
    var jetzt = new Date(), lst = (A.SiderealTime(jetzt) * 15 + LON) % 360;
    var sunEq = A.Equator('Sun', jetzt, O, true, true), sun = altaz(sunEq.ra * 15, sunEq.dec, lst);
    var sa = sun[0];
    // Himmelsfarbe nach Sonnenhöhe
    var g = ctx.createLinearGradient(0, 0, 0, Hh);
    if (sa > 0) { g.addColorStop(0, '#4f86c6'); g.addColorStop(1, '#9cc3e8'); }
    else if (sa > -6) { g.addColorStop(0, '#1c3a73'); g.addColorStop(1, '#5a6fa0'); }
    else if (sa > -12) { g.addColorStop(0, '#0f1d45'); g.addColorStop(1, '#2a3a6a'); }
    else { g.addColorStop(0, '#070c20'); g.addColorStop(1, '#141f46'); }
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, Hh);
    var sicht = Math.max(0, Math.min(1, (-sa - 4) / 8)); // Sterne erst bei dunklerem Himmel
    // Sternbild-Linien
    if (sicht > 0 && linien) {
      ctx.strokeStyle = 'rgba(140,170,230,' + (0.35 * sicht).toFixed(2) + ')'; ctx.lineWidth = 1;
      linien.features.forEach(function (f) {
        f.geometry.coordinates.forEach(function (ln) {
          ctx.beginPath(); var vorher = null;
          ln.forEach(function (pt) {
            var aa = altaz(pt[0], pt[1], lst), p = aa[0] > -1 ? proj(aa[0], aa[1]) : null;
            if (p && vorher && Math.abs(p[0] - vorher[0]) < W && Math.abs(p[1] - vorher[1]) < Hh) { ctx.lineTo(p[0], p[1]); }
            else if (p) { ctx.moveTo(p[0], p[1]); }
            vorher = p;
          });
          ctx.stroke();
        });
      });
    }
    // Sterne
    if (sicht > 0) {
      sterne.features.forEach(function (f) {
        var m = f.properties.mag; if (m > 5.4) return;
        var c = f.geometry.coordinates, aa = altaz(c[0], c[1], lst); if (aa[0] < 0) return;
        var p = proj(aa[0], aa[1]); if (!p || p[0] < -5 || p[0] > W + 5 || p[1] < -5 || p[1] > Hh + 5) return;
        var bv = parseFloat(f.properties.bv); var col = bv < 0.3 ? '210,225,255' : bv < 0.9 ? '255,255,255' : '255,220,170';
        var r = Math.max(0.6, 0.45 * (6.2 - m) * 0.62 + 0.25);
        ctx.fillStyle = 'rgba(' + col + ',' + Math.min(1, (0.55 + (5.4 - m) * 0.12) * sicht).toFixed(2) + ')';
        ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 6.2832); ctx.fill();
      });
    }
    // Planeten, Mond, Sonne
    var sichtbar = [], objekte = [];
    function marke(alt, az, farbe, r, name) {
      if (alt > -1.5) objekte.push([name, alt, az]);
      if (alt < -1.5) return; var p = proj(alt, az); if (!p || p[0] < -10 || p[0] > W + 10 || p[1] < -10 || p[1] > Hh + 10) return;
      ctx.fillStyle = farbe; ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 6.2832); ctx.fill();
      ctx.font = '600 12px Helvetica,Arial,sans-serif'; ctx.fillStyle = 'rgba(255,255,255,0.92)'; ctx.fillText(name, p[0] + r + 4, p[1] + 4);
      sichtbar.push(name);
    }
    PLAN.forEach(function (pl) {
      var eq = A.Equator(pl[0], jetzt, O, true, true), aa = altaz(eq.ra * 15, eq.dec, lst); marke(aa[0], aa[1], pl[2], 3.4, pl[1]);
    });
    var mEq = A.Equator('Moon', jetzt, O, true, true), mAa = altaz(mEq.ra * 15, mEq.dec, lst);
    var ill = Math.round(A.Illumination('Moon', jetzt).phase_fraction * 100);
    marke(mAa[0], mAa[1], '#f3f1e2', 7, 'Mond');
    marke(sun[0], sun[1], '#ffd84a', 8, 'Sonne');
    if (hook && handy) hook({ ctx: ctx, proj: proj, altaz: altaz, lst: lst, jetzt: jetzt, W: W, H: Hh, objekte: objekte, az0: az0, alt0: ALT0, sicht: sicht, sunAlt: sa });
    // Boden und Horizont
    var pts = [];
    for (var d = -150; d <= 150; d += 3) { var q = proj(0, az0 + d); if (q) pts.push(q); }
    if (pts.length > 1 && !handy) {
      ctx.beginPath(); ctx.moveTo(pts[0][0], Hh + 20);
      pts.forEach(function (q) { ctx.lineTo(q[0], q[1]); });
      ctx.lineTo(pts[pts.length - 1][0], Hh + 20); ctx.closePath();
      ctx.fillStyle = '#04060d'; ctx.fill();
    }
    if (pts.length > 1) {
      ctx.beginPath(); pts.forEach(function (q, i) { if (i) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]); });
      ctx.strokeStyle = 'rgba(160,185,235,0.55)'; ctx.lineWidth = 1.2; ctx.stroke();
    }
    // Himmelsrichtungen am Horizont
    ctx.font = '700 13px Helvetica,Arial,sans-serif'; ctx.fillStyle = '#c9c9a0'; ctx.textAlign = 'center';
    [[0, 'N'], [45, 'NO'], [90, 'O'], [135, 'SO'], [180, 'S'], [225, 'SW'], [270, 'W'], [315, 'NW']].forEach(function (r) {
      var p = proj(0, r[0]); if (p && p[0] > 8 && p[0] < W - 8) ctx.fillText(r[1], p[0], Math.min(Hh - 6, p[1] + 18));
    });
    ctx.textAlign = 'start';
    var zeit = jetzt.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' });
    var t = 'Blick nach ' + (NAMEN[az0] || '') + ', Stand ' + zeit + ' Uhr. Mond ' + ill + ' % beleuchtet' + (mAa[0] > 0 ? ', über dem Horizont' : ', unter dem Horizont') + '.';
    if (sa > -6) t += ' Die Sonne steht ' + (sa > 0 ? 'über dem Horizont' : 'knapp darunter') + ': Sterne sind jetzt nicht oder kaum zu sehen.';
    else if (sa > -12) t += ' Die Dämmerung läuft noch, nur die hellsten Sterne sind zu sehen.';
    if (!handy) txt.textContent = t;
  }

  function knopf(az) {
    az0 = az; zeichne();
    box.querySelectorAll('.ausblick-knopf').forEach(function (b) {
      var an = parseInt(b.getAttribute('data-az'), 10) === az;
      b.style.background = an ? '#1f5130' : '#fff'; b.style.color = an ? '#fff' : '#1f5130';
    });
  }
  box.querySelectorAll('.ausblick-knopf').forEach(function (b) { b.addEventListener('click', function () { knopf(parseInt(b.getAttribute('data-az'), 10)); }); });

  var gestartet = false;
  window.ausblickStart = function () { start(); };
  function start() {
    if (gestartet) return; gestartet = true;
    Promise.all([lade(DATA + 'stars.6.json'), lade(DATA + 'constellations.lines.json')]).then(function (r) {
      sterne = r[0]; linien = r[1]; zeichne();
      setInterval(zeichne, 60000);
      window.addEventListener('resize', function () { zeichne(); });
    }).catch(function () { txt.textContent = 'Die Sterndaten konnten nicht geladen werden.'; });
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { o.disconnect(); start(); } }, { rootMargin: '300px' }).observe(box);
  } else start();
})();
