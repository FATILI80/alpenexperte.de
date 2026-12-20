/* Sonnenbrand-Gefahr: UV-Index vom Modell, eingeordnet nach den WHO-Stufen. */
WZ.uv = function (el) {
  el.innerHTML = '<p>Lade den UV-Index …</p>';
  var u = 'https://api.open-meteo.com/v1/forecast?latitude=47.6701&longitude=11.854&elevation=1375&daily=uv_index_max&forecast_days=3&timezone=Europe%2FBerlin';
  Promise.all([WZ.json(u), WZ.json('/api/brecherspitz').catch(function () { return null; })]).then(function (a) {
    var d = a[0].daily, sch = a[1] && a[1].schnee && a[1].schnee[0] ? a[1].schnee[0].wert : null;
    var stufe = function (x) { return x < 3 ? ['niedrig', '#16a34a', 'Kein Schutz nötig – außer auf Schnee länger draußen.'] : x < 6 ? ['mäßig', '#eab308', 'Mittags Schatten, Sonnenbrille, Sonnencreme.'] : x < 8 ? ['hoch', '#ea580c', 'Sonnencreme mit hohem Schutz, Kopfbedeckung, Sonnenbrille.'] : x < 11 ? ['sehr hoch', '#dc2626', 'Mittags Sonne meiden, voller Schutz.'] : ['extrem', '#7c3aed', 'Möglichst nicht in die Mittagssonne.']; };
    el.innerHTML = d.time.map(function (t, i) { var x = d.uv_index_max[i] || 0, s = stufe(x); return '<div style="display:flex;gap:10px;align-items:center;margin:6px 0;"><span style="background:' + s[1] + ';color:#fff;font-weight:800;border-radius:8px;padding:6px 10px;min-width:42px;text-align:center;">' + WZ.z(x, 0) + '</span><span><strong>' + WZ.tag(new Date(t)) + ': ' + s[0] + '</strong><br><span style="font-size:.88rem;">' + s[2] + '</span></span></div>'; }).join('') +
      '<p style="margin:8px 0 0;">⛰️ In den Bergen ist die UV-Strahlung höher als im Tal: laut WHO etwa 10 % mehr je 1.000 Höhenmeter.' + (sch != null && sch >= 5 ? ' ❄️ Gerade liegt Schnee (Messstelle Spitzingsee: ' + WZ.z(sch) + ' cm) – frischer Schnee wirft laut WHO bis zu 80 % der UV-Strahlung zurück. Deshalb auch an grauen Tagen Sonnenbrille.' : '') + '</p>' +
      WZ.quelle('UV-Index: Tageshöchstwert laut Modell. ' + WZ.OM + ' Einordnung und Höhen-/Schneeangaben: Weltgesundheitsorganisation (WHO), „Global Solar UV Index – A Practical Guide“. Schneehöhe: Bayerisches Landesamt für Umwelt (CC BY 4.0).');
  }).catch(function () { WZ.fehler(el); });
};
