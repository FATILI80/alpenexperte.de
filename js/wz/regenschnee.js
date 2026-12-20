/* Regen oder Schnee an der Alm? Schneefallgrenze vom Modell, Temperatur-Abgleich mit der Messung an der Brecherspitz (LWD-Station, ca. 1.625 m). */
WZ.regenschnee = function (el) {
  el.innerHTML = '<p>Lade Modell und Messung …</p>';
  var u = 'https://api.open-meteo.com/v1/forecast?latitude=47.6701,47.6701&longitude=11.854,11.854&elevation=1375,1625&hourly=temperature_2m,precipitation,snowfall_height&forecast_hours=48&timezone=Europe%2FBerlin';
  Promise.all([WZ.json(u), WZ.json('/api/brecherspitz').catch(function () { return null; })]).then(function (a) {
    var alm = a[0][0].hourly, gipfel = a[0][1].hourly, m = a[1], mess = m && m.temperatur && m.temperatur[0];
    var diff = null;
    if (mess) { var i = gipfel.time.indexOf(mess.zeit.slice(0, 13) + ':00'); if (i < 0) i = 0; diff = gipfel.temperature_2m[i] - mess.wert; }
    var std = [];
    alm.time.forEach(function (t, i) { var n = alm.precipitation[i] || 0; if (n < 0.1) return; var g = alm.snowfall_height[i], art = g == null ? '?' : g <= 1275 ? '❄️ Schnee' : g >= 1475 ? '🌧️ Regen' : '🌨️ Schneeregen'; std.push({ t: t, n: n, g: g, art: art }); });
    var html = std.length ? '<p style="margin:0 0 6px;"><strong>Niederschlag in den nächsten 48 Stunden an der Alm (1.375 m):</strong></p><div style="display:grid;gap:3px;max-height:280px;overflow-y:auto;">' + std.map(function (s) {
      return '<div style="display:grid;grid-template-columns:96px 112px 1fr;gap:6px;font-size:.88rem;"><span>' + WZ.tag(new Date(s.t)) + ' ' + s.t.slice(11, 16) + '</span><span>' + s.art + '</span><span>' + WZ.z(s.n, 1) + ' mm · Grenze ca. ' + (s.g == null ? '–' : WZ.z(Math.round(s.g / 50) * 50) + ' m') + '</span></div>'; }).join('') + '</div>'
      : '<p>In den nächsten 48 Stunden rechnet das Modell an der Alm mit keinem nennenswerten Niederschlag.</p>';
    if (diff != null) html += '<p style="margin:10px 0 0;">🌡️ Abgleich: An der Brecherspitz (ca. 1.625 m) wurden zuletzt <strong>' + WZ.z(mess.wert, 1) + ' °C</strong> gemessen, das Modell sagt für diese Höhe ' + WZ.z(mess.wert + diff, 1) + ' °C. ' +
      (Math.abs(diff) < 1 ? 'Das passt – die Schneefallgrenze ist gerade glaubwürdig.' : diff > 0 ? 'Das Modell ist gerade ' + WZ.z(diff, 1) + ' °C zu warm – Schnee ist eher wahrscheinlicher und die Grenze liegt eher tiefer.' : 'Das Modell ist gerade ' + WZ.z(-diff, 1) + ' °C zu kalt – Regen ist eher wahrscheinlicher und die Grenze liegt eher höher.') + '</p>';
    el.innerHTML = html + WZ.quelle('Einteilung: Schneefallgrenze mindestens 100 m unter der Alm = Schnee, mindestens 100 m darüber = Regen, dazwischen Schneeregen. ' + WZ.OM + ' Messung: Lawinenwarndienst Bayern / Bayerisches Landesamt für Umwelt (CC BY 4.0).');
  }).catch(function () { WZ.fehler(el); });
};
