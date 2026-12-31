# Türkische und englische Seiten

Eleventy baut aus `seiten/tr/*.md` und `seiten/en/*.md` fertiges HTML nach `content/tr/` und `content/en/`. Kopf, Menü, Fußzeile und Gestaltung stehen einmal in `_includes/seite.njk`.

Ändern: Markdown bearbeiten, dann `npm ci && npm run build` in diesem Ordner, danach Quelle **und** HTML committen. Der Linkcheck auf GitHub meldet, wenn beides nicht zusammenpasst.

- `thema` verbindet die Sprachfassungen einer Seite, `deutsch` nennt das Original.
- `content/en/index.html` ist älter und wird weiter von Hand gepflegt.
- Ändert sich eine Zahl auf der deutschen Seite (Preise, Bus, Öffnungszeiten), hier mitändern.
