/* Sprachwahl (2026-11-30): öffnet die aktuelle Seite über Google Übersetzer (translate.goog).
   Keine Einbindung von Google-Skripten auf unserer Seite – erst der Klick führt zu Google. */
(function () {
    if (/translate\.goog$/.test(location.hostname)) { hinweis(); return; }
    if (document.getElementById('langPick')) return;
    var langs = [['en', '🇬🇧', 'English'], ['tr', '🇹🇷', 'Türkçe'], ['ru', '🇷🇺', 'Русский'], ['zh-CN', '🇨🇳', '中文'], ['ja', '🇯🇵', '日本語'], ['it', '🇮🇹', 'Italiano'], ['fr', '🇫🇷', 'Français']];
    // Eigene Übersetzungen (gebaut aus _sprachen/): [Deutsch, English, Türkçe]
    var EIGEN = [['/', '/content/en/index.html', '/content/tr/index.html'], ['/anreise.html', '/content/en/getting-there.html', '/content/tr/ulasim.html'],
        ['/content/winter/firstalm-rodelbahn.html', '/content/en/tobogganing.html', '/content/tr/kizak.html'], ['/content/sternenhimmel/index.html', '/content/en/stars.html', '/content/tr/yildizlar.html'],
        ['/content/sicherheit/index.html', '/content/en/safety.html', '/content/tr/guvenlik.html']];
    var hier = location.pathname.replace(/\/index\.html$/, '/'), satz = EIGEN.filter(function (z) { return z.some(function (p) { return p.replace(/\/index\.html$/, '/') === hier; }); })[0];
    var fremd = /^\/content\/(en|tr)\//.test(location.pathname); // hier ist die Seite selbst schon übersetzt
    if (fremd) langs = [['de', '🇩🇪', 'Deutsch'], ['en', '🇬🇧', 'English'], ['tr', '🇹🇷', 'Türkçe']];
    function url(tl) {
        if (satz && (tl === 'de' || tl === 'en' || tl === 'tr')) return satz[{ de: 0, en: 1, tr: 2 }[tl]];
        return 'https://alpenexperte-de.translate.goog' + location.pathname + '?_x_tr_sl=de&_x_tr_tl=' + tl + '&_x_tr_hl=' + tl + '&_x_tr_pto=wapp' + location.hash;
    }
    var box = document.createElement('div');
    box.id = 'langPick';
    box.innerHTML = '<button type="button" aria-expanded="false" aria-label="Sprache wählen / Choose language">🌐 <span>Sprache</span></button><div role="menu" hidden></div>';
    var btn = box.firstChild, menu = box.lastChild;
    menu.innerHTML = langs.map(function (l) {
        return '<a role="menuitem" href="' + url(l[0]) + '" ' + (/^\//.test(url(l[0])) ? 'hreflang="' + l[0] + '"' : 'rel="nofollow noopener"') + ' lang="' + l[0] + '">' + l[1] + ' ' + l[2] + '</a>';
    }).join('') + (fremd ? '' : '<p>' + (satz ? 'English und Türkçe: eigene Fassung. Übrige: ' : '') + 'Maschinelle Übersetzung durch Google · Machine translation by Google</p>');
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

    /* Übersetzte Sicherheitsseiten: Hinweis, dass die deutsche Fassung gilt */
    function hinweis() {
        if (!/^\/(content\/(sicherheit|winter|satellit)\/|wetter-webcams|haftungsausschluss)/.test(location.pathname)) return;
        var T = {
            en: ['Machine translation. For avalanche, weather and safety information, the German version applies.', 'Open the German original'],
            tr: ['Makine çevirisi. Çığ, hava durumu ve güvenlik bilgilerinde Almanca metin geçerlidir.', 'Almanca orijinali aç'],
            ru: ['Машинный перевод. Для информации о лавинах, погоде и безопасности действует немецкая версия.', 'Открыть немецкий оригинал'],
            'zh-CN': ['机器翻译。有关雪崩、天气和安全的信息以德文版为准。', '打开德文原文'],
            ja: ['機械翻訳です。雪崩・天気・安全に関する情報はドイツ語版が優先されます。', 'ドイツ語の原文を開く'],
            it: ['Traduzione automatica. Per valanghe, meteo e sicurezza vale la versione tedesca.', "Apri l'originale tedesco"],
            fr: ["Traduction automatique. Pour les avalanches, la météo et la sécurité, la version allemande fait foi.", "Ouvrir l'original allemand"]
        };
        var tl = (/[?&]_x_tr_tl=([^&]+)/.exec(location.search) || [])[1] || 'en', t = T[tl] || T.en, d = document.createElement('div'), a = document.createElement('a');
        d.id = 'uebersetzt-hinweis'; d.className = 'notranslate'; d.setAttribute('translate', 'no'); d.lang = T[tl] ? tl : 'en';
        d.style.cssText = 'background:#fef3c7;color:#1f2933;border:2px solid #b45309;border-radius:12px;padding:12px 14px;margin:12px 16px;line-height:1.5';
        d.textContent = '⚠️ ' + t[0] + ' ';
        a.href = 'https://alpenexperte.de' + location.pathname; a.textContent = t[1] + ' →'; a.style.cssText = 'color:#1d4ed8;font-weight:700'; d.appendChild(a);
        var m = document.querySelector('main') || document.body; m.insertBefore(d, m.firstChild);
    }
})();
