#!/usr/bin/env bash
# Packt nur die frei lizenzierten Daten für einen Upload bei Zenodo (DOI). Aufruf im Hauptordner: bash scripts/zenodo_paket.sh
# NICHT die automatische GitHub-Verbindung von Zenodo nutzen: Sie würde das ganze Repo mit Fotos und zwei Dateien ohne Lizenz dauerhaft veröffentlichen.
set -euo pipefail
ZIEL="${1:-/tmp/alpenexperte-daten}"; rm -f "$ZIEL.zip"; T=$(mktemp -d); mkdir -p "$T/daten"
cp -r data/reihen data/schule "$T/daten/"
find "$T" \( -name 'lawinenstufen-monate*' -o -name 'satelliten-nacht*' -o -name '*.zip' \) -delete
cp CITATION.cff "$T/"
echo "Lizenz: CC BY 4.0. Pflichtangaben der ursprünglichen Quellen: https://alpenexperte.de/rechtliches/datennutzung.html" > "$T/LIZENZ.txt"
if grep -rliE 'lawinenstufe|celestrak' "$T/daten"; then echo "Achtung: Diese Dateien nennen Lawinenstufen oder CelesTrak, vor dem Upload prüfen."; fi
python3 -c "import shutil,sys; shutil.make_archive(sys.argv[1],'zip',sys.argv[2])" "$ZIEL" "$T"; rm -r "$T"; echo "Fertig: $ZIEL.zip"
