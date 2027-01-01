/* Design seit 26.12.2026, gebaut von routing/startseite_build.py, eingebunden von routing/neu_inject.py (Klasse neu und css/neu.css stehen schon im Kopf).
   Setzt Kopf, Menü und Berglinie ein, nimmt Schmuck-Emojis weg und beruhigt die Farben. Warnfarben (rot, orange, gelb) und Ampeln bleiben. */
(function () {
  var D = document, H = D.documentElement; if (D.querySelector('.neu-kopf')) return; H.classList.add('neu');
  var START = '/', main = D.querySelector('main') || D.querySelector('article') || D.body;
  // Kopf und Menü
  var k = D.createElement('header'); k.className = 'neu-kopf'; k.innerHTML = '<div><a href="' + START + '">alpenexperte.de</a><button type="button" aria-haspopup="dialog">Menü</button></div>';
  var alt = D.querySelector('.site-header'); if (alt) alt.parentNode.insertBefore(k, alt); else D.body.insertBefore(k, D.body.firstChild);
  var m = D.createElement('dialog'); m.id = 'menue'; m.setAttribute('aria-label', 'Menü');
  m.innerHTML = '<div class="innen"><div class="oben"><span>Menü</span><button type="button" class="zu">Schließen</button></div><button type="button" class="suche">Suchen und „Auf dieser Seite“</button>__MENUE__</div>';
  D.body.appendChild(m);
  // Sprachen: sichtbare Zeile unter dem Kopf
  var sz = D.createElement('nav'); sz.className = 'sprachzeile notranslate'; sz.setAttribute('translate', 'no'); sz.setAttribute('aria-label', 'Sprache wählen, Choose language'); sz.innerHTML = '<div>__GLOBUS__</div>';
  function sprache(u, l, n) { var a = D.createElement('a'); a.href = u; if (/translate\.goog/.test(u)) a.rel = 'nofollow noopener'; else a.hreflang = l; a.lang = l; a.textContent = n; sz.firstChild.appendChild(a); }
  if (/translate\.goog$/.test(location.hostname)) sprache('https://alpenexperte.de' + location.pathname, 'de', 'Deutsch (Original)');
  else { var LP = {}; D.querySelectorAll('#langPick [role=menu] a').forEach(function (a) { LP[a.lang] = a; }); ['de', 'en', 'tr', 'it', 'fr', 'ru', 'zh-CN', 'ja'].forEach(function (l) { if (LP[l]) sprache(LP[l].href, l, LP[l].textContent.replace(/^\S+\s/, '')); }); }
  if (sz.querySelector('a[href*="translate.goog"]')) sz.firstChild.insertAdjacentHTML('beforeend', sz.querySelector('a[hreflang]') ? '<small>ab Italiano: Google</small>' : '<small>Übersetzung: Google</small>');
  if (sz.querySelector('a')) k.parentNode.insertBefore(sz, k.nextSibling);
  k.querySelector('button').addEventListener('click', function () { m.showModal(); });
  m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.zu')) m.close(); if (e.target.closest('.suche')) { m.close(); var w = D.getElementById('navi-knopf'); if (w) w.click(); else location.href = '/suche.html'; } });
  D.querySelectorAll('nav[aria-label="Breadcrumb"] a[href="/"],nav[aria-label="Breadcrumb"] a[href="/index.html"],nav.breadcrumb>a[href$="index.html"]:first-child').forEach(function (a) { a.href = START; a.textContent = 'Startseite'; });
  // Fuß
  var f = D.querySelector('.site-footer'); if (f) { var g = D.createElement('div'); g.className = 'neu-grat'; g.innerHTML = '__GRAT__'; f.parentNode.insertBefore(g, f); }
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
  // Diagramme mit Kurven: Zeichenbewegung nachladen, nur wo es welche gibt
  addEventListener('load', function () { setTimeout(function () { if (D.querySelector('main svg polyline[fill=none]') && !matchMedia('(prefers-reduced-motion:reduce)').matches) { var b = D.createElement('script'); b.src = '/js/bewegung.js?v=20270101a'; D.head.appendChild(b); } }, 300); });
  // Sprungziele: Kapitel klappen auf und Inhalte laden nach, deshalb nach dem Laden noch einmal ansteuern, bis der Gast selbst scrollt
  var frei = true; ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (x) { addEventListener(x, function () { frei = false; }, { passive: true, once: true }); });
  function ziel() { var e; try { e = location.hash.length > 1 && D.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (x) {} if (!e || !frei) return; for (var q = e; q; q = q.parentElement) if (q.tagName === 'DETAILS') q.open = true; var o = e.getBoundingClientRect().top; if (o < 55 || o > 220) e.scrollIntoView(); }
  function ziele() { [60, 700, 1800].forEach(function (x) { setTimeout(ziel, x); }); }
  if (D.readyState === 'complete') ziele(); else addEventListener('load', ziele); addEventListener('hashchange', function () { frei = true; ziele(); });
})();
