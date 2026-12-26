import requests,re,html
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def show(u,a=1500):
    try:
        r=requests.get(u,headers=H,timeout=30); t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',r.content.decode('utf8','replace')); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); print('LIVE ##',r.status_code,r.url,len(t)); print('LIVE',t[:a])
    except Exception as e: print('LIVE ##',u,repr(e)[:90])
for u in ['https://tegernseerhuette.de/kommen','https://tegernseerhuette.de/bleiben','https://tegernseerhuette.de/wissen']: show(u,2600)
show('https://kesselalm.de/de-de',2500); show('https://bayreuther-huette.de/unsere-huette/',3800); show('https://www.spitzingalm.de/',2000); show('https://www.spitzing-alm.de/',2000)
