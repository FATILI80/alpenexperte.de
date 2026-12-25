from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    p=pw.chromium.launch().new_page(viewport={'width':360,'height':780},timezone_id='Europe/Berlin',locale='de-DE');E=[];p.on('pageerror',lambda e:E.append(str(e)[:100]))
    for q,s in [('skitouren/index.html','#vh-box'),('firstalm-rodelbahn.html','#rb-status'),('wildschutzgebiete.html','header + div')]:
        r=p.goto('https://alpenexperte.de/content/winter/'+q);p.wait_for_timeout(5000);print('LIVE',r.status,p.title(),'|',p.inner_text(s).replace('\n',' | ')[:520],E)
