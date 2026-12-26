# write trimmed light curves of stray.json objects into d/ and set first/last in left.json (det3 may still write d/: these ids are not in its list)
import json,os
P='F:/Clusters/nova/unrep/'; S=json.load(open(P+'stray.json')); L=json.load(open(P+'left.json')); LF={x['oid']:x for x in L}; n=0
for o,v in S.items():
    d=json.load(open(P+'dl/'+o+'.json')); a,b=v['t']; d['det']=[x for x in d['det'] if a-1e-3<=x['mjd']<=b+1e-3]; f=P+f'd/{o}.json'
    if os.path.exists(f) and not LF[o].get('stray'): print('already in d/',o); continue
    json.dump(d,open(f,'w')); LF[o].update(firstmjd=a,lastmjd=b,stray=v['stray']); n+=1
json.dump(L,open(P+'left.json.t','w')); os.replace(P+'left.json.t',P+'left.json'); print('trimmed',n)
