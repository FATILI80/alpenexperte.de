// Bewegung: Anime.js zeichnet Linien, Motion macht die Übergänge. Bauen: esbuild --bundle --minify --format=iife (animejs, motion)
import { animate as anime, svg } from 'animejs';
import { animate as gleite } from 'motion/mini';
const ruhe = matchMedia('(prefers-reduced-motion:reduce)').matches, H = document.documentElement, held = document.querySelector('.held');
const weich = [0.22, 1, 0.36, 1];
// eine Linie zeichnen; danach stehen die alten Werte wieder da
function zeichne(p, ms, warte = 0) {
  const alt = ['stroke-dasharray', 'stroke-dashoffset', 'pathLength', 'stroke-linecap'].map(k => [k, p.getAttribute(k)]);
  const ende = () => alt.forEach(([k, v]) => v === null ? p.removeAttribute(k) : p.setAttribute(k, v));
  try { anime(svg.createDrawable(p), { draw: ['0 0', '0 1'], duration: ms, delay: warte, ease: 'inOutCubic', onComplete: ende }); } catch (e) { ende(); }
}
if (held && !ruhe) {
  const da = e => e && e.getClientRects().length;
  const weg = () => held.querySelectorAll('svg.h path, svg.q path').forEach(p => { if (da(p) && p.getTotalLength() > 400 && p.getAttribute('fill') === 'none') zeichne(p, 1800); });
  const text = () => [...held.querySelectorAll('.zahl > *'), ...held.querySelectorAll('.blatt > *')].filter(da).forEach((e, i) => gleite(e, { opacity: [0, 1], transform: ['translateY(14px)', 'none'] }, { duration: .5, delay: i * .035, ease: weich }));
  // nachts: gepunkteter Weg wächst über eine Maske von der Alm zum Stern, dann zieht sich der Kreis um den Stern zusammen
  const nacht = () => {
    const S = document.getElementById('nsvg'), p = S.querySelector('.weg'), k = S.querySelector('circle'), g = S.querySelector('g:not(.lauf)'); if (!p) return;
    const ns = 'http://www.w3.org/2000/svg', m = document.createElementNS(ns, 'mask'), q = document.createElementNS(ns, 'path');
    m.id = 'zug-maske'; m.setAttribute('maskUnits', 'userSpaceOnUse'); ['x', 'y'].forEach(a => m.setAttribute(a, 0)); m.setAttribute('width', S.clientWidth); m.setAttribute('height', S.clientHeight);
    Object.entries({ d: p.getAttribute('d'), fill: 'none', stroke: '#fff', 'stroke-width': 14 }).forEach(([a, b]) => q.setAttribute(a, b)); m.append(q); S.prepend(m); p.setAttribute('mask', 'url(#zug-maske)');
    anime(svg.createDrawable(q), { draw: ['0 0', '0 1'], duration: 1700, ease: 'inOutCubic', onComplete: () => { p.removeAttribute('mask'); m.remove(); } });
    anime(k, { r: [44, 17], opacity: [0, 1], duration: 900, delay: 1200, ease: 'outExpo' });
    if (g) gleite(g, { opacity: [0, 1] }, { duration: .4, delay: 1.5 });
  };
  let alt = H.dataset.modus, neu = false;
  new MutationObserver(() => { if (H.dataset.modus === alt) return; alt = H.dataset.modus; neu = true; if (alt !== 'nacht') { neu = false; requestAnimationFrame(() => { text(); weg(); }); } }).observe(H, { attributes: true, attributeFilter: ['data-modus'] });
  addEventListener('karte-nacht', () => { if (!neu) return; neu = false; text(); nacht(); [document.getElementById('himmel'), ...held.querySelectorAll('img.nb')].filter(da).forEach(e => gleite(e, { opacity: [0, 1] }, { duration: .9, ease: 'easeOut' })); });
  weg();
}
// Diagramme auf den anderen Seiten: Kurven einmal zeichnen, wenn sie ins Bild kommen
if (!held && !ruhe) {
  const schon = new WeakSet(), io = new IntersectionObserver(L => L.forEach(x => { if (!x.isIntersecting) return; io.unobserve(x.target); [...x.target.querySelectorAll('polyline,path')].filter(p => p.getAttribute('fill') === 'none' && !p.hasAttribute('stroke-dasharray') && p.getTotalLength() > 120).slice(0, 6).forEach((p, i) => zeichne(p, 1400, i * 120)); }), { threshold: .35 });
  const suche = () => document.querySelectorAll('main svg polyline[fill=none]').forEach(p => { const s = p.ownerSVGElement; if (!schon.has(s) && !s.closest('.leaflet-container,#flug3d')) { schon.add(s); io.observe(s); } });
  suche(); setTimeout(suche, 2500);
}
