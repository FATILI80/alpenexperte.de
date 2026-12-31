// Festtexte je Sprache und die feste Adresse content/<sprache>/<datei>.html
const T = {
  tr: { sprung: 'İçeriğe geç', start: 'Ana sayfa', menue: 'Menüyü aç/kapat', nav: 'Ana menü', sprachen: 'Dil seçimi', original: 'Almanca asıl sayfa', stand: 'Güncelleme', mehr: 'Türkçe sayfalar', gilt: 'Güvenlik, çığ ve hava durumunda Almanca sayfa geçerlidir. Bilgiler değişebilir, garanti verilmez.', impressum: 'Künye', datenschutz: 'Gizlilik', bild: 'Obere Firstalm terası' },
  en: { sprung: 'Skip to content', start: 'Home', menue: 'Open/close menu', nav: 'Main menu', sprachen: 'Choose language', original: 'German original', stand: 'Last updated', mehr: 'Pages in English', gilt: 'For safety, avalanche and weather information the German page applies. Details can change; no guarantee.', impressum: 'Imprint', datenschutz: 'Privacy', bild: 'Terrace of the Obere Firstalm' }
};
const pfad = (d) => `/content/${d.sprache}/${d.page.fileSlug === d.sprache || !d.page.fileSlug ? 'index' : d.page.fileSlug}.html`; // index.md trägt den Ordnernamen
module.exports = {
  eleventyComputed: {
    t: (d) => T[d.sprache],
    permalink: (d) => pfad(d),
    adresse: (d) => 'https://alpenexperte.de' + pfad(d)
  }
};
