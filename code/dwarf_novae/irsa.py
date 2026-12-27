import json,urllib.request,time,csv,io,os
O=json.load(open('irsa.json')) if os.path.exists('irsa.json') else {}
for x in json.load(open('cv2.json')):
    if x['o'] in O: continue
    u=f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{x['ra']:.6f}%20{x['dec']:.6f}%200.00042&BAD_CATFLAGS_MASK=32768&FORMAT=CSV"
    for k in range(3):
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=200).read().decode(); break
        except Exception as e: t='ERR '+repr(e); time.sleep(5)
    if t.startswith('ERR') or 'oid' not in t[:300]: print(x['o'],t[:100],flush=True); continue
    O[x['o']]=[(r['filtercode'],round(float(r['mjd']),5),round(float(r['mag']),3),round(float(r['magerr']),3),r['oid'][-14:]) for r in csv.DictReader(io.StringIO(t))]; print(x['o'],len(O[x['o']]),flush=True); json.dump(O,open('irsa.json','w'))
print('END',len(O))
