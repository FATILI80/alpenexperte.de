"""„Heute an der Alm“ – kurze Beobachtungen von Fatih (Obere Firstalm, 1.375 m). Neueste zuerst.
Felder: Datum (TT.MM.JJJJ), Wochentag, Text, Bild (ohne Endung, unter /images/), Alt-Text, Foto-Credit."""
NOTIZEN = [
    ('12.12.2026', 'Sa.', 'Letzte Nacht ca. 10 cm Neuschnee, in den letzten Tagen deutlich mehr. Terrasse und Bäume tief verschneit.',
     'alm-notiz-2026-12-12', 'Verschneite Terrasse der Oberen Firstalm mit eingeschneiten Bierbänken und Tannen, Dezember 2026', 'Fatih Özhan'),
]


def _bild(n, breite_css):
    return (f'<img src="/images/{n[3]}.webp" srcset="/images/{n[3]}-400.webp 400w, /images/{n[3]}-800.webp 800w, /images/{n[3]}.webp 1400w" '
            f'sizes="{breite_css}" alt="{n[4]}" loading="lazy" width="1400" height="1400" style="width:100%;height:100%;object-fit:cover;display:block;">')


def kasten(anker_id='alm-notiz'):
    """Großer Kasten für den Winter-Guide: neueste Notiz mit Foto, ältere als Liste."""
    if not NOTIZEN:
        return ''
    n = NOTIZEN[0]
    aelter = ''.join(f'<li style="margin:4px 0;"><strong>{a[1]} {a[0]}:</strong> {a[2]}</li>' for a in NOTIZEN[1:4])
    return (f'<div id="{anker_id}" role="region" aria-label="Heute an der Alm" style="background:#fff;border:1px solid #cbd5e1;border-radius:14px;overflow:hidden;margin:0 0 18px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));">'
            f'<div style="aspect-ratio:4/3;">{_bild(n, "(max-width: 600px) 100vw, 420px")}</div>'
            f'<div style="padding:14px 16px;"><div style="font-size:.78rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#64748b;">Heute an der Alm · beobachtet</div>'
            f'<h2 style="margin:4px 0 6px;font-size:1.15rem;color:#14532d;">{n[1]}, {n[0]} – Obere Firstalm (1.375 m)</h2>'
            f'<p style="margin:0 0 8px;line-height:1.55;">{n[2]}</p>'
            f'<p style="margin:0;font-size:.78rem;color:#64748b;">Foto: {n[5]} · Beobachtung vor Ort, keine Messung.</p>'
            + (f'<ul style="margin:10px 0 0;padding-left:18px;font-size:.88rem;color:#334155;">{aelter}</ul>' if aelter else '')
            + '</div></div>')


def kachel():
    """Kleine Kachel für die Startseite."""
    if not NOTIZEN:
        return ''
    n = NOTIZEN[0]
    return (f'<a href="/content/winter/index.html#alm-notiz" style="display:grid;grid-template-columns:120px 1fr;gap:0;background:#fff;border:1px solid #cbd5e1;border-radius:14px;overflow:hidden;text-decoration:none;color:#0f2942;">'
            f'<div style="height:100%;min-height:110px;">{_bild(n, "120px")}</div>'
            f'<div style="padding:10px 14px;"><div style="font-size:.74rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#64748b;">Heute an der Alm · {n[1]} {n[0]}</div>'
            f'<p style="margin:4px 0 0;font-size:.93rem;line-height:1.45;">{n[2]}</p>'
            f'<p style="margin:4px 0 0;font-size:.76rem;color:#64748b;">Foto: {n[5]}</p></div></a>')
