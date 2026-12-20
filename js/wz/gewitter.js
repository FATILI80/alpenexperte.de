/* Gewitter-Abstand: Sekunden zwischen Blitz und Donner zählen. Schall legt rund 343 m pro Sekunde zurück (bei 20 °C). */
WZ.gewitter = function (el) {
  el.innerHTML = '<label style="display:block;font-weight:700;margin-bottom:4px;" for="gw-s">Sekunden zwischen Blitz und Donner: <span id="gw-w" style="color:#1d4ed8;"></span></label><input type="range" id="gw-s" min="1" max="60" value="15" style="width:100%;"><div id="gw-o" style="margin-top:10px;"></div>' +
    WZ.quelle('Faustregel: Sekunden ÷ 3 ≈ Entfernung in Kilometern. Blitze können noch in rund 10 km Entfernung vom Gewitter einschlagen – deshalb gilt unter 30 Sekunden: sofort handeln (30/30-Regel, z. B. US-Wetterdienst NOAA). Verhalten nach den Empfehlungen des Deutschen Alpenvereins.');
  var s = el.querySelector('#gw-s'), o = el.querySelector('#gw-o'), w = el.querySelector('#gw-w');
  function rech() {
    var sek = +s.value, km = sek * 0.343; w.textContent = sek + ' s';
    o.innerHTML = '<div style="font-size:1.5rem;font-weight:800;color:' + (sek < 30 ? '#b91c1c' : '#0f172a') + ';">ca. ' + WZ.z(km, 1) + ' km</div>' +
      (sek < 30 ? '<ul style="margin:6px 0 0;padding-left:20px;line-height:1.55;"><li><strong>Du bist in Reichweite.</strong> Grate, Gipfel und Kreuze sofort verlassen, Stahlseile loslassen.</li><li>Nicht unter einzelne Bäume, nicht an Felskanten oder Wasser.</li><li>Bei Schutzlosigkeit: in eine Mulde, Füße zusammen auf den Rucksack hocken, Kopf einziehen, Abstand zur Gruppe halten.</li><li>Erst 30 Minuten nach dem letzten Donner weitergehen.</li></ul>'
        : '<p style="margin:6px 0 0;">Noch Abstand – aber Gewitter ziehen schnell. Jetzt schon den kürzesten Weg nach unten oder zur nächsten Hütte wählen und weiter zählen.</p>');
  }
  s.addEventListener('input', rech); rech();
};
