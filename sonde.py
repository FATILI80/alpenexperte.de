import requests,re,html,io
from pypdf import PdfReader
H={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'de'}
def show(u,k,w=300,n=6):
    try:
        r=requests.get(u,headers=H,timeout=40); print('LIVE ##',r.status_code,r.url,len(r.content))
        if 'pdf' in r.headers.get('content-type',''): t=' '.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(r.content)).pages)
        else: t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',r.content.decode('utf8','replace')); t=html.unescape(re.sub(r'<[^>]+>',' ',t))
        t=re.sub(r'\s+',' ',t); last=-9999;c=0
        for m in re.finditer(k,t):
            if m.start()-last>w and c<n: print('LIVE  >',t[max(0,m.start()-150):m.start()+w]); last=m.start(); c+=1
    except Exception as e: print('LIVE ##',u,repr(e)[:90])
show('https://digi.bib.uni-mannheim.de/fileadmin/statjahrb/514402342_1989/pdf/514402342_0013.pdf','Tegernsee|Schliersee|Tiefe')
show('https://www.tegernsee.com/en/the-markets','ship|boat|shuttle|bus')
show('https://mvv-muenchen.de/christkindlmarkttour','Tegernsee|Schiff')
show('https://muenchen.mitvergnuegen.com/2026/weihnachtsmaerkte-muenchner-umland/','Tegernsee|Schiff')
show('https://iconographic.warburg.sas.ac.uk/object-wpc-wid-ebbo','1710|1673')
show('https://www.hdbg.eu/kloster/index.php/detail/geschichte?id=KS0042','Birkenstein')
show('https://www.fischbachau.de/','Birkenstein')
show('https://www.tegernsee-schliersee.de/a-wallfahrtskirche-birkenstein','1710|1673')
show('https://www.nabu.de/tiere-und-pflanzen/aktionen-und-projekte/vogel-des-jahres/1980-birkhuhn/index.html','Legebeginn|Eier|Nest')
