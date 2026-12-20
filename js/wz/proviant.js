/* Trinken & Essen für die Tour: Energie nach dem Compendium of Physical Activities (MET), Trinkmenge als Faustregel. */
WZ.proviant = function (el) {
  var R = function (id, l, mn, mx, st, v, e) { return '<label style="display:block;font-weight:700;margin:6px 0 2px;" for="' + id + '">' + l + ': <span id="' + id + '-w" style="color:#1d4ed8;"></span></label><input type="range" id="' + id + '" min="' + mn + '" max="' + mx + '" step="' + st + '" value="' + v + '" style="width:100%;" data-e="' + e + '">'; };
  el.innerHTML = R('pv-kg', 'Gewicht mit Rucksack', 40, 130, 5, 80, 'kg') + R('pv-h', 'Gehzeit', 1, 10, 0.5, 4, 'Std.') + R('pv-t', 'Temperatur unterwegs', -10, 35, 1, 15, '°C') + '<div id="pv-o" style="margin-top:10px;"></div>' +
    WZ.quelle('Energie: Bergwandern ≈ 6 MET (Compendium of Physical Activities, Ainsworth u. a., Code 17080 „hiking, cross country“); kcal ≈ MET × kg × Stunden. Trinken: Faustregel rund 0,5 l pro Stunde, ab 25 °C mehr, im Winter nicht weniger (trockene Kaltluft). Grobe Orientierung, keine medizinische Empfehlung.');
  var q = function (s) { return el.querySelector(s); };
  function rech() {
    ['pv-kg', 'pv-h', 'pv-t'].forEach(function (id) { var i = q('#' + id); q('#' + id + '-w').textContent = WZ.z(i.value, id === 'pv-h' ? 1 : 0).replace(',0', '') + ' ' + i.getAttribute('data-e'); });
    var kg = +q('#pv-kg').value, h = +q('#pv-h').value, t = +q('#pv-t').value, kcal = 6 * kg * h, l = h * (0.5 + (t >= 25 ? 0.25 : 0) + (t >= 30 ? 0.25 : 0));
    q('#pv-o').innerHTML = '<div style="display:flex;gap:16px;flex-wrap:wrap;"><div><div style="font-size:1.5rem;font-weight:800;color:#0369a1;">' + WZ.z(Math.round(l * 4) / 4, 2).replace(/,?0+$/, '') + ' l</div><div style="font-size:.85rem;">trinken</div></div><div><div style="font-size:1.5rem;font-weight:800;color:#b45309;">≈ ' + WZ.z(Math.round(kcal / 50) * 50) + ' kcal</div><div style="font-size:.85rem;">Energieverbrauch</div></div></div>' +
      '<p style="margin:8px 0 0;">Zum Vergleich: eine Brezn hat etwa 250 kcal, ein Müsliriegel etwa 100–150 kcal. Es muss nicht alles unterwegs gegessen werden – aber leer sollte niemand am Gipfel ankommen. ' + (t <= 0 ? 'Bei Kälte warmen Tee in der Thermosflasche mitnehmen.' : '') + '</p>';
  }
  el.querySelectorAll('input').forEach(function (i) { i.addEventListener('input', rech); }); rech();
};
