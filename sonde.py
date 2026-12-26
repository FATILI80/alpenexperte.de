import requests,json,datetime as d
B='https://alpenexperte.de/'
j=requests.get(B+'api/messlog',timeout=40).json(); print('LIVE',{k:(v[-6:] if isinstance(v,list) else v) for k,v in j.items() if k!='schnee'})
r=requests.get(B+'api/wetter',timeout=40); print('LIVE wetter',r.status_code,r.text[:2500])
r=requests.get(B+'api/rodelstatus',timeout=40); print('LIVE rodel',r.status_code,r.text[:900])
r=requests.get(B+'api/firstalm',timeout=40); print('LIVE firstalm',r.status_code,r.text[:900])
r=requests.get(B+'api/brecherspitz',timeout=40); print('LIVE brech',r.status_code,r.text[:900])
