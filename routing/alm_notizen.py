"""„Heute an der Alm“ – kurze Beobachtungen von der Oberen Firstalm (1.375 m). Neueste zuerst.
Je Notiz: datum (TT.MM.JJJJ), tag, text, bilder [(name ohne Endung, breite, hoehe, [kleinere Breiten], alt), ...], foto (Credit)."""
NOTIZEN = [
    dict(datum='22.12.2026', tag='Di.',
         text='Abends gegen 19:45 Uhr im Licht des fast vollen Mondes: Nebel über dem Spitzingsee, die Alm darüber im Klaren. Weit hinten im Süden das verschneite Hintere Sonnwendjoch in Tirol, über den Fichten die Sterne.',
         bilder=[('alm-notiz-2026-12-22-sonnwendjoch', 1200, 675, [400], 'Mondnacht an der Oberen Firstalm: verschneites Hüttendach, Spielplatz, Nebel über dem Spitzingsee und dahinter das Hintere Sonnwendjoch, 22. Dezember 2026'),
                 ('alm-notiz-2026-12-22-sterne', 901, 1600, [400], 'Verschneite Fichten unter dem Sternenhimmel an der Oberen Firstalm in der Mondnacht vom 22. Dezember 2026')],
         foto='Fatih Özhan'),
    dict(datum='20.12.2026', tag='So.',
         text='Abends gegen 22:30 Uhr: Bänke und Bäume frisch eingeschneit. Das Licht am Hang gegenüber ist eine Pistenraupe, die drüben am Stümpfling die Skipiste präpariert.',
         bilder=[('alm-notiz-2026-12-20-terrasse', 738, 1600, [400], 'Frisch eingeschneite Bierbänke vor der beleuchteten Oberen Firstalm am späten Abend, 20. Dezember 2026'),
                 ('alm-notiz-2026-12-20-fichten', 738, 1600, [400], 'Verschneite Fichten an der Oberen Firstalm bei Nacht, gegenüber das Licht einer Pistenraupe auf der Skipiste am Stümpfling')],
         foto='Aysel Özhan'),
    dict(datum='16.12.2026', tag='Mi.',
         text='Statt Sternen gab es heute Nacht Besuch: Ein Fuchs suchte an der Alm im Schnee nach Mäusen.',
         bilder=[('alm-notiz-2026-12-16', 738, 640, [400], 'Rotfuchs nachts im Schnee an der Oberen Firstalm, im Lichtkegel einer Lampe')],
         foto='Aysel Özhan'),
    dict(datum='15.12.2026', tag='Di.',
         text='Sonne, aber Vorsicht: Am Hang Richtung Bodenschneid über der Unteren Firstalm haben sich Gleitschneerisse geöffnet, kleine Gleitschneelawinen sind schon abgegangen. Sie lösen sich von selbst, zu jeder Tageszeit. Unter dem Hang nicht stehen bleiben, Bodenschneid im Moment meiden. Aktuelle Lage: <a href="https://www.lawinenwarndienst.bayern.de" target="_blank" rel="noopener">Lawinenwarndienst Bayern</a>.',
         bilder=[('alm-notiz-2026-12-15', 1200, 1158, [400, 800], 'Gleitschneerisse und kleine Gleitschneelawinen am steilen Hang unter dem Waldrand Richtung Bodenschneid, 15. Dezember 2026')],
         foto='Fatih Özhan'),
    dict(datum='14.12.2026', tag='Mo.',
         text='Den ganzen Vormittag Schneefall, Alm tief verschneit.',
         bilder=[('alm-notiz-2026-12-14', 1200, 2132, [400, 800], 'Tief verschneite Hütte und große Tanne an der Oberen Firstalm bei Schneefall, 14. Dezember 2026')],
         foto='Fatih Özhan'),
    dict(datum='13.12.2026', tag='So.',
         text='Kurzes wolkenloses Fenster in der Nacht: viele Geminiden-Sternschnuppen, eine mit rot-gelbem Schweif. Orion über der Alm.',
         bilder=[('alm-notiz-2026-12-13-orion', 738, 1600, [400], 'Orion über dem verschneiten Hang an der Oberen Firstalm bei Nacht, links das Hüttendach'),
                 ('alm-notiz-2026-12-13-himmel', 738, 1600, [400], 'Sternenhimmel über der Oberen Firstalm in der Nacht vom 12. auf den 13.12.2026')],
         foto='Aysel Özhan'),
    dict(datum='12.12.2026', tag='Sa.',
         text='Letzte Nacht ca. 10 cm Neuschnee, in den letzten Tagen deutlich mehr. Terrasse und Bäume tief verschneit.',
         bilder=[('alm-notiz-2026-12-12', 1400, 1400, [400, 800], 'Verschneite Terrasse der Oberen Firstalm mit eingeschneiten Bierbänken und Tannen, Dezember 2026')],
         foto='Fatih Özhan'),
]


