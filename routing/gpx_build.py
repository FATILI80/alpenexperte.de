#!/usr/bin/env python3
"""GeoJSON (BRouter) -> GPX und Download-Links unter jeder Mini-Karte.

Idempotent: vorhandene GPX-Links werden vorher entfernt.
Aufruf: python3 routing/gpx_build.py
"""
import json, re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent

QUELLEN = [
    # (GeoJSON-Ordner, Suffix, GPX-Ordner, Seite)
    (ROOT / "content/gravel/geojson", "_gravel", ROOT / "content/gravel/gpx", ROOT / "gravel.html"),
    (ROOT / "content/wandern/geojson", "_wandern", ROOT / "content/wandern/gpx", ROOT / "content/wandern/index.html"),
]


ZUSATZ = {"F22": ["F22R"]}


def gpx(name, coords, laenge_m, hm):
    pts = "\n".join(
        f'      <trkpt lat="{c[1]:.6f}" lon="{c[0]:.6f}">' + (f"<ele>{c[2]:.1f}</ele>" if len(c) > 2 else "") + "</trkpt>"
        for c in coords
    )
    desc = f"Berechnet mit BRouter. Länge {laenge_m/1000:.1f} km, Anstieg {hm} Hm. Keine eigene GPS-Aufzeichnung. Quelle: alpenexperte.de"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="alpenexperte.de (BRouter)" xmlns="http://www.topografix.com/GPX/1/1">
  <metadata>
    <name>{escape(name)}</name>
    <desc>{escape(desc)}</desc>
    <link href="https://alpenexperte.de/"><text>alpenexperte.de</text></link>
  </metadata>
  <trk>
    <name>{escape(name)}</name>
    <trkseg>
{pts}
    </trkseg>
  </trk>
</gpx>
"""


def baue():
    gesamt = 0
    for gdir, suffix, odir, seite in QUELLEN:
        odir.mkdir(parents=True, exist_ok=True)
        vorhanden = set()
        for f in sorted(gdir.glob(f"*{suffix}.geojson")):
            tid = f.name[: -len(suffix + ".geojson")]
            d = json.loads(f.read_text())
            feat = d["features"][0]
            coords = feat["geometry"]["coordinates"]
            p = feat.get("properties", {})
            laenge = int(p.get("track-length", 0) or 0)
            hm = p.get("filtered ascend", "?")
            (odir / f"{tid}.gpx").write_text(gpx(f"alpenexperte.de {tid}", coords, laenge, hm))
            vorhanden.add(tid)
        gesamt += len(vorhanden)

        html = seite.read_text()
        html = re.sub(r'<a class="gpx-dl"[^>]*>[^<]*</a>', "", html)
        rel = "/" + str(odir.relative_to(ROOT))

        def link(m):
            tid = m.group(2)
            if tid not in vorhanden:
                return m.group(0)
            return (m.group(0) + f'<a class="gpx-dl" href="{rel}/{tid}.gpx" download '
                    f'style="display:inline-block;margin-top:6px;font-size:0.82rem;font-weight:600;color:#4fc3f7;">'
                    f'⬇ GPX herunterladen ({tid}, BRouter)</a>'
                    + "".join(f' <a class="gpx-dl" href="{rel}/{x}.gpx" download style="display:inline-block;margin-top:6px;font-size:0.82rem;font-weight:600;color:#4fc3f7;">⬇ GPX Rückweg ({x})</a>' for x in ZUSATZ.get(tid, []) if x in vorhanden))

        html, n = re.subn(r'(<div class="mini-karte[^"]*" data-route="([^"]+)"[^>]*></div>)', link, html)
        seite.write_text(html)
        print(f"{seite.relative_to(ROOT)}: {len(vorhanden)} GPX, {html.count('class=\"gpx-dl\"')} Links ({n} Karten)")
    print("GPX gesamt:", gesamt)


if __name__ == "__main__":
    baue()

import seo_inject; seo_inject.main()

import affiliate_inject; affiliate_inject.main()
import webp_inject; webp_inject.main()
