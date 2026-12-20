/* Fällt gerade etwas an der Alm? 10-Minuten-Niederschlag der DWD-Station Obere Firstalm (04617). */
WZ.niederschlag = function (el) {
  el.innerHTML = '<p>Lade die Messwerte der Station …</p>';
  Promise.all([WZ.json('/api/firstalm'), WZ.json('/api/brecherspitz').catch(function () { return null; })]).then(function (a) {
    var Z = a[0].zehn || [], m = a[1], t = m && m.temperatur && m.temperatur[0]; if (!Z.length) return WZ.fehler(el);
    var letzt = new Date(Z[Z.length - 1].t), sum = function (min) { var g = letzt - min * 6e4; return Z.filter(function (z) { return new Date(z.t) > g; }).reduce(function (s, z) { return s + z.mm; }, 0); };
    var h1 = sum(60), h6 = sum(360), h24 = sum(1440), L = Z.slice(-36), mx = Math.max(0.3, Math.max.apply(null, L.map(function (z) { return z.mm; })));
    var jetzt = h1 >= 0.1 ? (h1 >= 2 ? '🌧️ Es fällt gerade kräftig Niederschlag.' : '🌦️ Es fällt gerade etwas Niederschlag.') : '☀️ In der letzten Stunde ist nichts gefallen.';
    var svg = '<svg viewBox="0 0 360 90" style="width:100%;height:auto;display:block;background:#fff;border-radius:10px;" role="img" aria-label="Niederschlag der letzten 6 Stunden in 10-Minuten-Schritten">' + L.map(function (z, i) { var h = z.mm / mx * 64; return '<rect x="' + (6 + i * 9.7) + '" y="' + (74 - h) + '" width="7.5" height="' + Math.max(h, z.mm > 0 ? 1.5 : 0) + '" rx="1.5" fill="#0369a1"/>'; }).join('') +
      '<line x1="4" x2="356" y1="74.5" y2="74.5" stroke="#cbd5e1"/><text x="6" y="87" font-size="9" fill="#64748b">vor 6 Std.</text><text x="354" y="87" font-size="9" text-anchor="end" fill="#64748b">' + WZ.hm(letzt) + ' Uhr</text></svg>';
    el.innerHTML = '<p style="margin:0 0 6px;font-weight:700;">' + jetzt + '</p>' + svg +
      '<div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:8px;font-size:.92rem;"><span>1 Std.: <strong>' + WZ.z(h1, 1) + ' mm</strong></span><span>6 Std.: <strong>' + WZ.z(h6, 1) + ' mm</strong></span><span>24 Std.: <strong>' + WZ.z(h24, 1) + ' mm</strong></span></div>' +
      (t ? '<p style="margin:8px 0 0;">🌡️ An der Brecherspitz (ca. 1.625 m) zuletzt ' + WZ.z(t.wert, 1) + ' °C. ' + (t.wert <= 0 ? 'Oben fällt Niederschlag als Schnee.' : t.wert >= 3 ? 'Bis auf die Gipfel eher Regen.' : 'Grenzbereich – an der Alm Schnee oder Schneeregen möglich.') + '</p>' : '') +
      '<p style="margin:6px 0 0;font-size:.85rem;color:#475569;">1 mm Niederschlag sind etwa 1 cm Neuschnee, bei sehr kaltem, lockerem Schnee mehr.</p>' +
      WZ.quelle('Gemessen an der Station des Deutschen Wetterdienstes an der Oberen Firstalm (04617, 1.373 m), 10-Minuten-Werte, Stand ' + WZ.hm(letzt) + ' Uhr. Quelle: Deutscher Wetterdienst (CC BY 4.0). Temperatur: Lawinenwarndienst Bayern / Bayerisches Landesamt für Umwelt (CC BY 4.0).');
  }).catch(function () { WZ.fehler(el); });
};
