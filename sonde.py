import requests,time
for i in range(3):
    r=requests.get("https://www.muenchen.de/freizeit/ausflugsziele/riederstein",headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129 Safari/537.36","Accept-Language":"de"},timeout=30); print("LIVE",r.status_code,len(r.text)); time.sleep(8)
