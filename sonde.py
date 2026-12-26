from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':360,'height':780}).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100]))
    for u,w in [('huetten.html',['Freitag Ruhetag','Personalmangel','48 Schlafplätze']),('restaurants.html',['Mi–So 12–20 Uhr']),('content/winter/index.html',['Freitag Ruhetag']),('content/en/index.html',['45 minutes (2.4 km)'])]:
        g.goto('https://alpenexperte.de/'+u); g.wait_for_timeout(2500); h=g.content(); print('LIVE',u,[x in h for x in w],g.evaluate('[document.documentElement.className,document.documentElement.scrollWidth]'),er)
    b.close()
