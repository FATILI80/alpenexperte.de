import requests,os,io,pdfplumber
H={'User-Agent':'alpenexperte.de (Kontakt: siehe Impressum)'}; os.makedirs('daten',exist_ok=True)
for i,u in enumerate(('875fd7_332eda122fa84059a37168ebdcbc6741','875fd7_4c965f17547a4e7691f4cd7e10beeb00','875fd7_c93962d72bad4bf5bc49a864e8c72398')):
    r=requests.get('https://www.schlierseeschifffahrt.de/_files/ugd/'+u+'.pdf',headers=H,timeout=60); print('LIVE',r.status_code,u,len(r.content),r.headers.get('last-modified'))
    open(f'daten/s{i}.pdf','wb').write(r.content)
    p=pdfplumber.open(io.BytesIO(r.content)); print('LIVE META',p.metadata); print('LIVE PDF',' / '.join((x.extract_text() or '') for x in p.pages).replace('\n',' / ')[:1800])
    for k,x in enumerate(p.pages): x.to_image(resolution=90).save(f'daten/s{i}_{k}.png')
