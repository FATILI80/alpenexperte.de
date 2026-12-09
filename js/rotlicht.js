/* Rotlicht-Modus: dunkler Hintergrund, rote Schrift – schont die Dunkeladaption der Augen.
   Wirkt nur auf dieser Seite, wird im Tab (sessionStorage) gemerkt. Am Handy zusätzlich die Bildschirmhelligkeit senken. */
(function () {
  var k = document.getElementById('rotlicht-knopf');
  if (!k) return;
  var st = document.createElement('style');
  st.textContent = 'html.rotlicht,html.rotlicht body,html.rotlicht body *{background-color:#050000!important;color:#ff4a3d!important;border-color:#5a0f0a!important;box-shadow:none!important;text-shadow:none!important}' +
    'html.rotlicht a{color:#ff7a6e!important}html.rotlicht img,html.rotlicht canvas,html.rotlicht svg{filter:grayscale(1) sepia(1) saturate(6) hue-rotate(-50deg) brightness(.55)}' +
    'html.rotlicht #rotlicht-knopf{border:1px solid #ff4a3d!important}';
  document.head.appendChild(st);
  function setze(an) {
    document.documentElement.classList.toggle('rotlicht', an);
    k.textContent = an ? '⚪ Rotlicht-Modus beenden' : '🔴 Rotlicht-Modus';
    try { sessionStorage.setItem('rotlicht', an ? '1' : '0'); } catch (e) {}
  }
  k.addEventListener('click', function () { setze(!document.documentElement.classList.contains('rotlicht')); });
  try { if (sessionStorage.getItem('rotlicht') === '1') setze(true); } catch (e) {}
})();
