#!/usr/bin/env python3
"""Offene Touren per BRouter berechnen (läuft in GitHub Actions).

Wegpunkte werden per Nominatim geocodiert; die Treffer stehen im Ergebnis
und MÜSSEN gegen den gemeinten Ort geprüft werden.
Ausgabe: routing/ergebnis_offen.json und content/gravel/geojson/<ID>_gravel.geojson
"""
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path
import route

HIER = Path(__file__).resolve().parent
GEO_OUT = HIER.parent / "content" / "gravel" / "geojson"
NOMINATIM = "https://nominatim.openstreetmap.org/search"
UA = "alpenexperte-routing/1.1 (github.com/FATILI80/alpenexperte.de)"
FIRST = "@start"

TOUREN = [
    ("GG-AT-01", "gravel", [FIRST, "Forsthaus Valepp", "Erzherzog-Johann-Klause", "Pinegg, Brandenberg", "Aschau, Brandenberg, Tirol", "Schwaz, Tirol", "Innsbruck Hauptbahnhof"]),
    ("GG-AT-02", "gravel", [FIRST, "Forsthaus Valepp", "Ackernalm, Thiersee", "Landl, Thiersee", "Vorderthiersee", "Alpengasthof Schneeberg, Thiersee", "Kala Alm, Thiersee"]),
    ("F21", "gravel", [FIRST, "Gmund am Tegernsee", "Bahnhof Bad Tölz"]),
    ("F22", "gravel", [FIRST, "Bad Aibling", "Bahnhof Rosenheim"]),
    ("F22R", "gravel", ["Bahnhof Rosenheim", "Bad Aibling", "Bahnhof Miesbach", "Bahnhof Schliersee", "Freudenreich-Alm, Schliersee|Freudenreich-Alm|Freudenreichsattel", FIRST]),
    ("F23", "gravel", [FIRST, "Landsberger Straße 80, Inning am Ammersee"]),
]


def geocode(qs):
    for q in qs.split("|"):
        try:
            return _geocode(q)
        except SystemExit:
            continue
    raise SystemExit(f"Kein Treffer: {qs}")


def _geocode(q):
    url = NOMINATIM + "?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1, "countrycodes": "de,at"})
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
        t = json.loads(r.read().decode())
    time.sleep(1.2)
    if not t:
        raise SystemExit(f"Kein Treffer: {q}")
    return {"lat": float(t[0]["lat"]), "lon": float(t[0]["lon"]), "treffer": t[0]["display_name"], "anfrage": q}


def brouter_multi(punkte, profil):
    lonlats = "|".join(f"{p['lon']},{p['lat']}" for p in punkte)
    q = urllib.parse.urlencode({"lonlats": lonlats, "profile": profil, "format": "geojson", "alternativeidx": 0})
    with urllib.request.urlopen(f"{route.BROUTER}?{q}", timeout=600) as r:
        return json.loads(r.read().decode())


def main():
    profile_ok = set(sys.argv[1:]) or {"gravel"}
    start = json.loads((HIER / "start.json").read_text(encoding="utf-8"))
    start = {"lat": start["lat"], "lon": start["lon"], "treffer": "Obere Firstalm (start.json)", "anfrage": FIRST}
    cache, erg = {}, []
    GEO_OUT.mkdir(parents=True, exist_ok=True)
    for tid, profil, wps in TOUREN:
        if profil not in profile_ok:
            profil = "trekking"
        punkte = []
        for w in wps:
            if w == FIRST:
                punkte.append(start)
            else:
                if w not in cache: cache[w] = geocode(w); print("   ", w, "->", cache[w]["treffer"][:90], flush=True)
                punkte.append(cache[w])
        print(f"Routing {tid} ({profil}) …", flush=True)
        geo = brouter_multi(punkte, profil)
        p = geo["features"][0]["properties"]
        km = round(float(p.get("track-length", 0)) / 1000, 1)
        hm = round(float(p.get("filtered ascend", 0)))
        (GEO_OUT / f"{tid}_gravel.geojson").write_text(json.dumps(geo), encoding="utf-8")
        erg.append({"id": tid, "profil": profil, "km": km, "hm": hm, "wegpunkte": punkte})
        print(f"  {tid}: {km} km, {hm} Hm", flush=True)
    (HIER / "ergebnis_offen.json").write_text(json.dumps(erg, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
