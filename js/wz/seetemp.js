/* Wassertemperatur Schliersee: Messwerte des Gewässerkundlichen Dienstes Bayern. */
WZ.seetemp = function (el) {
  el.innerHTML = '<p>Lade die Wassertemperatur …</p>';
  WZ.json('/api/seetemp').then(function (d) {
    var W = d.werte || []; if (!W.length) return WZ.fehler(el);
    var j = W[0], alt = W.filter(function (w) { return Date.parse(w.zeit) <= Date.parse(j.zeit) - 864e5 + 18e5; })[0];
    var gef = j.wert < 15 ? 'Sehr kalt – nur kurz rein, Kälteschock-Gefahr.' : j.wert < 19 ? 'Erfrischend kühl.' : j.wert < 23 ? 'Angenehm zum Schwimmen.' : 'Warm – Hochsommer am See.';
    el.innerHTML = '<div style="font-size:1.6rem;font-weight:800;color:#0369a1;">' + WZ.z(j.wert, 1) + ' °C</div><div style="font-size:.88rem;color:#475569;">Schliersee, gemessen ' + WZ.tag(new Date(j.zeit)) + ' ' + j.zeit.slice(11, 16) + ' Uhr' + (alt ? ' · vor 24 Stunden ' + WZ.z(alt.wert, 1) + ' °C' : '') + '</div><p style="margin:8px 0 0;">' + gef + '</p>' +
      '<p style="margin:6px 0 0;font-size:.9rem;">Der Spitzingsee liegt rund 300 m höher und ist meist kälter – für ihn gibt es keine öffentliche Messstelle.</p>' +
      WZ.quelle('Datenquelle: Gewässerkundlicher Dienst Bayern, Bayerisches Landesamt für Umwelt (CC BY 4.0), Messstelle Schliersee (18222008).');
  }).catch(function () { WZ.fehler(el); });
};
