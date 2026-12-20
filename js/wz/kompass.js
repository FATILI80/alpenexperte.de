/* Kompass-Abweichung (Missweisung) am Spitzing nach dem World Magnetic Model WMM2025 (NOAA/BGS). */
WZ.kompass = function (el) {
  var j = new Date().getFullYear() + (new Date().getMonth() + 0.5) / 12, d = 4.41 + 0.11 * (j - 2026.97);
  el.innerHTML = '<div style="font-size:1.5rem;font-weight:800;color:#b91c1c;">' + WZ.z(d, 1) + '° Ost</div><div style="font-size:.88rem;color:#475569;">Missweisung an der Oberen Firstalm, ' + new Date().toLocaleDateString('de-DE', { month: 'long', year: 'numeric' }) + '</div>' +
    '<svg viewBox="0 0 200 200" style="width:160px;height:auto;display:block;margin:10px auto;" role="img" aria-label="Geografisch Nord und magnetisch Nord"><circle cx="100" cy="100" r="88" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>' +
    '<line x1="100" y1="100" x2="100" y2="14" stroke="#0f172a" stroke-width="3"/><text x="100" y="10" font-size="12" text-anchor="middle" fill="#0f172a">geogr. N</text>' +
    '<line x1="100" y1="100" x2="' + (100 + 86 * Math.sin(d * 4 * Math.PI / 180)) + '" y2="' + (100 - 86 * Math.cos(d * 4 * Math.PI / 180)) + '" stroke="#dc2626" stroke-width="3"/><text x="' + (104 + 86 * Math.sin(d * 4 * Math.PI / 180)) + '" y="' + (26 - 0) + '" font-size="12" fill="#dc2626">magn. N</text>' +
    '<text x="100" y="190" font-size="10" text-anchor="middle" fill="#64748b">Winkel zur Verdeutlichung vierfach überzeichnet</text></svg>' +
    '<ul style="margin:0;padding-left:20px;line-height:1.6;"><li>Die Kompassnadel zeigt hier etwa ' + WZ.z(d, 1) + '° östlich von geografisch Nord.</li><li>Auf kurzen Strecken macht das wenig aus – auf 1 km Strecke aber schon rund ' + WZ.z(Math.tan(d * Math.PI / 180) * 1000 / 10) * 10 + ' m seitlich aus.</li><li>Genau rechnen: Kartenrichtung (Grad) − ' + WZ.z(d, 1) + ' = Kompassrichtung.</li><li>Die Abweichung wächst gerade um etwa 0,1° pro Jahr.</li></ul>' +
    WZ.quelle('Berechnet mit dem World Magnetic Model WMM2025 (NOAA / British Geological Survey) für 47,67° N, 11,85° O, 1.375 m. Smartphone-Kompasse rechnen meist schon selbst auf geografisch Nord um.');
};
