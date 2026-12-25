# VSX (stars) and Milliquas (active cores) from NASA HEASARC, within 5" -> cross2.json {id:[[table,sep,name,type]]}.  run(list,file).  known objects are asked along each time
import json,os,math,urllib.request,urllib.parse,time,sys
P='F:/Clusters/nova/holes/'; CT=[('CTL_Q',187.27792,2.05239),('CTL_V',325.67842,43.58611)]
def q(s):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request('https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync',data=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='text',QUERY=s)).encode(),headers={'User-Agent':'research script'}),timeout=60).read().decode('utf8','replace')
        except Exception as e: er=repr(e); time.sleep(3)
    return 'FAIL '+er
def run(L,F,R=5,n=30):
    O=json.load(open(F)) if os.path.exists(F) else {}; L=[l for l in L if l[0] not in O]
    for k in range(0,len(L),n):
        S=L[k:k+n]+CT; H={x[0]:[] for x in S}; bad=0
        for T,c in(('aavsovsx','name,ra,dec,variability_type,period,ref_bibcode_1'),('milliquas','name,ra,dec,broad_type,redshift')):
            t=q(f"select {c} from {T} where "+' or '.join(f"1=contains(point('ICRS',ra,dec),circle('ICRS',{a:.6f},{d:.6f},{R/3600:.6f}))" for _,a,d in S))
            if t.startswith('FAIL') or 'Number of rows' not in t: print(T,t[:300].replace('\n',' ')); bad=1; break
            for l in t.splitlines()[1:]:
                p=[x.strip() for x in l.split('|')]
                if len(p)<4: continue
                a,d=float(p[1]),float(p[2])
                for o,x,y in S:
                    s=math.hypot((a-x)*math.cos(math.radians(y)),d-y)*3600
                    if s<R: H[o].append([T,round(s,2),p[0],' '.join(p[3:])])
        if bad or not H['CTL_Q'] or not H['CTL_V']: print('stop: control failed' if not bad else 'stop',{c[0]:H[c[0]] for c in CT}); break
        for x in S[:-2]: O[x[0]]=H[x[0]]
        json.dump(O,open(F+'.t','w')); os.replace(F+'.t',F); print(k+len(S)-2,'of',len(L),flush=True)
    return O
if __name__=='__main__':
    O={o['id']:o for o in json.load(open(P+'sr/pool.json'))}; A=run([(i,O[i]['ra'],O[i]['dec']) for i in json.load(open(P+'sr/cand.json'))],P+'sr/cross2.json'); print({i:v for i,v in A.items() if any(x[0]=='milliquas' for x in v)}); print('with a VSX entry',sum(any(x[0]=='aavsovsx' for x in v) for v in A.values()),'of',len(A))
