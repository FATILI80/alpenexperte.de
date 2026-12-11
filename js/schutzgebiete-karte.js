/* Amtliche Schutzgebiete (LfU Bayern, WMS, CC BY 4.0) auf OpenStreetMap – lädt erst nach Klick. */
(function () {
  var knopf = document.getElementById('sg-laden'), box = document.getElementById('sg-karte'); if (!knopf || !box) return;
  function css(h) { var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = h; document.head.appendChild(l); }
  function js(s, f) { var e = document.createElement('script'); e.src = s; e.onload = f; document.head.appendChild(e); }
  knopf.addEventListener('click', function () {
    knopf.disabled = true; knopf.textContent = 'Karte lädt …'; box.style.display = 'block';
    css('/vendor/leaflet-1.9.4/leaflet.css');
    js('/vendor/leaflet-1.9.4/leaflet.js', function () {
      var m = L.map(box, { scrollWheelZoom: false }).setView([47.655, 11.89], 12);
      var osm = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 17, attribution: '© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>-Mitwirkende' }).addTo(m);
      var LFU = 'https://www.lfu.bayern.de/gdi/wms/natur/schutzgebiete?', ATT = 'Schutzgebiete: Datenquelle Bayerisches Landesamt für Umwelt, <a href="https://www.lfu.bayern.de" target="_blank" rel="noopener">www.lfu.bayern.de</a> (CC BY 4.0)';
      function wms(name) { return L.tileLayer.wms(LFU, { layers: name, format: 'image/png', transparent: true, version: '1.3.0', opacity: .65, attribution: ATT }); }
      var lagen = {
        'Naturschutzgebiete': wms('naturschutzgebiet').addTo(m),
        'FFH-Gebiete (Natura 2000)': wms('fauna_flora_habitat_gebiet').addTo(m),
        'Vogelschutzgebiete (Natura 2000)': wms('vogelschutzgebiet'),
        'Landschaftsschutzgebiete': wms('landschaftsschutzgebiet')
      };
      L.control.layers({ 'OpenStreetMap': osm }, lagen, { collapsed: false }).addTo(m);
      L.marker([47.6701, 11.854]).addTo(m).bindPopup('<strong>Obere Firstalm</strong><br>1.375 m');
      m.on('click', function (e) {
        var p = m.latLngToContainerPoint(e.latlng, m.getZoom()), s = m.getSize(), b = m.getBounds();
        var bb = [b.getSouth(), b.getWest(), b.getNorth(), b.getEast()].join(',');
        var q = LFU + 'SERVICE=WMS&VERSION=1.3.0&REQUEST=GetFeatureInfo&LAYERS=naturschutzgebiet,fauna_flora_habitat_gebiet,vogelschutzgebiet,landschaftsschutzgebiet&QUERY_LAYERS=naturschutzgebiet,fauna_flora_habitat_gebiet,vogelschutzgebiet,landschaftsschutzgebiet&INFO_FORMAT=text/html&CRS=EPSG:4326&BBOX=' + bb + '&WIDTH=' + s.x + '&HEIGHT=' + s.y + '&I=' + Math.round(p.x) + '&J=' + Math.round(p.y) + '&FEATURE_COUNT=5';
        L.popup().setLatLng(e.latlng).setContent('<a href="' + q + '" target="_blank" rel="noopener">Schutzgebiete an dieser Stelle beim LfU anzeigen ↗</a>').openOn(m);
      });
      knopf.textContent = '✓ Karte geladen';
    });
  });
})();
