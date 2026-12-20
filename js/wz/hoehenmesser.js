/* Höhenmesser einstellen: aktueller Luftdruck (reduziert auf Meereshöhe) vom Deutschen Wetterdienst. */
WZ.hoehenmesser = function (el) {
  el.innerHTML = '<p>Lade den Luftdruck …</p>';
  WZ.json('/api/dwd').then(function (d) {
    if (!d.druck_msl) return WZ.fehler(el);
    var q = d.druck_msl, st = (d.stationen || []).filter(function (s) { return s.wert === 'pressure_msl'; })[0], sn = st && st.station ? st.station.name + ' (' + WZ.z(st.station.hoehe) + ' m, ' + WZ.z(st.station.abstand_km, 1) + ' km entfernt)' : (d.station ? d.station.name : 'DWD-Station');
    // Standardatmosphäre: Höhe, die ein auf 1013,25 hPa eingestellter Höhenmesser an der Alm anzeigt
    var p = q * Math.pow(1 - 0.0065 * 1375 / 288.15, 5.255), h1013 = 44330.8 * (1 - Math.pow(p / 1013.25, 0.190263));
    el.innerHTML = '<div style="font-size:1.6rem;font-weight:800;color:#1e3a8a;">' + WZ.z(q, 0) + ' hPa</div><div style="font-size:.88rem;color:#475569;">Luftdruck auf Meereshöhe umgerechnet (QNH), ' + WZ.hm(new Date(d.zeit)) + ' Uhr, gemessen in ' + sn + '</div>' +
      '<ul style="margin:10px 0 0;padding-left:20px;line-height:1.6;"><li><strong>Am besten:</strong> an einem Punkt mit bekannter Höhe einstellen – an der Oberen Firstalm auf <strong>1.375 m</strong>.</li>' +
      '<li>Ohne bekannten Punkt: Höhenmesser oder Uhr auf <strong>' + WZ.z(q, 0) + ' hPa</strong> stellen.</li>' +
      '<li>Wer gar nichts einstellt (1013 hPa), sieht an der Alm gerade etwa <strong>' + WZ.z(Math.round(h1013 / 5) * 5) + ' m</strong> statt 1.375 m.</li>' +
      '<li>Fällt der Luftdruck während der Tour um 1 hPa, zeigt der Höhenmesser in dieser Höhe etwa 9 m mehr an – bei Wetterumschwung schnell 50–100 m.</li></ul>' +
      WZ.quelle('Luftdruck: Deutscher Wetterdienst (DWD), über brightsky.dev. Umrechnung nach der internationalen Standardatmosphäre (ICAO) – eine Näherung.');
  }).catch(function () { WZ.fehler(el); });
};
