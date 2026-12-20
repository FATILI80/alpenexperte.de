/* ISS über der Oberen Firstalm: sichtbare Überflüge der nächsten Tage (satellite.js, Bahndaten von CelesTrak). */
WZ.iss = function (el) {
  el.innerHTML = '<p>Rechne die Überflüge …</p>';
  Promise.all([WZ.skript('/js/vendor/satellite-5.min.js'), WZ.skript('/js/vendor/astronomy-2.1.19.min.js'), WZ.json('/api/tle')]).then(function (a) {
    var t = a[2].tle; if (!t) return WZ.fehler(el);
    var rec = satellite.twoline2satrec(t.l1, t.l2), ob = { longitude: satellite.degreesToRadians(11.8544), latitude: satellite.degreesToRadians(47.6705), height: 1.375 }, AO = new Astronomy.Observer(47.6705, 11.8544, 1375);
    function lage(z) {
      var pv = satellite.propagate(rec, z); if (!pv.position) return null;
      var g = satellite.gstime(z), ecf = satellite.eciToEcf(pv.position, g), la = satellite.ecfToLookAngles(ob, ecf);
      return { el: la.elevation * 180 / Math.PI, az: (la.azimuth * 180 / Math.PI + 360) % 360, eci: pv.position };
    }
    function sonnig(z, eci) { // Erdschatten als Zylinder
      var s = Astronomy.GeoVector(Astronomy.Body.Sun, z, false), su = [s.x, s.y, s.z].map(function (v) { return v * 149597870.7; }), n = Math.hypot(su[0], su[1], su[2]), e = [su[0] / n, su[1] / n, su[2] / n];
      var p = [eci.x, eci.y, eci.z], dot = p[0] * e[0] + p[1] * e[1] + p[2] * e[2]; if (dot > 0) return true;
      var q = Math.hypot(p[0] - dot * e[0], p[1] - dot * e[1], p[2] - dot * e[2]); return q > 6371;
    }
    function sonneHoehe(z) { var e = Astronomy.Equator(Astronomy.Body.Sun, z, AO, true, true); return Astronomy.Horizon(z, AO, e.ra, e.dec, 'normal').altitude; }
    var R = ['N', 'NO', 'O', 'SO', 'S', 'SW', 'W', 'NW'], ri = function (az) { return R[Math.round(az / 45) % 8]; };
    var start = Date.now(), ende = start + 5 * 864e5, P = [], cur = null;
    for (var ms = start; ms < ende; ms += 20000) {
      var z = new Date(ms), l = lage(z); if (!l) continue;
      if (l.el > 10 && sonneHoehe(z) < -6 && sonnig(z, l.eci)) {
        if (!cur) cur = { ab: z, azA: l.az, max: l.el, azE: l.az, bis: z };
        cur.bis = z; cur.azE = l.az; if (l.el > cur.max) cur.max = l.el;
      } else if (cur) { if (cur.bis - cur.ab >= 60000) P.push(cur); cur = null; }
    }
    el.innerHTML = P.length ? '<p style="margin:0 0 6px;"><strong>Sichtbare Überflüge in den nächsten 5 Tagen:</strong></p><ul style="margin:0;padding-left:20px;line-height:1.6;">' + P.slice(0, 8).map(function (p) {
      return '<li><strong>' + WZ.tag(p.ab) + ' ' + WZ.hm(p.ab) + ' Uhr</strong> – ' + Math.round((p.bis - p.ab) / 60000) + ' Min., von ' + ri(p.azA) + ' nach ' + ri(p.azE) + ', höchstens ' + Math.round(p.max) + '° hoch' + (p.max > 50 ? ' ✨ sehr gut' : '') + '</li>'; }).join('') + '</ul><p style="margin:8px 0 0;">Die ISS sieht aus wie ein heller, ruhig ziehender Stern ohne Blinken. Berge können niedrige Überflüge verdecken.</p>'
      : '<p>In den nächsten 5 Tagen gibt es keinen sichtbaren Überflug (die ISS muss in der Dämmerung oder Nacht über 10° hoch und von der Sonne beleuchtet sein).</p>';
    el.innerHTML += WZ.quelle('Bahndaten: CelesTrak, Stand ' + t.l1.slice(18, 20) + '. Jahr, Tag ' + Math.floor(+t.l1.slice(20, 32)) + '. Berechnung: satellite.js (SGP4, MIT-Lizenz) und Astronomy Engine; Erdschatten vereinfacht. Zeiten können um ein bis zwei Minuten abweichen.');
  }).catch(function () { WZ.fehler(el); });
};
