#!/usr/bin/env bash
# Schreibt ein Interview auf dem eigenen Rechner ab (whisper.cpp), nichts wird hochgeladen.
# Einmal einrichten: git clone https://github.com/ggml-org/whisper.cpp && cd whisper.cpp && cmake -B build && cmake --build build -j && ./models/download-ggml-model.sh large-v3-turbo
# Dazu ffmpeg installieren. Aufruf: WHISPER=~/whisper.cpp bash scripts/interview.sh aufnahme.m4a
set -euo pipefail
W="${WHISPER:-$HOME/whisper.cpp}"; IN="${1:?Aufnahme angeben}"; AUS="${IN%.*}"
[ -x "$W/build/bin/whisper-cli" ] || { echo "whisper.cpp nicht gefunden in $W"; exit 1; }
TMP=$(mktemp -d); trap 'rm -r "$TMP"' EXIT
ffmpeg -loglevel error -y -i "$IN" -ar 16000 -ac 1 -c:a pcm_s16le "$TMP/ton.wav"
"$W/build/bin/whisper-cli" -m "$W/models/ggml-${MODELL:-large-v3-turbo}.bin" -l de -f "$TMP/ton.wav" -otxt -osrt -of "$AUS"
echo "Rohfassung: $AUS.txt (Text) und $AUS.srt (mit Zeiten). Dialekt, Namen und Zahlen immer gegen die Aufnahme prüfen."
