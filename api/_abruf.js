// Gemeinsamer Abruf für alle Schnittstellen: Zeitgrenze, zweiter Versuch, und Fehlschläge nur kurz speichern.
// Anlass (28.12.2026): Eine leere Antwort des Landesamts blieb bis zu 90 Minuten im Zwischenspeicher, obwohl die Quelle längst wieder lief.
const UA = { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' };
// lies(antwort) verarbeitet die Antwort; liefert es nichts Brauchbares (null, leere Liste) oder wirft es, folgt der nächste Versuch.
async function abruf(url, lies, { ms = 4000, versuche = 2 } = {}) {
  let fehler = null;
  for (let i = 0; i < versuche; i++) {
    try {
      const r = await fetch(url, { headers: UA, signal: AbortSignal.timeout(ms) });
      if (r.status === 404) return null; // gibt es (noch) nicht: kein zweiter Versuch
      if (!r.ok) throw new Error('Status ' + r.status);
      const w = await lies(r); if (w && !(Array.isArray(w) && !w.length)) return w;
      throw new Error('leere Antwort');
    } catch (e) { fehler = e; }
    if (i < versuche - 1) await new Promise((f) => setTimeout(f, 300));
  }
  throw fehler;
}
// gut: normale Speicherzeit; sonst nur eine Minute und ohne altes Ergebnis nachzuliefern
const speicher = (res, gut, frisch, nach) => res.setHeader('Cache-Control', gut ? `public, s-maxage=${frisch}, stale-while-revalidate=${nach}` : 'public, s-maxage=60');
module.exports = { abruf, speicher, UA };
