// Nacht: Sterne über der Alm. Himmel gerechnet mit Astronomy Engine, Bergkante aus js/himmel-heute.js
const NB={h:{w:1080,h:1980,az:158,pi:11.9,fov:80},q:{w:2240,h:1240,az:165,pi:6,fov:60}},RD=Math.PI/180,BERG=%%BERG%%,HR=['Norden','Nordosten','Osten','Südosten','Süden','Südwesten','Westen','Nordwesten'];
const PL=[['Jupiter','Jupiter','#ffe6b8',-2.3],['Venus','Venus','#fff6cf',-4],['Mars','Mars','#ff9a72',0],['Saturn','Saturn','#ead7a6',.8]];
const kante=a=>{a=((a%360)+360)%360;const i=a|0,f=a-i;return BERG[i]*(1-f)+BERG[(i+1)%360]*f};
const MQ=matchMedia('(min-width:760px) and (min-aspect-ratio:1/1)');let SD=null,NG=null,laedt=null;
const skript=u=>new Promise((a,b)=>{const s=document.createElement('script');s.src=u;s.onload=a;s.onerror=b;document.head.append(s)});
const holNacht=()=>laedt=laedt||Promise.all([skript('astronomy.js'),fetch('sternatlas.json').then(r=>r.json())]).then(r=>{SD=r[1]});
function rechneNacht(){const A=Astronomy,O=new A.Observer(47.6701,11.854,1375),jetzt=new Date();
 const sonne=d=>{const e=A.Equator('Sun',d,O,true,true);return A.Horizon(d,O,e.ra,e.dec,'normal').altitude};
 let st=new Date(jetzt);if(sonne(jetzt)>-12)st=A.SearchAltitude('Sun',O,-1,jetzt,1,-12)?.date||jetzt;
 const ende=A.SearchAltitude('Sun',O,1,st,1,-12)?.date||new Date(+st+6*36e5),dk=sonne(jetzt)>-18?A.SearchAltitude('Sun',O,-1,jetzt,1,-18)?.date:null;
 return{A,O,st,ende,dk}}
