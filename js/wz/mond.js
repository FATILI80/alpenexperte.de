/* Mondschein-Planer: Wann steht der Mond abends über den Bergen der Oberen Firstalm? Astronomy Engine + eigener Horizont (Copernicus GLO-30). */
WZ.mond = function (el) {
  el.innerHTML = '<p>Rechne die nächsten 30 Abende …</p>';
  Promise.all([WZ.skript('/js/vendor/astronomy-2.1.19.min.js'), WZ.json('/js/wz/horizont.json')]).then(function (a) {
    var H = a[1], ob = new Astronomy.Observer(47.6705, 11.8544, 1377);
    function hor(az) { return H.h[Math.round(((az % 360) + 360) % 360 / H.s) % H.h.length]; }
    var heute = new Date(), zeilen = [];
    for (var t = 0; t < 30; t++) {
      var d0 = new Date(heute.getFullYear(), heute.getMonth(), heute.getDate() + t), min = 0, ab = null, bis = null;
      for (var m = 18 * 60; m <= 22 * 60 + 30; m += 10) {
        var z = new Date(d0.getTime() + m * 6e4);
        var e = Astronomy.Equator(Astronomy.Body.Moon, z, ob, true, true), h = Astronomy.Horizon(z, ob, e.ra, e.dec, 'normal');
        if (h.altitude > hor(h.azimuth)) { min += 10; if (!ab) ab = z; bis = z; }
      }
      var ill = Astronomy.Illumination(Astronomy.Body.Moon, new Date(d0.getTime() + 20 * 36e5)).phase_fraction;
      zeilen.push({ d: d0, min: min, ill: ill, ab: ab, bis: bis, wert: min >= 60 ? ill * Math.min(1, min / 180) : 0 });
    }
    var top = zeilen.filter(function (x) { return x.wert >= 0.4; }).sort(function (a, b) { return b.wert - a.wert; }).slice(0, 4).sort(function (a, b) { return a.d - b.d; });
    var html = '<p style="margin:0 0 8px;"><strong>Hellste Rodelabende</strong> (Mond über den Bergen zwischen 18 und 22:30 Uhr):</p>' +
      (top.length ? '<ul style="margin:0 0 10px;padding-left:20px;">' + top.map(function (x) { return '<li><strong>' + WZ.tag(x.d) + '</strong> – ' + Math.round(x.ill * 100) + ' % beleuchtet, über den Bergen ' + WZ.hm(x.ab) + '–' + WZ.hm(x.bis) + ' Uhr</li>'; }).join('') + '</ul>' : '<p>In den nächsten 30 Tagen steht kein heller Mond abends über den Bergen.</p>');
    html += '<div style="display:grid;gap:3px;">' + zeilen.slice(0, 14).map(function (x) {
      var b = Math.round(x.wert * 100);
      return '<div style="display:grid;grid-template-columns:78px 1fr 92px;gap:8px;align-items:center;font-size:.86rem;"><span>' + WZ.tag(x.d) + '</span><span style="background:#e2e8f0;border-radius:6px;height:12px;overflow:hidden;"><span style="display:block;height:12px;width:' + b + '%;background:#facc15;"></span></span><span>' + (x.min ? Math.round(x.ill * 100) + ' % · ' + Math.round(x.min / 6) / 10 + ' h' : 'hinter Bergen') + '</span></div>';
    }).join('') + '</div>';
    el.innerHTML = html + WZ.quelle('Mondstand: Astronomy Engine (MIT-Lizenz). Horizont der Oberen Firstalm aus dem Geländemodell Copernicus GLO-30, eigene Auswertung. Ob es klar ist, sagt die Rechnung nicht – Wetter am Abend vorher prüfen. Termine fürs Mondscheinrodeln: <a href="https://www.mondscheinrodeln.de/" target="_blank" rel="noopener">mondscheinrodeln.de</a>.');
  }).catch(function () { WZ.fehler(el); });
};
