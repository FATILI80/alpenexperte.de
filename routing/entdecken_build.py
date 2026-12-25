#!/usr/bin/env python3
"""Baut entdecken.html: nur noch Quiz, Schwurbel-Alarm und häufige Fragen (Fatih, 25.12.2026). Die doppelten Themenkacheln, Klassiker-Routen,
DAV-Hütten, Wetter und Grundsätze sind entfallen: Sie stehen ausführlicher auf Startseite, Wander- und Hüttenseite, Freizeit und Über mich.
Das Quiz (Fragen und Skript) wird unverändert aus der bestehenden Seite übernommen."""
import sys
sys.path.insert(0, 'routing')
from kern import seite, H2
F = 'entdecken.html'
s = open(F, encoding='utf-8').read()
a = s.index('<section class="section" style="background:linear-gradient(135deg,#1f2a20'); z = s.index('</section>', s.index('</script>', a)) + 10
quiz = s[a:z].replace('padding:50px 20px;border-radius:18px;margin:30px auto;max-width:1100px;', 'padding:28px 16px;border-radius:18px;margin:14px 0 26px;')
if 'id="quiz"' not in quiz: quiz = quiz.replace('<section class="section"', '<section id="quiz" class="section"', 1)
X = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
K = 'background:#fff;border:1px solid #cbd5e1;border-radius:12px;padding:14px 16px;margin:10px 0;color:#1f2933;line-height:1.6;'
mythos = lambda m, f: f'<div style="{K}"><p style="margin:0 0 6px;font-weight:700;color:#9a3412;">❌ „{m}“</p><p style="margin:0;"><b>Fakt:</b> {f}</p></div>'
frage = lambda q, t: f'<details style="{K}"><summary style="font-weight:700;color:#14532d;cursor:pointer;">{q}</summary><p style="margin:8px 0 0;">{t}</p></details>'
body = (quiz
  + H2('schwurbel-title', '🔍 Schwurbel-Alarm', 'Was man rund um den Spitzingsee oft hört, und was davon stimmt.')
  + mythos('Der Spitzingsee wird amtlich als Badestelle geprüft', 'Nein. In der ' + X('https://www.lgl.bayern.de/gesundheit/hygiene/wasserhygiene/badeseen/eu_badestellen_bayern_links.htm', 'Liste der bayerischen EU-Badestellen')
           + ' stehen Schliersee, Tegernsee und Seehamer See, der Spitzingsee nicht (Stand: 25. Dezember 2026). Das heißt nicht, dass sein Wasser schlecht ist. Es gibt dort nur keine regelmäßigen amtlichen Badeproben. Mehr dazu unter <a href="/content/limnologie/index.html#baden">Seen &amp; Baden</a>.')
  + mythos('Aus einem Bergbach kann man immer trinken', 'Lieber nicht. Der ' + X('https://www.alpenverein.de/artikel/nicht-immer-trinkwasserqualitaet_3b0c66da-71b3-481c-9b9b-56b787fb3b3c', 'Deutsche Alpenverein')
           + ' rät von Quellen und Bächen ab, vor allem unterhalb von Weiden und Hütten. Klares Wasser kann trotzdem Keime enthalten. Füll deine Flasche zu Hause oder frag auf der Hütte.')
  + H2('faq-title', '❓ Häufige Fragen')
  + frage('Wie komme ich ohne Auto zum Spitzingsee?', 'Mit der RB 55 bis Fischhausen-Neuhaus und weiter mit dem Bus 362 zum Spitzingsattel oder Spitzingsee. Alles Weitere unter <a href="/anreise.html">Anreise</a>, die letzte Rückfahrt unter <a href="/content/heimweg/index.html">Heimweg</a>.')
  + frage('Wie lange dauert die Wanderung zum Rotwandhaus?', 'Etwa 2:30 Stunden ab der Alten Wurzhütte am Spitzingsee, mit rund 650 Höhenmetern. Öffnungszeiten und Quellen stehen beim <a href="/huetten.html#rotwandhaus">Rotwandhaus</a>.')
  + frage('Kann ich auf einer Hütte übernachten?', 'Ja, auf mehreren, aber nur mit Reservierung. Welche Häuser Betten haben und wann sie offen sind, steht bei den <a href="/huetten.html">Hütten &amp; Almen</a>. Weitere Unterkünfte findest du unter <a href="/content/uebernachten/index.html">Übernachten</a>.')
  + frage('Gelten die Wildschutzgebiete das ganze Jahr?', 'Im Rotwandgebiet gilt das Betretungsverbot vom 1. Dezember bis 14. Juli. Die Karte und die Regeln stehen unter <a href="/content/winter/wildschutzgebiete.html">Wildschutzgebiete</a>. Beachte immer die Schilder vor Ort.')
  + frage('Wo kann ich Auerhahn und Birkhuhn sehen?', 'Am besten suchst du sie nicht. Beide sind in Bayern vom Aussterben bedroht, und Störungen in der Balz und im Winter schaden ihnen. Bleib auf den Wegen und meide die Dämmerung. Mehr über die <a href="/content/fauna/index.html#raufusshuehner">Raufußhühner</a>.')
  + frage('Gibt es am Spitzingsee Murmeltiere?', 'Wir hören an der Oberen Firstalm morgens immer wieder Warnpfiffe, in der Fachliteratur haben wir für unser Gebiet aber keinen Beleg gefunden. Wenn du eines siehst: Abstand halten und nicht füttern. Mehr beim <a href="/content/fauna/index.html#murmeltier">Murmeltier</a>.')
)
seite(F, 'Quiz, Schwurbel-Alarm und häufige Fragen zum Spitzingsee', '🧩 Quiz, Schwurbel-Alarm & häufige Fragen',
      'Teste, wie gut du die Berge um den Spitzingsee kennst, und lies, welche Gerüchte nicht stimmen.', '',
      [('quiz', 'Quiz'), ('schwurbel-title', 'Schwurbel-Alarm'), ('faq-title', 'Häufige Fragen')], body,
      'Quiz mit 20 Fragen rund um den Spitzingsee, dazu verbreitete Irrtümer und kurze Antworten auf häufige Fragen von Gästen.',
      'Quiz & Fragen', 'Zurück zur <a href="/">Startseite</a> · <a href="/#themen">Alle Themen</a>')
import seo_inject; seo_inject.main()
