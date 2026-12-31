// Prüft die Auswertung in api/_warnung.js mit erfundenen Lagen: node routing/warnung_test.js
const assert = require('assert'), W = require('../api/_warnung.js');
const T = Date.parse('2027-07-10T14:00:00Z'), iso = (m) => new Date(T + m * 6e4).toISOString().slice(0, 19) + 'Z';
// Zelle startet x/y km neben der Alm und zieht mit vx/vy km je 5 Minuten
const xml = (x, y, vx, vy, o = {}) => { const la = (k) => 47.6701 + (y + k * vy) / 111.2, lo = (k) => 11.854 + (x + k * vx) / 74.96;
  return `<cells><feature identifier="1"><metadata><reference_time format="ISO 8601">${iso(0)}</reference_time></metadata><geometry><covered_area unit="km^2">${o.fl || 30}</covered_area><centroid_3d><geodetic_coordinate><latitude unit="degrees">${la(0)}</latitude><longitude unit="degrees">${lo(0)}</longitude></geodetic_coordinate></centroid_3d></geometry><intensity><severity unit="severity_points">${o.st || 0}</severity><severity_decimal unit="x">9</severity_decimal><hail_flag>${o.ha || 0}</hail_flag></intensity><hymec><area_hail_total unit="km^2">0.000000</area_hail_total></hymec><lightning><lightning_rate unit="strokes/5min">${o.bl || 0}</lightning_rate></lightning><forecast><centroid_forecasts>${[...Array(12)].map((_, i) => `<centroid_forecast forecast_time="${iso(5 * i + 5)}"><geodetic_coordinate><latitude unit="degrees">${la(i + 1)}</latitude><longitude unit="degrees">${lo(i + 1)}</longitude></geodetic_coordinate></centroid_forecast>`).join('')}</centroid_forecasts></forecast></feature></cells>`; };
const L = (x, q = {}) => W.lage(T, { zellen: x ? W.zellen(x) : [], ...q }), ids = (a) => a.map((m) => m.id);
assert.deepEqual(ids(L(xml(-40, 0, 5, 0, { ha: 1 }))), ['zelle-hagel']); // von Westen, 60 km/h
assert.match(L(xml(-40, 0, 5, 0, { ha: 1 }))[0].text, /etwa 35 Minuten/); // Radius 7,1 km: nach 33 km, also im 7. Schritt
assert.deepEqual(ids(L(xml(-40, 0, 5, 0, { bl: 12 }))), ['zelle-gewitter']);
assert.deepEqual(ids(L(xml(-40, 0, 5, 0))), []); // harmlose Zelle ohne Blitz und Hagel
assert.deepEqual(ids(L(xml(-40, 0, -5, 0, { ha: 1 }))), []); // zieht weg
assert.deepEqual(ids(L(xml(-40, 20, 5, 0, { ha: 1 }))), []); // zieht 20 km nördlich vorbei
assert.match(L(xml(1, 1, 0, 0, { ha: 1 }))[0].text, /jeden Moment/);
assert.deepEqual(ids(L(xml(-20, 0, 40, 0, { ha: 1, fl: 5 }))), ['zelle-hagel']); // springt zwischen zwei Schritten über die Alm
const alarm = (e, s, o = {}) => ({ status: 'actual', event_de: e, severity: s, headline_de: `Amtliche WARNUNG vor ${e}`, description_de: 'Text.', onset: iso(-60), expires: iso(120), ...o });
assert.equal(L(null, { alarme: [alarm('STURMBÖEN', 'moderate')] })[0].titel, '⚠️ Amtliche Warnung vor STURMBÖEN');
assert.equal(L(null, { alarme: [alarm('FROST', 'minor')] }).length, 0);
assert.equal(L(null, { alarme: [alarm('STURMBÖEN', 'moderate', { expires: iso(-1) })] }).length, 0);
assert.equal(L(null, { alarme: [alarm('STURMBÖEN', 'moderate'), alarm('STURMBÖEN', 'moderate')] }).length, 1);
const V = (bo, sn, t) => ({ t0: T / 3600e3 - 3, bo: Array(40).fill(bo), sn: Array(40).fill(sn), t: Array(40).fill(t) });
assert.deepEqual(ids(L(null, { vorhersage: V(85, 0, 5) })), ['vor-sturm']);
assert.deepEqual(ids(L(null, { vorhersage: V(60, 1.5, -5) })), ['vor-schnee']);
assert.deepEqual(ids(L(null, { vorhersage: V(60, 0.2, -5) })), []);
assert.equal(L(null, { vorhersage: V(85, 0, 5), alarme: [alarm('STURMBÖEN', 'moderate')] }).length, 1); // amtlich geht vor
assert.equal(W.lage(T + 9 * 3600e3, { vorhersage: { ...V(85, 2, -5) } }).length, 0); // nachts keine eigene Vorhersage
assert.deepEqual(L(null, {}), []);
const reg = (f) => [...Array(27)].map((_, i) => ({ t: iso(-10 + 5 * i), ...f(-10 + 5 * i) })), trocken = { mm: 0.01, umkreis: 0.02 };
assert.equal(W.regen(T, reg(() => trocken)), null);
assert.match(W.regen(T, reg((m) => (m >= 25 ? { mm: 0.2, umkreis: 0.3 } : trocken))).titel, /etwa 25 Minuten/);
assert.match(W.regen(T, reg((m) => (m >= 25 ? { mm: 0, umkreis: 0.2 } : trocken))).titel, /etwa 25 Minuten/); // Schauer knapp daneben zählt mit
assert.match(W.regen(T, reg(() => ({ mm: 0.5, umkreis: 0.5 }))).titel, /ist da/);
assert.equal(W.regen(T, []), null);
const R = (stunde, mm) => ({ t0: T / 3600e3 - 3, rr: [...Array(40)].map((_, i) => (i - 3 === stunde ? mm : 0)) });
assert.match(W.regen(T, reg(() => trocken), R(1, 1.5)).titel, /nächsten Stunde möglich/);
assert.match(W.regen(T, null, R(2, 0.5)).titel, /ein bis zwei Stunden/); // auch wenn das Radar ausfällt
assert.equal(W.regen(T, [], R(0, 5)), null); // vergangene Stunde
assert.equal(W.regen(T, [], R(3, 5)), null);
assert.equal(W.regen(T, reg(() => ({ mm: 0.5, umkreis: 0.5 })), R(1, 2)).id, 'regen'); // Radar geht vor
assert.equal(W.bisAbend(Date.parse('2027-07-10T08:00:00Z')), 12 * 3600); // 10 Uhr Sommerzeit bis 22 Uhr
assert.equal(W.bisAbend(Date.parse('2027-01-10T08:00:00Z')), 13 * 3600); // 9 Uhr Winterzeit
// Wächter
const st = (min, fehler = {}) => ({ zeit: new Date(T - min * 6e4).toISOString(), fehler });
assert.equal(W.wache(T, st(5), null), null);
assert.equal(W.wache(T, st(40), null), null); // kurze Lücke beim Neustart des Ablaufs ist normal
assert.equal(W.wache(T, st(50), null).art, 'aus');
assert.equal(W.wache(T, null, null).art, 'aus');
assert.equal(W.wache(T, st(50), iso(-10)), null); // nur einmal melden
assert.equal(W.wache(T, st(5), iso(-60)).art, 'wieder');
assert.equal(W.wache(T, st(5, { zellen: 'x' }), null), null); // eine Quelle reicht noch
assert.match(W.wache(T, st(5, { zellen: 'x', alarme: 'x' }), null).text, /nicht erreichbar/);
console.log('Auswertung in Ordnung');
