#!/usr/bin/env python3
"""Baut die drei MTB-Kompendium-Artikel neu (Header, lesbares Layout, Quellen).

Inhalte: belegte Aussagen mit Quelle, eigene Rechnungen als "Rechenbeispiel" markiert.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
kl = (ROOT / "content/klettern/index.html").read_text(encoding="utf-8")
a = kl.find('<header class="site-header"'); e = kl.find("</header>", a) + 9
HEADER = kl[a:e].replace(" nav-link--active", "").replace(' aria-current="page"', "")

CSS = """<style id="kompendium-artikel">
.ka{max-width:860px;margin:32px auto;padding:0 18px;color:#1f2933}
.ka article{background:#fff;border:1px solid #e0d8cc;border-radius:16px;padding:34px}
.ka h1{color:#14532d;font-size:1.9rem;margin:.4em 0 .3em}
.ka h2{color:#14532d;font-size:1.3rem;margin:1.6em 0 .5em}
.ka p,.ka li{color:#1f2933;line-height:1.7;font-size:1rem}
.ka .lead{font-size:1.1rem;color:#334155}
.ka .badge{background:rgba(45,138,86,.12);color:#2d8a56;padding:4px 12px;border-radius:8px;font-weight:700;font-size:.8rem}
.ka .rechnung{background:#f0f9ff;border-left:4px solid #0288d1;padding:14px 16px;border-radius:6px;margin:18px 0}
.ka .merke{background:#f0fdf4;border-left:4px solid #2d8a56;padding:14px 16px;border-radius:6px;margin:18px 0}
.ka .firstalm{background:#fff7ed;border-left:4px solid #ef6c00;padding:14px 16px;border-radius:6px;margin:18px 0}
.ka table{border-collapse:collapse;width:100%;margin:14px 0;font-size:.95rem}
.ka th,.ka td{border:1px solid #d5dde5;padding:7px 9px;text-align:left;color:#1f2933}
.ka th{background:#f4f6f8}
.ka .quellen li{font-size:.9rem}
.ka .quellen a{color:#0369a1}
.ka .anzeige{margin-top:34px;background:#f8f9fa;padding:22px;border-radius:14px;border:1px solid #ced4da}
</style>"""


def seite(slug, nr, titel, lead, body, quellen, ad_titel, ad_text, ad_url):
    ql = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in quellen)
    html = f"""<!DOCTYPE html><html lang="de"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{nr}. {titel} | MTB-Kompendium | alpenexperte.de</title>
<meta name="description" content="{lead}">
<link rel="canonical" href="https://www.alpenexperte.de/content/mtb/{slug}.html">
<link rel="stylesheet" href="/css/style.css?v=20261130a">
{CSS}
</head><body>
{HEADER}
<main class="ka" id="main"><article>
<span class="badge">🔬 MTB-Kompendium · Teil {nr} von 3</span>
<h1>{titel}</h1>
<p class="lead">{lead}</p>
{body}
<h2>Quellen</h2>
<ul class="quellen">{ql}</ul>
<p style="font-size:.85rem;color:#64748b;">Rechenbeispiele sind eigene Rechnungen mit den genannten Annahmen und keine Messwerte. Stand der Quellen: November 2026.</p>
<div class="anzeige"><span style="background:#6c757d;color:#fff;padding:3px 8px;border-radius:4px;font-size:.75rem;font-weight:700;">Anzeige / Affiliate</span>
<h3 style="margin:12px 0 6px;color:#1f2933;">🛒 {ad_titel}</h3><p>{ad_text}</p>
<a href="{ad_url}" target="_blank" rel="sponsored noopener nofollow" style="background:#ff9900;color:#111;font-weight:700;padding:8px 18px;border-radius:6px;text-decoration:none;display:inline-block;">Bei Amazon ansehen &rarr;</a></div>
<p style="margin-top:28px;text-align:center;"><a href="/content/mtb/index.html" style="font-weight:700;color:#14532d;">← Zurück zur MTB-Übersicht</a></p>
</article></main>
<footer class="site-footer" role="contentinfo"><div class="container" style="text-align:center;padding:var(--space-lg);"><p>&copy; 2025-2026 alpenexperte.de. Alle Rechte vorbehalten.</p></div></footer>
<script src="/js/main.js?v=20261130a" defer></script><script src="/js/lang.js?v=20261130a" defer></script>
</body></html>
"""
    (ROOT / f"content/mtb/{slug}.html").write_text(html, encoding="utf-8")


AMZ = "https://www.amazon.de/s?k={}&linkCode=ll2&tag=bb8ozi-21&ref_=as_li_ss_tl"

seite("flow-zustand", 1, "Flow auf dem Trail: Was die Forschung weiß – und was nicht",
"Wenn der Trail „von selbst“ läuft: woher der Begriff Flow kommt, was die Hypofrontalitäts-Hypothese behauptet und warum sie eine Hypothese bleibt.",
"""
<h2>Das Gefühl, das jeder kennt</h2>
<p>Jeder, der öfter bergab fährt, kennt diese Abfahrten: Die Linie ergibt sich, die Bremse kommt im richtigen Moment, und hinterher weiß man nicht mehr, wie lange es gedauert hat. In der Psychologie heißt dieser Zustand <em>Flow</em> – völliges Aufgehen in einer Tätigkeit, bei der Anforderung und Können zusammenpassen.</p>

<h2>Die bekannteste Erklärung: transiente Hypofrontalität</h2>
<p>Der Psychologe Arne Dietrich stellte 2003 die <strong>Transient-Hypofrontality-Hypothese</strong> vor: Bei intensiver Bewegung braucht das Gehirn so viel Rechenleistung für Motorik, Sinneseindrücke und Körpersteuerung, dass Bereiche, die dafür nicht gebraucht werden – etwa Teile des präfrontalen Kortex –, vorübergehend weniger aktiv sind. 2004 übertrug er die Idee auf Flow: Voraussetzung sei ein Zustand, in dem das analytische, sich selbst beobachtende Denken zeitweise zurückgefahren wird.</p>
<div class="merke"><strong>Wichtig:</strong> Das ist eine <em>Hypothese</em>. Sie wird seit 20 Jahren auf Sport, Kunst und Meditation angewendet, aber die Forschung sucht weiter nach anderen und ergänzenden Erklärungen. Aussagen wie „beim Flow schüttet das Gehirn Stoff X aus“ sind für Mountainbiken nicht belegt.</div>

<h2>Was man daraus für die Praxis mitnehmen kann</h2>
<ul>
<li><strong>Passende Schwierigkeit:</strong> Flow entsteht eher auf Trails, die dich fordern, aber nicht überfordern. Ein S2-Fahrer findet ihn selten auf S4 – und auf der Forststraße auch nicht.</li>
<li><strong>Bekannte Strecken:</strong> Wer die Linie nicht mehr bewusst suchen muss, hat Kapazität frei. Deshalb fühlt sich die dritte Abfahrt auf demselben Trail oft am besten an.</li>
<li><strong>Kein Zwang:</strong> Flow lässt sich nicht erzwingen. Gerade wenn man darauf wartet, beobachtet man sich selbst – genau das Gegenteil.</li>
</ul>
<div class="firstalm"><strong>Rund um die Firstalm:</strong> Die Touren auf der <a href="/content/mtb/index.html">MTB-Seite</a> sind nach Schwierigkeit sortiert. Für den „Flow-Bereich“ eine Kategorie unter dem eigenen Limit wählen.</div>
""",
[("Dietrich (2003): Functional neuroanatomy of altered states of consciousness – the transient hypofrontality hypothesis, Consciousness and Cognition 12", "https://bibliography.maps.org/resources/download/13063"),
 ("Dietrich (2004): Neurocognitive mechanisms underlying the experience of flow (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/15522630/"),
 ("Dietrich (2006): Transient hypofrontality as a mechanism for the psychological effects of exercise (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/17081621/"),
 ("BrainFacts.org (2024): Turning on Flow Means Turning Off Parts of the Brain", "https://brainfacts.org/thinking-sensing-and-behaving/thinking-and-awareness/2024/turning-on-flow-means-turning-off-parts-of-the-brain-031224")],
"Crankbrothers Stamp – Flatpedale", "Große Standfläche für sicheren Grip auf dem Trail.", AMZ.format("Crankbrothers+Stamp+Flatpedale"))

seite("g-kraefte", 2, "Kurven, Schräglage, G-Kräfte: Fahrphysik zum Nachrechnen",
"Warum der weite Bogen schneller ist als die enge Kurve, wie viel Schräglage welches Tempo braucht und wie lang der Bremsweg wirklich ist – alles mit Rechenbeispielen.",
"""
<h2>Die Formel hinter jeder Kurve</h2>
<p>Wer eine Kurve mit dem Radius <em>r</em> und dem Tempo <em>v</em> fährt, braucht eine Querbeschleunigung von <strong>a = v² / r</strong>. Diese Kraft muss der Reifen über die Haftung auf den Boden bringen. Damit Rad und Fahrer nicht kippen, legt man sich so weit in die Kurve, dass gilt: <strong>tan(Schräglage) = a / g</strong> (g = 9,81 m/s²).</p>
<div class="rechnung"><strong>Rechenbeispiel – Kurvenradius 10 m:</strong><br>
20 km/h (5,56 m/s): a = 5,56² / 10 ≈ 3,1 m/s² = <strong>0,31 g</strong> → Schräglage ≈ 17°<br>
30 km/h (8,33 m/s): a = 8,33² / 10 ≈ 6,9 m/s² = <strong>0,71 g</strong> → Schräglage ≈ 35°<br>
50 % mehr Tempo bedeutet also mehr als doppelt so viel Querkraft – weil das Tempo im Quadrat eingeht.</div>

<h2>Wo die Haftung endet</h2>
<p>Die maximale Querbeschleunigung ist ungefähr <strong>Haftbeiwert μ × g</strong>. Wie groß μ ist, hängt stark vom Untergrund ab – trockener Waldboden, nasse Wurzeln und loser Schotter unterscheiden sich gewaltig. Der Wert unten ist eine Annahme zum Rechnen, kein Messwert.</p>
<div class="rechnung"><strong>Rechenbeispiel – Grenztempo:</strong> angenommen μ = 0,6, Radius 10 m.<br>
v<sub>max</sub> = √(μ × g × r) = √(0,6 × 9,81 × 10) ≈ 7,7 m/s ≈ <strong>28 km/h</strong>.<br>
Bei μ = 0,3 (Annahme für nasse Wurzeln) sind es nur noch ≈ 5,4 m/s ≈ <strong>20 km/h</strong>.</div>

<h2>Linienwahl: Warum „außen – innen – außen“ funktioniert</h2>
<p>Die Querbeschleunigung sinkt mit dem Radius: Wer denselben Knick mit einem doppelt so großen Bogenradius fährt, braucht bei gleichem Tempo nur noch die halbe Querkraft. Genau das macht die klassische Linie: weit außen anfahren, am Scheitel innen, weit außen hinaus. So wird aus der engen Kurve ein größerer Bogen – mit mehr Reserve beim Grip.</p>

<h2>Bremsweg: die unterschätzte Zahl</h2>
<div class="rechnung"><strong>Rechenbeispiel:</strong> 25 km/h (6,94 m/s), Bremsverzögerung angenommen 0,5 g (4,9 m/s²), Reaktionszeit 1 s.<br>
Reaktionsweg: 6,94 m · Bremsweg: 6,94² / (2 × 4,9) ≈ 4,9 m · zusammen ≈ <strong>12 m</strong>.<br>
Bei 35 km/h sind es mit denselben Annahmen schon ≈ 19 m. Hinter einer uneinsehbaren Kurve kann auf diesem Abstand jemand stehen.</div>
<div class="firstalm"><strong>Im Mangfallgebirge:</strong> Viele Abfahrten sind Forststraßen mit Wanderern und Holzverkehr. Tempo auf Sichtweite ist hier keine Floskel, sondern Physik.</div>
""",
[("Eigene Rechnungen mit den Grundgleichungen der Kreisbewegung (a = v²/r) und der gleichmäßig verzögerten Bewegung (s = v²/2a); Annahmen jeweils angegeben", "/content/mtb/")],
"Fahrradhelm mit MIPS", "Für Trails, auf denen die Physik manchmal gewinnt.", AMZ.format("MTB+Helm+MIPS"))

seite("trail-erosion", 3, "Trail-Erosion: Schadet das Bike mehr als der Wanderschuh?",
"Was Studien zum Vergleich von Mountainbiken und Wandern tatsächlich gemessen haben – und welches Verhalten den Unterschied macht.",
"""
<h2>Die Ausgangsfrage</h2>
<p>Viele Probleme auf Wegen werden dem Mountainbike zugeschrieben. Die Forschung dazu ist überschaubar, aber es gibt Experimente, die beide Nutzungen unter gleichen Bedingungen verglichen haben.</p>

<h2>Was die Studien zeigen</h2>
<ul>
<li><strong>Thurston &amp; Reader (2001):</strong> In einem kanadischen Laubwald wurden Mountainbiken und Wandern experimentell auf Testbahnen angewendet. Beide schädigten Vegetation und Boden mit zunehmender Nutzung; ein klarer Unterschied zwischen den beiden Aktivitäten zeigte sich nicht. Die Schäden nahmen mit dem Abstand zur Bahnmitte stark ab, und ohne weitere Nutzung erholte sich die Fläche schnell.</li>
<li><strong>Pickering u. a. (2010):</strong> Eine Übersicht über Studien aus Australien und den USA kommt zu dem Schluss, dass viele Auswirkungen von Wandern, Reiten und Mountainbiken ähnlich sind, aber unterschiedlich stark ausfallen können. Typisch fürs Mountainbike sind Schäden durch <strong>Blockieren der Räder (Skidding)</strong> und durch <strong>illegal angelegte Trails, Sprünge und Bauten</strong>.</li>
<li><strong>Marion &amp; Wimpey:</strong> Zu den häufigsten Wegschäden zählen Vegetationsverlust, Bodenverdichtung, Erosion, Schlamm, schlechtere Wasserqualität und Störung von Wildtieren – unabhängig davon, wer den Weg nutzt. Entscheidend sind Lage und Bauweise des Weges.</li>
</ul>
<div class="merke"><strong>Kurz gesagt:</strong> Nicht das Rad an sich ist das Problem, sondern das Verhalten – blockierende Hinterräder, Abkürzungen neben dem Weg und selbst gebaute Linien.</div>

<h2>Was das für dich heißt</h2>
<ul>
<li>Bremsen, ohne das Hinterrad zu blockieren – Skidding reißt die Oberfläche auf und schafft Rinnen für das nächste Regenwasser.</li>
<li>Auf dem Weg bleiben, auch bei Pfützen. Wer außen herumfährt, macht den Weg breiter.</li>
<li>Nach starkem Regen weiche Trails meiden.</li>
<li>In Bayern gilt: Radfahren in der freien Natur nur auf dafür geeigneten Wegen (Art. 28 BayNatSchG).</li>
</ul>
""",
[("Thurston & Reader (2001): Impacts of experimentally applied mountain biking and hiking on vegetation and soil of a deciduous forest, Environmental Management 27(3)", "https://opact.sdu.edu.tr/vufind/SummonRecord/FETCH-LOGICAL-c412t-ea94132a6d0b8e5bb1102547ca299cedb9c77b2f2a5b6ca9dcfd52db4533ebe3"),
 ("Pickering u. a. (2010): Comparing hiking, mountain biking and horse riding impacts on vegetation and soils in Australia and the USA (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/19864052/"),
 ("Marion & Wimpey: Environmental Impacts of Mountain Biking – Science Review and Best Practices", "https://core.ac.uk/download/71343509.pdf"),
 ("IMBA Canada: Science Brief zu Thurston & Reader", "https://imbacanada.com/science-brief-hiking-biking-on-vegetation-disturbance/"),
 ("Bayerisches Naturschutzgesetz, Art. 28", "https://www.gesetze-bayern.de/Content/Document/BayNatSchG-28")],
"Scheibenbremsbeläge MTB", "Gut dosierbare Bremsen – weniger Blockieren, weniger Rinnen.", AMZ.format("MTB+Scheibenbremsbelaege"))
print("ok")

import seo_inject; seo_inject.main()
import webp_inject; webp_inject.main()
