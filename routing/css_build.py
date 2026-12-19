#!/usr/bin/env python3
"""css/style.src.css (lesbare Quelle, hier bearbeiten) -> css/style.css (verkleinert, wird ausgeliefert).
Entfernt nur Leerzeichen und Kommentare (rcssmin), die Regeln bleiben gleich. Wird von seo_inject.main() aufgerufen."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main():
    try:
        import rcssmin
    except ImportError:
        print('css_build: rcssmin fehlt (pip install rcssmin) – style.css nicht neu erzeugt'); return
    src = os.path.join(ROOT, 'css', 'style.src.css'); out = os.path.join(ROOT, 'css', 'style.css')
    neu = '/* Quelle: css/style.src.css – dort bearbeiten, diese Datei wird erzeugt */\n' + rcssmin.cssmin(open(src, encoding='utf-8').read()) + '\n'
    if not os.path.exists(out) or open(out, encoding='utf-8').read() != neu:
        open(out, 'w', encoding='utf-8').write(neu); print('css_build: style.css neu erzeugt')
if __name__ == '__main__':
    main()
