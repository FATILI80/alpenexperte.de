/* Sternenkarte für die Obere Firstalm (47,6701 N, 11,8540 E)
   Nutzt D3-Celestial (Olaf Frohn, BSD-3-Clause, siehe /js/vendor/celestial/LICENSE),
   d3 und d3.geo.projection (BSD-3-Clause). Alles liegt auf diesem Server; es werden keine
   Fremdserver aufgerufen und kein Standort des Besuchers abgefragt. */
(function () {
  var box = document.getElementById('sternenkarte');
  if (!box) return;
  var B = '/js/vendor/celestial/', started = false;
  var LAT = 47.6701, LON = 11.8540, names = false;

  function laden(src, cb) {
    var s = document.createElement('script');
    s.src = src; s.onload = cb; s.onerror = function () { box.innerHTML = '<p>Die Sternenkarte konnte nicht geladen werden.</p>'; };
    document.head.appendChild(s);
  }
  function starten() {
    if (started) return; started = true;
    var st = document.createElement('style'); st.textContent = '#celestial-form{display:none!important}'; document.head.appendChild(st);
    var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = B + 'celestial.css'; document.head.appendChild(css);
    laden(B + 'd3.min.js', function () {
      laden(B + 'd3.geo.projection.min.js', function () {
        laden(B + 'celestial.min.js', zeichnen);
      });
    });
  }
  function zeichnen() {
    var breite = Math.max(260, Math.min((box.clientWidth || 600) - 44, 676));
    Celestial.display({
      width: breite,
      projection: 'stereographic',
      transform: 'equatorial',
      center: null,
      geopos: [LAT, LON],
      follow: 'zenith',
      location: true,
      form: false,
      controls: false,
      interactive: false,
      zoomlevel: null,
      zoomextend: 4,
      container: 'celestial-map',
      datapath: B + 'data/',
      culture: 'de',
      lang: 'de',
      background: { fill: '#0b1230', opacity: 1, stroke: '#cccccc', width: 1 },
      stars: { show: true, limit: 4.8, colors: false, style: { fill: '#ffffff', opacity: 0.95 }, names: false, proper: false, size: 5, data: 'stars.6.json' },
      dsos: { show: false },
      constellations: { show: true, names: false, desig: false, lines: true,
        namestyle: { fill: '#c9c9a0', font: '12px Helvetica, Arial, sans-serif', align: 'center', baseline: 'middle' },
        linestyle: { stroke: '#7f8fb8', width: 1, opacity: 0.6 }, bounds: false },
      mw: { show: true, style: { fill: '#ffffff', opacity: 0.14 } },
      planets: { show: true, which: ['ter', 'sol', 'mer', 'ven', 'lun', 'mar', 'jup', 'sat'] },
      lines: { graticule: { show: false }, equatorial: { show: false }, ecliptic: { show: true, stroke: '#66cc66', width: 1, opacity: 0.5 }, galactic: { show: false }, supergalactic: { show: false } },
      horizon: { show: true, stroke: '#cccccc', width: 1.2, fill: '#000000', opacity: 0.55 },
      daylight: { show: false }
    });
    var cv = box.querySelector('canvas');
    if (cv) { cv.style.width = breite + 'px'; cv.style.height = 'auto'; cv.style.maxWidth = '100%'; cv.style.display = 'block'; cv.style.margin = '0 auto'; }
    jetzt();
    Celestial.apply({ constellations: { names: false } });
    var tg = document.getElementById('sternenkarte-namen');
    if (tg) tg.addEventListener('click', function () {
      names = !names;
      Celestial.apply({ constellations: { names: names } });
      tg.textContent = names ? 'Sternbild-Namen ausblenden' : 'Sternbild-Namen einblenden';
    });
  }
  function jetzt() {
    var d = new Date();
    Celestial.skyview({ date: d, location: [LAT, LON], timezone: -d.getTimezoneOffset() });
  }

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { o.disconnect(); starten(); } }, { rootMargin: '300px' }).observe(box);
  } else { starten(); }
})();
