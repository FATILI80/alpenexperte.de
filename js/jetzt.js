/* Kasten „Jetzt an der Alm“: Regenradar (1 Std. zurück, 2 Std. voraus), amtliche DWD-Warnungen, Saharastaub. Daten: /api/jetzt */
(function () {
  var el = document.getElementById('jetzt-box'); if (!el) return;
  function E(t) { return String(t || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function uhr(t) { return new Date(t).toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }); }
  function tagUhr(t) { return new Date(t).toLocaleDateString('de-DE', { weekday: 'short', day: 'numeric', month: 'numeric', timeZone: 'Europe/Berlin' }) + ' ' + uhr(t); }
  function z(n, d) { return n.toLocaleString('de-DE', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function warnung(W) {
    if (!W) return '<p style="margin:0 0 12px;">Warnungen gerade nicht abrufbar: <a href="https://www.dwd.de/warnungen" target="_blank" rel="noopener">direkt beim DWD</a>.</p>';
    if (!W.length) return '<p style="margin:0 0 12px;">✅ Für den Spitzingsee gilt gerade keine amtliche Wetterwarnung.</p>';
    var F = { minor: ['#fef9c3', '#a16207'], moderate: ['#ffedd5', '#c2410c'], severe: ['#fee2e2', '#b91c1c'], extreme: ['#f3e8ff', '#7e22ce'] };
    return W.map(function (w) { var f = F[w.stufe] || F.minor;
      return '<details style="background:' + f[0] + ';border-left:6px solid ' + f[1] + ';border-radius:10px;padding:9px 12px;margin:0 0 10px;"><summary style="cursor:pointer;font-weight:700;color:' + f[1] + ';">⚠️ ' + E(w.titel) + '<br><span style="font-weight:400;color:#1f2933;font-size:.88rem;">' + tagUhr(w.von) + (w.bis ? ' bis ' + tagUhr(w.bis) : '') + ' Uhr</span></summary><p style="margin:8px 0 0;font-size:.92rem;">' + E(w.text) + '</p></details>'; }).join('');
  }
  function radar(o) {
    var R = o.radar; if (!R || R.length < 12) return '<p>Das Regenradar ist gerade nicht erreichbar.</p>';
    var jetzt = Date.now(), W = 420, H = 130, n = R.length, bw = (W - 16) / n, hoch = Math.max.apply(null, R.map(function (r) { return r.mm * 12; }).concat([3])), k = R.findIndex(function (r) { return new Date(r.t) > jetzt; }); if (k < 0) k = n;
    var kom = R.slice(k), nass = function (r) { return r.mm * 12 >= 0.1; }, istNass = k > 0 && nass(R[k - 1]), art = o.grenze == null ? 'Niederschlag' : o.grenze <= 1275 ? 'Schnee' : o.grenze >= 1475 ? 'Regen' : 'Schneeregen', satz;
    var wechsel = kom.find(function (r) { return nass(r) !== istNass; }), summe = kom.reduce(function (s, r) { return s + r.mm; }, 0);
    if (istNass) satz = art + ' an der Alm' + (wechsel ? ', Pause ab etwa ' + uhr(wechsel.t) + ' Uhr' : ', auch in den nächsten 2 Stunden');
    else satz = wechsel ? 'Noch trocken – ' + art + ' ab etwa ' + uhr(wechsel.t) + ' Uhr' : 'Die nächsten 2 Stunden bleibt es laut Radar trocken';
    var S = o.station, frisch = S && jetzt - new Date(S.bis) < 75 * 6e4, blind = frisch && S.mm >= 0.1 && !istNass;
    if (blind) satz = art + ' an der Alm: ' + z(S.mm, 1) + ' mm in der letzten Stunde gemessen (Stand ' + uhr(S.bis) + ' Uhr)';
    var b = R.map(function (r, i) { var v = r.mm * 12, h = v < 0.1 ? 0 : Math.max(3, Math.sqrt(v / hoch) * (H - 40)); return h ? '<rect x="' + (8 + i * bw).toFixed(1) + '" y="' + (H - 22 - h).toFixed(1) + '" width="' + (bw - 1.5).toFixed(1) + '" height="' + h.toFixed(1) + '" rx="1.5" fill="' + (i < k ? '#94a3b8' : '#1d4ed8') + '"><title>' + uhr(r.t) + ' Uhr: ' + z(v, 1) + ' mm/h</title></rect>' : ''; }).join('');
    var xj = 8 + k * bw, m = R.map(function (r, i) { var t = new Date(r.t); return t.getUTCMinutes() % 30 === 0 && Math.abs(8 + i * bw - xj) > 34 ? '<text x="' + (8 + i * bw).toFixed(1) + '" y="' + (H - 6) + '" text-anchor="middle" font-size="11" fill="#475569">' + uhr(r.t) + '</text>' : ''; }).join('');
    return '<p style="margin:0 0 6px;font-size:1.12rem;font-weight:800;color:#0f172a;">' + (istNass || wechsel || blind ? (art === 'Schnee' ? '🌨️ ' : '🌧️ ') : '🌤️ ') + satz + '.</p>' +
      '<svg viewBox="0 0 ' + W + ' ' + H + '" style="width:100%;height:auto;display:block;background:#f8fafc;border-radius:10px;" role="img" aria-label="Niederschlag laut Radar von ' + uhr(R[0].t) + ' bis ' + uhr(R[n - 1].t) + ' Uhr"><line x1="8" x2="' + (W - 8) + '" y1="' + (H - 21) + '" y2="' + (H - 21) + '" stroke="#cbd5e1"/>' + b + m +
      '<line x1="' + xj + '" x2="' + xj + '" y1="8" y2="' + (H - 21) + '" stroke="#dc2626" stroke-width="2"/><text x="' + xj + '" y="' + (H - 6) + '" text-anchor="middle" font-size="11" font-weight="700" fill="#dc2626">jetzt</text></svg>' +
      '<p style="margin:5px 0 14px;font-size:.85rem;color:#475569;"><span style="color:#64748b;">■</span> gemessen · <span style="color:#1d4ed8;">■</span> Vorhersage · nächste 2 Stunden zusammen rund ' + (summe < 0.05 ? '0' : z(summe, 1)) + ' mm. ' + (blind ? 'Das Radar sieht davon nichts: Flachen Schneefall hinter den Bergen erkennt es oft nicht. Hier zählt die DWD-Station an der Alm.' : frisch ? 'Station an der Alm: ' + z(S.mm, 1) + ' mm in der letzten Stunde.' : 'Flachen Schneefall hinter den Bergen erkennt das Radar oft nicht.') + '</p>';
  }
  function staub(s) {
    if (!s) return ''; var ab = Date.now() / 36e5, mx = 0, wann = null;
    s.zeit.forEach(function (t, i) { if (t >= ab - 3 && s.aod[i] > mx) { mx = s.aod[i]; wann = t; } });
    return '<p style="margin:0;border-top:1px solid #e2e8f0;padding-top:10px;">🏜️ <strong>Saharastaub:</strong> ' + (mx < 0.1 ? 'in den nächsten Tagen keiner in Sicht.' : (mx < 0.3 ? 'etwas Staub' : 'viel Staub') + ' in der Luft, am meisten um ' + tagUhr(wann * 36e5) + ' Uhr. ' + (mx < 0.3 ? 'Der Himmel kann leicht milchig wirken.' : 'Der Himmel wirkt trüb und gelblich, Schnee kann sich braun färben.')) + '</p>';
  }
  fetch('/api/jetzt').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (o) {
    el.innerHTML = warnung(o.warnungen) + radar(o) + staub(o.staub) + '<p style="font-size:.78rem;color:#4b5563;margin:10px 0 0;">Quelle: <a href="https://www.dwd.de/" target="_blank" rel="noopener">Deutscher Wetterdienst</a> (Radar RV, Warnungen im Originaltext, Staubmodell ICON-ART), CC BY 4.0; Radar und Warnungen über <a href="https://brightsky.dev/" target="_blank" rel="noopener">Bright Sky</a>. Einordnung des Saharastaubs: eigene Faustregel nach der optischen Dicke.</p>';
  }).catch(function () { el.innerHTML = '<p>Gerade nicht abrufbar. <a href="https://www.dwd.de/warnungen" target="_blank" rel="noopener">Warnungen beim DWD</a></p>'; });
})();
