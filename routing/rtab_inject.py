#!/usr/bin/env python3
"""Tabellen mit 3+ Spalten werden auf dem Handy zu Karten (idempotent, ganze Website).

Die Kopfzeile wird ausgeblendet; jede Zelle bekommt ihre Spaltenüberschrift als kleines Etikett.
Übersprungen: Tabellen mit Klasse rtab (macht kern.TAB schon selbst), mit colspan/rowspan,
ohne Kopfzeile aus <th>, mit weniger als 3 Spalten und alles mit data-keine-karten.
Wird von seo_inject.main() aufgerufen und kann einzeln laufen.
"""
import html, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = '<!--RTAB2-->'
CSS = (MARK + '<style>@media (max-width:640px){table.rtab2 tr.rtab2-kopf,table.rtab2 thead{display:none}'
       'table.rtab2,table.rtab2 tbody,table.rtab2 tr,table.rtab2 td,table.rtab2 tbody th{display:block;width:100%!important;box-sizing:border-box}'
       'table.rtab2{table-layout:auto!important;min-width:0!important}'
       'table.rtab2 tr{background:#fff;border:1px solid #d1e7d6;border-left:5px solid #2e7d32;border-radius:10px;margin:0 0 10px;padding:6px 4px}'
       'table.rtab2 td,table.rtab2 tbody th{border:0!important;padding:3px 9px!important;text-align:left!important}'
       'table.rtab2 [data-l]:not(:first-child)::before{content:attr(data-l);display:block;font-size:.78rem;font-weight:700;color:#4b5563}'
       'table.rtab2 tr>:first-child{font-size:1rem;font-weight:700;color:#14532d}}</style>')
TAB_RE = re.compile(r'<table\b([^>]*)>(.*?)</table>', re.S | re.I)
TR_RE = re.compile(r'<tr\b([^>]*)>(.*?)</tr>', re.S | re.I)
CELL_RE = re.compile(r'<(t[hd])\b([^>]*)>(.*?)</\1>', re.S | re.I)


def text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def umbau(attrs, inner):
    if 'rtab' in attrs or 'data-keine-karten' in attrs or '<table' in inner.lower():
        return None
    rows = TR_RE.findall(inner)
    if len(rows) < 2:
        return None
    kopf_attr, kopf = rows[0]
    kz = CELL_RE.findall(kopf)
    if not kz or any(t.lower() != 'th' for t, _, _ in kz) or len(kz) < 3:
        return None
    if re.search(r'colspan|rowspan', inner, re.I):
        return None
    labels = [html.escape(text(c), quote=True) for _, _, c in kz]
    n = len(labels)

    def tr_neu(m):
        a, body = m.group(1), m.group(2)
        cells = CELL_RE.findall(body)
        if body is kopf or (cells and all(t.lower() == 'th' for t, _, _ in cells) and text(body) == text(kopf)):
            return f'<tr{a} class="rtab2-kopf">{body}</tr>' if 'rtab2-kopf' not in a else m.group(0)
        if len(cells) != n:
            return m.group(0)
        i = [0]

        def cell(cm):
            t, ca, c = cm.group(1), cm.group(2), cm.group(3)
            k = i[0]; i[0] += 1
            if 'data-l=' in ca or not labels[k]:
                return cm.group(0)
            return f'<{t} data-l="{labels[k]}"{ca}>{c}</{t}>'
        return f'<tr{a}>' + CELL_RE.sub(cell, body) + '</tr>'

    # Kopfzeile erkennen: erste <tr>
    erst = [True]

    def tr_sub(m):
        if erst[0]:
            erst[0] = False
            a = m.group(1)
            return m.group(0) if 'rtab2-kopf' in a else f'<tr{a} class="rtab2-kopf">{m.group(2)}</tr>'
        return tr_neu(m)
    neu_inner = TR_RE.sub(tr_sub, inner)
    if 'class="' in attrs:
        attrs = re.sub(r'class="([^"]*)"', lambda m: f'class="{m.group(1)} rtab2"', attrs, count=1)
    else:
        attrs = attrs + ' class="rtab2"'
    return f'<table{attrs}>{neu_inner}</table>'


def seite(s):
    neu = TAB_RE.sub(lambda m: umbau(m.group(1), m.group(2)) or m.group(0), s)
    if 'rtab2' in neu:
        if MARK in neu:
            neu = re.sub(re.escape(MARK) + r'<style>.*?</style>', lambda m: CSS, neu, count=1, flags=re.S)
        else:
            neu = neu.replace('</head>', CSS + '</head>', 1)
    return neu


def dateien():
    out = subprocess.run(['git', 'ls-files', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    neu = subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    return [f for f in sorted(set(out + neu)) if not f.startswith(('_', 'node_modules', 'templates/'))]


def main():
    n = 0
    for rel in dateien():
        p = os.path.join(ROOT, rel)
        s = open(p, encoding='utf-8').read()
        if '<table' not in s:
            continue
        t = seite(s)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
    return n


if __name__ == '__main__':
    print('rtab:', main())
