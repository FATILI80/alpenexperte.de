import urllib.request,re,html
from urllib.parse import urljoin,urlparse
S={'aqua':['https://www.aqua-schliersee.de'],'m1':['https://www.m1-schliersee.de','https://m1schliersee.de'],'gloeckerl':['https://www.schlierseer-gloeckerl.de','https://www.gloeckerl.de'],'ratskeller':['https://www.ratskeller-schliersee.de'],'milchhaeusl':['https://www.milchhaeusl-schliersee.de'],'mesner':['https://www.cafe-mesner.de'],'terofal':['https://www.terofal-schliersee.de'],'wofen':['https://www.wasmeier.de','https://www.zumwofen.de'],'slyrs':['https://www.slyrs.com','https://slyrs.com'],'spinnradl':['https://www.spinnradl-spitzingsee.de','https://www.spinnradl.de'],'wurzhuette':['https://www.alte-wurzhuette.de','https://www.altewurzhuette.de','https://www.wurzhuette.de'],'braeustueberl':['https://www.braustuberl.de'],'schlosswirtschaft':['https://www.schlosswirtschaft-tegernsee.de'],'leeberghof':['https://www.leeberghof.de'],'faehrhuette':['https://www.faehrhuette14.de','https://www.faehrhuette.de'],'sassa':['https://www.sassabar.de','https://www.sassa-bar.de'],'kloster':['https://www.klosterstueberl.com'],'winkl':['https://www.winklstueberl.de','https://www.cafe-winklstueberl.de'],'klosterhof':['https://www.klosterhof-bayrischzell.de','https://www.gasthof-zur-post-bayrischzell.de','https://www.klosterhofzurpost.de'],'valepp':['https://www.forsthaus-valepp.de','https://www.valepp.de'],'schliersberg':['https://www.schliersbergalm.de'],'tutzinger':['https://www.tutzinger-huette.de','https://www.dav-tutzing.de'],'gritscher':['https://www.baeckerei-gritscher.de'],'spitzingalm':['https://www.arabella-alpenhotel.com','https://www.spitzingalm.de'],'grieche':['https://www.zumgriechen-hausham.de'],'pinocchio':['https://www.pizzeria-pinocchio-hausham.de']}
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/130','Accept-Language':'de'}
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=15); return r.geturl(),r.read(2000000).decode('utf8','ignore')
def tx(h): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<(script|style|svg).*?</\1>',' ',h,flags=re.S))))
K=r'Öffnungszeit|geöffnet|Ruhetag|geschlossen|Betriebsurlaub|warme Küche|Küche von|\bUhr\b|Tel\.?|Telefon|\b8\d{4} (?:Schliersee|Tegernsee|Fischbachau|Bayrischzell|Rottach)'
for n,L in S.items():
    ok=False
    for u in L:
        try: b,h=g(u)
        except Exception as e: print('LIVE',n,u,repr(e)[:70]); continue
        ok=True; d=urlparse(b).netloc; links=[]
        for a in re.findall(r'href="([^"#]+)"',h):
            x=urljoin(b,html.unescape(a))
            if urlparse(x).netloc==d and x not in links and x!=b and re.search(r'ffnung|oeffnung|kontakt|restaurant|zeiten|anfahrt|gast|wirtshaus|impressum|cafe|aktuell',x,re.I) and not re.search(r'\.(css|js|jpg|png|webp|pdf|ico)',x): links.append(x)
        seen=[]
        for x in [b]+links[:7]:
            try: t=tx(h if x==b else g(x)[1])
            except Exception: continue
            o=[];last=-200
            for m in re.finditer(K,t):
                if m.start()-last<130: continue
                last=m.start(); s=t[max(0,m.start()-60):m.end()+130]
                if s[50:100] not in seen: seen.append(s[50:100]); o.append(s)
            if o: print('LIVE',n,x,'::',' ¦ '.join(o[:7])[:1300])
        break
