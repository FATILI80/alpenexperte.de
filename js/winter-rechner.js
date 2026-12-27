/* Winter-Rechner: Kälte (Windchill), Umkehrzeit, Skitouren-Aufstieg, Packliste, Hütten heute.
   Alles läuft im Browser, nichts wird gesendet. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function hm(min) { min = Math.round(min); var h = Math.floor(min / 60), m = min % 60; return h + ':' + String(m).padStart(2, '0') + ' h'; }
  function uhr(d) { return d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }); }
  function num(id) { var v = parseFloat(String($(id).value).replace(',', '.')); return isNaN(v) ? null : v; }

  /* ---------- Kälte-Rechner (Windchill nach Environment Canada / NWS, 2001) ---------- */
  function kaelte() {
    if (!$('k-temp')) return;
    var T = num('k-temp'), V = num('k-wind'), out = $('k-out'), bar = $('k-bar');
    if (T == null || V == null) { out.textContent = ''; return; }
    var W = (T <= 10 && V >= 4.8) ? 13.12 + 0.6215 * T - 11.37 * Math.pow(V, 0.16) + 0.3965 * T * Math.pow(V, 0.16) : T;
    var stufe, farbe, rat;
    if (W > -10) { stufe = 'Geringes Erfrierungsrisiko'; farbe = '#16a34a'; rat = 'Mütze, Handschuhe, winddichte Jacke reichen meist.'; }
    else if (W > -28) { stufe = 'Geringes Risiko, aber unangenehm'; farbe = '#ca8a04'; rat = 'Zwiebelprinzip, winddichte Außenschicht, Ersatzhandschuhe, warmer Tee. Bei langem Stehen (Lift, Warten an der Bahn) kühlt man schnell aus.'; }
    else if (W > -40) { stufe = 'Erfrierung ungeschützter Haut in 10–30 Minuten möglich'; farbe = '#ea580c'; rat = 'Gesicht schützen (Buff, Sturmhaube), Finger, Zehen, Nase und Ohren regelmäßig auf Taubheit oder weiße Flecken prüfen, in Bewegung bleiben.'; }
    else if (W > -48) { stufe = 'Erfrierung in 5–10 Minuten möglich'; farbe = '#dc2626'; rat = 'Keine Haut frei lassen, Tour kurz halten oder verschieben.'; }
    else { stufe = 'Erfrierung in 2–5 Minuten oder schneller'; farbe = '#7f1d1d'; rat = 'Draußen gefährlich – drinnen bleiben.'; }
    out.innerHTML = '<div style="font-size:2.2rem;font-weight:800;color:' + farbe + ';">' + z(W, 1) + ' °C</div>' +
      '<div style="font-weight:700;color:' + farbe + ';">' + stufe + '</div><p style="margin:6px 0 0;">' + rat + '</p>' +
      (T > 10 || V < 4.8 ? '<p style="font-size:.85rem;color:#64748b;margin:4px 0 0;">Die Formel gilt erst ab 4,8 km/h Wind und bis 10 °C – hier steht die Lufttemperatur.</p>' : '') +
      (T > 0 ? '<p style="font-size:.85rem;color:#64748b;margin:4px 0 0;">Über 0 °C droht keine Erfrierung, aber nasse Kleidung und Wind kühlen trotzdem aus.</p>' : '');
    // Skala -55..+10
    var p = Math.max(0, Math.min(1, (W + 55) / 65)) * 100;
    bar.style.setProperty('--p', p + '%'); $('k-pfeil').style.left = 'calc(' + p + '% - 7px)';
  }
  ['k-temp', 'k-wind'].forEach(function (i) { var e = $(i); if (e) e.addEventListener('input', kaelte); });
  if ($('k-jetzt')) $('k-jetzt').addEventListener('click', function () {
    var b = this; b.textContent = 'lädt …';
    fetch('/api/wetter?latitude=47.6701&longitude=11.854&elevation=1375&current=temperature_2m,wind_speed_10m&timezone=Europe%2FBerlin')
      .then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
        $('k-temp').value = Math.round(d.current.temperature_2m); $('k-wind').value = Math.round(d.current.wind_speed_10m);
        b.textContent = '✓ Werte von der Firstalm übernommen'; kaelte();
      }).catch(function () { b.textContent = 'Wetter nicht erreichbar'; });
  });
  kaelte();

  /* ---------- Umkehrzeit ---------- */
  var OBS = null;
  function umkehr() {
    if (!$('u-datum') || typeof Astronomy === 'undefined') return;
    OBS = OBS || new Astronomy.Observer(47.6701, 11.854, 1375);
    var d = $('u-datum').value ? new Date($('u-datum').value + 'T12:00:00') : new Date();
    var start = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate(), 3));
    var su = Astronomy.SearchRiseSet(Astronomy.Body.Sun, OBS, -1, start, 1);
    var dam = Astronomy.SearchAltitude(Astronomy.Body.Sun, OBS, -1, start, 1, -6);
    var ab = num('u-ab'), puffer = num('u-puffer'), berg = $('u-schatten').checked ? 30 : 0;
    if (!su || !dam || ab == null) { $('u-out').textContent = ''; return; }
    var ziel = new Date(su.date.getTime() - berg * 60e3);
    var umk = new Date(ziel.getTime() - (ab + (puffer || 0)) * 60e3);
    $('u-out').innerHTML = '<div style="font-size:2rem;font-weight:800;color:#b45309;">⏱️ ' + uhr(umk) + ' Uhr</div>' +
      '<p style="margin:4px 0 0;">spätestens umdrehen, damit du bei Tageslicht zurück bist.</p>' +
      '<ul style="margin:8px 0 0;padding-left:18px;line-height:1.6;font-size:.92rem;">' +
      '<li>Sonnenuntergang (freier Horizont): <strong>' + uhr(su.date) + ' Uhr</strong></li>' +
      (berg ? '<li>Berge verschatten früher: gerechnet mit Sonne weg um ' + uhr(ziel) + ' Uhr</li>' : '') +
      '<li>Bürgerliche Dämmerung endet: ' + uhr(dam.date) + ' Uhr – danach ohne Stirnlampe kaum noch etwas zu sehen</li>' +
      '<li>Abstieg ' + hm(ab) + ' + Puffer ' + hm(puffer || 0) + '</li></ul>';
  }
  if ($('u-datum')) {
    var h = new Date(); $('u-datum').value = h.getFullYear() + '-' + String(h.getMonth() + 1).padStart(2, '0') + '-' + String(h.getDate()).padStart(2, '0');
    ['u-datum', 'u-ab', 'u-puffer', 'u-schatten'].forEach(function (i) { $(i).addEventListener('input', umkehr); $(i).addEventListener('change', umkehr); });
    if (typeof Astronomy === 'undefined') window.addEventListener('load', umkehr); else umkehr();
  }

  /* ---------- Skitouren- und Schneeschuh-Aufstieg ---------- */
  function aufstieg() {
    if (!$('a-hm')) return;
    var hmA = num('a-hm'), km = num('a-km'), art = $('a-art').value, tempo = +$('a-tempo').value, neu = +$('a-neu').value;
    if (hmA == null || km == null) { $('a-out').textContent = ''; return; }
    var basisHm = 300, basisKm = art === 'ski' ? 4 : 3;
    var vHm = basisHm * tempo, vKm = basisKm * tempo;
    var tH = hmA / vHm * 60, tK = km / vKm * 60;
    var auf = Math.max(tH, tK) + Math.min(tH, tK) / 2;
    var zus = neu === 0 ? 0 : neu === 1 ? 0.15 : 0.35;
    auf = auf * (1 + zus);
    var ab = art === 'ski' ? auf / 3 : (function () { var a = hmA / 500 * 60, b = km / 4 * 60; return Math.max(a, b) + Math.min(a, b) / 2; })();
    var pause = Math.floor((auf + ab) / 120) * 15 + 30;
    $('a-out').innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;">' +
      [['⬆️ Aufstieg', hm(auf)], [art === 'ski' ? '⛷️ Abfahrt' : '⬇️ Abstieg', hm(ab)], ['☕ Pausen', hm(pause)], ['🕐 Gesamt', hm(auf + ab + pause)]]
        .map(function (x) { return '<div style="background:#f1f5f9;border-radius:10px;padding:10px;text-align:center;"><div style="font-size:.8rem;color:#475569;">' + x[0] + '</div><div style="font-size:1.3rem;font-weight:800;color:#0f172a;">' + x[1] + '</div></div>'; }).join('') + '</div>' +
      (zus ? '<p style="font-size:.85rem;color:#64748b;margin:6px 0 0;">Inklusive +' + Math.round(zus * 100) + ' % für Spuren im Neuschnee (eigene Faustregel).</p>' : '');
    if ($('u-ab') && !$('u-ab').dataset.selbst) { $('u-ab').value = Math.round(ab); umkehr(); }
  }
  ['a-hm', 'a-km', 'a-art', 'a-tempo', 'a-neu'].forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', aufstieg); e.addEventListener('change', aufstieg); } });
  if ($('u-ab')) $('u-ab').addEventListener('input', function () { this.dataset.selbst = '1'; });
  aufstieg();

  /* ---------- Packliste ---------- */
  var LISTE = {
    alle: ['Wasserdichte Winterschuhe', 'Funktionsunterwäsche (keine Baumwolle)', 'Fleece oder Daunenjacke', 'Winddichte Außenjacke', 'Mütze und Buff', 'Handschuhe + Ersatzpaar', 'Thermoskanne mit Tee', 'Geladenes Handy, Notruf 112', 'Stirnlampe', 'Sonnenbrille und Sonnencreme', 'Kleine Erste-Hilfe-Tasche'],
    rodeln: ['Rodel oder Leihschlitten', 'Helm (vor allem für Kinder)', 'Skibrille gegen Schnee im Gesicht', 'Grödel für den Aufstieg', 'Wechselsocken'],
    wandern: ['Grödel', 'Stöcke mit Schneetellern', 'Gamaschen', 'Sitzkissen', 'Karte oder Offline-Karte'],
    schneeschuh: ['Schneeschuhe mit Steighilfe', 'Stöcke mit Schneetellern', 'Gamaschen', 'LVS, Sonde, Schaufel abseits geräumter Wege', 'Lawinenlagebericht gelesen'],
    ski: ['LVS-Gerät (Batterie voll, eingeschaltet)', 'Sonde und Schaufel', 'Felle (gewachst) und Harscheisen', 'Skitourenhelm', 'Ersatzhandschuhe und Mütze für die Abfahrt', 'Biwaksack', 'Lawinenlagebericht gelesen'],
    kalt: ['Zweite warme Schicht (unter −10 °C)', 'Handwärmer', 'Gesichtsschutz / Sturmhaube', 'Powerbank (Akkus leeren sich in der Kälte schneller)']
  };
  var KEY = 'ae-winter-packliste';
  function gespeichert() { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; } }
  function speichern(o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} }
  function packliste() {
    if (!$('p-liste')) return;
    var art = $('p-art').value, kalt = $('p-kalt').checked, haken = gespeichert();
    var items = LISTE.alle.concat(LISTE[art] || [], kalt ? LISTE.kalt : []);
    var n = 0;
    $('p-liste').innerHTML = items.map(function (t, i) {
      var id = 'p-' + i, an = !!haken[t]; if (an) n++;
      return '<label for="' + id + '" style="display:flex;gap:8px;align-items:flex-start;padding:6px 8px;border-radius:8px;background:' + (an ? '#dcfce7' : '#fff') + ';border:1px solid #e2e8f0;cursor:pointer;">' +
        '<input type="checkbox" id="' + id + '" data-t="' + t.replace(/"/g, '&quot;') + '"' + (an ? ' checked' : '') + ' style="margin-top:3px;"> <span' + (an ? ' style="text-decoration:line-through;color:#64748b;"' : '') + '>' + t + '</span></label>';
    }).join('');
    $('p-stand').textContent = n + ' von ' + items.length + ' eingepackt';
    $('p-liste').querySelectorAll('input').forEach(function (c) { c.addEventListener('change', function () { var o = gespeichert(); o[this.dataset.t] = this.checked; speichern(o); packliste(); }); });
  }
  if ($('p-art')) {
    $('p-art').addEventListener('change', packliste); $('p-kalt').addEventListener('change', packliste);
    $('p-reset').addEventListener('click', function () { speichern({}); packliste(); });
    $('p-druck').addEventListener('click', function () { document.body.classList.add('nur-packliste'); window.print(); setTimeout(function () { document.body.classList.remove('nur-packliste'); }, 500); });
    packliste();
  }

  /* ---------- Welche Hütte hat heute offen ---------- */
  function huetten() {
    var box = $('h-liste'), D = window.WINTER_HUETTEN; if (!box || !D) return;
    var d = $('h-datum').value ? new Date($('h-datum').value + 'T12:00:00') : new Date();
    var wt = d.getDay(), TAG = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'][wt];
    var tag = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    function drin(liste) { return (liste || []).some(function (z) { return tag >= z[0] && tag <= z[1]; }); }
    var mt = tag.slice(5), sommer = mt >= '05-01' && mt <= '10-31';  // die Ruhetage in der Liste sind Winterzeiten
    var filter = $('h-bereich').value, gruen = 0;
    var html = D.filter(function (h) { return !filter || h.bereich === filter; }).map(function (h) {
      var st, f;
      var text = h.text.replace(/<span data-bis="([\d-]+)">(.*?)<\/span>/g, function (x, bis, satz) { return tag <= bis ? satz : ''; });
      if (drin(h.zu)) { st = '🔴 geschlossen'; f = '#fee2e2'; }
      else if (sommer) { st = '⚪ Zeiten vorher prüfen'; f = '#f1f5f9'; }
      else if (h.ruhe.indexOf(wt) >= 0 && !drin(h.auf)) { st = '🔴 ' + TAG + ' Ruhetag'; f = '#fee2e2'; }
      else if (!h.unsicher && (h.ruhe.length || /täglich|kein Ruhetag/.test(text))) { st = '🟢 kein Ruhetag'; f = '#dcfce7'; gruen++; }
      else { st = '⚪ Zeiten vorher prüfen'; f = '#f1f5f9'; }
      return '<div style="background:' + f + ';border-radius:10px;padding:10px 12px;"><div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;">' +
        '<a href="/huetten.html#' + h.id + '" style="font-weight:700;color:#14532d;">' + h.name + '</a><span style="font-size:.85rem;font-weight:700;">' + st + '</span></div>' +
        '<div style="font-size:.82rem;color:#475569;margin-top:3px;">' + text + '</div></div>';
    }).join('');
    box.innerHTML = html;
    $('h-stand').textContent = TAG + ', ' + d.toLocaleDateString('de-DE') + ': ' + (sommer ? 'Diese Liste gilt für November bis April. Die Zeiten im Sommer stehen im Hüttenführer.' : gruen + ' Hütten ohne Ruhetag laut Hüttenführer.');
  }
  if ($('h-datum')) {
    var t = new Date(); $('h-datum').value = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0');
    var sel = $('h-bereich'), ber = [];
    (window.WINTER_HUETTEN || []).forEach(function (h) { if (ber.indexOf(h.bereich) < 0) ber.push(h.bereich); });
    sel.innerHTML = '<option value="">Alle Bereiche</option>' + ber.map(function (b) { return '<option>' + b + '</option>'; }).join('');
    sel.value = '';
    $('h-datum').addEventListener('change', huetten); sel.addEventListener('change', huetten);
    huetten();
  }
})();
