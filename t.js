const h=require('./tle.js'),S=require('./satellite-5.min.js');
const ruf=(q)=>new Promise(ok=>h({query:q},{setHeader(){},status(){return this},json:ok}));
(async()=>{const n=await ruf({gruppe:'neu'});console.log('LIVE',n.ok,n.anzahl,n.starts,JSON.stringify(n.tle));
for(const t of n.tle){const r=S.twoline2satrec(t.l1,t.l2);console.log('LIVE',t.name,r.error,r.no*1440/2/Math.PI,JSON.stringify(S.propagate(r,new Date()).position))}
// Gegenprobe: ISS als OMM umgerechnet gegen echte TLE
const o=(await(await fetch('https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=JSON')).json())[0];const i=(await ruf({})).tle;
const src=require('fs').readFileSync('./tle.js','utf8');const omm=new Function(src.slice(src.indexOf('const expo'),src.indexOf('function ketten'))+';return omm')();const k=omm(o);console.log('LIVE',k.l1+'|\nLIVE',i.l1+'|\nLIVE',k.l2+'|\nLIVE',i.l2+'|');
const z=new Date(),p=S.propagate(S.twoline2satrec(k.l1,k.l2),z).position,q=S.propagate(S.twoline2satrec(i.l1,i.l2),z).position;console.log('LIVE Abweichung km',Math.hypot(p.x-q.x,p.y-q.y,p.z-q.z))})();