function aaF(t){const A=NG.A,l=(A.SiderealTime(t)*15+11.854),P=47.6701*RD,J=(+t-Date.UTC(2000,0,1,12))/31557600000;return(ra,de)=>{const r0=ra,d0=de;ra+=J*(46.12+20.04*Math.sin(r0*RD)*Math.tan(d0*RD))/3600;de+=J*20.04*Math.cos(r0*RD)/3600;const H=(l-ra)*RD,D=de*RD,s=Math.sin(D)*Math.sin(P)+Math.cos(D)*Math.cos(P)*Math.cos(H);return[Math.asin(s)/RD,(Math.atan2(-Math.sin(H)*Math.cos(D),Math.sin(D)*Math.cos(P)-Math.cos(D)*Math.sin(P)*Math.cos(H))/RD+360)%360]}}
const koerper=(n,t)=>{const A=NG.A,e=A.Equator(n,t,NG.O,true,true),h=A.Horizon(t,NG.O,e.ra,e.dec,'normal');return[h.altitude,h.azimuth]};
const uh=d=>new Date(Math.round(d/3e5)*3e5).toLocaleTimeString('de-DE',{timeZone:'Europe/Berlin',hour:'2-digit',minute:'2-digit'});
function zeigNacht(){const cv=$('himmel'),sv=$('nsvg'),breit=MQ.matches,so=held.dataset.j=='s',K={...NB[breit?'q':'h']},W=cv.clientWidth,H=cv.clientHeight,pr=Math.min(2,devicePixelRatio||1);if(!W||!SD)return;if(so)K.az=190;
 cv.width=W*pr;cv.height=H*pr;const c=cv.getContext('2d');c.setTransform(pr,0,0,pr,0,0);const s=Math.max(W/K.w,H/K.h),ox=(W-K.w*s)/2,oy=(H-K.h*s)/2,f=K.h/2/Math.tan(K.fov/2*RD),ca=Math.cos(K.pi*RD),sa=Math.sin(K.pi*RD);
 const pj=(h,a)=>{const d=(a-K.az)*RD,z0=Math.cos(h*RD)*Math.cos(d),x=Math.cos(h*RD)*Math.sin(d),y0=Math.sin(h*RD),z=z0*ca+y0*sa,y=y0*ca-z0*sa;return z<.15?null:[ox+(K.w/2+x/z*f)*s,oy+(K.h/2-y/z*f)*s]};
 $('rest').textContent='';$('was').textContent='Heute Nacht über der Alm';$('gross').textContent=$('gross').dataset.n||'Sirius';passt();const tx=$('gross').getBoundingClientRect(),hb=held.getBoundingClientRect(),tu=tx.bottom-hb.top,tr=Math.max(540,W*.4),frei=(x,y)=>x>34&&x<W-70&&y>(breit?110:250)&&(y>tu+12||breit&&x>tr);
 // Ziel: das hellste Objekt, das am frühesten frei über dem Berg steht
 const HE=SD.sterne.filter(q=>q[3]<2.6&&q[5]).map(q=>({n:q[5],m:q[3],b:SD.bilder[q[7]]?.[0]||{PsA:'Südlicher Fisch'}[q[7]],f:F=>F(q[1],q[2])}));
 let T=null,Z=null,P0=99;const t0=+NG.st;for(const gr of[1.5,2.6])if(!Z)for(let t=t0;t<Math.min(+NG.ende,t0+7*36e5);t+=9e5){const d=new Date(t),F=aaF(d);for(const o of[...PL.map(p=>({n:p[1],m:p[3],pl:1,f:()=>koerper(p[0],d)})),...HE]){const pk=o.m+(t-t0)/36e5*.35;if(o.m>=gr||pk>=P0)continue;const[h,a]=o.f(F);if(h<Math.max(kante(a)+2,8))continue;const p=pj(h,a);if(p&&frei(...p)&&p[1]<H*.66){Z={...o,p,h,a};T=d;P0=pk}}}
 T=T||NG.st;const F=aaF(T);
 const g=c.createLinearGradient(0,0,0,H*.72);g.addColorStop(0,'#081318');g.addColorStop(.65,'#14272e');g.addColorStop(1,'#33474a');c.fillStyle=g;c.fillRect(0,0,W,H);
 c.strokeStyle='#dfe9e4';c.globalAlpha=.3;c.lineWidth=1;for(const k in SD.linien)for(const L of SD.linien[k]){let v=null;for(const q of L){const[h,a]=F(q[0],q[1]),p=h>-5?pj(h,a):null;if(v&&p&&Math.abs(p[0]-v[0])<W){c.beginPath();c.moveTo(...v);c.lineTo(...p);c.stroke()}v=p}}c.globalAlpha=1;
 const lb=[];for(const q of SD.sterne){if(q[3]>5)continue;const[h,a]=F(q[1],q[2]);if(h<-2)continue;const p=pj(h,a);if(!p||p[0]<-4||p[0]>W+4||p[1]<-4)continue;c.fillStyle=q[4]<0?'#cfe0ff':q[4]<.6?'#f6f8ff':q[4]<1.1?'#fff0d2':'#ffcfa0';c.globalAlpha=q[3]>3.6?.65:1;c.beginPath();c.arc(...p,Math.max(.7,3.5-q[3]*.56),0,7);c.fill();if(q[5]&&q[3]<1.6&&h>kante(a)&&frei(...p))lb.push([q[5],p])}c.globalAlpha=1;
 for(const q of PL){const[h,a]=koerper(q[0],T),p=h>-2&&pj(h,a);if(!p)continue;c.fillStyle=q[2];c.beginPath();c.arc(...p,4.4,0,7);c.fill();if(h>kante(a)&&frei(...p))lb.push([q[1],p])}
 {const[h,a]=koerper('Moon',T),p=h>0&&pj(h,a);if(p){c.fillStyle='#fffaf0';c.shadowColor='#fff3d0';c.shadowBlur=26;c.beginPath();c.arc(...p,10,0,7);c.fill();c.shadowBlur=0;lb.push(['Mond',p])}}
 c.font="600 14px 'Schibsted Grotesk',system-ui,sans-serif";c.fillStyle='#e9efe9';const bel=[];for(const[n,p]of lb){if(Z&&n==Z.n)continue;const b=c.measureText(n).width;let x=p[0]+9;if(x+b>W-6)x=p[0]-9-b;if(bel.some(u=>x<u[0]+u[2]&&x+b>u[0]&&Math.abs(u[1]-p[1])<16))continue;bel.push([x,p[1],b]);c.fillText(n,x,p[1]+5)}
 const al=%%ALM%%[(breit?'q':'h')+(so?'s':'w')],a0=[ox+al[0]*K.w*s,oy+al[1]*K.h*s];sv.setAttribute('viewBox',`0 0 ${W} ${H}`);
 if(Z){const[x,y]=Z.p,d=`M${a0[0].toFixed(1)} ${a0[1].toFixed(1)}Q${(a0[0]*.75+x*.25+ (x<a0[0]?34:-34)).toFixed(1)} ${(y+(a0[1]-y)*.38).toFixed(1)} ${x.toFixed(1)} ${(y+19).toFixed(1)}`;const bn=Z.n.length*10+26,re=x+30+bn<W-8,bx=re?x+26:x-26-bn;
  sv.innerHTML=`<path class="weg" d="${d}" fill="none" stroke="#ff7a2f" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 10"/><circle cx="${x}" cy="${y}" r="17" fill="none" stroke="#ff7a2f" stroke-width="3"/><circle cx="${a0[0]}" cy="${a0[1]}" r="5" fill="#fff"/><g><rect x="${bx}" y="${y-14}" width="${bn}" height="28" rx="7" fill="#17352a" stroke="#fff" stroke-width="1.5"/><text x="${bx+bn/2}" y="${y+5}" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">${Z.n}</text></g><g class="lauf"><circle r="10" fill="#ff7a2f" fill-opacity=".35"/><circle r="6" fill="#fff"/><circle r="3.4" fill="#ff7a2f"/></g>`}else sv.innerHTML='';
 $('was').textContent='Heute Nacht über der Alm';$('gross').textContent=Z?Z.n:'Sterne';passt();
 const da=+T-Date.now()<6e5;
 const E=document.querySelectorAll('.ende span');E[0].textContent='Obere Firstalm';E[1].textContent=Z?Z.n:'Himmel';const D=document.querySelectorAll('dl div'),setD=(i,a,b)=>{D[i].children[0].textContent=a;D[i].children[1].textContent=b};
 const mh=koerper('Moon',T),mo=NG.A.SearchRiseSet('Moon',NG.O,mh[0]>0?-1:1,T,1);setD(0,'Ganz dunkel',NG.dk&&+NG.dk-Date.now()<864e5*.7?'ab '+uh(NG.dk):'jetzt');setD(1,'Mond',mo&&mo.date<NG.ende?(mh[0]>0?'bis ':'ab ')+uh(mo.date):mh[0]>0?'die ganze Nacht':'keiner');setD(2,'Zu sehen',Z?da?'jetzt':'um '+uh(T):'–');
 $('zug').textContent=(Z?'Im '+HR[Math.round(Z.a/45)%8]+(Z.b?', '+Z.b:Z.pl?', Planet':'')+'. ':'')+'Ohne Wolken gerechnet.';$('knopf').textContent='Heute Nacht am Himmel';$('knopf').href='https://alpenexperte.de/content/sternenhimmel/index.html#himmel-heute';messen()}
