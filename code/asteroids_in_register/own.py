import re,glob,json,urllib.request,time,numpy as np
S=set()
for f in glob.glob('../../*/*.csv'):
    if 'asteroids_in' in f or 'position_pull' in f or 'moving' in f: continue
    S|=set(re.findall(r'ZTF\d\d[a-z]{7}',open(f,encoding='utf8',errors='replace').read()))
S=sorted(S); print(len(S)); R=[];N=[]
for i in range(0,len(S),50):
    for k in range(4):
        try: j=json.load(urllib.request.urlopen(urllib.request.Request('https://api.alerce.online/ztf/v1/objects/?page_size=100&count=false&'+'&'.join('oid='+o for o in S[i:i+50]),headers={'User-Agent':'research script'}),timeout=90)); break
        except Exception: j={'items':[]}; time.sleep(4)
    for x in j['items']:
        for w,m in(('first',x['firstmjd']),('last',x['lastmjd'])): R.append((m+2400000.5,x['meanra'],x['meandec'],20.)); N.append([x['oid'],'','ZTF','',w,str(x['ndet']),x['oid']])
np.savez('ent_own.npz',e=np.array(R)); json.dump(N,open('ent_own.json','w')); print(len(R))
