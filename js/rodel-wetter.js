/* Rodelwetter heute Abend an der Oberen Firstalm: Mond (berechnet), Wetter (Open-Meteo, erst nach Klick). */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return n.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function mond() {
    if (typeof Astronomy === 'undefined') { $('rw-mond').textContent = ''; return; }
    var obs = new Astronomy.Observer(47.6701, 11.854, 1375), h = new Date(); h.setHours(20, 0, 0, 0);
    var ill = Astronomy.Illumination(Astronomy.Body.Moon, h).phase_fraction * 100;
    var eq = Astronomy.Equator(Astronomy.Body.Moon, h, obs, true, true), hor = Astronomy.Horizon(h, obs, eq.ra, eq.dec, 'normal');
    $('rw-mond').innerHTML = '🌙 Mond heute um 20 Uhr: <strong>' + z(ill) + ' % beleuchtet</strong>, ' + (hor.altitude > 0 ? z(hor.altitude) + '° über dem Horizont' : 'unter dem Horizont') + ' (berechnet).';
  }
  if (typeof Astronomy === 'undefined') window.addEventListener('load', mond); else mond();
  var b = $('rw-laden'); if (!b) return;
  b.addEventListener('click', function () {
    var box = $('rw-wetter'); box.textContent = 'lädt …';
    fetch('https://api.open-meteo.com/v1/forecast?latitude=47.6701&longitude=11.854&elevation=1375&hourly=temperature_2m,apparent_temperature,precipitation,snowfall,wind_gusts_10m,weather_code&forecast_days=1&timezone=Europe%2FBerlin')
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
        var h = d.hourly, t = [], g = 0, n = 0, rg = 0, tmin = 99, tmax = -99, gf = 99;
        h.time.forEach(function (zt, i) { var s = +zt.slice(11, 13); if (s < 17 || s > 22) return; tmin = Math.min(tmin, h.temperature_2m[i]); tmax = Math.max(tmax, h.temperature_2m[i]); gf = Math.min(gf, h.apparent_temperature[i]); g = Math.max(g, h.wind_gusts_10m[i]); n += h.snowfall[i] || 0; rg += h.precipitation[i] || 0; });
        var hinweis = [];
        if (n >= 1) hinweis.push('❄️ Es schneit (ca. ' + z(n, 1) + ' cm)');
        else if (rg >= 0.5) hinweis.push(tmax > 0.5 ? '🌧️ Regen möglich (' + z(rg, 1) + ' mm), Bahn kann weich oder nass werden' : '🌨️ Niederschlag möglich (' + z(rg, 1) + ' mm)');
        if (g >= 50) hinweis.push('💨 Böen bis ' + z(g) + ' km/h');
        if (gf <= -10) hinweis.push('🥶 gefühlt bis ' + z(gf) + ' °C – warm anziehen');
        box.innerHTML = '🌡️ ' + z(tmin) + ' bis ' + z(tmax) + ' °C (gefühlt bis ' + z(gf) + ' °C) · Böen bis ' + z(g) + ' km/h' + (hinweis.length ? '<br>' + hinweis.join(' · ') : '<br>✅ Trocken laut Modell.');
      }).catch(function () { box.innerHTML = 'Wetter konnte nicht geladen werden. Siehe <a href="/wetter-webcams.html">Wetter &amp; Webcams</a>.'; });
  });
})();
