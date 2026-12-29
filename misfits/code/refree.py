import json,irtest as T
O=json.load(open('DATA/misfit/irtest.json'))
for t,v in O.items():
    if v['free'][1]>45 or len(v['free'])<4: v['free']=T.free2(T.prep('mf_'+t)); print(v['n'],v['zeye'],v['test']['sig'],v['free'],flush=True)
json.dump(O,open('DATA/misfit/irtest.json','w'))
