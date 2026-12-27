from playwright.sync_api import sync_playwright as P
Z="""()=>{const A=[...document.querySelectorAll('body,body *')].map(e=>[e,parseFloat(getComputedStyle(e).fontSize),getComputedStyle(e).lineHeight]);A.forEach(([e,f,l])=>{if(e.style){e.style.setProperty('font-size',f*1.5+'px','important');if(l!=='normal')e.style.setProperty('line-height',parseFloat(l)*1.5+'px','important')}})}"""
O="""()=>{const w=innerWidth,r=[];document.querySelectorAll('body *').forEach(e=>{const b=e.getBoundingClientRect();if(b.width&&b.right>w+1&&getComputedStyle(e).position!=='fixed'){let p=e.parentElement,s=false;while(p&&p!==document.body){if(/auto|scroll|hidden|clip/.test(getComputedStyle(p).overflowX)){s=true;break}p=p.parentElement}if(!s)r.push(e.tagName+'#'+(e.id||e.closest('[id]')?.id)+'.'+(e.className.baseVal??e.className)+' | '+e.textContent.trim().slice(0,40)+' | r='+Math.round(b.right)+' w='+Math.round(b.width))}});return [document.documentElement.scrollWidth,document.body.scrollWidth,visualViewport.width,r]}"""
with P() as p:
    b=p.chromium.launch()
    for u in ['/content/werkzeuge/index.html','/content/werkzeuge/index.html#wz-iss','/content/sternenhimmel/index.html','/wetter-webcams.html','/content/winter/index.html','/content/klima/index.html','/content/daten/index.html','/content/methodik/index.html','/content/satellit/index.html','/content/status/index.html','/content/panorama/index.html','/content/limnologie/index.html','/content/heute/index.html','/']:
        c=b.new_context(viewport={'width':360,'height':800},is_mobile=True,has_touch=True,device_scale_factor=2); g=c.new_page()
        g.goto('https://alpenexperte.de'+u); g.wait_for_timeout(1500); g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        for y in range(14): g.evaluate(f"scrollTo(0,{y*1500})"); g.wait_for_timeout(220)
        g.wait_for_timeout(5000); a=g.evaluate(O); g.evaluate(Z); g.wait_for_timeout(400); x=g.evaluate(O); print('LIVE',u,'normal',a[0],a[2],a[3][:2],'| groß',x[0],x[1],x[2],len(x[3])); 
        for r in x[3][:9]: print('LIVE    ',r)
        c.close()
    b.close()
