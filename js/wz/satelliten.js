/* Helle Satelliten und Starlink-Ketten über der Oberen Firstalm (satellite.js, Bahndaten von CelesTrak).
   Sichtbar ist ein Satellit nur, wenn er über 15–20° hoch steht, selbst noch von der Sonne beschienen ist
   und es an der Alm schon dämmert oder dunkel ist (Sonne tiefer als −6°). */
WZ.satelliten = function (el) {
  el.innerHTML = '<p>Rechne die Überflüge …</p>';
  Promise.all([WZ.skript('/js/vendor/satellite-5.min.js'), WZ.skript('/js/vendor/astronomy-2.1.19.min.js'),
               WZ.json('/api/tle?gruppe=hell'), WZ.json('/api/tle?gruppe=neu')]).then(function (a) {
    var hell = (a[2] && a[2].tle) || [], neu = (a[3] && a[3].tle) || [];
    if (!hell.length && !neu.length) return WZ.fehler(el);
    var ob = { longitude: satellite.degreesToRadians(11.8544), latitude: satellite.degreesToRadians(47.6705), height: 1.375 },
        AO = new Astronomy.Observer(47.6705, 11.8544, 1375), R = ['N', 'NO', 'O', 'SO', 'S', 'SW', 'W', 'NW'],
        ri = function (az) { return R[Math.round(az / 45) % 8]; }, sonneCache = {};
    function sonneTief(z) { // Sonnenhöhe, minutengenau zwischengespeichert
      var k = Math.floor(z.getTime() / 60000); if (sonneCache[k] === undefined) { var e = Astronomy.Equator(Astronomy.Body.Sun, z, AO, true, true); sonneCache[k] = Astronomy.Horizon(z, AO, e.ra, e.dec, 'normal').altitude < -6; } return sonneCache[k];
    }
    var sonneVek = {};
    function sonnig(z, eci) {
      var k = Math.floor(z.getTime() / 600000);
      if (!sonneVek[k]) { var s = Astronomy.GeoVector(Astronomy.Body.Sun, z, false), n = Math.hypot(s.x, s.y, s.z); sonneVek[k] = [s.x / n, s.y / n, s.z / n]; }
      var e = sonneVek[k], p = [eci.x, eci.y, eci.z], dot = p[0] * e[0] + p[1] * e[1] + p[2] * e[2]; if (dot > 0) return true;
      return Math.hypot(p[0] - dot * e[0], p[1] - dot * e[1], p[2] - dot * e[2]) > 6371;
    }
    function passagen(t, stunden, minEl) {
      var rec; try { rec = satellite.twoline2satrec(t.l1, t.l2); } catch (e) { return []; }
      var P = [], cur = null, start = Date.now(), ende = start + stunden * 36e5;
      for (var ms = start; ms < ende; ms += 30000) {
        var z = new Date(ms); if (!sonneTief(z)) { if (cur) { P.push(cur); cur = null; } continue; }
        var pv = satellite.propagate(rec, z); if (!pv || !pv.position) continue;
        var la = satellite.ecfToLookAngles(ob, satellite.eciToEcf(pv.position, satellite.gstime(z))), elv = la.elevation * 180 / Math.PI, az = (la.azimuth * 180 / Math.PI + 360) % 360;
        if (elv > minEl && sonnig(z, pv.position)) { if (!cur) cur = { ab: z, azA: az, max: elv, azE: az, bis: z }; cur.bis = z; cur.azE = az; if (elv > cur.max) cur.max = elv; }
        else if (cur) { P.push(cur); cur = null; }
      }
      if (cur) P.push(cur);
      return P.filter(function (p) { return p.bis - p.ab >= 60000; });
    }
    function name(n) { return n.replace(/\s*\(.*?\)/g, '').replace(/^ISS.*$/, 'ISS (Raumstation)').trim(); }
    function zeile(p, nm, extra) {
      return '<li><strong>' + WZ.tag(p.ab) + ' ' + WZ.hm(p.ab) + ' Uhr</strong> · ' + nm + ' – von ' + ri(p.azA) + ' nach ' + ri(p.azE) + ', höchstens ' + Math.round(p.max) + '° hoch' + (extra || '') + '</li>';
    }
    // 1) hellste Satelliten: heute Nacht (14 Stunden)
    var alle = [];
    hell.forEach(function (t) { passagen(t, 14, 20).forEach(function (p) { p.n = name(t.name); alle.push(p); }); });
    alle.sort(function (x, y) { return y.max - x.max; });
    var top = alle.slice(0, 10).sort(function (x, y) { return x.ab - y.ab; });
    // 2) Starlink-Ketten: frisch gestartete Satelliten fliegen noch tief (unter ca. 450 km) und hintereinander
    var ketten = {};
    neu.forEach(function (t) {
      var mm = parseFloat(t.l2.slice(52, 63)), a = Math.pow(398600.4418 / Math.pow(mm * 2 * Math.PI / 86400, 2), 1 / 3) - 6378;
      var start = t.l1.slice(9, 14).trim(); if (a < 450 && !ketten[start]) ketten[start] = { t: t, hoehe: Math.round(a), n: 0 };
      if (ketten[start]) ketten[start].n++;
    });
    var kp = [];
    Object.keys(ketten).forEach(function (k) { var c = ketten[k]; if (c.n < 10) return; passagen(c.t, 72, 15).forEach(function (p) { p.k = c; kp.push(p); }); });
    kp.sort(function (x, y) { return x.ab - y.ab; });
    var h = '';
    h += '<p style="margin:0 0 6px;"><strong>✨ Die hellsten Satelliten heute Nacht</strong> (die 10 höchsten Überflüge):</p>';
    h += top.length ? '<ul style="margin:0;padding-left:20px;line-height:1.6;">' + top.map(function (p) { return zeile(p, p.n); }).join('') + '</ul>'
                    : '<p style="margin:0;">Heute Nacht kein heller Satellit hoch genug am Himmel.</p>';
    h += '<p style="margin:12px 0 6px;"><strong>🚂 Starlink-Ketten in den nächsten 3 Nächten:</strong></p>';
    h += kp.length ? '<ul style="margin:0;padding-left:20px;line-height:1.6;">' + kp.slice(0, 6).map(function (p) { return zeile(p, 'Starlink-Kette (' + p.k.n + ' Satelliten, ca. ' + p.k.hoehe + ' km hoch)', ' – wie eine Perlenschnur, die Minuten dauert'); }).join('') + '</ul>'
                   : '<p style="margin:0;">Gerade keine frische Starlink-Kette, die über der Alm sichtbar wäre. Ketten sieht man nur in den ersten Tagen nach einem Start, solange die Satelliten noch tief fliegen.</p>';
    h += '<p style="margin:8px 0 0;">Satelliten ziehen ruhig und ohne Blinken über den Himmel – blinkt es, ist es ein Flugzeug. Berge können niedrige Überflüge verdecken.</p>';
    el.innerHTML = h + WZ.quelle('Bahndaten: CelesTrak (Gruppen „visual“ und „last-30-days“). Berechnung: satellite.js (SGP4, MIT-Lizenz) und Astronomy Engine; Erdschatten vereinfacht. Die Helligkeit wird nicht berechnet, nur ob der Satellit beleuchtet und hoch genug ist. Zeiten können um ein bis zwei Minuten abweichen.');
  }).catch(function () { WZ.fehler(el); });
};
