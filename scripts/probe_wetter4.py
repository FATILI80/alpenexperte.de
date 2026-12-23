"""Vierter Quellentest: Archiv der C-LAEF-Läufe (für einen Rückblick gegen unsere Messungen), Stationsliste MOSMIX, Niederschlag 04617 seit 12.12."""
import json, os, re, sys, urllib.request, urllib.parse, math
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'alpenexperte.de Quellentest (https://alpenexperte.de)'}
def get(url, binary=False, hdr=None):
    with urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(hdr or {})}), timeout=120) as r:
        b = r.read(); return (b if binary else b.decode('utf-8', 'replace')), dict(r.headers), r.status
def save(n, x): open(os.path.join(OUT, n), 'w', encoding='utf-8').write(x if isinstance(x, str) else json.dumps(x, indent=1, ensure_ascii=False))
erg = {}
def versuch(name, fn):
    try: erg[name] = fn(); print('OK', name)
    except Exception as e: erg[name] = 'FEHLER: ' + repr(e)[:500]; print('FEHLER', name, e)
B = 'https://public.hub.geosphere.at/datahub/resources/nwp-v2-1h-1km/filelisting'
def listing():
    for u in (B, B + '/', B + '/filelisting.json', B + '.json'):
        try:
            t, h, s = get(u); fn = re.findall(r'([A-Za-z0-9_\-]+\.nc)', t)
            return {'url': u, 'status': s, 'typ': h.get('Content-Type'), 'anzahl': len(set(fn)), 'dateien': sorted(set(fn))[:4] + ['...'] + sorted(set(fn))[-4:], 'anfang': t[:600]}
        except Exception as e: erg.setdefault('listing_fehler', []).append(u + ' ' + repr(e)[:120])
    return None
versuch('listing', listing)
def chunks():
    import fsspec, h5py
    fn = [x for x in (erg.get('listing') or {}).get('dateien', []) if x.endswith('.nc')]
    out = {}
    for f in (fn[-1:] if fn else []):
        u = f'{B}/{f}'
        _, h, s = get(u, True, {'Range': 'bytes=0-99'}); out[f] = {'range': s, 'inhalt': h.get('Content-Range')}
        with fsspec.open(u, 'rb', block_size=2**20, cache_type='readahead').open() as fo:
            h5 = h5py.File(fo, 'r'); out[f]['vars'] = {k: [list(v.shape), list(v.chunks or []), str(v.dtype), v.compression] for k, v in h5.items() if hasattr(v, 'shape')}
    return out
versuch('chunks', chunks)
def mosmix_liste():
    t, _, _ = get('https://www.dwd.de/DE/leistungen/met_verfahren_mosmix/mosmix_stationskatalog.cfg?view=nasPublication&nn=16102')
    z = []
    for line in t.splitlines()[2:]:
        m = re.match(r'^(\S+)\s+(\S+)\s+(.+?)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+)\s*$', line)
        if not m: continue
        g = lambda x: (abs(int(float(x))) + (abs(float(x)) - abs(int(float(x)))) * 100 / 60) * (-1 if x.startswith('-') else 1)  # Katalog: Grad.Minuten
        la, lo = g(m.group(4)), g(m.group(5))
        if 46.0 <= la <= 48.2 and 10.6 <= lo <= 13.2: z.append([m.group(1), m.group(3).strip(), round(la, 3), round(lo, 3), int(m.group(6))])
    save('mosmix_region.json', z); return {'n': len(z), 'firstalm_nah': sorted(z, key=lambda r: math.hypot((r[2] - 47.67) * 111, (r[3] - 11.854) * 75))[:14]}
versuch('mosmix_liste', mosmix_liste)
def nied():
    d = json.loads(get('https://api.brightsky.dev/weather?dwd_station_id=04617&date=2026-12-12&last_date=2026-12-23T12:00')[0])
    w = [(x['timestamp'][:16], x.get('precipitation')) for x in d['weather']]; save('nied_04617.json', w)
    return {'n': len(w), 'summe': round(sum(v or 0 for _, v in w), 1), 'fehlend': sum(1 for _, v in w if v is None)}
versuch('nied_04617', nied)
def lfu():
    d = json.loads(get('https://alpenexperte.de/api/brecherspitz')[0]); save('api_brecherspitz.json', d)
    return {k: (len(v), v[0] if v else None, v[-1] if v else None) for k, v in d.items() if isinstance(v, list)}
versuch('lfu', lfu)
def firstalm():
    d = json.loads(get('https://alpenexperte.de/api/firstalm')[0]); save('api_firstalm.json', d); return json.dumps(d, ensure_ascii=False)[:1500]
versuch('firstalm', firstalm)
save('zusammenfassung4.json', erg)
