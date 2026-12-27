# sample: quasars with ZTF alerts -> qso_list.json
import json,urllib.request,time
O={}
for p in range(1,200):
    u=f'https://api.alerce.online/ztf/v1/objects/?classifier=lc_classifier&class=QSO&ndet=20&ndet=120&probability=0.35&page_size=100&page={p}&count=false&order_by=oid&order_mode=ASC'
    for k in range(3):
        try: j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90)); break
        except Exception as e: j=None; time.sleep(4)
    if not j or not j['items']: print(p,'stop'); break
    for x in j['items']: O[x['oid']]=(x['meanra'],x['meandec'],x['ndet'],x['firstmjd'],x['lastmjd'])
    if p%5==0: json.dump(O,open('qso_list.json','w')); print(p,len(O),flush=True)
json.dump(O,open('qso_list.json','w')); print('END',len(O))
