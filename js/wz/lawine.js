/* Lawinenlage für die Region der Oberen Firstalm (Bayerische Voralpen Mitte, DE-BY-42) – Lawinenwarndienst Bayern. */
WZ.lawine = function (el) {
  el.innerHTML = '<p>Lade den Lawinenlagebericht …</p>';
  var ST = { low: [1, 'gering', '#16a34a'], moderate: [2, 'mäßig', '#eab308'], considerable: [3, 'erheblich', '#ea580c'], high: [4, 'groß', '#dc2626'], very_high: [5, 'sehr groß', '#7f1d1d'] };
  var PR = { new_snow: 'Neuschnee', wind_slab: 'Triebschnee', persistent_weak_layers: 'Altschnee', wet_snow: 'Nassschnee', gliding_snow: 'Gleitschnee', cornices: 'Wechten', favourable_situation: 'günstige Situation', no_distinct_avalanche_problem: 'kein ausgeprägtes Problem' };
  var ZT = { all_day: 'ganztägig', earlier: 'vormittags', later: 'im Tagesverlauf' };
  var RI = { N: 'N', NE: 'NO', E: 'O', SE: 'SO', S: 'S', SW: 'SW', W: 'W', NW: 'NW' };
  function hoehe(e) { if (!e) return ''; var f = function (v) { return v === 'treeline' ? 'Waldgrenze' : WZ.z(+v) + ' m'; }; return e.lowerBound && e.upperBound ? ' zwischen ' + f(e.lowerBound) + ' und ' + f(e.upperBound) : e.lowerBound ? ' oberhalb ' + f(e.lowerBound) : ' unterhalb ' + f(e.upperBound); }
  WZ.json('/api/lawine').then(function (d) {
    var jetzt = Date.now(), B = (d.berichte || []).filter(function (b) { return b.validTime && Date.parse(b.validTime.endTime) > jetzt; });
    if (!B.length) { el.innerHTML = '<p>Gerade liegt kein gültiger Lawinenlagebericht vor (außerhalb der Saison oder noch nicht erschienen). Immer aktuell: <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">Lawinenwarndienst Bayern</a>.</p>'; return; }
    el.innerHTML = B.map(function (b) {
      var bis = new Date(b.validTime.endTime), von = new Date(b.validTime.startTime);
      var st = b.dangerRatings.map(function (r) { var s = ST[r.mainValue] || [0, r.mainValue, '#64748b']; return '<div style="display:flex;gap:10px;align-items:center;margin:4px 0;"><span style="background:' + s[2] + ';color:#fff;font-weight:800;border-radius:8px;padding:6px 12px;min-width:34px;text-align:center;">' + s[0] + '</span><span><strong>' + s[1] + '</strong>' + hoehe(r.elevation) + (r.validTimePeriod && r.validTimePeriod !== 'all_day' ? ', ' + ZT[r.validTimePeriod] : '') + '</span></div>'; }).join('');
      var pr = (b.avalancheProblems || []).map(function (p) { return '<li>' + (PR[p.problemType] || p.problemType) + (p.aspects && p.aspects.length ? ' – Hangrichtungen ' + p.aspects.map(function (a) { return RI[a] || a; }).join(', ') : '') + hoehe(p.elevation) + '</li>'; }).join('');
      return '<div style="margin-bottom:10px;"><div style="font-size:.85rem;color:#475569;">Gültig ' + WZ.tag(von) + ' ' + WZ.hm(von) + ' bis ' + WZ.tag(bis) + ' ' + WZ.hm(bis) + ' Uhr</div>' + st + (pr ? '<p style="margin:8px 0 2px;font-weight:700;">Lawinenprobleme</p><ul style="margin:0;padding-left:20px;">' + pr + '</ul>' : '') + '</div>';
    }).join('') + '<p style="margin:6px 0 0;"><strong>Das ist nur die Kurzfassung.</strong> Gefahrenstellen und Verhaltenshinweise stehen im <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">vollständigen Lagebericht</a> – vor jeder Wintertour dort lesen.</p>' +
      WZ.quelle('Quelle: Lawinenwarndienst Bayern (Bayerisches Landesamt für Umwelt), Region Bayerische Voralpen Mitte (DE-BY-42) – zu ihr gehören laut den EAWS-Regionsgrenzen Obere Firstalm, Rotwand und Brecherspitz. Daten im EAWS-Format über avalanche.report.');
  }).catch(function () { WZ.fehler(el, 'Der Lagebericht konnte nicht geladen werden. Direkt beim <a href="https://lawinenwarndienst.bayern.de/" target="_blank" rel="noopener">Lawinenwarndienst Bayern</a> nachsehen.'); });
};
