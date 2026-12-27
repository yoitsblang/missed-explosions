# all ZTF alert objects that ALeRCE's classifiers call CV/Nova -> cvlist.json
import json,urllib.request,time
O={}
for cl,c,pm in(('lc_classifier','CV/Nova',.25),('lc_classifier_transient','CV/Nova',.3)):
    for p in range(1,400):
        u=f'https://api.alerce.online/ztf/v1/objects/?classifier={cl}&class={urllib.request.quote(c,safe="")}&ndet=6&probability={pm}&page_size=200&page={p}&count=false&order_by=oid&order_mode=ASC'
        for k in range(3):
            try: j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=100)); break
            except Exception as e: j=None; print(repr(e)[:90],flush=True); time.sleep(5)
        if not j or not j.get('items'): print(cl,p,'stop'); break
        for x in j['items']: O[x['oid']]=dict(ndet=x['ndet'],t0=x['firstmjd'],t1=x['lastmjd'],ra=x['meanra'],dec=x['meandec'],p=x.get('probability'),gr=x.get('g_r_max'),cl=cl)
        if p%5==0: json.dump(O,open('cvlist.json','w')); print(cl,p,len(O),flush=True)
json.dump(O,open('cvlist.json','w')); print('END',len(O))
