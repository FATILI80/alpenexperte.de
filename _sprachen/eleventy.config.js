// Schreibt nach ../content/tr und ../content/en. Die übrige Website bleibt unberührt, Vercel baut nichts: Das fertige HTML liegt im Repo.
module.exports = function (c) {
  c.setUseGitIgnore(false);
  c.ignores.add('node_modules/**'); c.ignores.add('README.md');
  // Partnerseite in der anderen Sprache: gleicher Schlüssel "thema"
  c.addFilter('fassungen', (alle, thema) => Object.fromEntries(alle.filter((p) => p.data.thema === thema).map((p) => [p.data.sprache, p.data.adresse])));
  c.addFilter('menue', (alle, sprache) => alle.filter((p) => p.data.sprache === sprache).sort((a, b) => a.data.rang - b.data.rang));
  c.addFilter('json', (x) => JSON.stringify(x).replace(/</g, '\\u003c'));
  return { dir: { input: 'seiten', output: '..', includes: '../_includes' }, markdownTemplateEngine: 'njk', templateFormats: ['md'] };
};
