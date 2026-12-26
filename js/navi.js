/* Kompass-Navigation (alpenexperte.de, 22.12.2026)
   Ein Knopf "🧭 Wohin?" unten rechts. Er öffnet:
   - eine Suche über alle Seiten UND deren Abschnitte (springt direkt zum Abschnitt)
   - "Jetzt passend": Vorschläge nach Uhrzeit und Jahreszeit (im Browser berechnet)
   - "Auf dieser Seite": alle Abschnitte, der aktuelle ist markiert
   - "Zuletzt angesehen": nur im eigenen Browser gespeichert
   Nichts davon wird verschickt. */
(function () {
  'use strict';
  if (window.__navi) return; window.__navi = 1;
  var main = document.querySelector('main') || document.body;

  // ---------- Hilfen ----------
  function slug(t) {
    t = t.replace(/^[^\p{L}\p{N}_]+/u, '').toLowerCase()
      .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss');
    t = t.normalize('NFKD').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
    return t.slice(0, 50);
  }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function txt(el) { return (el.textContent || '').replace(/\s+/g, ' ').trim(); }
  function oeffne(el) { for (var p = el; p; p = p.parentElement) if (p.tagName === 'DETAILS' && !p.open) p.open = true; }
  function hier() { return location.pathname.replace(/\/index\.html$/, '/'); }
  function gleich(u) { return u.replace(/\/index\.html$/, '/').replace(/^$/, '/') === hier(); }

  // ---------- Abschnitte dieser Seite ----------
  var abschn = [];
  [].forEach.call(main.querySelectorAll('h2, h3'), function (h) {
    if (h.closest('nav, footer, #navi-blatt, .kap-ignore')) return;
    var t = txt(h); if (!t || t.length > 90) return;
    var s = slug(t); if (!s) return;
    h.setAttribute('data-ah', s);
    if (!h.style.scrollMarginTop) h.style.scrollMarginTop = '90px';
    abschn.push({ el: h, t: t, s: s, e: h.tagName === 'H2' ? 2 : 3 });
  });
  function springe(s) {
    var h = main.querySelector('[data-ah="' + s + '"]'); if (!h) return false;
    oeffne(h); setTimeout(function () { h.scrollIntoView({ block: 'start' }); }, 30); return true;
  }
  function hashPruefen() {
    var m = /^#ah-(.+)$/.exec(location.hash); if (m) springe(decodeURIComponent(m[1]));
  }
  hashPruefen(); window.addEventListener('hashchange', hashPruefen);

  // ---------- Zuletzt angesehen ----------
  var titelSeite = document.title.replace(/\s*\|\s*alpenexperte\.de\s*$/, '');
  var zuletzt = [];
  try {
    zuletzt = JSON.parse(localStorage.getItem('ae-zuletzt') || '[]').filter(function (z) { return z && z.u && !gleich(z.u); });
    localStorage.setItem('ae-zuletzt', JSON.stringify([{ u: location.pathname, t: titelSeite }].concat(zuletzt).slice(0, 6)));
  } catch (e) { zuletzt = []; }

  // ---------- Jetzt passend ----------
  function bz(d) { var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' }).formatToParts(d).forEach(function (x) { p[x.type] = +x.value; }); return new Date(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); } // Ortszeit der Alm, auch wenn das Geraet in einer anderen Zeitzone laeuft
  function vorschlaege() {
    var d = bz(new Date()), m = d.getMonth() + 1, h = d.getHours() + d.getMinutes() / 60;
    // ungefährer Sonnenuntergang (Ortszeit) am Spitzingsee je Monat
    var su = [0, 16.8, 17.5, 18.2, 20.0, 20.7, 21.2, 21.2, 20.6, 19.6, 18.5, 16.8, 16.4][m];
    var dunkel = h >= su + 0.7 || h < 6.5;
    var winter = m === 12 || m <= 3, sommer = m >= 5 && m <= 10;
    var W = '/content/winter/index.html', S = '/content/sternenhimmel/index.html';
    var L = [];
    if (dunkel && winter) L = [
      ['🔭', 'Was heute Nacht am Himmel steht', S + '#heute'],
      ['🛷', 'Rodelbahn Obere Firstalm', '/content/winter/firstalm-rodelbahn.html'],
      ['🌙', 'Winterabend an der Alm planen', W + '#abendplan-titel'],
      ['☁️', 'Wolken jetzt vom Satelliten', '/content/satellit/index.html']];
    else if (dunkel) L = [
      ['🔭', 'Was heute Nacht am Himmel steht', S + '#heute'],
      ['✨', 'Die Milchstraße über den Bergen', S + '#ah-die-milchstrasse-ueber-den-bergen'],
      ['🔦', 'Nachts unterwegs', S + '#ah-nachts-unterwegs'],
      ['☁️', 'Wolken jetzt vom Satelliten', '/content/satellit/index.html']];
    else if (winter) L = [
      ['❄️', 'Winter: heute & live', W + '#k-live'],
      ['🛰️', 'Schneekarte vom Satelliten', '/content/winter/schneekarte.html'],
      ['⚠️', 'Lawine & Notruf', W + '#lawine'],
      ['🛷', 'Rodelbahn Obere Firstalm', '/content/winter/firstalm-rodelbahn.html']];
    else if (sommer) L = [
      ['🧭', 'Was machen wir heute?', '/content/heute/index.html'],
      ['🥾', 'Wanderrouten', '/content/wandern/index.html'],
      ['🚴', 'Gravel-Touren', '/gravel.html'],
      ['⚡', 'Gewitter? Satellit live', '/content/satellit/index.html']];
    else L = [
      ['🌦️', 'Wetter & Webcams', '/wetter-webcams.html'],
      ['🧭', 'Was machen wir heute?', '/content/heute/index.html'],
      ['🥾', 'Wanderrouten', '/content/wandern/index.html'],
      ['☔', 'Schlechtwetter-Tipps', '/content/schlechtwetter/index.html']];
    var tage = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'];
    var grund = tage[d.getDay()] + ', ' + d.getHours() + ':' + ('0' + d.getMinutes()).slice(-2) + ' Uhr · ' + (winter ? 'Winter' : sommer ? 'Sommer' : 'Übergangszeit') + ' · ' + (dunkel ? 'dunkel' : 'hell');
    return { grund: grund, L: L.filter(function (x) { return !gleich(x[2].split('#')[0]) || x[2].indexOf('#') > 0; }) };
  }

  // ---------- Stil ----------
  var css = document.createElement('style');
  css.textContent =
    '#navi-knopf{position:fixed;right:12px;bottom:14px;z-index:1200;font:inherit;border:0;border-radius:999px;background:#14532d;color:#fff;padding:11px 16px;font-size:.95rem;font-weight:700;box-shadow:0 4px 16px rgba(0,0,0,.3);cursor:pointer;max-width:64vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '#navi-knopf small{font-weight:600;opacity:.85}' +
    '#navi-blatt{position:fixed;inset:0;z-index:1300;background:rgba(15,23,42,.55);display:none}' +
    '#navi-blatt.auf{display:block}' +
    '#navi-blatt .nb{position:absolute;left:0;right:0;bottom:0;top:6vh;background:#f8fafc;border-radius:18px 18px 0 0;display:flex;flex-direction:column;box-shadow:0 -6px 24px rgba(0,0,0,.25)}' +
    '@media(min-width:900px){#navi-blatt .nb{left:auto;right:18px;top:auto;bottom:74px;width:460px;height:78vh;border-radius:16px}}' +
    '#navi-blatt .nk{padding:12px 14px 10px;border-bottom:1px solid #e2e8f0;background:#fff;border-radius:18px 18px 0 0}' +
    '#navi-blatt .nz{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}' +
    '#navi-blatt .nz b{color:#14532d;font-size:1.05rem}' +
    '#navi-blatt .nz button{font:inherit;border:0;background:#f1f5f9;border-radius:8px;padding:6px 11px;cursor:pointer;font-size:1rem}' +
    '#navi-q{width:100%;box-sizing:border-box;padding:12px 14px;border:2px solid #14532d;border-radius:12px;font-size:1.02rem;background:#fff;color:#0f172a}' +
    '#navi-blatt .ni{overflow:auto;padding:6px 14px 24px;flex:1}' +
    '#navi-blatt h3{font-size:.78rem;text-transform:uppercase;letter-spacing:.05em;color:#475569;margin:16px 0 6px}' +
    '#navi-blatt .ng{font-size:.8rem;color:#64748b;margin:-2px 0 8px}' +
    '.nv{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;margin:0 0 7px;text-decoration:none!important;color:#0f172a!important}' +
    '.nv:hover{border-color:#14532d}.nv .i{font-size:1.25rem;width:28px;text-align:center}.nv b{font-weight:700;color:#14532d}.nv span.u{display:block;font-size:.8rem;color:#64748b}' +
    '.ns a{display:block;padding:8px 10px;border-radius:8px;text-decoration:none!important;color:#1f2933!important;font-size:.93rem}' +
    '.ns a.e3{padding-left:26px;font-size:.86rem;color:#475569!important}' +
    '.ns a.akt{background:#dcfce7;font-weight:700;color:#14532d!important}' +
    '.ns a:hover{background:#f1f5f9}' +
    '.nt mark{background:#fef08a;color:inherit;padding:0 1px;border-radius:2px}';
  document.head.appendChild(css);

  // ---------- Bausteine ----------
  var knopf = document.createElement('button');
  knopf.id = 'navi-knopf'; knopf.type = 'button'; knopf.setAttribute('aria-haspopup', 'dialog');
  knopf.innerHTML = '🧭 Wohin?';
  document.body.appendChild(knopf);

  var blatt = document.createElement('div');
  blatt.id = 'navi-blatt'; blatt.setAttribute('role', 'dialog'); blatt.setAttribute('aria-modal', 'true'); blatt.setAttribute('aria-label', 'Navigation');
  blatt.innerHTML = '<div class="nb"><div class="nk"><div class="nz"><b>🧭 Wohin?</b><button type="button" id="navi-zu" aria-label="Schließen">✕</button></div>' +
    '<input id="navi-q" type="search" autocomplete="off" placeholder="Suchen: Rodeln, Milchstraße, Parken …" aria-label="Seite und Abschnitte durchsuchen"></div>' +
    '<div class="ni" id="navi-inhalt"></div></div>';
  document.body.appendChild(blatt);
  var inhalt = blatt.querySelector('#navi-inhalt'), q = blatt.querySelector('#navi-q');

  var aktIdx = -1;
  function start() {
    var v = vorschlaege(), h = '';
    h += '<h3>Jetzt passend</h3><p class="ng">' + esc(v.grund) + '</p>' + v.L.map(function (x) {
      return '<a class="nv" href="' + esc(x[2]) + '"><span class="i">' + x[0] + '</span><span><b>' + esc(x[1]) + '</b></span></a>';
    }).join('');
    if (abschn.length > 2) {
      h += '<h3>Auf dieser Seite</h3><div class="ns">' + abschn.map(function (a, i) {
        return '<a href="#ah-' + a.s + '" data-i="' + i + '" class="e' + a.e + (i === aktIdx ? ' akt' : '') + '">' + esc(a.t) + '</a>';
      }).join('') + '</div>';
    }
    if (zuletzt.length) {
      h += '<h3>Zuletzt angesehen</h3>' + zuletzt.slice(0, 4).map(function (z) {
        return '<a class="nv" href="' + esc(z.u) + '"><span class="i">↩︎</span><span><b>' + esc(z.t) + '</b></span></a>';
      }).join('');
    }
    h += '<p class="ng" style="margin-top:18px;">Suche und Vorschläge laufen nur in deinem Browser. „Zuletzt angesehen“ bleibt auf deinem Gerät.</p>';
    inhalt.innerHTML = h;
    inhalt.scrollTop = 0;
  }

  // ---------- Suche ----------
  var IDX = null, ladend = false;
  function laden(cb) {
    if (IDX) return cb();
    if (ladend) return; ladend = true;
    fetch('/js/navi-index.json?v=' + new Date().toISOString().slice(0, 10)).then(function (r) { return r.json(); }).then(function (d) { IDX = d; cb(); })
      .catch(function () { inhalt.innerHTML = '<p class="ng">Suche gerade nicht verfügbar.</p>'; });
  }
  function norm(t) { return t.toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').normalize('NFKD').replace(/[\u0300-\u036f]/g, ''); }
  function hl(t, w) {
    var out = esc(t);
    w.forEach(function (x) { if (x.length < 2) return; var re = new RegExp('(' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'); out = out.replace(re, '<mark>$1</mark>'); });
    return out;
  }
  function suche() {
    var roh = q.value.trim();
    if (roh.length < 2) return start();
    laden(function () {
      var w = norm(roh).split(/\s+/).filter(Boolean), wr = roh.split(/\s+/);
      var T = [];
      IDX.forEach(function (p) {
        var pt = norm(p.t), pd = gleich(p.u);
        var pTreff = w.every(function (x) { return pt.indexOf(x) >= 0; });
        if (pTreff) T.push({ sc: 30 + (pd ? 15 : 0), u: p.u, t: p.t, sub: 'Seite' });
        p.s.forEach(function (s) {
          var st = norm(s[1]);
          var alle = w.every(function (x) { return st.indexOf(x) >= 0 || pt.indexOf(x) >= 0; });
          var eins = w.some(function (x) { return st.indexOf(x) >= 0; });
          if (!alle || !eins) return;
          var sc = 20 + (w.every(function (x) { return st.indexOf(x) >= 0; }) ? 10 : 0) + (s[2] === 2 ? 3 : 0) + (pd ? 15 : 0);
          T.push({ sc: sc, u: p.u + '#ah-' + s[0], t: s[1], sub: p.t });
        });
      });
      T.sort(function (a, b) { return b.sc - a.sc; });
      T = T.slice(0, 25);
      inhalt.innerHTML = '<h3>' + T.length + (T.length === 25 ? '+' : '') + ' Treffer</h3>' + (T.length ? T.map(function (x) {
        return '<a class="nv nt" href="' + esc(x.u) + '"><span class="i">' + (x.sub === 'Seite' ? '📄' : '↳') + '</span><span><b>' + hl(x.t, wr) + '</b><span class="u">' + esc(x.sub === 'Seite' ? 'ganze Seite' : x.sub) + '</span></span></a>';
      }).join('') : '<p class="ng">Nichts gefunden. Anderes Wort probieren, z. B. „Hütte“, „Parken“, „Tour“.</p>');
    });
  }
  q.addEventListener('input', suche);

  // ---------- Öffnen / Schließen ----------
  function auf() { blatt.classList.add('auf'); if (!q.value) start(); laden(function () {}); }
  function zu() { blatt.classList.remove('auf'); }
  knopf.addEventListener('click', auf);
  blatt.querySelector('#navi-zu').addEventListener('click', zu);
  blatt.addEventListener('click', function (e) {
    if (e.target === blatt) return zu();
    var a = e.target.closest('a[href]'); if (!a) return;
    var href = a.getAttribute('href');
    var m = /^(.*?)#ah-(.+)$/.exec(href);
    if (href.charAt(0) === '#' || (m && gleich(m[1] || location.pathname))) {
      e.preventDefault(); zu();
      if (m) { history.replaceState(null, '', '#ah-' + m[2]); springe(m[2]); }
      else { var el = document.getElementById(href.slice(1)); if (el) { oeffne(el); el.scrollIntoView({ block: 'start' }); } }
    } else zu();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') zu(); });

  // ---------- Wo bin ich? ----------
  var lauf = false;
  function pruefe() {
    lauf = false;
    var y = window.innerHeight * 0.3, akt = -1, h2 = -1;
    for (var i = 0; i < abschn.length; i++) {
      var r = abschn[i].el.getBoundingClientRect();
      if (!r.height && !r.top) continue;
      if (r.top <= y) { akt = i; if (abschn[i].e === 2) h2 = i; } else break;
    }
    aktIdx = akt;
    var name = h2 >= 0 ? abschn[h2].t : (akt >= 0 ? abschn[akt].t : '');
    knopf.innerHTML = name && window.scrollY > 300 ? '🧭 <small>' + esc(name.replace(/^[^\p{L}\p{N}]+/u, '')) + '</small>' : '🧭 Wohin?';
  }
  window.addEventListener('scroll', function () { if (!lauf) { lauf = true; requestAnimationFrame(pruefe); } }, { passive: true });
  pruefe();
})();

/* Fehler melden: eine Zeile am Ende jeder Inhaltsseite, öffnet eine vorbereitete E-Mail */
(function () {
  var m = document.querySelector('main') || document.querySelector('article'); if (!m || document.getElementById('melden') || /impressum|datenschutz|kontakt|haftung|suche|offline/.test(location.pathname)) return;
  var t = document.title.replace(/ \| alpenexperte\.de$/, ''), p = document.createElement('p');
  p.id = 'melden'; p.style.cssText = 'max-width:1040px;margin:18px auto 0;padding:12px 16px;font-size:.92rem;line-height:1.5;color:#374151;border-top:1px solid #d1d5db;';
  p.innerHTML = 'Stimmt etwas nicht mehr? <a style="font-weight:700;">Fehler melden</a>. Jeder Hinweis wird geprüft.';
  p.querySelector('a').href = 'mailto:oezhanfatih@gmail.com?subject=' + encodeURIComponent('Fehler auf alpenexperte.de: ' + t) + '&body=' + encodeURIComponent('Seite: ' + location.href.split('#')[0] + '\n\nWas stimmt nicht?\n\n\nWoher weißt du es (wenn du magst)?\n');
  m.appendChild(p);
})();

/* Neuer Look als Vorschau: nur auf Geräten, die content/vorschau/heute.html geöffnet haben */
(function () {
  var n; try { n = localStorage.getItem('look') === 'neu'; } catch (e) {} if (!n) return;
  if (/^\/(index\.html)?$/.test(location.pathname)) { location.replace('/content/vorschau/heute.html'); return; }
  var s = document.createElement('script'); s.src = '/js/neu.js?v=20261226a'; document.body.appendChild(s);
})();
