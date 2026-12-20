/* Winter-Werkzeuge Teil 2: Rodel-Physik, Schneelast & Schneewasser, Handy-Akku in der Kälte, Wachs-Wahl, Schneemann-Statik. */
(function () {
  function $(i) { return document.getElementById(i); }
  function z(n, d) { return (+n).toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function v(id) { var x = parseFloat(String($(id).value).replace(',', '.')); return isNaN(x) ? 0 : x; }
  function on(ids, f) { ids.forEach(function (i) { var e = $(i); if (e) { e.addEventListener('input', f); e.addEventListener('change', f); } }); }
  function w(id, t) { var e = $(id + '-w'); if (e) e.textContent = t; }

  /* ---------- Schneelast & Schneewasser ---------- */
  var DICHTE = { neu: 100, alt: 300, nass: 500 };
  function last() {
    if (!$('sl-cm')) return;
    var cm = v('sl-cm'), art = $('sl-art').value, flaeche = v('sl-m2'); w('sl-cm', z(cm) + ' cm'); w('sl-m2', z(flaeche) + ' m²');
    var rho = DICHTE[art], kgm2 = cm / 100 * rho, wasser = kgm2; // 1 kg/m² = 1 mm Wasser
    var gesamt = kgm2 * flaeche;
    var autos = gesamt / 1500;
    $('sl-out').innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px;">' +
      [['⚖️ pro m²', z(kgm2) + ' kg'], ['💧 als Wasser', z(wasser) + ' mm'], ['🏠 auf der Fläche', gesamt >= 1000 ? z(gesamt / 1000, 1) + ' t' : z(gesamt) + ' kg']].map(function (x) {
        return '<div style="background:#f1f5f9;border-radius:10px;padding:10px;text-align:center;"><div style="font-size:.8rem;color:#475569;">' + x[0] + '</div><div style="font-size:1.3rem;font-weight:800;">' + x[1] + '</div></div>'; }).join('') + '</div>' +
      (gesamt >= 1500 ? '<p style="margin:8px 0 0;">Das entspricht etwa <strong>' + z(autos, 1) + ' Autos</strong> à 1,5 t.</p>' : '') +
      '<p style="font-size:.85rem;margin:6px 0 0;">' + (art === 'nass' ? '⚠️ Nasser Schnee ist schwer und rutscht bei Tauwetter von Dächern – Abstand von Dachkanten halten.' : 'Wird der Schnee bei Regen oder Tauwetter nass, kann das Gewicht auf das Doppelte und mehr steigen.') + '</p>';
    // Grafik: Säule Schnee vs Wasser
    var hS = Math.min(150, cm * 1.2), hW = Math.min(150, wasser / 10 * 1.2);
    $('sl-grafik').innerHTML = '<svg viewBox="0 0 420 180" style="width:100%;height:auto;display:block;" role="img" aria-label="Schnee und Wasser im Vergleich">' +
      '<rect x="90" y="' + (165 - hS) + '" width="90" height="' + hS + '" rx="4" fill="#e0f2fe" stroke="#7dd3fc"/><text x="135" y="' + (160 - hS) + '" text-anchor="middle" font-size="12" font-weight="700">' + z(cm) + ' cm Schnee</text>' +
      '<rect x="240" y="' + (165 - hW) + '" width="90" height="' + Math.max(hW, 2) + '" rx="4" fill="#2563eb"/><text x="285" y="' + (160 - hW) + '" text-anchor="middle" font-size="12" font-weight="700">' + z(wasser / 10, 1) + ' cm Wasser</text>' +
      '<line x1="60" x2="360" y1="165" y2="165" stroke="#64748b"/></svg>';
  }
  on(['sl-cm', 'sl-art', 'sl-m2'], last); last();

  /* ---------- Handy-Akku in der Kälte ---------- */
  function akku() {
    if (!$('ak-t')) return;
    var T = v('ak-t'), voll = v('ak-std'), stand = v('ak-pro'); w('ak-t', z(T) + ' °C'); w('ak-pro', z(stand) + ' %');
    // grobe Näherung: 100 % bei ≥ 10 °C, linear auf 50 % bei −18 °C (Battery University), darunter weiter fallend
    var faktor = T >= 10 ? 1 : Math.max(0.2, 1 - (10 - T) / 28 * 0.5);
    var std = voll * stand / 100 * faktor;
    var aus = T <= -5;
    $('ak-out').innerHTML = '<div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;">' +
      '<svg viewBox="0 0 120 56" style="width:120px;height:56px;"><rect x="2" y="6" width="104" height="44" rx="8" fill="none" stroke="#0f172a" stroke-width="4"/><rect x="108" y="20" width="8" height="16" rx="2" fill="#0f172a"/>' +
      '<rect x="8" y="12" width="' + (92 * stand / 100 * faktor) + '" height="32" rx="4" fill="' + (faktor < .6 ? '#dc2626' : faktor < .85 ? '#f59e0b' : '#16a34a') + '"/></svg>' +
      '<div><div style="font-size:1.5rem;font-weight:800;">ca. ' + z(std, 1) + ' h</div><div style="font-size:.85rem;color:#475569;">statt ' + z(voll * stand / 100, 1) + ' h bei Zimmertemperatur (' + z(faktor * 100) + ' %)</div></div></div>' +
      (aus ? '<p style="margin:8px 0 0;">⚠️ Ab etwa −5 bis −10 °C bricht die Spannung unter Last ein – das Handy kann sich schon bei 20–30 % Anzeige abschalten. Nah am Körper tragen, nicht in der Kälte laden.</p>' : '<p style="margin:8px 0 0;">Tipp: Handy in der Innentasche tragen, Powerbank warm halten, für den Notruf Akku sparen.</p>');
  }
  on(['ak-t', 'ak-std', 'ak-pro'], akku); akku();
  /* ---------- Wachs-Wahl ---------- */
  function wachs() {
    if (!$('wx-t')) return;
    var T = v('wx-t'), neu = $('wx-neu').checked; w('wx-t', z(T) + ' °C');
    var schnee = Math.min(0, T), typ, farbe, text;
    if (T > -1) { typ = 'Warm / nass'; farbe = '#dc2626'; text = 'Nasser, schwerer Schnee um 0 °C: Wachs für warme Bedingungen (meist rot oder gelb gekennzeichnet).'; }
    else if (T > -9) { typ = 'Mittel'; farbe = '#7c3aed'; text = 'Etwa 0 bis −8 °C: Wachs für mittlere Temperaturen – im Zweifel ein Universalwachs.'; }
    else { typ = 'Kalt'; farbe = '#2563eb'; text = 'Ab etwa −10 °C: Kaltwachs (meist blau oder grün), härter und für trockenen, stumpfen Schnee.'; }
    $('wx-out').innerHTML = '<div style="display:flex;gap:12px;align-items:center;"><div style="width:54px;height:54px;border-radius:12px;background:' + farbe + ';"></div><div><div style="font-size:1.3rem;font-weight:800;color:' + farbe + ';">' + typ + '</div><div style="font-size:.85rem;color:#475569;">Schneetemperatur ca. ' + z(schnee) + ' °C (Schnee wird nicht wärmer als 0 °C)</div></div></div>' +
      '<p style="margin:8px 0 0;">' + text + (neu ? ' Frischer Neuschnee ist „aggressiver“ – eher die kältere Stufe wählen.' : '') + '</p>' +
      '<p style="margin:4px 0 0;font-size:.85rem;">Für Tourenski reicht meist ein Universalwachs; wichtiger ist, dass die Felle nicht stollen.</p>';
  }
  on(['wx-t', 'wx-neu'], wachs); wachs();
})();
