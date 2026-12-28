/* alpenexperte.de – 3D-Ansicht und Tourenflug
 * Gelände: Mapterhorn (Terrarium, u. a. DGM1 Bayern + Copernicus GLO-30), Luftbild: Copernicus Sentinel-2 via Mapterhorn
 * Bibliothek: MapLibre GL JS (lokal in /vendor). Lädt erst nach Klick.
 * Aufruf: <div class="flug3d" data-geojson="/content/gravel/geojson/F09_gravel.geojson"
 *              data-titel="Firstalm → Elendsattel" data-start="Obere Firstalm" data-ziel="Elendsattel"></div>
 */
(function () {
  'use strict';
  var V = '/vendor/maplibre-gl-5.24.2/';
  var BLAU = '#2563eb', ORANGE = '#ea580c';

  function lade(src, css) {
    return new Promise(function (ok, fehler) {
      var e = document.createElement(css ? 'link' : 'script');
      if (css) { e.rel = 'stylesheet'; e.href = src; } else { e.src = src; }
      e.onload = ok; e.onerror = fehler; document.head.appendChild(e);
    });
  }
  function hav(a, b) {
    var R = 6371000, r = Math.PI / 180, p1 = a[1] * r, p2 = b[1] * r, dp = p2 - p1, dl = (b[0] - a[0]) * r;
    return 2 * R * Math.asin(Math.sqrt(Math.sin(dp / 2) * Math.sin(dp / 2) + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) * Math.sin(dl / 2)));
  }
  function peil(a, b) {
    var r = Math.PI / 180, y = Math.sin((b[0] - a[0]) * r) * Math.cos(b[1] * r),
      x = Math.cos(a[1] * r) * Math.sin(b[1] * r) - Math.sin(a[1] * r) * Math.cos(b[1] * r) * Math.cos((b[0] - a[0]) * r);
    return (Math.atan2(y, x) / r + 360) % 360;
  }
  function fmt(n, d) { return n.toFixed(d || 0).replace('.', ','); }
  function tausend(n) { return Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }

  /* Spur aufbereiten: Distanzen, geglättete Höhe, Abschnitte rauf/runter */
  function spur(coords) {
    var d = [0], i;
    for (i = 1; i < coords.length; i++) d.push(d[i - 1] + hav(coords[i - 1], coords[i]));
    var h = coords.map(function (c) { return c[2] || 0; }), hs = [];
    for (i = 0; i < coords.length; i++) { // Höhe über ±150 m glätten
      var s = 0, n = 0;
      for (var j = i; j >= 0 && d[i] - d[j] <= 150; j--) { s += h[j]; n++; }
      for (j = i + 1; j < coords.length && d[j] - d[i] <= 150; j++) { s += h[j]; n++; }
      hs.push(s / n);
    }
    var auf = 0, ab = 0;
    for (i = 1; i < hs.length; i++) { var dh = hs[i] - hs[i - 1]; if (dh > 0) auf += dh; else ab -= dh; }
    // Abschnitte: Richtung nach Höhenänderung über die nächsten ~300 m
    var teile = [], akt = null;
    for (i = 0; i < coords.length - 1; i++) {
      var k = i; while (k < coords.length - 1 && d[k] - d[i] < 300) k++;
      var rauf = hs[k] - hs[i] >= 0;
      if (!akt || akt.rauf !== rauf) { if (akt) teile.push(akt); akt = { rauf: rauf, c: [coords[i]] }; }
      akt.c.push(coords[i + 1]);
    }
    if (akt) teile.push(akt);
    return { c: coords, d: d, h: hs, L: d[d.length - 1], auf: auf, ab: ab, teile: teile,
      min: Math.min.apply(null, hs), max: Math.max.apply(null, hs) };
  }
  function punktBei(S, m) {
    var lo = 0, hi = S.d.length - 1;
    while (hi - lo > 1) { var mi = (lo + hi) >> 1; if (S.d[mi] < m) lo = mi; else hi = mi; }
    var t = (m - S.d[lo]) / ((S.d[hi] - S.d[lo]) || 1), a = S.c[lo], b = S.c[hi];
    return { p: [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t], h: S.h[lo] + (S.h[hi] - S.h[lo]) * t, i: lo };
  }

  function profilSVG(S) {
    var W = 300, H = 46, pts = [];
    for (var i = 0; i < S.c.length; i += Math.max(1, Math.floor(S.c.length / 150))) {
      pts.push((W * S.d[i] / S.L).toFixed(1) + ',' + (H - 4 - (H - 8) * (S.h[i] - S.min) / ((S.max - S.min) || 1)).toFixed(1));
    }
    return '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none" style="width:100%;height:46px;display:block">' +
      '<polygon points="0,' + H + ' ' + pts.join(' ') + ' ' + W + ',' + H + '" fill="rgba(255,255,255,.28)"/>' +
      '<polyline points="' + pts.join(' ') + '" fill="none" stroke="#fff" stroke-width="1.6"/>' +
      '<line class="f3-cur" x1="0" x2="0" y1="0" y2="' + H + '" stroke="#fde047" stroke-width="2"/></svg>';
  }

  function spurFarbe(q) {
    q = Math.max(0.0001, Math.min(0.9999, q));
    return ['step', ['line-progress'], '#fde047', q, 'rgba(253,224,71,0)'];
  }

  function baue(box) {
    var url = box.getAttribute('data-geojson'), titel = box.getAttribute('data-titel') || '',
      start = box.getAttribute('data-start') || 'Start', ziel = box.getAttribute('data-ziel') || 'Ziel',
      quelle = box.getAttribute('data-quelle') || 'BRouter, Daten', richtung = box.getAttribute('data-richtung');
    box.innerHTML = '<style>.f3-wrap:fullscreen{border-radius:0!important}</style><div class="f3-wrap" style="position:relative;height:min(78vh,620px);min-height:420px;border-radius:14px;overflow:hidden;background:#dfe4ea">' +
      '<div class="f3-map" style="position:absolute;inset:0"></div>' +
      '<div class="f3-kopf" style="position:absolute;left:12px;right:60px;top:10px;pointer-events:none;color:#0f172a;text-shadow:0 1px 3px rgba(255,255,255,.9)">' +
      '<div style="font:800 1.25rem/1.15 system-ui,sans-serif">' + titel + '</div><div class="f3-eck" style="font:700 .95rem system-ui,sans-serif;margin-top:3px"></div></div>' +
      '<div class="f3-hud" style="position:absolute;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom,0px));background:rgba(15,23,42,.72);color:#fff;border-radius:10px;padding:8px 10px;font:600 .85rem system-ui,sans-serif">' +
      '<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:6px">' +
      '<button type="button" class="f3-play" style="background:#fde047;color:#0f172a;border:0;border-radius:8px;padding:8px 14px;font:800 .95rem system-ui,sans-serif;cursor:pointer">▶ Tour abfliegen</button>' +
      '<button type="button" class="f3-bild" style="background:rgba(255,255,255,.15);color:#fff;border:1px solid rgba(255,255,255,.4);border-radius:8px;padding:7px 10px;font:600 .85rem system-ui,sans-serif;cursor:pointer">🛰️ Luftbild</button>' +
      '<span class="f3-wert" style="margin-left:auto"></span></div><div class="f3-prof"></div>' +
      '<div style="display:flex;gap:12px;font-size:.78rem;margin-top:4px;opacity:.9"><span><b style="color:#93c5fd">━</b> bergauf</span><span><b style="color:#fdba74">━</b> bergab</span></div></div></div>' +
      '<p style="font-size:.72rem;color:#64748b;margin:5px 2px 0;line-height:1.4">Gelände: <a href="https://mapterhorn.com/attribution" target="_blank" rel="noopener">Mapterhorn</a> (Bayerische Vermessungsverwaltung, CC BY 4.0; Copernicus GLO-30) · Luftbild: Copernicus Sentinel data · Strecke: ' + quelle + ' © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap-Mitwirkende</a> · Karte: <a href="https://maplibre.org" target="_blank" rel="noopener">MapLibre</a> · Höhen überhöht (×1,35)</p>';
    var mapEl = box.querySelector('.f3-map');

    Promise.all([lade(V + 'maplibre-gl.css', true), lade(V + 'maplibre-gl.js'), fetch(url).then(function (r) { return r.json(); })])
      .then(function (res) {
        var gj = res[2], f = gj.features ? gj.features[0] : gj, roh = f.geometry.coordinates;
        var ohneHoehe = roh[0].length < 3, S = spur(roh), cur, wert = box.querySelector('.f3-wert');
        function kopf() {
          box.querySelector('.f3-eck').textContent = fmt(S.L / 1000, 1) + ' km' + (ohneHoehe ? ' · Höhen werden berechnet …' : ' · ' + tausend(S.auf) + ' Hm ↑ · ' + tausend(S.ab) + ' Hm ↓');
          box.querySelector('.f3-prof').innerHTML = ohneHoehe ? '' : profilSVG(S);
          cur = box.querySelector('.f3-cur');
        }
        function zeige(m, h) { var x = 300 * m / S.L; if (cur) { cur.setAttribute('x1', x); cur.setAttribute('x2', x); } wert.textContent = 'km ' + fmt(m / 1000, 1) + (ohneHoehe ? '' : ' · ' + tausend(h) + ' m'); }
        kopf(); zeige(0, S.h[0]);

        var ML = window.maplibregl;
        var feats = S.teile.map(function (t) { return { type: 'Feature', properties: { rauf: t.rauf }, geometry: { type: 'LineString', coordinates: t.c } }; });
        var map = new ML.Map({
          container: mapEl, attributionControl: false, maxPitch: 80, pitch: 62, bearing: peil(S.c[0], S.c[S.c.length - 1]) - 20,
          center: S.c[0], zoom: 12,
          style: {
            version: 8,
            sources: {
              dem: { type: 'raster-dem', url: 'https://tiles.mapterhorn.com/tilejson.json', tileSize: 512, encoding: 'terrarium' },
              schatten: { type: 'raster-dem', url: 'https://tiles.mapterhorn.com/tilejson.json', tileSize: 512, encoding: 'terrarium' },
              bild: { type: 'raster', url: 'https://tiles.mapterhorn.com/imagery/tilejson.json', tileSize: 512 },
              route: { type: 'geojson', data: { type: 'FeatureCollection', features: feats } },
              erledigt: { type: 'geojson', lineMetrics: true, data: { type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: S.c.map(function (c) { return [c[0], c[1]]; }) } } },
              punkte: { type: 'geojson', data: { type: 'FeatureCollection', features: [
                { type: 'Feature', properties: {}, geometry: { type: 'Point', coordinates: S.c[0] } },
                { type: 'Feature', properties: {}, geometry: { type: 'Point', coordinates: S.c[S.c.length - 1] } }] } }
            },
            terrain: { source: 'dem', exaggeration: 1.35 },
            sky: { 'sky-color': '#cfe3f5', 'horizon-color': '#eef3f8', 'fog-color': '#eef3f8', 'sky-horizon-blend': 0.6, 'horizon-fog-blend': 0.6, 'fog-ground-blend': 0.4 },
            layers: [
              { id: 'grund', type: 'background', paint: { 'background-color': '#eef1f5' } },
              { id: 'luftbild', type: 'raster', source: 'bild', layout: { visibility: 'none' }, paint: { 'raster-saturation': -0.1 } },
              { id: 'relief', type: 'hillshade', source: 'schatten', paint: { 'hillshade-exaggeration': 0.75, 'hillshade-shadow-color': '#4b5563', 'hillshade-highlight-color': '#ffffff', 'hillshade-accent-color': '#94a3b8' } },
              { id: 'rand', type: 'line', source: 'route', layout: { 'line-join': 'round', 'line-cap': 'round' }, paint: { 'line-color': '#fff', 'line-width': 10, 'line-opacity': 0.95 } },
              { id: 'linie', type: 'line', source: 'route', layout: { 'line-join': 'round', 'line-cap': 'round' }, paint: { 'line-color': ['case', ['get', 'rauf'], BLAU, ORANGE], 'line-width': 6 } },
              { id: 'spur', type: 'line', source: 'erledigt', layout: { 'line-join': 'round', 'line-cap': 'round' }, paint: { 'line-width': 3.5, 'line-gradient': spurFarbe(0) } },
              { id: 'pkt', type: 'circle', source: 'punkte', paint: { 'circle-radius': 7, 'circle-color': '#fff', 'circle-stroke-color': '#0f172a', 'circle-stroke-width': 3 } }
            ]
          }
        });
        map.addControl(new ML.NavigationControl({ visualizePitch: true }), 'top-right');
        map.addControl(new ML.FullscreenControl({ container: box.querySelector('.f3-wrap') }), 'top-right'); // samt Leiste mit Play-Knopf
        // Beschriftungen als HTML-Marker (kein Schrift-Server nötig)
        var schildM = [];
        function schilder() {
          schildM.forEach(function (x) { x.remove(); }); schildM = [];
          var ende = S.c[S.c.length - 1], runde = hav(S.c[0], ende) < 300, gipfel = 0;
          for (var gi = 1; gi < S.h.length; gi++) if (S.h[gi] > S.h[gipfel]) gipfel = gi;
          var liste = [[S.c[0], start, '🏠']];
          if (runde) { if (!ohneHoehe) liste.push([S.c[gipfel], tausend(S.h[gipfel]) + ' m', '⛰️']); } else liste.push([ende, ziel, '🏁']);
          liste.forEach(function (m) {
            var el = document.createElement('div');
            el.style.cssText = 'font:800 .82rem system-ui,sans-serif;color:#0f172a;background:rgba(255,255,255,.92);border-radius:7px;padding:2px 7px;box-shadow:0 1px 4px rgba(0,0,0,.3);transform:translateY(-16px);white-space:nowrap';
            el.textContent = m[2] + ' ' + m[1];
            schildM.push(new ML.Marker({ element: el, anchor: 'bottom' }).setLngLat(m[0]).addTo(map));
          });
          map.getSource('punkte').setData({ type: 'FeatureCollection', features: [S.c[0], ende].map(function (c) { return { type: 'Feature', properties: {}, geometry: { type: 'Point', coordinates: [c[0], c[1]] } }; }) });
        }
        if (!ohneHoehe) map.on('load', schilder);
        // Spuren ohne Höhen (z. B. Rodelbahnen aus OpenStreetMap): Höhen aus dem Geländemodell holen, Richtung festlegen
        if (ohneHoehe) {
          var versuche = 0;
          map.on('idle', function hol() {
            if (!ohneHoehe) return;
            var ex = map.getTerrain() ? map.getTerrain().exaggeration : 1, neu = [], fehlt = 0;
            roh.forEach(function (c) { var e = map.queryTerrainElevation([c[0], c[1]]); if (e === null || isNaN(e)) fehlt++; neu.push([c[0], c[1], (e || 0) / ex]); });
            if (fehlt && ++versuche < 6) { map.triggerRepaint(); return; }
            if (fehlt) { map.off('idle', hol); schilder(); return; }
            map.off('idle', hol);
            if (richtung === 'runter' && neu[0][2] < neu[neu.length - 1][2]) neu.reverse();
            if (richtung === 'rauf' && neu[0][2] > neu[neu.length - 1][2]) neu.reverse();
            ohneHoehe = false; S = spur(neu);
            map.getSource('route').setData({ type: 'FeatureCollection', features: S.teile.map(function (t) { return { type: 'Feature', properties: { rauf: t.rauf }, geometry: { type: 'LineString', coordinates: t.c } }; }) });
            map.getSource('erledigt').setData({ type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: S.c.map(function (c) { return [c[0], c[1]]; }) } });
            kopf(); zeige(0, S.h[0]); schilder();
          });
        }

        var pos = document.createElement('div');
        pos.style.cssText = 'width:16px;height:16px;border-radius:50%;background:#fde047;border:3px solid #0f172a;box-shadow:0 0 0 4px rgba(253,224,71,.35)';
        var posM = new ML.Marker({ element: pos }).setLngLat(S.c[0]);
        var b = new ML.LngLatBounds(); S.c.forEach(function (c) { b.extend([c[0], c[1]]); });
        function ueberblick(dauer) {
          var cam = map.cameraForBounds(b, { padding: { top: 80, bottom: 150, left: 30, right: 60 }, bearing: map.getBearing() });
          map.easeTo({ center: cam.center, zoom: cam.zoom + 0.15, pitch: 58, bearing: map.getBearing(), duration: dauer });
        }
        map.on('load', function () { ueberblick(0); });

        var luft = false;
        box.querySelector('.f3-bild').onclick = function () {
          luft = !luft;
          map.setLayoutProperty('luftbild', 'visibility', luft ? 'visible' : 'none');
          map.setPaintProperty('relief', 'hillshade-exaggeration', luft ? 0.3 : 0.75);
          this.textContent = luft ? '⛰️ Relief' : '🛰️ Luftbild';
        };

        var lauf = null, blick = { dreh: 0, neig: 0, zoom: 0 };
        var play = box.querySelector('.f3-play');
        function stopp(neu) {
          if (lauf) cancelAnimationFrame(lauf.raf); lauf = null;
          play.textContent = neu ? '▶ Nochmal abfliegen' : '▶ Weiter';
        }
        play.onclick = function () {
          if (lauf) { stopp(false); return; }
          var km = S.L / 1000;
          var dauer = Math.min(km > 150 ? 120 : 80, Math.max(30, km * 3)) * 1000;
          // Kamera: von schräg hinten über der Strecke, Blick 1–2 km voraus; lange Touren etwas höher
          var zoomF = Math.max(10, Math.min(13.8, 13.8 - Math.log(Math.max(1, km / 15)) / Math.LN2 * 0.7));
          var ab = (play.textContent.indexOf('Weiter') >= 0 && play._m) ? play._m : 0;
          var ae = Math.min(1, ab / S.L), aq = ae < .5 ? Math.sqrt(ae / 2) : 1 - Math.sqrt(2 * (1 - ae)) / 2; // Umkehrung des weichen Anfahrens
          var t0 = performance.now() - dauer * aq, peilung = null;
          play.textContent = '⏸ Pause';
          lauf = {};
          (function schritt(jetzt) {
            var q = Math.min(1, (jetzt - t0) / dauer);
            var e = q < .5 ? 2 * q * q : 1 - Math.pow(-2 * q + 2, 2) / 2; // weich anfahren/abbremsen
            var m = e * S.L, P = punktBei(S, m);
            var vor = Math.max(400, km * 40), V1 = punktBei(S, Math.min(S.L, m + vor)), V2 = punktBei(S, Math.min(S.L, m + vor * 3));
            var ziel = peil(P.p, V2.p);
            if (peilung === null) peilung = ziel;
            var diff = ((ziel - peilung + 540) % 360) - 180;
            peilung += diff * 0.03;
            var mitte = [P.p[0] + (V1.p[0] - P.p[0]) * 0.3, P.p[1] + (V1.p[1] - P.p[1]) * 0.3];
            map.jumpTo({ center: mitte, bearing: peilung + blick.dreh, pitch: Math.max(5, Math.min(78, 48 + blick.neig)), zoom: Math.max(8, Math.min(16.5, zoomF + blick.zoom)) });
            posM.setLngLat(P.p); if (!posM._map) posM.addTo(map);
            map.setPaintProperty('spur', 'line-gradient', spurFarbe(m / S.L));
            zeige(m, P.h); play._m = m;
            if (q < 1) { lauf.raf = requestAnimationFrame(schritt); }
            else { stopp(true); play._m = 0; ueberblick(2500); }
          })(performance.now());
        };
        // Während des Flugs: drehen, neigen und zoomen, ohne dass der Flug anhält. Die Gesten gehen dann nicht an die Karte, sondern verstellen nur den Blick.
        var griff = null, stelle = function (e) {
          var t = e.touches || [e], a = t[0], b2 = t[1];
          return b2 ? { n: 2, x: (a.clientX + b2.clientX) / 2, y: (a.clientY + b2.clientY) / 2, w: Math.atan2(b2.clientY - a.clientY, b2.clientX - a.clientX) * 180 / Math.PI, l: Math.hypot(b2.clientX - a.clientX, b2.clientY - a.clientY) || 1 } : { n: 1, x: a.clientX, y: a.clientY };
        };
        function halt(e) { e.stopPropagation(); if (e.cancelable) e.preventDefault(); }
        function anfang(e) { if (!lauf || e.target.closest('.maplibregl-ctrl')) return; halt(e); griff = stelle(e); }
        function ziehen(e) {
          if (!griff) return; if (!lauf) { griff = null; return; } halt(e); var n = stelle(e);
          if (n.n === griff.n) {
            blick.neig = Math.max(-43, Math.min(30, blick.neig - (n.y - griff.y) * 0.25));
            if (n.n === 2) { blick.dreh -= ((n.w - griff.w + 540) % 360) - 180; blick.zoom = Math.max(-3, Math.min(3, blick.zoom + Math.log(n.l / griff.l) / Math.LN2)); }
            else blick.dreh -= (n.x - griff.x) * 0.4;
          }
          griff = n;
        }
        function ende3(e) { if (griff && e.touches && e.touches.length) griff = stelle(e); else griff = null; }
        mapEl.addEventListener('touchstart', anfang, { capture: true, passive: false }); mapEl.addEventListener('touchmove', ziehen, { capture: true, passive: false });
        mapEl.addEventListener('touchend', ende3, true); mapEl.addEventListener('touchcancel', ende3, true);
        mapEl.addEventListener('mousedown', anfang, true); window.addEventListener('mousemove', ziehen, true); window.addEventListener('mouseup', ende3, true);
        mapEl.addEventListener('wheel', function (e) { if (!lauf) return; halt(e); blick.zoom = Math.max(-3, Math.min(3, blick.zoom - e.deltaY * 0.002)); }, { capture: true, passive: false });
        mapEl.addEventListener('click', function (e) {
          var k = lauf && e.target.closest('.maplibregl-ctrl-zoom-in,.maplibregl-ctrl-zoom-out,.maplibregl-ctrl-compass'); if (!k) return; halt(e);
          if (/compass/.test(k.className)) blick = { dreh: 0, neig: 0, zoom: 0 }; else blick.zoom = Math.max(-3, Math.min(3, blick.zoom + (/zoom-in/.test(k.className) ? 0.5 : -0.5)));
        }, true);
      })
      .catch(function (e) {
        mapEl.innerHTML = '<p style="padding:20px;color:#7f1d1d;font:600 .95rem system-ui">3D-Ansicht konnte nicht geladen werden (' + (e && e.message || e) + '). Braucht WebGL und eine Internetverbindung.</p>';
      });
  }

  function init() {
    document.querySelectorAll('.flug3d').forEach(function (box) {
      if (box._ok) return; box._ok = true;
      var titel = box.getAttribute('data-titel') || '3D-Ansicht';
      box.innerHTML = '<div style="border:2px dashed #94a3b8;border-radius:14px;padding:22px 16px;text-align:center;background:linear-gradient(180deg,#eef2f7,#dfe5ec)">' +
        '<div style="font-size:2rem">🏔️</div><div style="font:800 1.05rem system-ui,sans-serif;color:#0f172a;margin:4px 0">' + titel + ' in 3D</div>' +
        '<button type="button" style="background:#14532d;color:#fff;border:0;border-radius:9px;padding:11px 18px;font:800 1rem system-ui,sans-serif;cursor:pointer;margin:8px 0">3D-Ansicht laden</button>' +
        '<div style="font-size:.8rem;color:#475569;max-width:440px;margin:4px auto 0;line-height:1.45">Lädt ca. 1 MB Kartenprogramm von alpenexperte.de und Geländedaten von <b>mapterhorn.com</b> (dabei wird deine IP-Adresse an diesen Server übertragen). Braucht WebGL.</div></div>';
      box.querySelector('button').onclick = function () { baue(box); };
    });
  }
  function overlay(attr) {
    var o = document.createElement('div');
    o.style.cssText = 'position:fixed;inset:0;z-index:2147483000;background:#0f172a;overflow:auto;padding:12px';
    o.innerHTML = '<div style="max-width:900px;margin:0 auto"><div style="display:flex;justify-content:flex-end;margin-bottom:8px"><button type="button" style="background:#fff;border:0;border-radius:8px;padding:8px 14px;font:800 .95rem system-ui,sans-serif;cursor:pointer">✕ Schließen</button></div><div class="flug3d"></div></div>';
    var box = o.querySelector('.flug3d');
    Object.keys(attr).forEach(function (k) { if (attr[k]) box.setAttribute('data-' + k, attr[k]); });
    o.querySelector('button').onclick = function () { o.remove(); document.body.style.overflow = ''; };
    document.body.appendChild(o); document.body.style.overflow = 'hidden'; init();
  }
  /* Seiten mit kleinen Tourenkarten (Gravel, MTB, Nordic Walking, Klettern): Knopf „3D-Flug“ öffnet die Ansicht im Vollbild */
  function knoepfe() {
    var std = location.pathname.indexOf('/content/mtb/') === 0 ? 'mtb' : location.pathname === '/gravel.html' ? 'gravel' : 'wandern';
    document.querySelectorAll('.mini-karte[data-route]').forEach(function (mk) {
      if (mk._f3 || mk.getAttribute('data-route') === 'F06') return; mk._f3 = true; // F06: noch keine Strecke
      var pf = mk.getAttribute('data-pfad') || std, rid = mk.getAttribute('data-route');
      var karte = null, h = null, el = mk.parentElement;
      for (var stufe = 0; el && stufe < 8 && !h; stufe++, el = el.parentElement) {
        var hs = el.querySelectorAll('h2,h3,h4');
        for (var k = 0; k < hs.length; k++) if (hs[k].compareDocumentPosition(mk) & Node.DOCUMENT_POSITION_FOLLOWING) { h = hs[k]; karte = el; }
      }
      var titel = h ? h.textContent.replace(/\s*\(.*?\)/g, '').replace(/^[^A-Za-zÄÖÜäöü0-9]+/, '').replace(/^Ziel:\s*/, '').trim() : rid;
      var txt = karte ? karte.textContent : '', sm = /Start:\s*([^·✅(]+)/.exec(txt);
      var startN = sm ? sm[1].trim() : (/ab Oberer Firstalm/.test(txt) ? 'Obere Firstalm' : 'Start');
      var b = document.createElement('button'); b.type = 'button';
      b.textContent = '🏔️ 3D-Flug'; b.style.cssText = 'margin:8px 0 0;background:#fde047;color:#0f172a;border:0;border-radius:8px;padding:6px 12px;font:800 .85rem system-ui,sans-serif;cursor:pointer';
      b.onclick = function () { overlay({ geojson: '/content/' + pf + '/geojson/' + rid + '_' + pf + '.geojson', titel: titel, start: startN, ziel: titel }); };
      var zu = mk.closest('details'); // sichtbar auf der Tourenkarte, nicht in den zugeklappten Details
      if (zu) { b.style.margin = '6px 0 10px'; b.style.display = 'block'; b.style.minHeight = '44px'; zu.insertAdjacentElement('beforebegin', b); } else mk.insertAdjacentElement('afterend', b);
    });
  }
  function fertigeKnoepfe() {
    document.querySelectorAll('.flug3d-knopf').forEach(function (b) {
      if (b._f3) return; b._f3 = true;
      var zu = b.closest('details'); if (zu) { b.style.margin = '6px 0 10px'; b.style.display = 'block'; b.style.minHeight = '44px'; zu.insertAdjacentElement('beforebegin', b); }
      b.onclick = function () { overlay({ geojson: b.dataset.geojson, titel: b.dataset.titel, start: b.dataset.start, ziel: b.dataset.ziel, quelle: b.dataset.quelle, richtung: b.dataset.richtung }); };
    });
  }
  function start() { init(); knoepfe(); fertigeKnoepfe(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
