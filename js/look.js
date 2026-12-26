/* Neuer Look als Vorschau, für Seiten ohne js/navi.js (Englisch) */
(function () { var n; try { n = localStorage.getItem('look') === 'neu'; } catch (e) {} if (!n) return; var s = document.createElement('script'); s.src = '/js/neu.js?v=20261226a'; document.body.appendChild(s); })();
