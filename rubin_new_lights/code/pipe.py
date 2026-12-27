# pipe.py tag.json : every object not in the register, >=2 detections >=0.4 h apart or >=2 nights, |ecliptic latitude|>25 or >=2 nights, outshines its place x1.8 -> p_<in>
import json,math,sys,collections,statistics as S; from reg import near,newest
f=sys.argv[1]; skip={q['id'] for g in sys.argv[2:] for q in json.load(open(g))}; O=json.load(open(f)); bad=lambda v:str(v) in('None','nan','Fail','','Unknown'); c=collections.Counter(); out=[]
def ecl(a,d): e=math.radians(23.44); a,d=math.radians(a),math.radians(d); return math.degrees(math.asin(math.sin(d)*math.cos(e)-math.cos(d)*math.sin(e)*math.sin(a)))
for k,o in O.items():
    p=sorted(o['p']); a=S.median(x[7] for x in p); d=S.median(x[8] for x in p); i=o['i']; nn=len({int(x[0]-.5) for x in p}); r=max(x[2]/max(30,x[5] or 30) for x in p)
    w='seen before' if k in skip else 'vsx/agn' if not bad(i.get('xm_vsx_Type')) or not bad(i.get('xm_milliquas_type')) else 'weak against its place' if r<1.8 else 'low rel' if S.median(x[6] or 0 for x in p)<.8 else 'near ecliptic one night' if abs(ecl(a,d))<25 and nn<2 else 'registered' if near(a,d) else ''
    c[w or 'KEEP']+=1
    if w: continue
    out.append(dict(id=k,ra=round(a,6),dec=round(d,6),n=len(p),nn=nn,t0=round(p[0][0],2),t1=round(p[-1][0],2),mag=round(min(31.4-2.5*math.log10(x[2]) for x in p if x[2]>0),2),tpl=round(31.4-2.5*math.log10(max(30,S.median(x[5] or 30 for x in p))),2),ratio=round(r,2),rel=round(S.median(x[6] or 0 for x in p),2),g='nn%d'%nn,i=i))
out.sort(key=lambda q:(-min(q['nn'],2),q['mag'])); print(newest,len(O),dict(c),'nights',collections.Counter(q['nn'] for q in out)); json.dump(out,open('p_'+f,'w'))
