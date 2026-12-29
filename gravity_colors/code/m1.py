import math,json
from names import rows
R=[]
for l in open('rfc_cat.txt'):
    if l[0]=='#': continue
    p=l.split()
    try:
        n=l[0:14].strip(); q=[x for x in p]
        # find RA fields: hh mm ss.s sdd mm ss.s
        for i in range(2,8):
            try:
                h,m,s,d,dm,ds=int(q[i]),int(q[i+1]),float(q[i+2]),q[i+3],int(q[i+4]),float(q[i+5])
                if d[0] in '+-' and '.' in q[i+2]: break
            except Exception: continue
        sg=-1 if d[0]=='-' else 1
        R.append((15*(h+m/60+s/3600),sg*(abs(int(d))+dm/60+ds/3600),l.rstrip()))
    except Exception as e: pass
print(len(R))
json.dump(R,open('rfc.json','w'))
for n,a,d in rows:
    for x in R:
        r=math.hypot((x[0]-a)*math.cos(math.radians(d)),x[1]-d)*3600
        if r<30: print(n,f"{(x[0]-a)*3600*math.cos(math.radians(d)):+.3f} {(x[1]-d)*3600:+.3f}",x[2][:150])
