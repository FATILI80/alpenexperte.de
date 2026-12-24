/* Tageslicht für Touren ab der Oberen Firstalm (47,6705 N, 11,8544 E, 1.375 m).
   Sonnenstand nach NOAA-Näherung; Berghorizont nach Westen aus dem Geländemodell (Copernicus GLO-30, eigene Auswertung). */
(function () {
  var LAT = 47.6705, LON = 11.8544, R = Math.PI / 180;
  var HOR = [7.8, 7.8, 7.7, 7.6, 7.6, 7.5, 7.4, 7.4, 7.3, 7.2, 7.1, 6.9, 6.8, 6.6, 6.4, 6.3, 6.2, 6.1, 5.9, 5.8, 5.6, 5.5, 5.3, 5.2, 5.0, 4.9, 4.7, 4.6, 4.5, 4.4, 4.4, 4.3, 4.2, 4.1, 3.9, 3.9, 3.7, 3.6, 3.4, 3.3, 3.1, 3.0, 2.9, 2.9, 2.6, 2.6, 2.6, 2.6, 2.4, 2.2, 2.1, 2.0, 2.0, 2.2, 2.4, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.6, 2.8, 3.0, 3.0, 3.1, 3.1, 3.1, 2.9, 2.8, 3.0, 3.2, 3.4, 3.5, 3.6, 3.9, 4.1, 4.2, 4.3, 4.4, 4.6, 4.8, 5.0, 5.2, 5.5, 5.6, 5.7, 5.9, 6.2, 6.5, 6.6, 6.8, 6.8, 6.7, 6.5, 6.4, 6.4, 6.6, 6.9, 7.3, 7.6, 8.1, 8.2, 8.6, 8.8, 9.0, 9.1, 9.4, 9.6, 9.6, 9.6, 9.7, 9.8, 10.0, 10.1, 10.2, 10.3, 10.6, 10.8, 10.9, 11.0, 11.2, 11.3, 11.4, 11.5, 11.6, 11.8, 12.0, 12.1, 12.3, 12.3, 12.5, 12.6, 12.9, 13.0, 13.2, 13.3, 13.4, 13.5, 13.6, 13.7, 13.9, 14.0, 14.1, 14.1, 14.3, 14.4, 14.5, 14.4, 14.3, 14.4, 14.7, 14.8, 15.0, 15.1, 15.3, 15.4, 15.5, 15.6, 15.8, 15.8, 15.8, 15.8, 15.8, 15.7, 15.5, 15.2, 14.9, 14.8, 14.8, 14.7, 14.8, 14.8, 14.8, 14.5, 14.4, 14.2, 13.9, 13.6, 13.5, 13.3, 13.1, 13.0, 13.0, 12.9, 12.9, 12.9, 12.8, 12.8, 12.8, 12.9, 12.9, 13.1, 13.8, 14.3, 14.9, 15.4, 16.1, 16.5, 17.0, 17.3, 17.6, 17.7, 17.9, 18.1, 18.3, 18.4, 18.7, 18.8, 19.0, 19.2, 19.4, 19.5, 19.5, 19.2, 19.0, 18.7, 18.5, 18.2, 18.0, 17.7, 17.5, 17.2, 17.0, 16.7, 16.5, 16.2, 16.0, 15.7, 15.5, 15.2, 15.0, 14.8, 14.6, 14.4, 14.2, 14.0, 13.8, 13.6, 13.4, 13.2, 13.0, 12.8, 12.6, 12.3, 12.1, 11.9, 11.7, 11.5, 11.3, 11.1, 10.9, 10.7, 10.6, 10.4, 10.3, 10.0, 9.9, 9.7, 9.5, 9.3, 9.2, 9.0, 8.8, 8.6, 8.5, 8.3, 8.2, 8.0, 8.0, 7.9, 7.8, 7.7, 7.6, 7.5, 7.4, 7.3, 7.2, 7.0, 7.0, 6.8, 6.7, 6.5, 6.4, 6.3, 6.2, 6.1, 6.1, 6.1, 6.1, 6.1, 6.0, 5.9, 5.9, 5.8, 5.8, 5.7, 5.6, 5.5, 5.3, 5.2]; // 180°–330° in 0,5°-Schritten, Grad über dem Horizont
  function sonne(t) {
    var jd = t / 864e5 + 2440587.5, n = jd - 2451545.0, T = n / 36525;
    var L = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360, M = 357.52911 + T * (35999.05029 - 0.0001537 * T);
    var e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T);
    var C = Math.sin(M * R) * (1.914602 - T * (0.004817 + 0.000014 * T)) + Math.sin(2 * M * R) * (0.019993 - 0.000101 * T) + Math.sin(3 * M * R) * 0.000289;
    var om = 125.04 - 1934.136 * T, lam = L + C - 0.00569 - 0.00478 * Math.sin(om * R);
    var eps = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60 + 0.00256 * Math.cos(om * R);
    var dek = Math.asin(Math.sin(eps * R) * Math.sin(lam * R));
    var y = Math.pow(Math.tan(eps * R / 2), 2);
    var eqt = 4 / R * (y * Math.sin(2 * L * R) - 2 * e * Math.sin(M * R) + 4 * e * y * Math.sin(M * R) * Math.cos(2 * L * R) - 0.5 * y * y * Math.sin(4 * L * R) - 1.25 * e * e * Math.sin(2 * M * R));
    var d = new Date(t), min = d.getUTCHours() * 60 + d.getUTCMinutes() + d.getUTCSeconds() / 60;
    var ha = ((min + eqt + 4 * LON) / 4 - 180) * R;
    var alt = Math.asin(Math.sin(LAT * R) * Math.sin(dek) + Math.cos(LAT * R) * Math.cos(dek) * Math.cos(ha)) / R;
    var az = (Math.atan2(Math.sin(ha), Math.cos(ha) * Math.sin(LAT * R) - Math.tan(dek) * Math.cos(LAT * R)) / R + 180) % 360;
    var ref = alt > -1 ? 1.02 / Math.tan((alt + 10.3 / (alt + 5.11)) * R) / 60 : 0;
    return { alt: alt, app: alt + ref, az: az };
  }
  function berg(az) { if (az < 180 || az > 330) return -90; return HOR[Math.round((az - 180) * 2)]; }
  window.Tageslicht = function (datum) {
    var t0 = new Date(datum.getFullYear(), datum.getMonth(), datum.getDate(), 12, 0).getTime(), r = {};
    for (var k = 0; k <= 720; k++) { if (sonne(t0 - k * 6e4).alt < -0.833) { r.auf = new Date(t0 - (k - 1) * 6e4); break; } }
    for (var m = 0; m <= 600; m++) {
      var t = t0 + m * 6e4, s = sonne(t);
      if (!r.alm && s.app < berg(s.az)) r.alm = new Date(t);
      if (!r.unter && s.alt < -0.833) r.unter = new Date(t);
      if (!r.dunkel && s.alt < -6) { r.dunkel = new Date(t); break; }
    }
    return r;
  };
  function hm(d) { return d ? d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }) : '–'; }
  var box = document.getElementById('tl-box'); if (!box) return;
  var mon = new Date().getMonth() + 1;
  if (box.getAttribute('data-sommer') && (mon === 12 || mon <= 3)) {
    box.innerHTML = '<div style="font-weight:800;">❄️ Jetzt ist Winter: diese Tour bitte nicht gehen</div><div style="font-size:.9rem;color:#334155;margin-top:4px;">Sie ist nur etwas für die schneefreie Zeit.</div>'; return;
  }
  var geh = +box.getAttribute('data-geh') || 0, r = window.Tageslicht(new Date());
  var start = r.unter ? new Date(r.unter.getTime() - (geh + 30) * 6e4) : null, jetzt = new Date();
  var spaet = start && jetzt > start, lang = start && r.auf && start < r.auf;
  var tag = r.auf && r.unter ? Math.round((r.unter - r.auf) / 6e4) : 0;
  box.innerHTML = '<div style="font-weight:800;margin-bottom:4px;">🌅 Tageslicht heute</div>' +
    (lang ? '<div>⏰ <strong>Heute reicht das Tageslicht nicht</strong> (mit 30 Min. Reserve): ' + Math.floor(geh / 60) + ':' + ('0' + geh % 60).slice(-2) + ' Std. Gehzeit, aber nur ' + Math.floor(tag / 60) + ':' + ('0' + tag % 60).slice(-2) + ' Std. Tag (Sonnenaufgang ' + hm(r.auf) + ' Uhr). Stirnlampe mit, sehr früh los oder auf zwei Tage teilen.</div>'
          : '<div>⏰ Spätester Start: <strong>' + hm(start) + ' Uhr</strong>' + (spaet ? ' <span style="color:#b91c1c;font-weight:700;">– für heute schon knapp</span>' : '') + '</div>') +
    '<div style="font-size:.9rem;color:#334155;margin-top:4px;">Sonnenuntergang ' + hm(r.unter) + ' Uhr, dunkel ab etwa ' + hm(r.dunkel) + ' Uhr. An der Oberen Firstalm ist die Sonne schon um ' + hm(r.alm) + ' Uhr hinter den Bergen – danach schattig und kälter.</div>' +
    '<div style="font-size:.8rem;color:#64748b;margin-top:4px;">Rechnung: Sonnenuntergang minus Gehzeit (' + Math.floor(geh / 60) + ':' + ('0' + geh % 60).slice(-2) + ' Std.) minus 30 Min. Reserve, ohne Pausen.</div>';
})();
