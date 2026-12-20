import subprocess, urllib.request, re
subprocess.run(['git', 'clone', '-q', '--depth', '1', 'https://git.uibk.ac.at/rslab/lwdmeteo', '/tmp/lwdm'], check=True)
print(open('/tmp/lwdm/src/lwdmeteo/download.py').read()[:5000]); print(open('/tmp/lwdm/src/lwdmeteo/constants.py').read())
for u in ['https://wiski.tirol.gv.at/lawine/produkte/ogd/', 'https://wiski.tirol.gv.at/lawine/grafiken/']:
    try: t = urllib.request.urlopen(u, timeout=60).read().decode('latin-1'); print(u, len(t)); print('\n'.join(l for l in re.findall(r'href="([^"]+)"', t) if 'cker' in l.lower() or 'ACK' in l)[:2000]); print(t[:1500])
    except Exception as ex: print('x', u, ex)
