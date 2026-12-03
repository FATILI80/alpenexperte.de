#!/usr/bin/env python3
"""Vercel Web Analytics (ohne Cookies) in jede Seite einbinden – idempotent."""
import subprocess
SNIP = ('<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments);};</script>'
        '<script defer src="/_vercel/insights/script.js"></script>')
def main():
    n = 0
    for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split():
        if f.startswith('_'): continue
        s = open(f, encoding='utf-8').read()
        if '/_vercel/insights/script.js' in s or '</head>' not in s: continue
        s = s.replace('</head>', SNIP + '\n</head>', 1); open(f, 'w', encoding='utf-8').write(s); n += 1
    print('Analytics eingebunden:', n)
if __name__ == '__main__': main()
