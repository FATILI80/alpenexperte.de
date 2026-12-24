#!/usr/bin/env python3
"""Jahreswerte der nächtlichen Helligkeit (NASA Black Marble, jährliches Komposit) für feste Orte.
Bis 2025 Suomi NPP (VNP46A4). Der Satellit liefert seit 2.11.2026 nichts mehr, ab 2026 deshalb NOAA-20 (VJ146A4), angeglichen mit dem
mittleren Verhältnis 2018 bis 2025 an Schliersee, Tegernsee, Miesbach, Holzkirchen und München (NOAA-20 / Suomi NPP = 0,933).
Braucht EARTHDATA_TOKEN (Umgebungsvariable). Kachel h19v04 deckt 10-20° Ost, 40-50° Nord ab.
Aufruf: python3 nachtlicht.py <ausgabe.json>"""
import json, os, sys, urllib.request, urllib.error, urllib.parse, datetime as dt, tempfile

TOKEN = os.environ.get('EARTHDATA_TOKEN', '').strip()
AUS = sys.argv[1] if len(sys.argv) > 1 else 'nachtlicht.json'
ORTE = [('firstalm', 'Obere Firstalm', 47.6701, 11.8540), ('spitzingsee', 'Spitzingsee (Ort)', 47.6650, 11.8870),
        ('schliersee', 'Schliersee (Ort)', 47.7360, 11.8600), ('tegernsee', 'Tegernsee (Ort)', 47.7120, 11.7580),
        ('miesbach', 'Miesbach', 47.7890, 11.8330), ('holzkirchen', 'Holzkirchen', 47.8850, 11.6990),
        ('muenchen', 'München (Marienplatz)', 48.1374, 11.5755)]
BASIS = 'https://ladsweb.modaps.eosdis.nasa.gov'
NEU_AB, VERHAELTNIS = 2026, 0.933
produkt = lambda jahr: 'VJ146A4' if jahr >= NEU_AB else 'VNP46A4'


import http.cookiejar
_JAR = http.cookiejar.CookieJar()


class _KeinRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_OPENER = urllib.request.build_opener(_KeinRedirect, urllib.request.HTTPCookieProcessor(_JAR))


def _oeffne(url):
    # Weiterleitungen selbst folgen und den Token bei jedem Schritt mitschicken (urllib lässt ihn sonst fallen)
    for _ in range(10):
        rq = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + TOKEN, 'User-Agent': 'alpenexperte-nachtlicht'})
        try:
            return _OPENER.open(rq, timeout=300)
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308) and e.headers.get('Location'):
                url = urllib.parse.urljoin(url, e.headers['Location'])
                print('  weiter zu', url.split('?')[0])
                continue
            print('  Fehler', e.code, 'bei', url.split('?')[0], (e.read()[:300] if e.fp else b'').decode('utf-8', 'replace'))
            raise
    raise RuntimeError('zu viele Weiterleitungen')


def hole(url, ziel=None):
    with _oeffne(url) as r:
        if ziel is None:
            return r.read()
        import time
        t0, n = time.time(), 0
        print('  lade', r.headers.get('Content-Length'), 'Bytes', flush=True)
        with open(ziel, 'wb') as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
                n += len(b)
                if n % (20 << 20) < (1 << 20):
                    print(f'  {n >> 20} MB nach {time.time() - t0:.0f} s', flush=True)


def datei(jahr):
    for coll in ('5200', '5000'):
        try:
            lst = json.loads(hole(f'{BASIS}/archive/allData/{coll}/{produkt(jahr)}/{jahr}/001.json'))
        except Exception as e:
            print(jahr, coll, 'Liste nicht abrufbar:', e)
            continue
        eintr = lst.get('content', lst) if isinstance(lst, dict) else lst
        for e in eintr:
            n = e.get('name', '')
            if '.h19v04.' in n and n.endswith('.h5'):
                return coll, f'{BASIS}/archive/allData/{coll}/{produkt(jahr)}/{jahr}/001/{n}'
    return None, None


def werte(pfad):
    import h5py, numpy as np
    with h5py.File(pfad, 'r') as h:
        kand = []
        h.visititems(lambda n, o: kand.append(n) if hasattr(o, 'shape') and n.endswith('AllAngle_Composite_Snow_Free') else None)
        ds = h[kand[0]]
        a = ds[()].astype('float64')
        fill = ds.attrs.get('_FillValue', [65535])
        sk = float(ds.attrs.get('scale_factor', [0.1])[0]) if 'scale_factor' in ds.attrs else 0.1
        a[a == float(np.ravel(fill)[0])] = np.nan
        a *= sk
    n = a.shape[0]
    res = {}
    for k, _, lat, lon in ORTE:
        r = int((50 - lat) * n / 10)
        c = int((lon - 10) * n / 10)
        blk = a[r - 1:r + 2, c - 1:c + 2]
        res[k] = None if np.all(np.isnan(blk)) else round(float(np.nanmean(blk)), 2)
    return res, kand[0], sk


def main():
    if not TOKEN:
        sys.exit('EARTHDATA_TOKEN fehlt')
    try:
        alt = json.load(open(AUS, encoding='utf-8'))
    except Exception:
        alt = {}
    jahre = alt.get('jahre', {})
    letzt = dt.date.today().year - 1
    print('Jahre bis', letzt, flush=True)
    for j in range(2012, letzt + 1):
        if str(j) in jahre:
            continue
        coll, url = datei(j)
        if not url:
            print(j, 'keine Datei gefunden')
            continue
        with tempfile.NamedTemporaryFile(suffix='.h5') as t:
            hole(url, t.name)
            w, ds, sk = werte(t.name)
        if j >= NEU_AB:
            w = {k: None if v is None else round(v / VERHAELTNIS, 2) for k, v in w.items()}
        jahre[str(j)] = {'werte': w, 'satellit': 'NOAA-20, angeglichen' if j >= NEU_AB else 'Suomi NPP', 'datei': url.rsplit('/', 1)[1], 'collection': coll}
        print(j, w, flush=True)
        speichern(jahre)
    speichern(jahre)


def speichern(jahre):
    out = {'orte': [{'id': k, 'name': n, 'lat': la, 'lon': lo} for k, n, la, lo in ORTE],
           'einheit': 'nW/cm²/sr', 'quelle': 'NASA Black Marble VNP46A4, ab 2026 VJ146A4 angeglichen (jährlich, AllAngle_Composite_Snow_Free), Mittel aus 3×3 Bildpunkten (~1,4 km)',
           'jahre': dict(sorted(jahre.items())), 'stand': dt.date.today().isoformat()}
    json.dump(out, open(AUS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
