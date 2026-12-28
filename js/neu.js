/* Design seit 26.12.2026, gebaut von routing/startseite_build.py, eingebunden von routing/neu_inject.py (Klasse neu und css/neu.css stehen schon im Kopf).
   Setzt Kopf, Menü und Berglinie ein, nimmt Schmuck-Emojis weg und beruhigt die Farben. Warnfarben (rot, orange, gelb) und Ampeln bleiben. */
(function () {
  var D = document, H = D.documentElement; if (D.querySelector('.neu-kopf')) return; H.classList.add('neu');
  var START = '/', main = D.querySelector('main') || D.querySelector('article') || D.body;
  // Kopf und Menü
  var k = D.createElement('header'); k.className = 'neu-kopf'; k.innerHTML = '<div><a href="' + START + '">alpenexperte.de</a><button type="button" aria-haspopup="dialog">Menü</button></div>';
  var alt = D.querySelector('.site-header'); if (alt) alt.parentNode.insertBefore(k, alt); else D.body.insertBefore(k, D.body.firstChild);
  var m = D.createElement('dialog'); m.id = 'menue'; m.setAttribute('aria-label', 'Menü');
  m.innerHTML = '<div class="innen"><div class="oben"><span>Menü</span><button type="button" class="zu">Schließen</button></div><button type="button" class="suche">Suchen und „Auf dieser Seite“</button><h2>Unterwegs</h2><div><a href="/content/wandern/index.html">Wandern</a><a href="/gravel.html">Gravel</a><a href="/content/mtb/index.html">Mountainbike</a><a href="/content/klettern/index.html">Klettern</a><a href="/content/nordic-walking/index.html">Nordic Walking</a><a href="/content/gravel/bikepacking-schwerpunkt.html">Bikepacking</a><a href="/content/gravel/tour-einreichen.html">Tour einreichen</a><a href="/content/heute/index.html">Was machen wir heute?</a></div><h2>Winter</h2><div><a href="/content/winter/index.html">Winter-Guide</a><a href="/content/winter/rodeln-familie.html">Rodeln</a><a href="/content/winter/skitouren/index.html">Skitouren</a><a href="/content/winter/schneeschuh/index.html">Schneeschuh</a><a href="/content/winter/langlauf/index.html">Langlauf</a><a href="/content/skigebiete/index.html">Skigebiete</a><a href="/content/winter/schneekarte.html">Schneekarte</a><a href="/content/winter/wissen.html">Winterwissen</a></div><h2>Himmel und Wetter</h2><div><a href="/wetter-webcams.html">Wetter und Webcams</a><a href="/content/sternenhimmel/index.html">Sternenhimmel</a><a href="/content/sternenhimmel/sonne-licht.html">Sonne und Licht</a><a href="/content/sternenhimmel/sternenjagd.html">Sternenjagd</a><a href="/content/satellit/index.html">Satellit live</a><a href="/content/klima/index.html">Klima</a><a href="/content/klima/region.html">Langzeitdaten</a><a href="/content/daten/index.html">Daten</a><a href="/content/status/index.html">Datenstatus</a><a href="/content/werkzeuge/index.html">Werkzeuge</a></div><h2>Natur und Kultur</h2><div><a href="/content/fauna/index.html">Tiere</a><a href="/content/botanik/index.html">Pflanzen</a><a href="/content/natur/index.html">Wald und Gestein</a><a href="/content/limnologie/index.html">Seen und Baden</a><a href="/content/kultur_geschichte/index.html">Geschichte</a><a href="/content/almkultur/index.html">Almkultur</a><a href="/content/almwirtschaft/index.html">Almwirtschaft</a><a href="/content/kultur_geschichte/firstalm-geschichte.html">Geschichte der Firstalm</a><a href="/content/regional/index.html">Region</a></div><h2>Vor Ort</h2><div><a href="/content/obere-firstalm/index.html">Obere Firstalm</a><a href="/huetten.html">Hütten</a><a href="/restaurants.html">Restaurants</a><a href="/content/uebernachten/index.html">Übernachten</a><a href="/anreise.html">Anreise und Parken</a><a href="/content/heimweg/index.html">Heimweg</a><a href="/content/familie/index.html">Mit Kindern</a><a href="/content/entdecker/index.html">Entdeckerpass</a><a href="/content/schlechtwetter/index.html">Schlechtwetter</a><a href="/content/freizeit/index.html">Freizeit</a></div><h2>Praktisch</h2><div><a href="/content/faq/index.html">Fragen und Antworten</a><a href="/content/ausruestung/index.html">Ausrüstung</a><a href="/content/layering/index.html">Kleidung</a><a href="/packlisten.html">Packlisten</a><a href="/entdecken.html">Quiz und Entdecken</a><a href="/content/sicherheit/index.html">Sicherheit</a><a href="/content/postkarte/index.html">Postkarte</a><a href="/neuigkeiten.html">Neu auf der Seite</a><a href="/shopping.html">Angebote</a><a href="/content/en/index.html">English</a></div></div>';
  D.body.appendChild(m);
  // Sprachen: sichtbare Zeile unter dem Kopf
  var sz = D.createElement('nav'); sz.className = 'sprachzeile notranslate'; sz.setAttribute('translate', 'no'); sz.setAttribute('aria-label', 'Sprache wählen, Choose language'); sz.innerHTML = '<div><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c3.4 3 3.4 16 0 19M12 2.5c-3.4 3-3.4 16 0 19"/></svg></div>';
  function sprache(u, l, n) { var a = D.createElement('a'); a.href = u; a.rel = 'nofollow noopener'; a.lang = l; a.textContent = n; sz.firstChild.appendChild(a); }
  if (/translate\.goog$/.test(location.hostname)) sprache('https://alpenexperte.de' + location.pathname, 'de', 'Deutsch (Original)');
  else { var LP = {}; D.querySelectorAll('#langPick [role=menu] a').forEach(function (a) { LP[a.lang] = a; }); ['en', 'tr', 'it', 'fr', 'ru', 'zh-CN', 'ja'].forEach(function (l) { if (LP[l]) sprache(LP[l].href, l, LP[l].textContent.replace(/^\S+\s/, '')); }); }
  if (sz.querySelector('a')) sz.firstChild.insertAdjacentHTML('beforeend', '<small>Übersetzung: Google</small>');
  if (sz.querySelector('a')) k.parentNode.insertBefore(sz, k.nextSibling);
  k.querySelector('button').addEventListener('click', function () { m.showModal(); });
  m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.zu')) m.close(); if (e.target.closest('.suche')) { m.close(); var w = D.getElementById('navi-knopf'); if (w) w.click(); else location.href = '/suche.html'; } });
  D.querySelectorAll('nav[aria-label="Breadcrumb"] a[href="/"],nav[aria-label="Breadcrumb"] a[href="/index.html"],nav.breadcrumb>a[href$="index.html"]:first-child').forEach(function (a) { a.href = START; a.textContent = 'Startseite'; });
  // Fuß
  var f = D.querySelector('.site-footer'); if (f) { var g = D.createElement('div'); g.className = 'neu-grat'; g.innerHTML = '<div aria-hidden="true" style="height:70px;background:#17352a;clip-path:polygon(0 101%,0.0% 96.0%,0.4% 95.3%,0.8% 93.8%,1.2% 93.1%,1.5% 92.6%,1.9% 91.7%,2.3% 90.8%,2.7% 89.6%,3.1% 89.4%,3.5% 88.5%,3.8% 88.0%,4.2% 87.1%,4.6% 86.2%,5.0% 84.9%,5.4% 84.5%,5.8% 82.9%,6.2% 81.9%,6.5% 81.4%,6.9% 80.6%,7.3% 79.7%,7.7% 78.0%,8.1% 76.6%,8.5% 75.9%,8.8% 75.4%,9.2% 75.2%,9.6% 76.0%,10.0% 76.7%,10.4% 77.3%,10.8% 77.1%,11.2% 76.7%,11.5% 75.8%,11.9% 73.5%,12.3% 72.1%,12.7% 70.4%,13.1% 68.5%,13.5% 67.2%,13.8% 65.5%,14.2% 64.4%,14.6% 63.5%,15.0% 62.5%,15.4% 61.5%,15.8% 60.2%,16.2% 60.1%,16.5% 60.2%,16.9% 59.8%,17.3% 59.3%,17.7% 58.3%,18.1% 57.7%,18.5% 57.3%,18.8% 56.7%,19.2% 56.0%,19.6% 54.9%,20.0% 53.7%,20.4% 53.0%,20.8% 52.4%,21.2% 51.8%,21.5% 51.1%,21.9% 50.4%,22.3% 50.1%,22.7% 49.5%,23.1% 48.9%,23.5% 48.0%,23.8% 47.0%,24.2% 46.2%,24.6% 45.5%,25.0% 45.0%,25.4% 44.4%,25.8% 43.6%,26.2% 42.9%,26.5% 41.9%,26.9% 41.0%,27.3% 40.4%,27.7% 39.7%,28.1% 39.2%,28.5% 38.7%,28.8% 38.2%,29.2% 37.7%,29.6% 37.0%,30.0% 36.1%,30.4% 35.7%,30.8% 35.4%,31.2% 35.0%,31.5% 34.2%,31.9% 33.3%,32.3% 33.5%,32.7% 34.2%,33.1% 34.3%,33.5% 33.7%,33.8% 32.5%,34.2% 31.6%,34.6% 30.8%,35.0% 30.0%,35.4% 29.3%,35.8% 28.4%,36.2% 28.1%,36.5% 27.5%,36.9% 26.8%,37.3% 26.1%,37.7% 26.0%,38.1% 26.0%,38.5% 26.2%,38.8% 26.4%,39.2% 26.8%,39.6% 28.3%,40.0% 29.9%,40.4% 31.2%,40.8% 31.4%,41.2% 31.3%,41.5% 31.8%,41.9% 32.0%,42.3% 31.7%,42.7% 31.3%,43.1% 32.2%,43.5% 33.4%,43.8% 34.6%,44.2% 35.0%,44.6% 37.0%,45.0% 38.2%,45.4% 38.8%,45.8% 39.5%,46.2% 40.7%,46.5% 41.2%,46.9% 41.3%,47.3% 41.8%,47.7% 41.7%,48.1% 41.6%,48.5% 42.1%,48.8% 42.4%,49.2% 42.4%,49.6% 42.6%,50.0% 42.1%,50.4% 41.8%,50.8% 41.8%,51.2% 39.3%,51.5% 36.3%,51.9% 33.2%,52.3% 30.7%,52.7% 27.7%,53.1% 25.2%,53.5% 22.2%,53.8% 19.6%,54.2% 18.0%,54.6% 17.0%,55.0% 16.0%,55.4% 15.1%,55.8% 14.1%,56.2% 13.3%,56.5% 12.3%,56.9% 11.3%,57.3% 10.5%,57.7% 9.6%,58.1% 8.8%,58.5% 7.8%,58.8% 6.8%,59.2% 6.0%,59.6% 6.6%,60.0% 7.9%,60.4% 8.9%,60.8% 10.2%,61.2% 11.3%,61.5% 12.7%,61.9% 14.0%,62.3% 15.1%,62.7% 16.5%,63.1% 17.6%,63.5% 19.1%,63.8% 20.5%,64.2% 21.7%,64.6% 23.1%,65.0% 24.4%,65.4% 25.5%,65.8% 26.8%,66.2% 27.8%,66.5% 29.0%,66.9% 30.2%,67.3% 31.2%,67.7% 32.4%,68.1% 33.3%,68.5% 34.4%,68.8% 35.4%,69.2% 36.3%,69.6% 37.3%,70.0% 38.3%,70.4% 39.2%,70.8% 40.3%,71.2% 41.3%,71.5% 42.4%,71.9% 43.6%,72.3% 44.5%,72.7% 45.7%,73.1% 46.7%,73.5% 47.8%,73.8% 48.9%,74.2% 49.8%,74.6% 50.9%,75.0% 51.9%,75.4% 52.7%,75.8% 53.6%,76.2% 54.4%,76.5% 55.3%,76.9% 56.2%,77.3% 57.0%,77.7% 57.9%,78.1% 58.7%,78.5% 59.7%,78.8% 60.7%,79.2% 61.4%,79.6% 62.4%,80.0% 63.3%,80.4% 64.1%,80.8% 65.0%,81.2% 65.7%,81.5% 66.6%,81.9% 67.4%,82.3% 68.1%,82.7% 68.5%,83.1% 68.9%,83.5% 69.4%,83.8% 69.9%,84.2% 70.3%,84.6% 70.9%,85.0% 71.4%,85.4% 71.9%,85.8% 72.5%,86.2% 73.0%,86.5% 73.6%,86.9% 74.2%,87.3% 74.7%,87.7% 75.4%,88.1% 76.0%,88.5% 76.7%,88.8% 77.3%,89.2% 77.8%,89.6% 78.4%,90.0% 78.6%,90.4% 78.6%,90.8% 78.7%,91.2% 78.8%,91.5% 78.9%,91.9% 79.4%,92.3% 79.8%,92.7% 80.0%,93.1% 80.0%,93.5% 80.4%,93.8% 80.8%,94.2% 81.2%,94.6% 81.6%,95.0% 82.5%,95.4% 83.2%,95.8% 83.6%,96.2% 83.8%,96.5% 84.2%,96.9% 84.5%,97.3% 84.8%,97.7% 85.2%,98.1% 85.5%,98.5% 85.9%,98.8% 86.3%,99.2% 87.0%,99.6% 88.2%,100.0% 89.5%,100% 101%);"></div>'; f.parentNode.insertBefore(g, f); }
  // Farben: Farbwert einordnen
  function hsl(s) { var x = /rgba?\((\d+), ?(\d+), ?(\d+)(?:, ?([\d.]+))?/.exec(s || ''); if (!x || x[4] === '0') return null; var r = x[1] / 255, g = x[2] / 255, b = x[3] / 255, a = Math.max(r, g, b), i = Math.min(r, g, b), l = (a + i) / 2, d = a - i, h = 0; if (d) h = a === r ? ((g - b) / d + 6) % 6 : a === g ? (b - r) / d + 2 : (r - g) / d + 4; return { h: h * 60, s: d ? d / (1 - Math.abs(2 * l - 1)) : 0, l: l, a: x[4] == null ? 1 : +x[4], c: d }; }
  function warn(c) { return c.c > 0.03 && (c.h < 62 || c.h > 345); }
  var AUS = 'svg,.leaflet-container,canvas,td,tr,.neu-aus,[id^="wh-"],[id^="ts-"],[data-farbe]';
  function klassen(e) {
      if (!(e instanceof HTMLElement) || /^(IMG|INPUT|SELECT|OPTION|SCRIPT|STYLE|SUP|BR|VIDEO|PROGRESS)$/.test(e.tagName) || e.closest(AUS)) return [];
      var c = getComputedStyle(e), t = e.tagName, bg = hsl(c.backgroundColor), im = c.backgroundImage, txt = hsl(c.color), K = [];
      var leer = !e.textContent.trim(), klein = leer && e.offsetWidth < 40, zeile = (t === 'SPAN' || t === 'I' || t === 'B') && c.display === 'inline';
      var weiss = txt && txt.l > 0.85, holz = bg && bg.h > 18 && bg.h < 62;
      if (/gradient/.test(im) && !/url\(/.test(im) && !klein && !leer) { var g = hsl(im.replace(/^.*?(rgba?\()/, '$1')); if (g && g.a > 0.6) { if (g.l < 0.5) K.push('neu-dunkel'); else if (g.l > 0.85 && !warn(g)) K.push('neu-karte'); } }
      if (bg && !klein && !(zeile && bg.l > 0.5) && !(leer && t === 'DIV') && !e.hasAttribute('data-rf')) {
        if (bg.l < 0.6 && bg.a > 0.6 && (!warn(bg) || ((t === 'BUTTON' || t === 'A') && holz && !/^tel:/.test(e.getAttribute('href') || '')))) K.push('neu-dunkel');
        else if (bg.a > 0.9 && bg.l > 0.85 && !warn(bg) || (bg.a < 0.13 && !warn(bg) && !weiss)) K.push('neu-karte');
      }
      if (txt && !zeile && txt.l < 0.5 && txt.c > 0.05 && !warn(txt) && (e.style.color || t === 'H3' || t === 'H4')) K.push(t === 'A' ? 'neu-link' : 'neu-text');
      if (c.borderTopWidth !== '0px' || c.borderLeftWidth !== '0px') { var r = hsl(c.borderLeftWidth !== '0px' ? c.borderLeftColor : c.borderTopColor); if (r && r.a > 0.5 && (!warn(r) || t === 'ARTICLE') && !weiss) K.push('neu-rand'); }
      if (/^H[234]$/.test(t) && !e.closest('.aff40') && (e.hasAttribute('data-rf') || (t === 'H2' && bg && bg.l < 0.5) || (txt && txt.l < 0.55))) K = ['neu-h'];
      return K;
  }
  function farben(w) {
    var A = []; w.querySelectorAll('*').forEach(function (e) { var K = klassen(e); if (K.length) A.push([e, K]); });
    A.forEach(function (x) { x[0]._nk = x[1]; x[0].classList.add.apply(x[0].classList, x[1]); });
  }
  // Knöpfe, die eine Seite später umschaltet (gewählt / nicht gewählt): Farben neu bestimmen, sonst bleibt der alte Stand stehen
  var KN = 'button,[role=button],[role=tab],a,label';
  function neuFarbe(e) {
    [e].concat([].slice.call(e.querySelectorAll('*'))).forEach(function (x) {
      if (x._nf && x.style && x.style.getPropertyPriority('color') === 'important') x.style.setProperty('color', x._nf[0]); x._nf = null;
    });
    if (e._nk) e.classList.remove.apply(e.classList, e._nk); var K = klassen(e); e._nk = K; if (K.length) e.classList.add.apply(e.classList, K); kontrast(e);
  }
  // Lesbarkeit: Wo Text und Grund zu nah beieinander liegen, wird der Text hell oder dunkel
  function lum(s) { var x = /rgba?\((\d+), ?(\d+), ?(\d+)/.exec(s); return x ? [1, 2, 3].reduce(function (a, i) { var v = x[i] / 255; v = v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); return a + v * [0, 0.2126, 0.7152, 0.0722][i]; }, 0) : 1; }
  function grund(e) { for (; e && e !== D.documentElement; e = e.parentElement) { var c = getComputedStyle(e), b = hsl(c.backgroundColor); if (/url\(/.test(c.backgroundImage) || /^(FIGURE|PICTURE)$/.test(e.tagName) && e.querySelector('img') && c.position !== 'static') return null; if (/gradient/.test(c.backgroundImage)) { var g = c.backgroundImage.replace(/^.*?(rgba?\()/, '$1'), h = hsl(g); return h && h.a > 0.6 ? g : null; } if (b && b.a > 0.6) return c.backgroundColor; if (c.position === 'absolute') return null; } return 'rgb(231, 236, 229)'; }
  function kontrast(w) {
    var L = D.createTreeWalker(w, NodeFilter.SHOW_TEXT), n, S = new Set();
    while ((n = L.nextNode())) if (n.nodeValue.trim() && n.parentElement) S.add(n.parentElement);
    S.forEach(function (e) {
      if (e.closest('svg,.leaflet-container,script,style,option,textarea') || !e.offsetParent) return; var g = grund(e); if (!g) return;
      var a = lum(g), b = lum(getComputedStyle(e).color), q = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); if (q >= 4.4) return;
      var f = hsl(getComputedStyle(e).color) || { c: 0 }; e._nf = [e.style.getPropertyPriority('color') ? '' : e.style.color]; e.style.setProperty('color', a < 0.2 ? '#ffffff' : warn(f) ? (f.h > 18 && f.h < 62 ? '#7d480c' : '#8a2f10') : '#17352a', 'important');
    });
  }
  // Emojis: nur Schmuck am Anfang von Überschriften, Knöpfen, Links und Beschriftungen. Zeichen mit Bedeutung bleiben.
  var E = /^[\s\u00a0]*(?:(?:\p{Extended_Pictographic}|\p{Regional_Indicator})[\u{1F3FB}-\u{1F3FF}\uFE0F\u200D\u20E3]*)+[\s\u00a0]*/u, BLEIBT = /[✅❌✔✓☑⚠🟢🟡🟠🔴🔵⚪⚫🆘🛑⛔🚫©®™▶◀↔↕↗↘↙↖]/u, IN = 'h1,h2,h3,h4,h5,summary,button,a,label,b,strong,th,dt,legend,figcaption,small,li,p,span,div,td';
  var MITTE = /([·|•–]|\s\s)([\s\u00a0]*)((?:\p{Extended_Pictographic}[\uFE0F\u200D]*)+)[\s\u00a0]+/gu;
  function ohne(x) { var t = E.exec(x); if (t && !BLEIBT.test(t[0])) x = x.slice(t[0].length); return x.replace(MITTE, function (a, b, c, d) { return BLEIBT.test(d) ? a : b + (c || ' '); }); }
  function emojis(w) {
    var L = D.createTreeWalker(w, NodeFilter.SHOW_TEXT), n, A = [];
    while ((n = L.nextNode())) if (/\p{Extended_Pictographic}|\p{Regional_Indicator}/u.test(n.nodeValue)) A.push(n);
    A.forEach(function (n) {
      var e = n.parentElement; if (!e || !e.matches(IN) || e.closest('svg,.leaflet-container,script,style,textarea,.neu-emoji,#qz,#quiz')) return;
      var neu = ohne(n.nodeValue); if (neu === n.nodeValue) return;
      if (!neu.trim() && !e.textContent.replace(E, '').trim()) { if (e.children.length === 0 && !/^(BUTTON|A|TD|LI)$/.test(e.tagName)) e.style.display = 'none'; else if (e.tagName !== 'BUTTON' && e.tagName !== 'A') n.nodeValue = ''; return; }
      n.nodeValue = neu;
    });
  }
  try { localStorage.removeItem('look'); } catch (e) {}
  farben(main); kontrast(main); H.classList.add('neu-da'); emojis(main); emojis(D.querySelector('#navi-blatt') || main);
  var nb = D.querySelector('#navi-blatt .ni') || D.querySelector('#navi-blatt'); if (nb) new MutationObserver(function () { emojis(nb); }).observe(nb, { childList: true, subtree: true });
  var um = new MutationObserver(function (L) { var S = new Set(); L.forEach(function (x) { if (x.target.matches && x.target.matches(KN) && x.target.isConnected) S.add(x.target); }); S.forEach(neuFarbe); um.takeRecords(); });
  um.observe(main, { attributes: true, attributeFilter: ['aria-pressed', 'aria-selected', 'aria-current', 'class', 'style'], subtree: true });
  var z = 0; new MutationObserver(function (L) { if (z || !L.some(function (x) { return x.addedNodes.length; })) return; z = setTimeout(function () { z = 0; emojis(main); kontrast(main); um.takeRecords(); }, 150); }).observe(main, { childList: true, subtree: true });
  // Sprungziele: Kapitel klappen auf und Inhalte laden nach, deshalb nach dem Laden noch einmal ansteuern, bis der Gast selbst scrollt
  var frei = true; ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (x) { addEventListener(x, function () { frei = false; }, { passive: true, once: true }); });
  function ziel() { var e; try { e = location.hash.length > 1 && D.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (x) {} if (!e || !frei) return; for (var q = e; q; q = q.parentElement) if (q.tagName === 'DETAILS') q.open = true; var o = e.getBoundingClientRect().top; if (o < 55 || o > 220) e.scrollIntoView(); }
  function ziele() { [60, 700, 1800].forEach(function (x) { setTimeout(ziel, x); }); }
  if (D.readyState === 'complete') ziele(); else addEventListener('load', ziele); addEventListener('hashchange', function () { frei = true; ziele(); });
})();
