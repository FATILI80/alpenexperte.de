/* Polarlicht-Hinweis: lädt die NOAA-SWPC-Kp-Vorhersage (services.swpc.noaa.gov) und warnt ab Kp 7 in den nächsten 48 Stunden.
   Ohne gültige Daten wird nur auf die offizielle Seite verwiesen – es wird nichts geraten. */
(function () {
  var box = document.getElementById('polarlicht-live');
  if (!box) return;
  var LINK = ' <a href="https://www.swpc.noaa.gov/products/planetary-k-index" target="_blank" rel="noopener">NOAA SWPC: Kp-Index</a>';
  function zeit(d) { return d.toLocaleString('de-DE', { weekday: 'short', day: 'numeric', month: 'numeric', hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }); }
  function fehler() { box.innerHTML = 'Die Vorhersage konnte nicht geladen werden. Aktuelle Werte:' + LINK; }
  fetch('https://services.swpc.noaa.gov/products/noaa-planetary-k-index-forecast.json', { cache: 'no-store' })
    .then(function (r) { if (!r.ok) throw 0; return r.json(); })
    .then(function (j) {
      var jetzt = Date.now(), rows = [];
      (Array.isArray(j) ? j : []).forEach(function (e) {
        var t, k;
        if (Array.isArray(e)) { t = e[0]; k = e[1]; } else if (e && typeof e === 'object') { t = e.time_tag; k = e.kp; }
        k = parseFloat(k);
        if (!t || !isFinite(k)) return;
        t = String(t).replace(' ', 'T'); if (!/(Z|[+-]\d\d:?\d\d)$/.test(t)) t += 'Z';
        var d = new Date(t); if (isNaN(d)) return;
        rows.push({ d: d, k: k });
      });
      rows = rows.filter(function (x) { return x.d.getTime() > jetzt - 3 * 3600e3 && x.d.getTime() < jetzt + 48 * 3600e3; });
      if (!rows.length) return fehler();
      var max = rows.reduce(function (a, x) { return x.k > a.k ? x : a; }, rows[0]);
      if (max.k >= 7) {
        box.style.background = '#fef3c7'; box.style.borderLeft = '5px solid #b45309';
        box.innerHTML = '<strong>Polarlicht möglich:</strong> Die NOAA sagt für die nächsten 48 Stunden bis zu Kp ' + max.k.toFixed(1).replace('.', ',') + ' voraus (um ' + zeit(max.d) + ' Uhr). Bei klarem Himmel Richtung Norden schauen, auch ein Foto mit dem Handy lohnt sich. Eine Prognose ist keine Garantie.' + LINK;
      } else {
        box.innerHTML = 'Aktuell keine Vorhersage mit Kp 7 oder mehr (höchster Prognosewert der nächsten 48 Stunden: Kp ' + max.k.toFixed(1).replace('.', ',') + '; NOAA SWPC).' + LINK;
      }
    })
    .catch(fehler);
})();
