"""Score of the calculated eclipses. Written before the first of them; not changed afterwards.
python score.py forecast.csv observations.csv
observations.csv: gaia_dr4, mjd_utc (at the telescope), filter (g, r, i or other), dmag (magnitudes fainter than the star's normal light), err
1. Every eclipse gets HIT, MISS or OPEN.
   HIT:  inside the window the star was fainter by at least half of the depth, and by more than 3 errors.
   MISS: the window was watched without a gap longer than half of the eclipse, and that did not happen.
   OPEN: anything else.
   A hit needs one good night and a miss needs many, so this count alone flatters the forecast. Therefore:
2. Every night counts, whatever it shows. For each night within 4 errors + one eclipse length of a date the forecast gives a chance that the star
   is at less than half light loss or more (a normal curve of the date error over the length of the eclipse). Sum of the chances = expected number of
   faint nights. Success: the real number lies in the 95 % range, and the squared error is smaller than that of an opponent who knows only how much
   of its time the star spends in eclipse.
"""
import csv,sys,math,collections,random
Phi=lambda x:.5*(1+math.erf(x/2**.5))
def chance(t,mid,err,half):
    return Phi((t-mid+half/2)/err)-Phi((t-mid-half/2)/err)
def nights(L,gap=.15):
    # exposures closer than 3.6 hours are one look: mean time, median loss
    L=sorted(L);G=[]
    for x in L:
        if G and x[0]-G[-1][0][0]<gap and x[1]==G[-1][0][1]: G[-1].append(x)
        else: G.append([x])
    out=[]
    for g in G:
        d=sorted(y[2] for y in g);out.append((sum(y[0] for y in g)/len(g),g[0][1],d[len(d)//2],max(.005,sorted(y[3] for y in g)[len(g)//2]/len(g)**.5)))
    return out
def main(fc,ob):
    O=collections.defaultdict(list)
    for r in csv.DictReader(open(ob)): O[r['gaia_dr4']].append((float(r['mjd_utc']),r['filter'],float(r['dmag']),float(r['err'])))
    V=collections.Counter();Q=[]
    for e in csv.DictReader(open(fc)):
        m,s,h=float(e['mid_mjd_utc']),max(float(e['err_d']),.002),float(e['half_depth_length_d']);a,b=float(e['window_start_mjd']),float(e['window_end_mjd']);full=float(e['length_h'])/24
        dep=lambda f:float(e.get(f'depth_{f}_mag') or e['depth_r_mag']) if f in 'gri' else float(e['depth_r_mag'])
        N=nights(O.get(e['gaia_dr4'],[]));W=[x for x in N if a<=x[0]<=b];faint=lambda x:x[2]>=.5*dep(x[1]) and x[2]>3*x[3];able=[x for x in W if x[3]*3<.5*dep(x[1])]
        if any(faint(x) for x in W): v='HIT'
        else:
            t=[a]+[x[0] for x in able]+[b];v='MISS' if able and max(q-p for p,q in zip(t,t[1:]))<=full/2 else 'OPEN'
        V[v]+=1
        if W: print(e['gaia_dr4'],e['mid_ut'],v,[(round(x[0],3),x[1],round(x[2],3)) for x in W])
        for x in N:
            if abs(x[0]-m)<4*s+full and x[3]*3<.5*dep(x[1]): Q.append((chance(x[0],m,s,h),float(e['random_date_chance']),faint(x),(e['gaia_dr4'],e['eclipse']),x[0]-m,s,h))
    print(dict(V))
    if Q:
        # 95 % range: all looks at one star share one error of the date (if one eclipse comes late, the next one does too)
        E=sum(q[0] for q in Q);n=sum(q[2] for q in Q);R=random.Random(1);K=sorted({q[3] for q in Q});sim=[]
        for _ in range(2000):
            z={k:R.gauss(0,1) for k in K};sim.append(sum(abs(q[4]-z[q[3]]*q[5])<q[6]/2 for q in Q))
        sim.sort();B=[sum((q[k]-q[2])**2 for q in Q)/len(Q) for k in(0,1)];ok=sim[50]<=n<=sim[1949] and B[0]<B[1]
        print(f'{len(Q)} looks near a date: dark {n}, expected {E:.1f} (95 % range {sim[50]} to {sim[1949]}); squared error {B[0]:.4f}, opponent {B[1]:.4f}:','success' if ok else 'failure')
        return ok
if __name__=='__main__': main(*sys.argv[1:3])
