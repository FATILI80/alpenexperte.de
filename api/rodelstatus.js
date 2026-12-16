// Bahnstatus der Rodelbahn Obere Firstalm, so wie ihn die Firstalm selbst auf mondscheinrodeln.de meldet
// ("Aktuelle Rodelbedingungen: <Datum> – RODELBAHN GEÖFFNET/GESCHLOSSEN"). Mit Einverständnis der Wirtsleute.
// Wird höchstens einmal am Tag gelesen: Cache bis zum nächsten Morgen 9:30 Uhr (Europe/Berlin).
const QUELLE = 'https://www.mondscheinrodeln.de/';

function entities(t) {
  const m = { auml: 'ä', ouml: 'ö', uuml: 'ü', Auml: 'Ä', Ouml: 'Ö', Uuml: 'Ü', szlig: 'ß', nbsp: ' ', amp: '&', ndash: '–' };
  return t.replace(/&([a-zA-Z]+);/g, (a, n) => m[n] || a).replace(/&#(\d+);/g, (a, n) => String.fromCharCode(+n)).replace(/&#x([0-9a-f]+);/gi, (a, n) => String.fromCharCode(parseInt(n, 16)));
}

function lesen(html) {
  const text = entities(html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/gi, ' ').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
  const i = text.search(/Aktuelle Rodelbedingungen/i);
  if (i < 0) return null;
  const s = text.slice(i, i + 600);
  const d = s.match(/(\d{1,2})\.(\d{1,2})\.(\d{2,4})/);
  const st = s.match(/RODELBAHN\s+(GE(?:Ö|OE)FFNET|GESCHLOSSEN|GESPERRT)/i);
  if (!d || !st) return null;
  let jahr = +d[3]; if (jahr < 100) jahr += 2000;
  const datum = `${jahr}-${String(+d[2]).padStart(2, '0')}-${String(+d[1]).padStart(2, '0')}`;
  return { datum, offen: /GE(Ö|OE)FFNET/i.test(st[1]), text: st[0].toUpperCase() };
}

function sekundenBisMorgen() {
  const jetzt = new Date();
  const ber = new Date(jetzt.toLocaleString('en-US', { timeZone: 'Europe/Berlin' }));
  const ziel = new Date(ber); ziel.setHours(9, 30, 0, 0);
  if (ber >= ziel) ziel.setDate(ziel.getDate() + 1);
  return Math.max(600, Math.round((ziel - ber) / 1000));
}

module.exports = async (req, res) => {
  let out = { quelle: QUELLE, status: null };
  try {
    const r = await fetch(QUELLE, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } });
    if (r.ok) out.status = lesen(await r.text());
  } catch (e) { /* Status bleibt null */ }
  out.gelesen = new Date().toISOString();
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', `public, s-maxage=${out.status ? sekundenBisMorgen() : 1800}, stale-while-revalidate=3600`);
  res.status(200).send(JSON.stringify(out));
};
module.exports.lesen = lesen;