def _img(b, sizes, stil):
    name, w, h, klein, alt = b
    srcset = ', '.join([f'/images/{name}-{k}.webp {k}w' for k in klein] + [f'/images/{name}.webp {w}w'])
    return (f'<img src="/images/{name}.webp" srcset="{srcset}" sizes="{sizes}" alt="{alt}" loading="lazy" '
            f'width="{w}" height="{h}" style="{stil}">')


def kasten(anker_id='alm-notiz'):
    """Kasten für den Winter-Guide: neueste Notiz mit Fotos, bis zu drei ältere als Liste."""
    if not NOTIZEN:
        return ''
    n = NOTIZEN[0]
    bs = n['bilder']
    sp = len(bs)
    bilder = (f'<div style="display:grid;grid-template-columns:repeat({sp},1fr);gap:2px;grid-template-rows:340px;height:340px;overflow:hidden;">'
              + ''.join(_img(b, f'(max-width: 600px) {100 // sp}vw, {420 // sp}px', 'width:100%;height:100%;object-fit:cover;object-position:center 25%;display:block;') for b in bs)
              + '</div>')
    aelter = ''.join(f'<li style="margin:4px 0;"><strong>{a["tag"]} {a["datum"]}:</strong> {a["text"]}</li>' for a in NOTIZEN[1:4])
    return (f'<div id="{anker_id}" role="region" aria-label="Heute an der Alm" style="background:#fff;border:1px solid #cbd5e1;border-radius:14px;overflow:hidden;margin:0 0 18px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));">'
            f'{bilder}'
            f'<div style="padding:14px 16px;"><div style="font-size:.78rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#64748b;">An der Alm beobachtet</div>'
            f'<h2 style="margin:4px 0 6px;font-size:1.15rem;color:#14532d;">{n["tag"]}, {n["datum"]} – Obere Firstalm (1.375 m)</h2>'
            f'<p style="margin:0 0 8px;line-height:1.55;">{n["text"]}</p>'
            f'<p style="margin:0;font-size:.78rem;color:#64748b;">Foto: {n["foto"]} · Beobachtung vor Ort, keine Messung.</p>'
            + (f'<ul style="margin:10px 0 0;padding-left:18px;font-size:.88rem;color:#334155;">{aelter}</ul>' if aelter else '')
            + '</div></div>')


def kachel():
    """Kleine Kachel für die Startseite."""
    if not NOTIZEN:
        return ''
    n = NOTIZEN[0]
    return (f'<a href="/content/winter/index.html#alm-notiz" style="display:grid;grid-template-columns:120px 1fr;gap:0;background:#fff;border:1px solid #cbd5e1;border-radius:14px;overflow:hidden;text-decoration:none;color:#0f2942;">'
            f'<div style="height:100%;min-height:110px;">{_img(n["bilder"][0], "120px", "width:100%;height:100%;object-fit:cover;object-position:center 25%;display:block;")}</div>'
            f'<div style="padding:10px 14px;"><div style="font-size:.74rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#64748b;">An der Alm · {n["tag"]} {n["datum"]}</div>'
            f'<p style="margin:4px 0 0;font-size:.93rem;line-height:1.45;">{n["text"]}</p>'
            f'<p style="margin:4px 0 0;font-size:.76rem;color:#64748b;">Foto: {n["foto"]}</p></div></a>')
