# second step: steady in every band, tight place -> nearest Pan-STARRS sources (galaxy or star?) from ALeRCE -> host.json {oid:[[sg1,d1,r1,sg2,d2,sg3,d3,n]]}.  host.py <seconds>
import math,sys,os,csv,json,time,glob,collections; sys.path.append('F:/Clusters/nova/sn'); import altap
P='F:/Clusters/nova/holes/'; f=P+'host.json'
def gb(a,d):   # height above the Milky Way
    D=math.pi/180; return math.degrees(math.asin(math.sin(d*D)*math.sin(27.12825*D)+math.cos(d*D)*math.cos(27.12825*D)*math.cos((a-192.85948)*D)))
def load():
    B=collections.defaultdict(list)
    for g in glob.glob(P+'raw/*.csv'):
        for r in csv.DictReader(open(g)): B[r['oid']].append(r)
    return B
def steady(R):   # expected scatter grows for faint light: known holes 0.10 at 18.7-19.6, 0.16 at 20.4
    for r in R:
        m,s=float(r['mag']),float(r['sig'])
        if not 16.5<m<21.2 or s>(.17 if m<19.7 else .21): return False
    try: return sum(int(r['nf']) for r in R)>=.8*int(R[0]['ndet']) and float(R[0]['sra'] or 9)<.05
    except ValueError: return False
if __name__=='__main__':
    B=load(); S=[o for o,R in B.items() if steady(R)]; O=json.load(open(f)) if os.path.exists(f) else {}; S=[o for o in S if abs(gb(float(B[o][0]['ra']),float(B[o][0]['dec'])))>=10]; T=[o for o in S if o not in O]; t0=time.time(); print('objects',len(B),'steady',len(S),'to ask',len(T),flush=True)
    for k in range(0,len(T),250):
        if time.time()-t0>float(sys.argv[1]): print('time up'); break
        L=T[k:k+250]; s="SELECT oid,sgscore1,AVG(distpsnr1) AS d1,MIN(srmag1) AS r1,sgscore2,AVG(distpsnr2) AS d2,sgscore3,AVG(distpsnr3) AS d3,COUNT(*) AS n FROM ztf.ps1_ztf WHERE oid IN ("+','.join(f"'{o}'" for o in L)+") GROUP BY oid,sgscore1,sgscore2,sgscore3"
        try: r=altap.q(s,60)
        except Exception as e: print(repr(e)[:150],flush=True); time.sleep(5); continue
        for o in L: O[o]=[]
        for x in r: v=list(x.values()); O[v[0]].append([float(q) if q else None for q in v[1:]])
        json.dump(O,open(f+'.t','w')); os.replace(f+'.t',f); time.sleep(.4)
    print('END have',len(O),round(time.time()-t0),'s',flush=True)
