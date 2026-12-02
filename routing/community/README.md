# Eingereichte Touren („Von euch gefahren“)

1. GPX nach `content/gravel/community/gpx/<tour-id>.gpx` legen (id: klein, z. B. `lena-01`).
2. In `touren.json` eintragen:
   - Fahrer: `{"id": "lena", "name": "Lena", "ueber": "optional"}`
   - Tour: `{"id": "lena-01", "fahrer": "lena", "titel": "…", "datum": "2026-12-05", "start": "…", "text": "…", "zustimmung": true, "geprueft": true}`
   - Nur mit schriftlicher Zustimmung (E-Mail) und nach eigener Prüfung `true` setzen.
3. `python3 routing/community_build.py` → Seiten, RSS, Block auf gravel.html. Danach sitemap_build + linkcheck.
4. Like-Zähler: `api/like.js` braucht Upstash Redis (Vercel → Storage → Upstash, Region Frankfurt) mit KV_REST_API_URL/KV_REST_API_TOKEN. Ohne Datenbank bleibt der Button unsichtbar.
