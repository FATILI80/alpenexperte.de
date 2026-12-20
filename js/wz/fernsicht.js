/* Fernsicht heute: gemessene Sichtweite (DWD) und welche Gipfel aus unserem Panorama in dieser Entfernung liegen. */
WZ.fernsicht = function (el) {
  el.innerHTML = '<p>Lade die Sichtweite …</p>';
  Promise.all([WZ.json('/api/dwd'), WZ.json('/js/wz/gipfel.json')]).then(function (a) {
    var d = a[0], G = a[1]; if (!d.sicht_m) return WZ.fehler(el);
    var km = d.sicht_m / 1000, st = (d.stationen || []).filter(function (s) { return s.wert === 'visibility'; })[0], sn = st && st.station ? st.station.name + ' (' + WZ.z(st.station.hoehe) + ' m)' : (d.station ? d.station.name : 'DWD-Station');
    var drin = G.filter(function (g) { return g[2] <= km; }).sort(function (a, b) { return b[2] - a[2]; }), raus = G.filter(function (g) { return g[2] > km; }).sort(function (a, b) { return a[2] - b[2]; });
    el.innerHTML = '<div style="font-size:1.5rem;font-weight:800;color:#0369a1;">Sicht ca. ' + WZ.z(km) + ' km</div><div style="font-size:.88rem;color:#475569;">gemessen ' + WZ.hm(new Date(d.zeit)) + ' Uhr in ' + sn + '</div>' +
      '<p style="margin:10px 0 4px;"><strong>Von der Oberen Firstalm aus damit in Reichweite:</strong></p><p style="margin:0;">' + (drin.length ? drin.slice(0, 8).map(function (g) { return g[0] + ' (' + WZ.z(g[2], 1).replace(',0', '') + ' km)'; }).join(' · ') : 'kaum ein Gipfel – trüb') + '</p>' +
      (raus.length ? '<p style="margin:6px 0 0;font-size:.9rem;color:#475569;">Wahrscheinlich nicht zu sehen: ' + raus.slice(0, 5).map(function (g) { return g[0] + ' (' + WZ.z(g[2]) + ' km)'; }).join(', ') + '</p>' : '<p style="margin:6px 0 0;">Alle Gipfel unseres Panoramas liegen in Sichtweite. 👉 <a href="/content/panorama/index.html">Welcher Berg ist das?</a></p>') +
      WZ.quelle('Sichtweite: Deutscher Wetterdienst (DWD), über brightsky.dev. Achtung: Die Messstation liegt im Tal – an der Alm kann die Sicht besser (über dem Nebel) oder schlechter (in den Wolken) sein. Gipfel und Entfernungen: unser Panorama (Copernicus GLO-30, OpenStreetMap).');
  }).catch(function () { WZ.fehler(el); });
};
