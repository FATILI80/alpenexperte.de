// Lawinenlagebericht des Lawinenwarndienstes Bayern im EAWS-Format (static.avalanche.report), nur die Region der Oberen Firstalm.
// Quelle: Lawinenwarndienst Bayern (LfU). 30 Minuten Cache.
const REGION = process.env.LAWINEN_REGION || 'DE-BY-42';
const tag = (d) => d.toISOString().slice(0, 10);
async function hole(d) {
  for (const sp of ['_de', '']) {
    try {
      const r = await fetch(`https://static.avalanche.report/eaws_bulletins/${d}/${d}-DE-BY${sp}.json`, { headers: { 'User-Agent': 'alpenexperte.de (Kontakt: siehe Impressum)' } });
      if (r.ok) return { j: await r.json(), sprache: sp ? 'de' : 'en' };
    } catch (e) { /* weiter */ }
  }
  return null;
}
module.exports = async (req, res) => {
  const jetzt = new Date(), morgen = new Date(Date.now() + 864e5), out = { region: REGION, quelle: 'Lawinenwarndienst Bayern (LfU), lawinenwarndienst.bayern.de', berichte: [] };
  for (const d of [tag(jetzt), tag(morgen)]) {
    const x = await hole(d); if (!x) continue;
    for (const b of x.j.bulletins || []) {
      if (!(b.regions || []).some((r) => r.regionID === REGION)) continue;
      out.berichte.push({ datei: d, sprache: x.sprache, publicationTime: b.publicationTime, validTime: b.validTime, dangerRatings: b.dangerRatings, avalancheProblems: (b.avalancheProblems || []).map((p) => ({ problemType: p.problemType, aspects: p.aspects, elevation: p.elevation, validTimePeriod: p.validTimePeriod })), highlights: b.avalancheActivity && b.avalancheActivity.highlights, regions: b.regions.map((r) => r.regionID + ' ' + (r.name || '')) });
    }
  }
  res.setHeader('Cache-Control', 'public, s-maxage=1800, stale-while-revalidate=3600');
  res.status(200).json(out);
};
