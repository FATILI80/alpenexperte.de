/* Sternatlas für die Obere Firstalm: Sternbild wählen, Lage und gemessene Werte lesen. Handy-Modus zeigt den Weg über den Lagesensor.
   Sterne/Linien: D3-Celestial (BSD-3, /js/vendor/celestial/LICENSE), Sonne/Mond/Planeten: astronomy-engine (MIT).
   Berge: Horizont der Oberen Firstalm aus dem Copernicus-Höhenmodell. Alles rechnet im Browser, Sensordaten bleiben auf dem Gerät.
   Entfernungen: Hipparcos (van Leeuwen 2007, VizieR I/311), Helligkeit und Farbe: Hipparcos-Hauptkatalog (I/239). Präzession ist eingerechnet. */
(function () {
  var box = document.getElementById('lern-box'); if (!box || typeof Astronomy === 'undefined') return;
  var A = Astronomy, LAT = 47.6701, LON = 11.8540, RAD = Math.PI / 180, O = new A.Observer(LAT, LON, 1375);
  var $ = function (i) { return document.getElementById(i); }, cv = $('lern-karte'), ctx = cv.getContext('2d');
  var BERG = [2.5,3.2,3.7,4.3,5.0,5.6,6.3,7.2,7.8,8.4,9.0,9.8,10.5,11.4,12.0,12.5,13.0,13.3,13.7,13.9,14.0,13.9,13.8,14.1,14.3,14.3,14.8,15.1,15.1,15.0,14.5,13.8,12.5,11.1,9.9,8.6,7.3,6.2,4.9,3.7,4.1,4.7,4.9,5.2,5.5,4.6,3.6,3.3,2.8,3.0,3.1,4.2,4.2,3.3,3.6,4.2,4.1,4.0,3.7,2.5,1.9,1.1,0.7,1.4,1.7,1.2,1.8,2.3,2.9,3.1,3.0,2.5,2.8,2.9,3.0,3.4,4.2,4.7,5.1,5.7,6.3,6.3,6.0,6.9,7.3,7.7,7.8,7.8,7.9,7.8,7.8,7.5,7.2,6.7,6.1,5.5,5.0,4.5,4.1,3.6,3.0,2.6,2.3,1.9,2.6,2.6,3.0,2.9,3.3,4.0,4.5,5.3,6.0,6.7,6.4,7.4,8.7,9.5,9.8,10.3,11.0,11.4,12.1,12.6,13.2,13.6,14.1,14.3,14.8,15.4,15.8,15.6,14.8,14.8,14.1,13.2,12.9,12.8,12.9,15.2,17.2,18.0,18.7,19.5,18.6,17.6,16.6,15.6,14.7,13.9,13.1,12.2,11.4,10.7,10.0,9.3,8.6,8.0,7.6,7.2,6.8,6.3,6.1,5.9,5.6,5.2,4.9,4.5,3.6,2.7,2.0,1.3,0.7,0.2,-0.2,-0.5,-0.7,0.3,1.1,1.8];
  var WAGEN = [[67301, 65378, 62956, 59774, 54061, 53910, 58001, 59774]];
  var F = [
    ['wagen', 'Großer Wagen', 'Teil des Großen Bären, kein eigenes Sternbild', { k: WAGEN }, 'Vier Sterne bilden den Kasten, drei die Deichsel. Von der Alm aus ist er in jeder klaren Nacht zu finden, er steht nur mal höher, mal tiefer.', 'Sieben fast gleich helle Sterne. Die Form ist größer, als man erwartet: Eine Faust am ausgestreckten Arm deckt etwa 10° ab, der Wagen ist rund 25° lang.'],
    ['baer', 'Großer Bär', 'Ursa Major, UMa', { l: 'UMa' }, 'Der Große Wagen (grün) ist der auffällige Teil: Rücken und Schwanz des Bären. Kopf und Beine bestehen aus schwächeren Sternen.', 'Vom Kasten des Wagens aus nach vorn und nach unten weitersuchen.'],
    ['polar', 'Polarstern', 'Alpha Ursae Minoris, im Kleinen Bären', { s: [11767], z: [[53910, 54061, 11767]] }, 'Er steht weniger als 1° neben dem Himmelsnordpol. Deshalb bleibt er fast am selben Platz, während sich alle anderen Sterne um ihn drehen. Seine Höhe entspricht ungefähr unserem Breitengrad.', 'Die beiden hinteren Kastensterne des Großen Wagens verbinden (Merak und Dubhe) und den Abstand fünfmal verlängern, siehe grüne Linie.'],
    ['kbaer', 'Kleiner Bär', 'Ursa Minor, UMi', { l: 'UMi' }, 'Er sieht aus wie ein kleiner Wagen. Der Polarstern sitzt am Ende der Deichsel. Mehrere Sterne sind so schwach, dass man sie nur bei dunklem Himmel sieht.', 'Vom Polarstern aus. Kochab und Pherkad am Kasten sind die nächsten hellen Sterne.'],
    ['kass', 'Kassiopeia', 'Cassiopeia, Cas', { l: 'Cas' }, 'Fünf Sterne bilden ein W oder M, je nach Uhrzeit und Jahreszeit. Sie liegt in der Milchstraße.', 'Vom Großen Wagen über den Polarstern hinweg, etwa gleich weit auf der anderen Seite.'],
    ['orion', 'Orion', 'Orion, Ori', { l: 'Ori' }, 'Das auffälligste Sternbild des Winters. Beteigeuze leuchtet rötlich, Rigel bläulich weiß. Unter dem Gürtel (grün) liegt der Orionnebel, eine Gaswolke, in der neue Sterne entstehen.', 'Drei gleich helle Sterne in einer geraden Reihe, das ist der Gürtel.'],
    ['hund', 'Großer Hund', 'Canis Major, CMa', { l: 'CMa' }, 'Hier steht Sirius, der hellste Stern am Nachthimmel. Er ist so hell, weil er uns mit rund 9 Lichtjahren sehr nahe ist.', 'Die Gürtelreihe des Orion nach links unten verlängern.'],
    ['stier', 'Stier', 'Taurus, Tau', { l: 'Tau' }, 'Aldebaran leuchtet orange. Er steht vor dem Sternhaufen der Hyaden, gehört aber nicht dazu: Er ist uns viel näher.', 'Die Gürtelreihe des Orion nach rechts oben verlängern.'],
    ['plej', 'Plejaden', 'Messier 45, Sternhaufen im Stier', { s: [17702, 17847, 17499, 17573, 17531, 17608, 17851] }, 'Ein Haufen junger Sterne, die gemeinsam entstanden sind. Mit bloßem Auge erkennt man meist sechs, im Fernglas Dutzende.', 'Vom Gürtel des Orion über Aldebaran hinaus weitergehen.'],
    ['zwil', 'Zwillinge', 'Gemini, Gem', { l: 'Gem' }, 'Kastor und Pollux stehen nur 4,5° auseinander. Pollux ist der hellere und leuchtet gelblicher.', 'Links oberhalb des Orion zwei helle Sterne nebeneinander.'],
    ['fuhr', 'Fuhrmann', 'Auriga, Aur', { l: 'Aur' }, 'Ein großes Vieleck. Capella ist in Wirklichkeit ein Mehrfachsystem: Zwei gelbe Riesensterne umkreisen einander.', 'Capella ist der hellste Stern in der Gegend, oberhalb des Stiers.'],
    ['loewe', 'Löwe', 'Leo, Leo', { l: 'Leo' }, 'Kopf und Mähne bilden ein spiegelverkehrtes Fragezeichen, Regulus ist der Punkt darunter.', 'Unterhalb des Kastens vom Großen Wagen suchen.'],
    ['boot', 'Bootes', 'Bootes, Boo', { l: 'Boo' }, 'Die Form erinnert an einen Papierdrachen. Arktur ist der hellste Stern des nördlichen Sternhimmels und leuchtet orange.', 'Den Bogen der Wagendeichsel weiterziehen, er führt zu Arktur.'],
    ['dreieck', 'Sommerdreieck', 'Leier, Schwan und Adler, kein eigenes Sternbild', { k: [[91262, 102098, 97649, 91262]] }, 'Drei helle Sterne aus drei Sternbildern. Deneb wirkt am schwächsten, ist aber mit Abstand am weitesten entfernt.', 'Im Sommer hoch im Süden die drei hellsten Sterne.'],
    ['schwan', 'Schwan', 'Cygnus, Cyg', { l: 'Cyg' }, 'Ein großes Kreuz, das längs in der Milchstraße liegt.', 'Deneb im Sommerdreieck ist der Schwanz, Albireo der Kopf.'],
    ['adler', 'Adler', 'Aquila, Aql', { l: 'Aql' }, 'Atair ist mit rund 17 Lichtjahren einer unserer nahen Nachbarn.', 'Atair ist die südliche Spitze des Sommerdreiecks.'],
    ['pega', 'Pegasus', 'Pegasus, Peg', { l: 'Peg' }, 'Das Pegasus-Viereck ist die große Form des Herbsthimmels. Der vierte Eckstern gehört heute zur Andromeda.', 'Vier ähnlich helle Sterne in einem großen, fast leeren Viereck.'],
    ['mond', 'Mond', 'Begleiter der Erde', { p: 'Moon' }, 'Er leuchtet im zurückgeworfenen Sonnenlicht. Bei hellem Mond sind schwache Sterne nicht zu sehen.', ''],
    ['venus', 'Venus', 'Planet', { p: 'Venus' }, 'Nach dem Mond das hellste Objekt am Nachthimmel. Sie steht nie weit von der Sonne.', 'Abends im Westen oder morgens im Osten.'],
    ['jupiter', 'Jupiter', 'Planet', { p: 'Jupiter' }, 'Der größte Planet. Im Fernglas sieht man bis zu vier seiner Monde als Punkte.', 'Ein heller Punkt, der ruhiger leuchtet als die Sterne.'],
    ['mars', 'Mars', 'Planet', { p: 'Mars' }, 'Seine Farbe kommt von Eisenoxid im Staub.', 'Ein rötlicher Punkt, der ruhiger leuchtet als die Sterne.'],
    ['saturn', 'Saturn', 'Planet', { p: 'Saturn' }, 'Die Ringe zeigt schon ein kleines Fernrohr, ein Fernglas nicht.', 'Ein gelblicher Punkt, der ruhiger leuchtet als die Sterne.']
  ].map(function (f) { return { id: f[0], n: f[1], u: f[2], q: f[3], satz: f[4], weg: f[5] }; });
  var HS = {"wagen":[[62956,"Alioth","1.76","-0.022",39.51,0.2],[54061,"Dubhe","1.81","1.061",26.54,0.48],[67301,"Alkaid","1.85","-0.099",31.38,0.24],[65378,"Mizar","2.23","0.057",38.01,1.71],[53910,"Merak","2.34","0.033",40.9,0.16],[58001,"Phekda","2.41","0.044",39.21,0.4],[59774,"Megrez","3.32","0.077",40.51,0.15]],"polar":[[11767,"Polarstern","1.97","0.636",7.54,0.11]],"kbaer":[[11767,"Polarstern","1.97","0.636",7.54,0.11],[72607,"Kochab","2.07","1.465",24.91,0.12],[75097,"Pherkad","3.00","0.058",6.7,0.11]],"kass":[[4427,"Gamma Cassiopeiae","2.15","-0.046",5.94,0.12],[3179,"Schedar","2.24","1.170",14.29,0.15],[746,"Caph","2.28","0.380",59.58,0.38],[6686,"Ruchbah","2.66","0.160",32.81,0.14],[8886,"Segin","3.35","-0.150",7.92,0.43]],"orion":[[24436,"Rigel","0.18","-0.030",3.78,0.34],[27989,"Beteigeuze","0.45","1.500",6.55,0.83],[25336,"Bellatrix","1.64","-0.224",12.92,0.52],[26311,"Alnilam","1.69","-0.184",1.65,0.45],[26727,"Alnitak","1.74","-0.199",4.43,0.64],[27366,"Saiph","2.07","-0.168",5.04,0.22],[25930,"Mintaka","2.25","-0.175",4.71,0.58]],"hund":[[32349,"Sirius","-1.44","0.009",379.21,1.58],[33579,"Adhara","1.50","-0.211",8.05,0.14],[34444,"Wezen","1.83","0.671",2.03,0.38],[30324,"Mirzam","1.98","-0.240",6.62,0.22]],"stier":[[21421,"Aldebaran","0.87","1.538",48.94,0.77],[25428,"Elnath","1.65","-0.130",24.36,0.34]],"plej":[[17702,"Alkyone","2.85","-0.086",8.09,0.42],[17847,"Atlas","3.62","-0.070",8.53,0.39],[17499,"Elektra","3.72","-0.105",8.06,0.25],[17573,"Maia","3.87","-0.063",8.51,0.28],[17608,"Merope","4.14","-0.051",8.58,0.37],[17531,"Taygeta","4.30","-0.110",7.97,0.33],[17851,"Pleione","5.05","-0.082",8.54,0.31]],"zwil":[[37826,"Pollux","1.16","0.991",96.54,0.27],[36850,"Kastor","1.58","0.034",64.12,3.75],[31681,"Alhena","1.93","0.001",29.84,2.23]],"fuhr":[[24608,"Capella","0.08","0.795",76.2,0.46],[28360,"Menkalinan","1.90","0.077",40.21,0.23]],"loewe":[[49669,"Regulus","1.36","-0.087",41.13,0.35],[50583,"Algieba","2.01","1.128",25.07,0.52],[57632,"Denebola","2.14","0.090",90.91,0.52]],"boot":[[69673,"Arktur","-0.05","1.239",88.83,0.54],[72105,"Izar","2.35","0.966",16.1,0.66]],"dreieck":[[91262,"Wega","0.03","-0.001",130.23,0.36],[97649,"Atair","0.76","0.221",194.95,0.57],[102098,"Deneb","1.25","0.092",2.31,0.32]],"schwan":[[102098,"Deneb","1.25","0.092",2.31,0.32],[100453,"Sadr","2.23","0.673",1.78,0.27],[95947,"Albireo","3.05","1.088",7.51,0.33]],"adler":[[97649,"Atair","0.76","0.221",194.95,0.57],[97278,"Tarazed","2.72","1.507",8.26,0.17]],"pega":[[107315,"Enif","2.38","1.520",4.73,0.17],[113881,"Scheat","2.44","1.655",16.64,0.15],[113963,"Markab","2.49","-0.002",24.46,0.19],[1067,"Algenib","2.83","-0.190",8.33,0.53]],"baer":[[62956,"Alioth","1.76","-0.022",39.51,0.2],[54061,"Dubhe","1.81","1.061",26.54,0.48],[67301,"Alkaid","1.85","-0.099",31.38,0.24],[65378,"Mizar","2.23","0.057",38.01,1.71]]};
  var P = [['Mercury', '#d8c9a8'], ['Venus', '#fff6c8'], ['Mars', '#ff8a5c'], ['Jupiter', '#ffe0a0'], ['Saturn', '#e8d49a']];
  var sterne = null, hip = {}, linien = {}, W, H, R, az0 = 180, alt0 = 32, fov = 95, wahl = null, handy = false, schub = 0, zeit, lst, sonne, liste = [], ani = null;

  // Gipfel ab der Oberen Firstalm (Richtung in Grad) zum Eichen, aus der Rundumblick-Berechnung
  var GIPFEL = [['Brecherspitz', 62.1], ['Jägerkamp', 85], ['Hochmiesing', 102.2], ['Rotwand', 110.6], ['Hinteres Sonnwendjoch', 138.2], ['Stolzenberg', 156.7], ['Stümpfling', 171], ['Guffert', 199.7], ['Halserspitz', 211.9], ['Risserkogel', 225.6], ['Bodenschneid', 276.5], ['Wasserspitz', 308.5], ['Rainerkopf', 332]];
  var eichModus = false, offH = 0, offAnfang = 0, haltBis = 0;

  function altaz(ra, dec) {
    var h = (lst - ra) * RAD, d = dec * RAD, p = LAT * RAD, sa = Math.sin(d) * Math.sin(p) + Math.cos(d) * Math.cos(p) * Math.cos(h);
    return [Math.asin(Math.max(-1, Math.min(1, sa))) / RAD, ((Math.atan2(-Math.sin(h) * Math.cos(d), Math.sin(d) * Math.cos(p) - Math.cos(d) * Math.sin(p) * Math.cos(h)) / RAD) + 360) % 360];
  }
  function koerper(n, t) { var e = A.Equator(n, t, O, true, true), l = lst; lst = (A.SiderealTime(t) * 15 + LON) % 360; var r = altaz(e.ra * 15, e.dec); lst = l; return r; }
  function berg(az) { az = ((az % 360) + 360) % 360; var i = Math.floor(az / 2), f = az / 2 - i; return BERG[i] * (1 - f) + BERG[(i + 1) % 180] * f; }
  function wrap(d) { return ((d % 360) + 540) % 360 - 180; }
  function abstand(a, b) { return Math.acos(Math.max(-1, Math.min(1, Math.sin(a[0] * RAD) * Math.sin(b[0] * RAD) + Math.cos(a[0] * RAD) * Math.cos(b[0] * RAD) * Math.cos((a[1] - b[1]) * RAD)))) / RAD; }
  function proj(alt, az) {
    var a = alt * RAD, b = alt0 * RAD, d = (az - az0) * RAD, c = Math.sin(b) * Math.sin(a) + Math.cos(b) * Math.cos(a) * Math.cos(d); if (c < -0.6) return null;
    var k = 2 / (1 + c); return [W / 2 + R * k * Math.cos(a) * Math.sin(d), H / 2 - R * k * (Math.cos(b) * Math.sin(a) - Math.sin(b) * Math.cos(a) * Math.cos(d))];
  }
  function uhr(t) { return t.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' }); }
  var vorschau = false, basis, ALLG = [], INFO = {}, stern = null;
  function rechneZeit() {
    var t = window.lernZeit ? new Date(window.lernZeit) : new Date(); vorschau = false;
    if (!handy) { if (koerper('Sun', t)[0] > -8) { vorschau = true; for (var i = 0; i < 144 && koerper('Sun', t)[0] > -12; i++) t = new Date(t.getTime() + 600000); } basis = t; t = new Date(t.getTime() + schub * 60000); }
    zeit = t; lst = (A.SiderealTime(t) * 15 + LON) % 360; sonne = koerper('Sun', t)[0];
    liste = F.concat(ALLG).map(function (f) {
      var eq = [], ke = [], e = null;
      if (f.q.p) { e = A.Equator(f.q.p, t, O, true, true); eq = [[e.ra * 15, e.dec]]; }
      else { if (f.q.l) ke = linien[f.q.l]; if (f.q.k) ke = f.q.k.map(function (k) { return k.map(function (h) { return hip[h]; }); }); if (f.q.s) eq = f.q.s.map(function (h) { return hip[h]; }); ke.forEach(function (k) { eq = eq.concat(k); }); }
      var x = 0, y = 0, z = 0; eq.forEach(function (q) { var c = Math.cos(q[1] * RAD); x += c * Math.cos(q[0] * RAD); y += c * Math.sin(q[0] * RAD); z += Math.sin(q[1] * RAD); });
      var m = [(Math.atan2(y, x) / RAD + 360) % 360, Math.atan2(z, Math.sqrt(x * x + y * y)) / RAD], az = function (q) { return altaz(q[0], q[1]); }, pts = eq.map(az), mitte = az(m), weit = 0;
      pts.forEach(function (q) { weit = Math.max(weit, abstand(q, mitte)); }); var frei = pts.filter(function (q) { return q[0] > berg(q[1]); }).length / pts.length;
      return { f: f, eq: m, pts: pts, ketten: ke.map(function (k) { return k.map(az); }), mitte: mitte, weit: weit, frei: frei, da: frei > 0.75, zeiger: (f.q.z || []).map(function (k) { return k.map(function (h) { return az(hip[h]); }); }) };
    });
  }
  function hol(id) { return liste.filter(function (o) { return o.f.id === id; })[0]; }
  var RI = ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten'];
  function richtung(az) { return RI[Math.round(az / 45) % 8]; }
  function zug(k, zu) { var v = null; ctx.beginPath(); k.forEach(function (q) { var p = q[0] > -3 ? proj(q[0], q[1]) : null; if (p && v && Math.abs(p[0] - v[0]) < W * 2) ctx.lineTo(p[0], p[1]); else if (p) ctx.moveTo(p[0], p[1]); v = p; }); ctx.stroke(); }
  function schrift(t, x, y, farbe, fett, belegt, mittig) {
    var gr = Math.min(1.45, Math.max(1, parseFloat(getComputedStyle(document.documentElement).fontSize) / 16)); ctx.font = (fett ? '700 ' + Math.round(14 * gr) : '500 ' + Math.round(12.5 * gr)) + 'px system-ui,sans-serif'; var w = ctx.measureText(t).width; if (mittig) x -= w / 2; x = Math.max(5, Math.min(W - w - 5, x)); y = Math.max(16, Math.min(H - 6, y));
    if (belegt.some(function (b) { return x < b[0] + b[2] + 3 && x + w + 3 > b[0] && y - 13 < b[1] + 4 && y + 4 > b[1] - 13; })) return; belegt.push([x, y, w]);
    ctx.textAlign = 'left'; ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(7,12,32,.85)'; ctx.strokeText(t, x, y); ctx.fillStyle = farbe; ctx.fillText(t, x, y);
  }
  function groesse(m) { return Math.max(0.6, 0.31 * (6.2 - m) + 0.2); }
  function zeichne() {
    if (!sterne) return;
    var dpr = window.devicePixelRatio || 1; W = Math.max(260, Math.min(box.clientWidth || 360, 720)); H = Math.round(W * (W < 520 ? 1.05 : 0.68)); if (voll) { W = Math.max(200, cv.parentNode.clientWidth); H = Math.max(160, cv.parentNode.clientHeight); }
    if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.height = H + 'px'; }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); R = (W / 2) / (2 * Math.tan(fov / 4 * RAD)); ctx.fillStyle = '#0a1024'; ctx.fillRect(0, 0, W, H);
    var ziel = wahl ? hol(wahl) : null, belegt = [[W - 60, 20, 60], [W - 60, 45, 60], [W - 60, 70, 60], [W - 60, 95, 60], [W - 60, 118, 60]], i, k; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    // Gradnetz: Höhe alle 15 Grad, Richtung alle 30 Grad
    ctx.strokeStyle = 'rgba(120,145,200,.20)'; ctx.lineWidth = 0.8; for (i = 15; i < 90; i += 15) { k = []; for (var a = 0; a <= 360; a += 4) k.push([i, a]); zug(k); } for (i = 0; i < 360; i += 30) { k = []; for (a = 0; a <= 88; a += 4) k.push([a, i]); zug(k); }
    // Ekliptik
    k = []; for (i = 0; i <= 360; i += 4) { var ek = 23.437 * RAD, l = i * RAD; k.push(altaz(Math.atan2(Math.sin(l) * Math.cos(ek), Math.cos(l)) / RAD, Math.asin(Math.sin(l) * Math.sin(ek)) / RAD)); } ctx.setLineDash([2, 6]); ctx.strokeStyle = 'rgba(214,190,120,.45)'; ctx.lineWidth = 1.2; zug(k); ctx.setLineDash([]);
    ctx.strokeStyle = 'rgba(148,170,230,' + (ziel ? 0.22 : 0.45) + ')'; ctx.lineWidth = 1; liste.forEach(function (o) { if (o !== ziel && o.f.id !== 'dreieck' && o.f.id !== 'wagen') o.ketten.forEach(zug); });
    if (ziel) { ctx.strokeStyle = '#f5d77a'; ctx.lineWidth = 1.8; ziel.ketten.forEach(zug); ctx.strokeStyle = '#86efac'; ctx.lineWidth = 2; if (ziel.f.id === 'baer') hol('wagen').ketten.forEach(zug); if (ziel.f.id === 'orion') zug([25930, 26311, 26727].map(function (h) { return altaz(hip[h][0], hip[h][1]); })); if (ziel.zeiger.length) { ctx.lineWidth = 1.2; hol('wagen').ketten.forEach(zug); ctx.setLineDash([4, 6]); ziel.zeiger.forEach(zug); ctx.setLineDash([]); } }
    sterne.forEach(function (s) { var a = altaz(s[1], s[2]); if (a[0] < -1) return; var p = proj(a[0], a[1]); if (!p || p[0] < -5 || p[0] > W + 5 || p[1] < -5 || p[1] > H + 5) return; ctx.fillStyle = 'rgba(' + (s[4] < 0 ? '190,212,255' : s[4] < 0.3 ? '232,240,255' : s[4] < 0.8 ? '255,250,235' : s[4] < 1.4 ? '255,222,170' : '255,190,140') + ',' + Math.min(1, 0.55 + (5.4 - s[3]) * 0.13).toFixed(2) + ')'; ctx.beginPath(); ctx.arc(p[0], p[1], groesse(s[3]) * Math.min(1.8, Math.sqrt(Math.max(1, 75 / fov))), 0, 6.2832); ctx.fill(); });
    var KO = {}; [['Moon', 'Mond', '#f3f1e2', 8]].concat(P.map(function (q) { return [q[0], { Mercury: 'Merkur' }[q[0]] || q[0], q[1], 4]; })).forEach(function (q) { var a = koerper(q[0], zeit), p = proj(a[0], a[1]); if (a[0] < berg(a[1]) || !p || p[0] < 0 || p[0] > W || p[1] < 0 || p[1] > H) return; ctx.fillStyle = q[2]; ctx.beginPath(); ctx.arc(p[0], p[1], q[3], 0, 6.2832); ctx.fill(); KO[q[1]] = p; });
    if (ziel && !ziel.ketten.length) { var c = proj(ziel.mitte[0], ziel.mitte[1]); if (c) { ctx.strokeStyle = '#f5d77a'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(c[0], c[1], 16, 0, 6.2832); ctx.stroke(); } }
    var pts = []; for (var d = -110; d <= 110; d += 1) { var q = proj(berg(az0 + d), az0 + d); if (q) pts.push(q); }
    if (pts.length > 2 && alt0 < 75) {
      ctx.beginPath(); pts.forEach(function (q, i) { if (i) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]); }); for (d = 110; d >= -110; d -= 5) { q = proj(-35, az0 + d); if (q) ctx.lineTo(q[0], q[1]); } ctx.closePath(); ctx.fillStyle = handy ? 'rgba(4,8,18,.75)' : '#04070f'; ctx.fill();
      ctx.strokeStyle = 'rgba(148,175,220,.55)'; ctx.lineWidth = 1.2; ctx.beginPath(); pts.forEach(function (q, i) { if (i) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]); }); ctx.stroke();
    }
    if (eichModus) GIPFEL.forEach(function (g) { var p = proj(berg(g[1]), g[1]); if (!p || p[0] < 10 || p[0] > W - 10 || p[1] < 20 || p[1] > H - 4) return; ctx.strokeStyle = '#f5d77a'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(p[0], p[1] - 2); ctx.lineTo(p[0], p[1] - 16); ctx.stroke(); schrift(g[0], p[0], p[1] - 21, '#f5d77a', true, belegt, true); });
    RI.forEach(function (n, i) { var p = proj(0, i * 45); if (p && p[0] > 20 && p[0] < W - 20 && p[1] > 0) schrift(n + ' ' + i * 45 + '°', p[0], p[1] + 16, '#cbd5e1', false, belegt, true); });
    for (i = 30; i < 90; i += 30) { var g = proj(i, az0 - fov * 0.42 / Math.max(.4, Math.cos(i * RAD))); if (g && g[1] > 14 && g[1] < H) schrift(i + '°', 6, g[1], 'rgba(160,180,225,.8)', false, belegt); }
    if (ziel) { (HS[ziel.f.id] || []).forEach(function (s) { if (ziel.f.id === 'plej') return; var a = altaz(hip[s[0]][0], hip[s[0]][1]), p = proj(a[0], a[1]); if (p && a[0] > berg(a[1]) && p[0] > 0 && p[0] < W && p[1] > 0 && p[1] < H) schrift(s[1], p[0] + 8, p[1] - 5, '#f8fafc', false, belegt); }); if (!HS[ziel.f.id] || ziel.f.id === 'plej') { c = proj(ziel.mitte[0], ziel.mitte[1]); if (c) schrift(ziel.f.n, c[0], c[1] + 34, '#f5d77a', true, belegt, true); } }
    Object.keys(KO).forEach(function (n) { if (!ziel || ziel.f.n !== n) schrift(n, KO[n][0] + 11, KO[n][1] + 4, '#e2e8f0', false, belegt); });
    // Namen: je näher herangezoomt, desto mehr Sterne; ohne Eigennamen mit griechischem Buchstaben
    var gr = grenze(), sternnamen = function (von, bis) { for (var i = 0; i < sterne.length && sterne[i][3] <= bis; i++) { if (sterne[i][3] <= von) continue; var sn = INFO[sterne[i][0]]; if (!sn) continue; var nam = sn.n || (fov <= 62 ? sn.b : ''); if (!nam) continue; var a = altaz(sterne[i][1], sterne[i][2]); if (a[0] < berg(a[1])) continue; var sp = proj(a[0], a[1]); if (sp && sp[0] > 0 && sp[0] < W && sp[1] > 0 && sp[1] < H) schrift(nam, sp[0] + 7, sp[1] - 5, 'rgba(222,230,246,.92)', false, belegt); } }; var sp; sternnamen(-9, Math.min(gr, 1.6));
    if (stern) { a = altaz(hip[stern][0], hip[stern][1]); sp = proj(a[0], a[1]); if (sp) { ctx.strokeStyle = '#f5d77a'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(sp[0], sp[1], 12, 0, 6.2832); ctx.stroke(); } }
    liste.forEach(function (o) { if (o === ziel || o.frei < 0.6 || o.f.q.p || o.f.id === 'dreieck' || o.f.id === 'wagen' || o.f.id === 'polar') return; var p = proj(o.mitte[0], o.mitte[1]); if (p && p[0] > 20 && p[0] < W - 20 && p[1] > 14 && p[1] < H - 20 && o.mitte[0] > berg(o.mitte[1])) schrift(o.f.n, p[0], p[1], 'rgba(140,165,225,.95)', !o.f.allg, belegt, true); });
    sternnamen(1.6, gr);
    if (handy) wegweiser(ziel);
  }
  function grenze() { return fov > 85 ? 2.7 : fov > 58 ? 3.3 : fov > 40 ? 4.0 : 4.6; }
  function wegweiser(ziel) {
    var x = W / 2, y = H / 2; ctx.strokeStyle = 'rgba(255,255,255,.8)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.arc(x, y, 22, 0, 6.2832); ctx.moveTo(x - 32, y); ctx.lineTo(x - 14, y); ctx.moveTo(x + 14, y); ctx.lineTo(x + 32, y); ctx.moveTo(x, y - 32); ctx.lineTo(x, y - 14); ctx.moveTo(x, y + 14); ctx.lineTo(x, y + 32); ctx.stroke();
    if (Date.now() < haltBis) return;
    if (eichModus) { melde(sonne > -6 ? 'Auf einen Berg zielen und die Karte schieben, bis die Kante passt (gilt ab Oberer Firstalm).' : 'Auf Mond, hellen Stern oder Berg zielen und die Karte schieben, bis sie passt.'); return; }
    if (stern) { var si = INFO[stern]; melde((si.n || si.b + ' ' + si.c) + ': ' + komma(si.m, 1) + ' mag, ' + (si.p ? ferne(si.p, si.e) + ' Lichtjahre, ' : '') + farbe(si.f) + '.'); return; } var pos = richtung(az0) + ' ' + Math.round(az0) + '°, Höhe ' + Math.round(alt0) + '°. '; if (!ziel) {
      if (alt0 < -4) { melde('Handy höher halten, es zeigt unter den Horizont.'); return; }
      var nah = null; liste.forEach(function (o) { if (o.frei < 0.6 || o.f.id === 'dreieck') return; var e = abstand([alt0, az0], o.mitte); if (e < Math.max(7, o.weit * 0.8) && (!nah || e < nah.e)) nah = { e: e, n: o.f.n }; }); melde(pos + (nah ? 'Bildmitte: ' + nah.n + '.' : '')); return;
    } var d = abstand([alt0, az0], ziel.mitte); if (d < Math.max(6, ziel.weit * 0.5)) { melde(pos + ziel.f.n + ' liegt in der Bildmitte.'); return; }
    var dx = wrap(ziel.mitte[1] - az0) * Math.cos(Math.min(75, Math.max(alt0, ziel.mitte[0])) * RAD), dy = ziel.mitte[0] - alt0, w = Math.atan2(-dy, dx), r = Math.min(W, H) / 2 - 26;
    ctx.save(); ctx.translate(x + Math.cos(w) * r, y + Math.sin(w) * r); ctx.rotate(w); ctx.fillStyle = '#f5d77a'; ctx.beginPath(); ctx.moveTo(16, 0); ctx.lineTo(-10, -11); ctx.lineTo(-10, 11); ctx.closePath(); ctx.fill(); ctx.restore();
    var s = []; if (Math.abs(dx) > 4) s.push(Math.round(Math.abs(wrap(ziel.mitte[1] - az0))) + '° nach ' + (dx > 0 ? 'rechts' : 'links')); if (Math.abs(dy) > 4) s.push(Math.round(Math.abs(dy)) + '° ' + (dy > 0 ? 'höher' : 'tiefer')); melde(ziel.f.n + ': ' + s.join(', ') + '.');
  }
  var letzteMeldung = ''; function melde(t) { if (t !== letzteMeldung) { letzteMeldung = t; $('lern-stand').textContent = t; } }

  function fahr(az, alt, f) {
    if (handy) { zeichne(); return; } if (ani) cancelAnimationFrame(ani);
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) { az0 = az; alt0 = alt; fov = f; zeichne(); return; }
    var a = az0, b = alt0, c = fov, da = wrap(az - az0), t0 = null;
    ani = requestAnimationFrame(function sch(t) { if (t0 === null) t0 = t; var x = Math.min(1, (t - t0) / 700), e = x * x * (3 - 2 * x); az0 = (a + da * e + 360) % 360; alt0 = b + (alt - b) * e; fov = c + (f - c) * e; zeichne(); if (x < 1) ani = requestAnimationFrame(sch); else ani = null; });
  }
  function zeig(o) {
    var z = o.mitte, w = o.weit; if (o.f.id === 'polar') { var g = hol('wagen').mitte; z = [(z[0] + g[0]) / 2, z[1] + wrap(g[1] - z[1]) / 2]; w = 26; }
    fahr(z[1], Math.max(27, Math.min(72, z[0] - 3)), Math.max(o.f.id === 'plej' ? 40 : 60, Math.min(105, w * 3.4)));
  }
  function zahl(x) { return x.toLocaleString('de-DE'); }
  function rundz(x) { if (x < 100) return Math.round(x); var s = Math.pow(10, Math.floor(Math.log(x) / Math.LN10) - 1); return Math.round(x / s) * s; }
  function ferne(p, e) { return e / p > 0.35 ? 'mehr als ' + zahl(rundz(3261.56 / (p + e))) : e / p < 0.05 ? zahl(rundz(3261.56 / p)) : zahl(rundz(3261.56 / (p + e))) + ' bis ' + zahl(rundz(3261.56 / (p - e))); }
  function farbe(b) { return b < 0 ? 'bläulich' : b < 0.3 ? 'weiß' : b < 0.8 ? 'gelblich weiß' : b < 1.4 ? 'gelb bis orange' : 'orange bis rötlich'; }
  function komma(x, n) { return x.toFixed(n).replace('.', ',').replace('-', '−'); }
  // nächster Durchgang durch die Nord-Süd-Linie und größte Höhe
  function hoechst(o) { var d = ((o.eq[0] - lst) % 360 + 360) % 360 / 15 / 1.0027379; if (d > 14) d -= 23.9345; var t = new Date(zeit.getTime() + d * 3600000); return { t: t, h: 90 - Math.abs(LAT - o.eq[1]), ri: o.eq[1] > LAT ? 'Norden' : 'Süden', tag: koerper('Sun', t)[0] > -6 }; }
  var TD = 'padding:7px 8px 7px 0;border-bottom:1px solid #dbe1ea;vertical-align:top;', KN = 'flex:0 0 auto;padding:9px 13px;border-radius:8px;cursor:pointer;font:600 .92rem system-ui,sans-serif;white-space:nowrap;border:1px solid #1e1b4b;';
  function zeile(a, b) { return '<tr><th scope="row" style="' + TD + 'text-align:left;font-weight:600;padding-right:14px;">' + a + '</th><td style="' + TD + '">' + b + '</td></tr>'; }
  function sternwerte() {
    var i = INFO[stern], a = altaz(hip[stern][0], hip[stern][1]), bild = liste.filter(function (o) { return o.f.q.l === i.c; })[0], k = $('lern-info');
    k.innerHTML = '<h4 style="margin:0;font-size:1.2rem;color:#1e1b4b;">' + (i.n || i.b + ' ' + i.c) + '</h4><p style="margin:0 0 8px;color:#4b5563;">Stern im Sternbild ' + (bild ? bild.f.n : i.c) + (i.b && i.n ? ', Bezeichnung ' + i.b + ' ' + i.c : '') + '</p><table style="border-collapse:collapse;width:100%;margin:0 0 10px;">' + zeile('Richtung', richtung(a[1]) + ' (' + Math.round(a[1]) % 360 + '°)') + zeile('Höhe', Math.round(a[0]) + '° über dem Horizont') + zeile('Helligkeit', komma(i.m, 1) + ' mag') + zeile('Entfernung', i.p ? ferne(i.p, i.e) + ' Lichtjahre' : 'nicht sicher gemessen') + zeile('Farbe', farbe(i.f)) + '</table>';
    if (bild) { var b = document.createElement('button'); b.type = 'button'; b.textContent = 'Sternbild ' + bild.f.n + ' zeigen'; b.style.cssText = KN + 'background:#fff;color:#1e1b4b;'; b.onclick = function () { waehle(bild.f.id, true); }; k.appendChild(b); }
  }
  function werte() {
    if (stern) { sternwerte(); return; }
    var o = wahl && hol(wahl), k = $('lern-info'); if (!o) { k.innerHTML = 'Wähle oben ein Sternbild oder tippe auf der Karte einen Stern an.'; return; }
    var h = '<h4 style="margin:0;font-size:1.2rem;color:#1e1b4b;">' + o.f.n + '</h4><p style="margin:0 0 8px;color:#4b5563;">' + o.f.u + '</p>' + (o.f.satz ? '<p style="margin:0 0 8px;">' + o.f.satz + '</p>' : '') + (o.f.weg ? '<p style="margin:0 0 10px;"><b>So findest du es:</b> ' + o.f.weg + '</p>' : '');
    var m = o.mitte, z = zeile('Richtung', richtung(m[1]) + ' (' + Math.round(m[1]) % 360 + '°)') + zeile('Höhe', m[0] > 0 ? Math.round(m[0]) + '° über dem Horizont' + (m[0] < berg(m[1]) ? ', hinter den Bergen' : '') : 'unter dem Horizont');
    if (o.f.id !== 'polar') { var x = hoechst(o); z += zeile('Höchster Stand', uhr(x.t) + ' Uhr, ' + Math.round(x.h) + '° im ' + x.ri + (x.tag ? ' (bei Tageslicht)' : '')); }
    if (o.f.q.p) { var il = A.Illumination(o.f.q.p, zeit), km = il.geo_dist * 149597870.7; z += zeile('Helligkeit', komma(il.mag, 1) + ' mag') + (o.f.q.p === 'Moon' ? zeile('Beleuchtet', Math.round(il.phase_fraction * 100) + ' %') + zeile('Entfernung', zahl(Math.round(km / 1000) * 1000) + ' km') : zeile('Entfernung', zahl(Math.round(km / 1e6)) + ' Millionen km, das Licht braucht ' + Math.round(km / 299792.458 / 60) + ' Minuten')); }
    h += '<table style="border-collapse:collapse;width:100%;margin:0 0 12px;">' + z + '</table>';
    if (HS[o.f.id]) h += '<div style="overflow-x:auto;"><table style="border-collapse:collapse;width:100%;"><thead><tr>' + ['Stern', 'Helligkeit (mag)', 'Entfernung (Lichtjahre)', 'Farbe'].map(function (t) { return '<th scope="col" style="' + TD + 'text-align:left;border-bottom:2px solid #1e1b4b;font-size:.86rem;">' + t + '</th>'; }).join('') + '</tr></thead><tbody>' + HS[o.f.id].map(function (s) { return '<tr><td style="' + TD + 'font-weight:600;">' + s[1] + '</td><td style="' + TD + '">' + komma(parseFloat(s[2]), 1) + '</td><td style="' + TD + '">' + (s[4] ? ferne(s[4], s[5]) : 'nicht sicher gemessen') + '</td><td style="' + TD + '">' + farbe(parseFloat(s[3])) + '</td></tr>'; }).join('') + '</tbody></table></div>';
    k.innerHTML = h;
  }
  function eichKnoepfe() {
    var o = wahl && hol(wahl); $('lern-eichen').textContent = eichModus ? 'Passt so' : 'Eichen'; $('lern-null').style.display = eichModus && (off !== offAnfang || offH) ? '' : 'none'; $('lern-stimmt').style.display = eichModus && o && o.da ? '' : 'none'; $('lern-handy').style.display = handy && eichModus ? 'none' : ''; if (o) $('lern-eich-name').textContent = o.f.n;
  }
  function waehle(id, fest) { stern = null; wahl = wahl === id && !fest ? null : id; knoepfe(); werte(); var o = wahl && hol(wahl); if (o) { $('lern-eich-name').textContent = o.f.n; zeig(o); } else fahr(az0, 32, 95); stand(); }
  function knoepfe() {
    var h = $('lern-knoepfe'), x = h.scrollLeft; h.innerHTML = '';
    if (handy) { var fr = document.createElement('button'); fr.type = 'button'; fr.textContent = 'Frei schauen'; fr.setAttribute('aria-pressed', !wahl && !stern); fr.style.cssText = KN + 'background:#fff;color:#1e1b4b;'; fr.onclick = function () { stern = null; if (wahl) waehle(wahl); else { knoepfe(); zeichne(); } h.scrollLeft = 0; }; h.appendChild(fr); }
    eichKnoepfe(); liste.forEach(function (o) { if ((!o.da || o.f.allg) && o.f.id !== wahl) return; var b = document.createElement('button'), an = o.f.id === wahl; b.type = 'button'; b.setAttribute('aria-pressed', an); b.textContent = o.f.n; b.style.cssText = KN + (an ? 'background:#1e1b4b;color:#fff;' : 'background:#fff;color:#1e1b4b;'); b.onclick = function () { waehle(o.f.id); }; h.appendChild(b); if (an) x = Math.max(0, b.offsetLeft - h.offsetLeft - 60); }); h.scrollLeft = x;
  }
  function stand() { $('lern-zeit-text').textContent = uhr(zeit) + ' Uhr'; if (handy) return; melde(vorschau && !schub ? 'Berechnet für heute ' + uhr(zeit) + ' Uhr, wenn es dunkel ist.' : schub ? 'Berechnet für ' + uhr(zeit) + ' Uhr' + (sonne > -6 ? ', dann ist es schon hell.' : '.') : 'Berechnet für jetzt, ' + uhr(zeit) + ' Uhr.'); }
  $('lern-zeit').addEventListener('input', function () { schub = +this.value; rechneZeit(); if (wahl) { var o = hol(wahl); az0 = o.mitte[1]; alt0 = Math.max(27, Math.min(72, o.mitte[0] - 3)); } knoepfe(); werte(); stand(); zeichne(); });

  // Vollbild im Handy-Modus: Die Karte füllt den Bildschirm, die Seite dahinter kann nicht wegrutschen
  var voll = false, platz = null, wach = null, css = document.createElement('style');
  css.textContent = '#lern-box.voll{position:fixed!important;inset:0;z-index:2147483000;margin:0!important;max-width:none!important;background:#0a1024;color:#fff!important;display:flex;flex-direction:column;padding:6px 8px calc(6px + env(safe-area-inset-bottom));box-sizing:border-box;overscroll-behavior:none;touch-action:none}' +
    '#lern-box.voll>*{flex:0 0 auto}#lern-box.voll>#lern-flaeche{flex:1 1 0;min-height:0;overflow:hidden;border-radius:10px}#lern-box.voll #lern-karte{touch-action:none!important}#lern-box.voll #lern-knoepfe{touch-action:pan-x}' +
    '#lern-box.voll>label,#lern-box.voll>#lern-zeit,#lern-box.voll>#lern-info,#lern-box.voll>details{display:none!important}#lern-box.voll #lern-stand{color:#fff!important;height:3.9em!important;overflow:hidden;line-height:1.3!important;margin:6px 2px 4px!important;font-size:min(1.05rem,19px)!important}' +
    '#lern-box.voll #lern-eich{padding:0!important;background:none!important}#lern-box.voll #lern-stimmt{width:100%;margin:6px 0 0!important}#lern-box.voll #lern-handy{margin:6px 0 0!important;border:1px solid #94a3b8!important}#lern-box.voll button{font-size:min(1rem,20px)!important;background:#1b2547!important;color:#fff!important;border:1px solid #64748b!important}#lern-box.voll button[aria-pressed=true]{background:#f5d77a!important;color:#0a1024!important}#lern-box.voll #lern-eich{margin-top:6px!important}';
  document.head.appendChild(css); cv.parentNode.id = 'lern-flaeche';
  function vollEin() {
    if (voll) return; voll = true; platz = document.createElement('div'); platz.style.height = box.offsetHeight + 'px'; box.parentNode.insertBefore(platz, box); document.body.appendChild(box); box.classList.add('voll'); document.documentElement.style.overflow = 'hidden';
    try { history.pushState({ lern: 1 }, ''); } catch (e) {} if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (w) { if (voll) wach = w; else w.release(); }).catch(function () {});
  }
  function vollAus(zurueck) {
    if (!voll) return; voll = false; box.classList.remove('voll'); platz.parentNode.insertBefore(box, platz); platz.remove(); platz = null; document.documentElement.style.overflow = ''; if (wach) { wach.release(); wach = null; }
    if (!zurueck && history.state && history.state.lern) history.back(); setTimeout(function () { cv.scrollIntoView({ block: 'center' }); }, 60);
  }
  window.addEventListener('popstate', function () { if (voll) handyAus(true); });

  // Lagesensor
  var v = null, off = 0, spur = [], tipp = 0, gesehen = false, letzt = 0;
  function ereignis(e) {
    if (e.alpha == null || e.beta == null || e.gamma == null) return; gesehen = true;
    var a = e.alpha * RAD, b = e.beta * RAD, g = e.gamma * RAD, z = [-(Math.cos(g) * Math.sin(a) * Math.sin(b) + Math.cos(a) * Math.sin(g)), -(Math.sin(a) * Math.sin(g) - Math.cos(a) * Math.cos(g) * Math.sin(b)), -Math.cos(b) * Math.cos(g)];
    if (typeof e.webkitCompassHeading === 'number' && !e.absolute && off === 0 && !ereignis.ios) { ereignis.ios = true; off = offAnfang = wrap(e.webkitCompassHeading - Math.atan2(z[0], z[1]) / RAD); }
    v = v ? [v[0] * .8 + z[0] * .2, v[1] * .8 + z[1] * .2, v[2] * .8 + z[2] * .2] : z; var n = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) || 1, az = Math.atan2(v[0], v[1]) / RAD, t = Date.now();
    var hoehe = Math.asin(Math.max(-1, Math.min(1, v[2] / n))) / RAD; spur.push([t, az, hoehe]); while (spur[0][0] < t - 2000) spur.shift();
    if (t - letzt < 60) return; letzt = t; az0 = (az + off + 720) % 360; alt0 = Math.max(-10, Math.min(88, hoehe + offH)); zeichne();
  }
  function handyEin() {
    stern = null; wahl = null; eichModus = false; haltBis = 0; vollEin(); // startet frei, ohne Sternbild und Pfeil
    if (ani) cancelAnimationFrame(ani); handy = true; gesehen = false; v = null; schub = 0; $('lern-zeit').value = 0; $('lern-zeit').disabled = true; fov = 62; rechneZeit(); knoepfe(); werte();
    if ('ondeviceorientationabsolute' in window) { window.addEventListener('deviceorientationabsolute', ereignis, true); setTimeout(function () { if (handy && !gesehen) window.addEventListener('deviceorientation', ereignis, true); }, 1000); } else window.addEventListener('deviceorientation', ereignis, true);
    $('lern-handy').textContent = 'Beenden'; $('lern-eich').style.display = 'block'; $('lern-knoepfe').scrollLeft = 0; melde('Halte das Handy wie beim Fotografieren zum Himmel.'); zeichne();
    setTimeout(function () { if (handy && !gesehen) { handyAus(); melde('Dieses Gerät liefert keine Bewegungsdaten. Du kannst die Karte mit dem Finger verschieben.'); } }, 2800);
  }
  function handyAus(zurueck) { vollAus(zurueck === true); stern = null; handy = false; eichModus = false; if (!('ondeviceorientationabsolute' in window)) { off = offAnfang = offH = 0; } $('lern-zeit').disabled = false; ereignis.ios = false; window.removeEventListener('deviceorientationabsolute', ereignis, true); window.removeEventListener('deviceorientation', ereignis, true); $('lern-handy').textContent = 'Handy-Modus: Handy zum Himmel halten'; $('lern-eich').style.display = 'none'; rechneZeit(); knoepfe(); if (wahl) waehle(wahl, true); else { fahr(az0, 32, 95); stand(); } }
  $('lern-handy').addEventListener('click', function () {
    if (handy) { handyAus(); return; } var D = window.DeviceOrientationEvent;
    if (D && typeof D.requestPermission === 'function') D.requestPermission().then(function (r) { if (r === 'granted') handyEin(); else melde('Ohne deine Erlaubnis für Bewegungssensoren geht das nicht.'); }).catch(function () { melde('Die Erlaubnis konnte nicht abgefragt werden.'); }); else handyEin();
  });
  function fertig() {
    eichModus = false; var k = Math.round(wrap(off - offAnfang)), h = Math.round(offH); haltBis = Date.now() + 3000;
    melde(k || h ? 'Geeicht: ' + (k ? Math.abs(k) + '° nach ' + (k > 0 ? 'rechts' : 'links') : '') + (k && h ? ', ' : '') + (h ? Math.abs(h) + '° nach ' + (h > 0 ? 'oben' : 'unten') : '') + ' korrigiert.' : 'Nichts verschoben.'); knoepfe(); zeichne();
  }
  $('lern-eichen').addEventListener('click', function () { if (eichModus) { fertig(); return; } eichModus = true; stern = null; haltBis = 0; knoepfe(); zeichne(); });
  $('lern-null').addEventListener('click', function () { off = offAnfang; offH = 0; knoepfe(); zeichne(); });
  $('lern-stimmt').addEventListener('pointerdown', function () { tipp = Date.now(); });
  $('lern-stimmt').addEventListener('click', function () {
    var o = wahl && hol(wahl); if (!o || !spur.length) { melde('Wähle zuerst oben ein Objekt, das du am Himmel sicher erkennst.'); return; }
    var t = tipp || Date.now(), w = spur.filter(function (s) { return s[0] >= t - 800 && s[0] <= t - 120; }); if (!w.length) w = [spur[spur.length - 1]]; var x = 0, y = 0; w.forEach(function (s) { x += Math.cos(s[1] * RAD); y += Math.sin(s[1] * RAD); });
    var hm = 0; w.forEach(function (s) { hm += s[2]; }); off = wrap(o.mitte[1] - Math.atan2(y, x) / RAD); offH = Math.max(-30, Math.min(30, o.mitte[0] - hm / w.length)); tipp = 0; fertig();
  });
  // Finger: seitlich ziehen dreht die Karte, tippen wählt ein Bild; senkrecht scrollt die Seite weiter
  var zieh = null; cv.style.touchAction = 'pan-y';
  cv.addEventListener('pointerdown', function (e) { zieh = { x: e.clientX, y: e.clientY, az: az0, weit: 0 }; if (ani) { cancelAnimationFrame(ani); ani = null; } });
  window.addEventListener('pointermove', function (e) {
    if (!zieh) return; var dx = e.clientX - zieh.x, dy = e.clientY - zieh.y; zieh.weit = Math.max(zieh.weit, Math.abs(dx) + Math.abs(dy));
    if (handy) { // beim Eichen schiebt der Finger die Karte gegen die Handy-Richtung
      if (zieh.weit <= 6) return; if (!eichModus) { haltBis = Date.now() + 2500; melde('Zum Verschieben zuerst „Eichen“ antippen.'); return; }
      var mx = e.clientX - (zieh.lx == null ? zieh.x : zieh.lx), my = e.clientY - (zieh.ly == null ? zieh.y : zieh.ly), g = fov / W; zieh.lx = e.clientX; zieh.ly = e.clientY;
      var da = -mx * g / Math.max(.35, Math.cos(alt0 * RAD)), dh = my * g, neuH = Math.max(-30, Math.min(30, offH + dh)); off = wrap(off + da); az0 = (az0 + da + 720) % 360; alt0 = Math.max(-10, Math.min(88, alt0 + neuH - offH)); offH = neuH; eichKnoepfe(); zeichne(); return;
    }
    if (zieh.weit > 6) { az0 = (zieh.az - dx * fov / W / Math.max(.35, Math.cos(alt0 * RAD)) + 720) % 360; zeichne(); }
  });
  window.addEventListener('pointercancel', function () { zieh = null; });
  window.addEventListener('pointerup', function (e) {
    if (!zieh) return; var z = zieh; zieh = null; if (z.weit > 6 || e.target !== cv || eichModus) return; var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) * W / r.width, y = (e.clientY - r.top) * H / r.height, best = null;
    var sb = null; Object.keys(INFO).forEach(function (h) { var s = INFO[h]; if (s.m > grenze() + 0.4) return; var a = altaz(hip[h][0], hip[h][1]); if (a[0] < berg(a[1])) return; var p = proj(a[0], a[1]); if (!p) return; var d = Math.hypot(p[0] - x, p[1] - y) + s.m; if (d < 24 && (!sb || d < sb.d)) sb = { d: d, h: h }; }); if (sb) { stern = +sb.h; if (handy) { letzteMeldung = ''; knoepfe(); } werte(); zeichne(); return; }
    liste.forEach(function (o) { if (o.frei < .6 || o.f.id === 'wagen') return; o.pts.concat([o.mitte]).forEach(function (q) { var p = proj(q[0], q[1]); if (!p) return; var d = Math.hypot(p[0] - x, p[1] - y); if (d < 34 && (!best || d < best.d)) best = { d: d, id: o.f.id }; }); });
    if (best) waehle(best.id, true);
  });
  cv.tabIndex = 0; cv.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { az0 = (az0 + (e.key === 'ArrowLeft' ? -10 : 10) + 360) % 360; zeichne(); e.preventDefault(); } });

  function zoom(f) { if (ani) { cancelAnimationFrame(ani); ani = null; } fov = Math.max(24, Math.min(110, fov * f)); zeichne(); }
  $('lern-nah').addEventListener('click', function () { zoom(0.75); }); $('lern-weit').addEventListener('click', function () { zoom(1.33); });
  function los(d) {
    var rot = A.Rotation_EQJ_EQD(new Date()), dreh = function (ra, dec) { var c = Math.cos(dec * RAD), v = A.RotateVector(rot, new A.Vector(c * Math.cos(ra * RAD), c * Math.sin(ra * RAD), Math.sin(dec * RAD), A.MakeTime(new Date()))); return [(Math.atan2(v.y, v.x) / RAD + 360) % 360, Math.asin(Math.max(-1, Math.min(1, v.z))) / RAD]; };
    sterne = d.sterne.map(function (s) { var q = dreh(s[1], s[2]); hip[s[0]] = q; if (s.length > 5) INFO[s[0]] = { n: s[5], b: s[6], c: s[7], p: s[8], e: s[9], m: s[3], f: s[4] }; return [s[0], q[0], q[1], s[3], s[4]]; }); linien = {}; Object.keys(d.linien).forEach(function (k) { linien[k] = d.linien[k].map(function (z) { return z.map(function (c) { return dreh(c[0], c[1]); }); }); });
    var da = {}; F.forEach(function (f) { if (f.q.l) da[f.q.l] = 1; }); Object.keys(d.bilder).forEach(function (k) { if (da[k]) return; ALLG.push({ id: 'x' + k, n: d.bilder[k][0], u: d.bilder[k][1] + ', ' + k, q: { l: k }, satz: '', weg: '', allg: true }); HS['x' + k] = d.sterne.filter(function (s) { return s[7] === k; }).slice(0, 6).map(function (s) { return [s[0], s[5] || s[6] + ' ' + k, s[3], s[4], s[8], s[9]]; }); });
    rechneZeit(); var an = ['orion', 'wagen', 'kass'].filter(function (i) { return hol(i).da; })[0]; if (an) { var o = hol(an); az0 = o.mitte[1]; waehle(an, true); } else { knoepfe(); werte(); zeichne(); stand(); }
    setInterval(function () { if (schub) return; rechneZeit(); zeichne(); werte(); stand(); }, 60000); window.addEventListener('resize', zeichne);
  }
  window.lernTest = { liste: function () { return liste; }, ereignis: ereignis, blick: function () { return [az0, alt0, fov]; }, hoechst: function (i) { return hoechst(hol(i)); } };
  function start() { if (window.LERN_DATEN) los(window.LERN_DATEN); else fetch('/data/sternatlas.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(los).catch(function () { melde('Die Sterndaten konnten nicht geladen werden.'); }); }
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { o.disconnect(); start(); } }, { rootMargin: '300px' }).observe(box); else start();
})();
