import urllib.request,json
b=urllib.request.urlopen('https://alpenexperte.de/api/jetzt',timeout=40).read().decode(); print('LIVE',b[:5000])
