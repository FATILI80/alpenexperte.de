// Datenauszug auf /content/forschung/: Reihe, Zeitraum und Spalten wählen, als Datei speichern. Alles läuft im Browser.
(function () {
  var F = document.getElementById('auszug-feld'); if (!F) return;
  var R = [], K = [], Z = [], akt = null, nr = 0;
  var el = function (t, a, k) { var e = document.createElement(t); Object.keys(a || {}).forEach(function (n) { if (n === 'text') e.textContent = a[n]; else e.setAttribute(n, a[n]); }); (k || []).forEach(function (c) { e.appendChild(c); }); return e; };
  function zerlegen(t) { // CSV mit Anführungszeichen
    var aus = [], z = [], f = '', q = false; t = t.replace(/^\uFEFF/, '').replace(/\r/g, '');
    for (var i = 0; i < t.length; i++) { var c = t[i];
      if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"') q = true; else if (c === ',') { z.push(f); f = ''; } else if (c === '\n') { z.push(f); aus.push(z); z = []; f = ''; } else f += c; }
    if (f !== '' || z.length) { z.push(f); aus.push(z); } return aus;
  }
  var wahl = el('select', { id: 'az-r' }), von = el('input', { id: 'az-v', type: 'text', autocomplete: 'off' }), bis = el('input', { id: 'az-b', type: 'text', autocomplete: 'off' }), zeit = el('div'), sp = el('div', { class: 's', role: 'group', 'aria-labelledby': 'az-s' }),
    form = el('select', { id: 'az-f' }), info = el('p', { role: 'status', 'aria-live': 'polite', style: 'margin:14px 0 0;font-weight:700' }), schau = el('div', { class: 'ft', tabindex: '0', 'aria-label': 'Vorschau der ersten Zeilen' }), quelle = el('div', { class: 'zit', style: 'margin-top:10px' }),
    knopf = el('button', { type: 'button', text: 'Auszug speichern' }), kopie = el('button', { type: 'button', text: 'Quellenangabe kopieren' });
  [['csv', 'CSV für R und Python (Komma, Dezimalpunkt)'], ['excel', 'CSV für deutsches Excel (Semikolon, Dezimalkomma)'], ['json', 'JSON mit Quellenangabe']].forEach(function (f) { form.appendChild(el('option', { value: f[0], text: f[1] })); });
  function zitat() { return 'alpenexperte.de (2026): ' + akt.titel + '. https://alpenexperte.de/content/forschung/index.html, abgerufen am ' + new Date().toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }) + '. CC BY 4.0. ' + akt.quelle + '.'; }
  function auswahl() {
    var i = K.indexOf(akt.zeit), a = von.value.trim(), b = bis.value.trim();
    var L = Z.filter(function (z) { if (i < 0) return true; var w = z[i]; return (!a || w.slice(0, a.length) >= a) && (!b || w.slice(0, b.length) <= b); });
    var S = [].slice.call(sp.querySelectorAll('input:checked')).map(function (c) { return +c.value; });
    return { k: S.map(function (n) { return K[n]; }), z: L.map(function (z) { return S.map(function (n) { return z[n] == null ? '' : z[n]; }); }) };
  }
  function zeigen() {
    var x = auswahl(); schau.textContent = ''; knopf.disabled = !x.z.length || !x.k.length; quelle.textContent = zitat();
    info.textContent = !x.k.length ? 'Bitte mindestens eine Spalte wählen.' : !x.z.length ? 'In diesem Zeitraum gibt es keine Werte.' : x.z.length.toLocaleString('de-DE') + (x.z.length === 1 ? ' Zeile' : ' Zeilen') + ' ausgewählt. Die ersten davon:';
    if (knopf.disabled) return;
    schau.appendChild(el('table', { 'data-keine-karten': '' }, [el('thead', {}, [el('tr', {}, x.k.map(function (t) { return el('th', { text: t }); }))]), el('tbody', {}, x.z.slice(0, 5).map(function (z) { return el('tr', {}, z.map(function (t) { return el('td', { text: t }); })); }))]));
  }
  function laden() {
    akt = R[wahl.selectedIndex]; var n = ++nr; info.textContent = 'Reihe wird geladen …'; knopf.disabled = true; schau.textContent = '';
    fetch(akt.url).then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (t) {
      if (n !== nr) return; var a = zerlegen(t); K = a[0]; Z = a.slice(1).filter(function (z) { return z.length === K.length; });
      var i = K.indexOf(akt.zeit), w = i < 0 ? [] : Z.map(function (z) { return z[i]; }).sort(); zeit.style.display = i < 0 ? 'none' : ''; von.value = bis.value = '';
      if (w.length) { von.placeholder = 'ab ' + w[0].slice(0, 10); bis.placeholder = 'bis ' + w[w.length - 1].slice(0, 10); }
      sp.textContent = ''; K.forEach(function (k, j) { var c = el('input', { type: 'checkbox', value: j }); c.checked = true; c.addEventListener('change', zeigen); sp.appendChild(el('label', {}, [c, el('span', { text: k })])); }); zeigen();
    }).catch(function () { if (n === nr) info.textContent = 'Die Reihe ist gerade nicht erreichbar. Bitte später noch einmal versuchen oder die Datei aus der Tabelle laden.'; });
  }
  knopf.addEventListener('click', function () {
    var x = auswahl(), f = form.value, t, typ = 'text/csv', q = function (s, tr) { return s.indexOf(tr) >= 0 || /["\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
    if (f === 'json') { typ = 'application/json'; t = JSON.stringify({ titel: akt.titel, quellenangabe: zitat(), lizenz: 'https://creativecommons.org/licenses/by/4.0/', daten: x.z.map(function (z) { var o = {}; x.k.forEach(function (k, i) { o[k] = z[i] === '' ? null : /^-?\d+(\.\d+)?$/.test(z[i]) ? +z[i] : z[i]; }); return o; }) }, null, 1); }
    else { var tr = f === 'excel' ? ';' : ','; t = (f === 'excel' ? '\uFEFF' : '') + [x.k].concat(x.z).map(function (z) { return z.map(function (s) { return q(f === 'excel' && /^-?\d+\.\d+$/.test(s) ? s.replace('.', ',') : s, tr); }).join(tr); }).join('\n') + '\n'; }
    var u = URL.createObjectURL(new Blob([t], { type: typ + ';charset=utf-8' })), a = el('a', { href: u, download: 'alpenexperte-' + akt.id + (f === 'json' ? '.json' : '.csv') }); document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 5000);
  });
  kopie.addEventListener('click', function () { var ok = function () { kopie.textContent = 'Kopiert'; setTimeout(function () { kopie.textContent = 'Quellenangabe kopieren'; }, 2500); }; if (navigator.clipboard) navigator.clipboard.writeText(quelle.textContent).then(ok, function () { kopie.textContent = 'Bitte von Hand markieren'; }); else kopie.textContent = 'Bitte von Hand markieren'; });
  fetch('/data/forschung/reihen.json').then(function (r) { return r.json(); }).then(function (d) {
    R = d; ['Langzeit', 'Laufend'].forEach(function (g) { var o = el('optgroup', { label: g === 'Langzeit' ? 'Langzeitreihen' : 'Laufende Messreihen' }); d.forEach(function (r) { if (r.gruppe === g) o.appendChild(el('option', { value: r.id, text: r.titel })); }); wahl.appendChild(o); });
    F.textContent = ''; zeit.appendChild(el('label', { for: 'az-v', text: 'Von (Jahr oder Datum, zum Beispiel 1990 oder 2026-12-24)' })); zeit.appendChild(von); zeit.appendChild(el('label', { for: 'az-b', text: 'Bis' })); zeit.appendChild(bis);
    [el('label', { for: 'az-r', text: 'Reihe' }), wahl, zeit, el('details', { style: 'margin-top:12px' }, [el('summary', { id: 'az-s', text: 'Spalten auswählen', style: 'font-weight:700;cursor:pointer;padding:8px 0' }), sp]), el('label', { for: 'az-f', text: 'Format' }), form, info, schau, knopf, kopie, quelle].forEach(function (e) { F.appendChild(e); });
    wahl.addEventListener('change', laden); von.addEventListener('input', zeigen); bis.addEventListener('input', zeigen); laden();
  }).catch(function () {});
})();
