/* Sprachwahl (2026-11-30): öffnet die aktuelle Seite über Google Übersetzer (translate.goog).
   Keine Einbindung von Google-Skripten auf unserer Seite – erst der Klick führt zu Google. */
(function () {
    if (/translate\.goog$/.test(location.hostname) || document.getElementById('langPick')) return;
    var langs = [['en', '🇬🇧', 'English'], ['tr', '🇹🇷', 'Türkçe'], ['ru', '🇷🇺', 'Русский'], ['zh-CN', '🇨🇳', '中文'], ['ja', '🇯🇵', '日本語'], ['it', '🇮🇹', 'Italiano'], ['fr', '🇫🇷', 'Français']];
    function url(tl) {
        return 'https://alpenexperte-de.translate.goog' + location.pathname + '?_x_tr_sl=de&_x_tr_tl=' + tl + '&_x_tr_hl=' + tl + '&_x_tr_pto=wapp' + location.hash;
    }
    var box = document.createElement('div');
    box.id = 'langPick';
    box.innerHTML = '<button type="button" aria-expanded="false" aria-label="Sprache wählen / Choose language">🌐 <span>Sprache</span></button><div role="menu" hidden></div>';
    var btn = box.firstChild, menu = box.lastChild;
    menu.innerHTML = langs.map(function (l) {
        return '<a role="menuitem" href="' + url(l[0]) + '" rel="nofollow noopener" lang="' + l[0] + '">' + l[1] + ' ' + l[2] + '</a>';
    }).join('') + '<p>Maschinelle Übersetzung durch Google · Machine translation by Google</p>';
    btn.addEventListener('click', function () {
        var open = menu.hidden; menu.hidden = !open; btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function (e) { if (!box.contains(e.target)) { menu.hidden = true; btn.setAttribute('aria-expanded', 'false'); } });
    var css = document.createElement('style');
    css.textContent = '#langPick{position:fixed;left:12px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:4500;font-family:inherit}'
        + '#langPick>button{background:#14532d;color:#fff;border:2px solid #fff;border-radius:999px;padding:8px 13px;font-weight:700;font-size:.85rem;box-shadow:0 3px 10px rgba(0,0,0,.35);cursor:pointer}'
        + '#langPick [role=menu]{position:absolute;left:0;bottom:48px;background:#fff;border:1px solid #d1d5db;border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.25);padding:6px;min-width:190px}'
        + '#langPick [role=menu] a{display:block;padding:9px 11px;border-radius:8px;color:#14532d;text-decoration:none;font-weight:600;font-size:.95rem}'
        + '#langPick [role=menu] a:hover{background:#e8f5e9}'
        + '#langPick [role=menu] p{margin:4px 8px 4px;font-size:.72rem;color:#6b7280;line-height:1.3}';
    document.head.appendChild(css);
    document.body.appendChild(box);
})();
