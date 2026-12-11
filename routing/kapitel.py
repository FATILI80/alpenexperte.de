"""Gruppiert Seitenabschnitte in aufklappbare Kapitel (nichts wird entfernt). Abschnitte beginnen mit <h2 id="x"> oder <section id="x">."""
import re

def gliedern(items, KAPITEL, dunkel='#14532d', hell='#dcfce7', rand='#86efac', aussen=('quellen',)):
    kopf, chunks, fuss, akt = [], {}, [], None
    for x in items:
        m = re.match(r'\s*<(?:h2|section)[^>]*\bid="([^"]+)"', x)
        if m: akt = m.group(1); chunks[akt] = [x]; continue
        if x.strip().startswith('</article>'): fuss.append(x); continue
        (chunks[akt] if akt else kopf).append(x)
    alle = [i for k in KAPITEL for i in k[3]]
    rest = [k for k in chunks if k not in alle]
    assert set(rest) <= set(aussen), f'Nicht zugeordnete Abschnitte: {rest}'
    html = list(kopf)
    html.append(f'<div style="display:flex;justify-content:flex-end;margin:8px 0 4px;"><button type="button" id="k-alle" style="padding:6px 12px;border-radius:8px;border:1px solid {dunkel};background:#fff;color:{dunkel};font-weight:700;cursor:pointer;font-size:.85rem;">Alle Kapitel aufklappen</button></div>')
    for kid, titel, inhalt, ids, offen in KAPITEL:
        html.append(f'<details class="kapitel" id="{kid}"{" open" if offen else ""} style="margin:12px 0;border:1px solid {rand};border-radius:14px;background:#fff;scroll-margin-top:140px;">'
                    f'<summary style="cursor:pointer;list-style:none;padding:14px 16px;background:{dunkel};color:#fff;border-radius:13px;display:flex;align-items:center;gap:10px;">'
                    f'<span style="flex:1;"><span style="font-size:1.15rem;font-weight:800;display:block;">{titel}</span><span style="font-size:.84rem;color:{hell};">{inhalt}</span></span>'
                    '<span class="k-pfeil" aria-hidden="true" style="font-size:1.2rem;">▾</span></summary><div style="padding:0 14px 14px;">')
        sprung = []
        for i in ids:
            t = re.search(r'<h2[^>]*>(.*?)</h2>', ''.join(chunks.get(i, [''])), re.S)
            if t: sprung.append(f'<a href="#{i}" style="display:inline-block;background:{hell};color:{dunkel};border:1px solid {rand};border-radius:999px;padding:5px 11px;margin:3px 4px 3px 0;font-size:.84rem;font-weight:600;text-decoration:none;">{re.sub("<[^>]+>", "", t.group(1))}</a>')
        if len(sprung) > 1: html.append('<div style="margin:12px 0 0;"><span style="font-size:.8rem;color:#4b5563;margin-right:4px;">In diesem Kapitel:</span>' + ''.join(sprung) + '</div>')
        for i in ids: html.extend(chunks.get(i, []))
        html.append('</div></details>')
    for i in rest: html.extend(chunks[i])
    html.append('<style>details.kapitel>summary::-webkit-details-marker{display:none}details.kapitel>div>h2:first-child,details.kapitel>div>section:first-child{margin-top:16px!important}'
                'details.kapitel:not([open]) .k-pfeil{transform:rotate(-90deg)}@media print{details.kapitel>div{display:block!important}}</style>'
                '<script>(function(){function oeffne(h){if(!h)return;var el=document.getElementById(decodeURIComponent(h.slice(1)));if(!el)return;var d=el.closest("details.kapitel");'
                'if(d&&!d.open){d.open=true;}setTimeout(function(){el.scrollIntoView({block:"start"});},30);}'
                'window.addEventListener("hashchange",function(){oeffne(location.hash);});'
                'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^=\\"#\\"]");if(a&&a.getAttribute("href").length>1){oeffne(a.getAttribute("href"));}});'
                'var k=document.getElementById("k-alle");if(k)k.addEventListener("click",function(){var ds=document.querySelectorAll("details.kapitel"),zu=[].some.call(ds,function(d){return!d.open});'
                '[].forEach.call(ds,function(d){d.open=zu;});k.textContent=zu?"Alle Kapitel zuklappen":"Alle Kapitel aufklappen";});'
                'window.addEventListener("beforeprint",function(){[].forEach.call(document.querySelectorAll("details.kapitel"),function(d){d.open=true;});});'
                'if(location.hash)oeffne(location.hash);})();</script>')
    return html + fuss
