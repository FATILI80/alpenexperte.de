/* Neuer Look (Vorschau), gebaut von routing/vorschau_heute_build.py. Wird von js/navi.js nur bei look=neu geladen.
   Setzt Kopf, Menü und Berglinie ein, nimmt Schmuck-Emojis weg und beruhigt die Farben. Warnfarben (rot, orange, gelb) und Ampeln bleiben. */
(function () {
  var D = document, H = D.documentElement; if (H.classList.contains('neu')) return;
  var css = D.createElement('link'); css.rel = 'stylesheet'; css.href = '/css/neu.css?v=20261226a'; D.head.appendChild(css); H.classList.add('neu');
  var START = '/content/vorschau/heute.html', main = D.querySelector('main') || D.querySelector('article') || D.body;
  // Kopf und Menü
  var k = D.createElement('header'); k.className = 'neu-kopf'; k.innerHTML = '<div><a href="' + START + '">alpenexperte.de</a><button type="button" aria-haspopup="dialog">Menü</button></div>';
  var alt = D.querySelector('.site-header'); if (alt) alt.parentNode.insertBefore(k, alt); else D.body.insertBefore(k, D.body.firstChild);
  var m = D.createElement('dialog'); m.id = 'menue'; m.setAttribute('aria-label', 'Menü');
  m.innerHTML = '<div class="innen"><div class="oben"><span>Menü</span><button type="button" class="zu">Schließen</button></div><button type="button" class="suche">Suchen und „Auf dieser Seite“</button><h2>Unterwegs</h2><div><a href="/content/wandern/index.html">Wandern</a><a href="/gravel.html">Gravel</a><a href="/content/mtb/index.html">Mountainbike</a><a href="/content/klettern/index.html">Klettern</a><a href="/content/nordic-walking/index.html">Nordic Walking</a><a href="/content/heute/index.html">Was machen wir heute?</a></div><h2>Winter</h2><div><a href="/content/winter/index.html">Winter-Guide</a><a href="/content/winter/rodeln-familie.html">Rodeln</a><a href="/content/winter/skitouren/index.html">Skitouren</a><a href="/content/winter/schneeschuh/index.html">Schneeschuh</a><a href="/content/winter/langlauf/index.html">Langlauf</a><a href="/content/skigebiete/index.html">Skigebiete</a><a href="/content/winter/schneekarte.html">Schneekarte</a></div><h2>Himmel und Wetter</h2><div><a href="/wetter-webcams.html">Wetter und Webcams</a><a href="/content/sternenhimmel/index.html">Sternenhimmel</a><a href="/content/satellit/index.html">Satellit live</a><a href="/content/klima/index.html">Klima</a><a href="/content/daten/index.html">Daten</a><a href="/content/werkzeuge/index.html">Werkzeuge</a></div><h2>Natur und Kultur</h2><div><a href="/content/fauna/index.html">Tiere</a><a href="/content/botanik/index.html">Pflanzen</a><a href="/content/natur/index.html">Wald und Gestein</a><a href="/content/limnologie/index.html">Seen und Baden</a><a href="/content/kultur_geschichte/index.html">Geschichte</a><a href="/content/almkultur/index.html">Almkultur</a><a href="/content/almwirtschaft/index.html">Almwirtschaft</a><a href="/content/regional/index.html">Region</a></div><h2>Vor Ort</h2><div><a href="/content/obere-firstalm/index.html">Obere Firstalm</a><a href="/huetten.html">Hütten</a><a href="/restaurants.html">Restaurants</a><a href="/content/uebernachten/index.html">Übernachten</a><a href="/anreise.html">Anreise und Parken</a><a href="/content/heimweg/index.html">Heimweg</a><a href="/content/familie/index.html">Mit Kindern</a><a href="/content/schlechtwetter/index.html">Schlechtwetter</a><a href="/content/freizeit/index.html">Freizeit</a></div><h2>Praktisch</h2><div><a href="/content/faq/index.html">Fragen und Antworten</a><a href="/content/ausruestung/index.html">Ausrüstung</a><a href="/packlisten.html">Packlisten</a><a href="/content/sicherheit/index.html">Sicherheit</a><a href="/content/postkarte/index.html">Postkarte</a><a href="/neuigkeiten.html">Neu auf der Seite</a><a href="/shopping.html">Angebote</a><a href="/content/en/index.html">English</a></div><h2>Sprache</h2><div class="sprachen"></div><p>Maschinelle Übersetzung durch Google</p></div>';
  D.body.appendChild(m);
  k.querySelector('button').addEventListener('click', function () { D.querySelectorAll('#langPick [role=menu] a').forEach(function (a, i) { if (i === 0) m.querySelector('.sprachen').innerHTML = ''; var n = D.createElement('a'); n.href = a.href; n.rel = a.rel; n.lang = a.lang; n.textContent = ohne(a.textContent); m.querySelector('.sprachen').appendChild(n); }); m.showModal(); });
  m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.zu')) m.close(); if (e.target.closest('.suche')) { m.close(); var w = D.getElementById('navi-knopf'); if (w) w.click(); else location.href = '/suche.html'; } });
  D.querySelectorAll('nav[aria-label="Breadcrumb"] a[href="/"],nav[aria-label="Breadcrumb"] a[href="/index.html"]').forEach(function (a) { a.href = START; a.textContent = 'Startseite'; });
  // Fuß
  var f = D.querySelector('.site-footer'); if (f) { var g = D.createElement('div'); g.className = 'neu-grat'; g.innerHTML = '<svg aria-hidden="true" viewBox="0 0 1000 100" preserveAspectRatio="none" style="display:block;width:100%;height:70px;"><path d="M0 101L0 96.0L4 95.3L8 93.8L12 93.1L15 92.6L19 91.7L23 90.8L27 89.6L31 89.4L35 88.5L38 88.0L42 87.1L46 86.2L50 84.9L54 84.5L58 82.9L62 81.9L65 81.4L69 80.6L73 79.7L77 78.0L81 76.6L85 75.9L88 75.4L92 75.2L96 76.0L100 76.7L104 77.3L108 77.1L112 76.7L115 75.8L119 73.5L123 72.1L127 70.4L131 68.5L135 67.2L138 65.5L142 64.4L146 63.5L150 62.5L154 61.5L158 60.2L162 60.1L165 60.2L169 59.8L173 59.3L177 58.3L181 57.7L185 57.3L188 56.7L192 56.0L196 54.9L200 53.7L204 53.0L208 52.4L212 51.8L215 51.1L219 50.4L223 50.1L227 49.5L231 48.9L235 48.0L238 47.0L242 46.2L246 45.5L250 45.0L254 44.4L258 43.6L262 42.9L265 41.9L269 41.0L273 40.4L277 39.7L281 39.2L285 38.7L288 38.2L292 37.7L296 37.0L300 36.1L304 35.7L308 35.4L312 35.0L315 34.2L319 33.3L323 33.5L327 34.2L331 34.3L335 33.7L338 32.5L342 31.6L346 30.8L350 30.0L354 29.3L358 28.4L362 28.1L365 27.5L369 26.8L373 26.1L377 26.0L381 26.0L385 26.2L388 26.4L392 26.8L396 28.3L400 29.9L404 31.2L408 31.4L412 31.3L415 31.8L419 32.0L423 31.7L427 31.3L431 32.2L435 33.4L438 34.6L442 35.0L446 37.0L450 38.2L454 38.8L458 39.5L462 40.7L465 41.2L469 41.3L473 41.8L477 41.7L481 41.6L485 42.1L488 42.4L492 42.4L496 42.6L500 42.1L504 41.8L508 41.8L512 39.3L515 36.3L519 33.2L523 30.7L527 27.7L531 25.2L535 22.2L538 19.6L542 18.0L546 17.0L550 16.0L554 15.1L558 14.1L562 13.3L565 12.3L569 11.3L573 10.5L577 9.6L581 8.8L585 7.8L588 6.8L592 6.0L596 6.6L600 7.9L604 8.9L608 10.2L612 11.3L615 12.7L619 14.0L623 15.1L627 16.5L631 17.6L635 19.1L638 20.5L642 21.7L646 23.1L650 24.4L654 25.5L658 26.8L662 27.8L665 29.0L669 30.2L673 31.2L677 32.4L681 33.3L685 34.4L688 35.4L692 36.3L696 37.3L700 38.3L704 39.2L708 40.3L712 41.3L715 42.4L719 43.6L723 44.5L727 45.7L731 46.7L735 47.8L738 48.9L742 49.8L746 50.9L750 51.9L754 52.7L758 53.6L762 54.4L765 55.3L769 56.2L773 57.0L777 57.9L781 58.7L785 59.7L788 60.7L792 61.4L796 62.4L800 63.3L804 64.1L808 65.0L812 65.7L815 66.6L819 67.4L823 68.1L827 68.5L831 68.9L835 69.4L838 69.9L842 70.3L846 70.9L850 71.4L854 71.9L858 72.5L862 73.0L865 73.6L869 74.2L873 74.7L877 75.4L881 76.0L885 76.7L888 77.3L892 77.8L896 78.4L900 78.6L904 78.6L908 78.7L912 78.8L915 78.9L919 79.4L923 79.8L927 80.0L931 80.0L935 80.4L938 80.8L942 81.2L946 81.6L950 82.5L954 83.2L958 83.6L962 83.8L965 84.2L969 84.5L973 84.8L977 85.2L981 85.5L985 85.9L988 86.3L992 87.0L996 88.2L1000 89.5L1000 101z" fill="#17352a"/></svg>'; f.parentNode.insertBefore(g, f); var p = D.createElement('p'); p.className = 'neu-wahl'; p.innerHTML = '<a href="/">Zurück zur jetzigen Ansicht</a>'; p.firstChild.addEventListener('click', function () { try { localStorage.removeItem('look'); } catch (e) {} }); (f.querySelector('.footer-brand') || f).appendChild(p); }
  // Farben: Farbwert einordnen
  function hsl(s) { var x = /rgba?\((\d+), ?(\d+), ?(\d+)(?:, ?([\d.]+))?/.exec(s || ''); if (!x || x[4] === '0') return null; var r = x[1] / 255, g = x[2] / 255, b = x[3] / 255, a = Math.max(r, g, b), i = Math.min(r, g, b), l = (a + i) / 2, d = a - i, h = 0; if (d) h = a === r ? ((g - b) / d + 6) % 6 : a === g ? (b - r) / d + 2 : (r - g) / d + 4; return { h: h * 60, s: d ? d / (1 - Math.abs(2 * l - 1)) : 0, l: l, a: x[4] == null ? 1 : +x[4], c: d }; }
  function warn(c) { return c.c > 0.03 && (c.h < 62 || c.h > 345); }
  var AUS = 'svg,.leaflet-container,canvas,td,tr,.neu-aus,[id^="wh-"],[id^="ts-"],[data-farbe]';
  function farben(w) {
    var A = [];
    w.querySelectorAll('*').forEach(function (e) {
      if (!(e instanceof HTMLElement) || /^(IMG|INPUT|SELECT|OPTION|SCRIPT|STYLE|SUP|BR|VIDEO|PROGRESS)$/.test(e.tagName) || e.closest(AUS)) return;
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
      if (K.length) A.push([e, K]);
    });
    A.forEach(function (x) { x[0].classList.add.apply(x[0].classList, x[1]); });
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
      var f = hsl(getComputedStyle(e).color) || { c: 0 }; e.style.setProperty('color', a < 0.2 ? '#ffffff' : warn(f) ? (f.h > 18 && f.h < 62 ? '#7d480c' : '#8a2f10') : '#17352a', 'important');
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
  css.onload = function () { farben(main); kontrast(main); }; emojis(main); emojis(D.querySelector('#navi-blatt') || main);
  var nb = D.querySelector('#navi-blatt .ni') || D.querySelector('#navi-blatt'); if (nb) new MutationObserver(function () { emojis(nb); }).observe(nb, { childList: true, subtree: true });
  var z = 0; new MutationObserver(function (L) { if (z || !L.some(function (x) { return x.addedNodes.length; })) return; z = setTimeout(function () { z = 0; emojis(main); kontrast(main); }, 150); }).observe(main, { childList: true, subtree: true });
})();
