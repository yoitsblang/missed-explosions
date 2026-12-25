# control for chance photos: the same subtraction with two photos that are BOTH outside the event -> chctl.json.  chctl.py <seconds>
import sys; sys.path[:0]=['F:/Clusters/nova/sn']; from chrun import *; import chance
if __name__=='__main__':
    f=P+'chctl.json'; O=json.load(open(f)) if os.path.exists(f) else {}; t0=time.time(); N=json.load(open(P+'names.json')); X={x['id']:x for x in json.load(open(P+'far_ok.json'))}
    LC={}; [LC.setdefault(r['gaia_dr4'],[]).append((float(r['decimal_year']),float(r['G']))) for r in csv.DictReader(open('C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/light_curves.csv'))]; PO={r['gaia_dr4']:(float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open('C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/list.csv',encoding='utf8'))}
    C=json.load(open(P+'chance.json')); import threading; lk=threading.Lock(); part=[int(v) for v in (sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')]
    def job(i):
        if time.time()-t0>float(sys.argv[1]): return
        V=LC.get(i) or [v[:2] for v in X[i]['V']]; a,d=PO.get(i) or (X[i]['ra'],X[i]['dec']); res=[]
        try:
            R=page(i,a,d); F=noir.find(a,d); lo,hi=V[0][0]-.3,V[-1][0]+.8
            for ff in sorted({q['f'] for q in C[i] if 'snr' in q}):
                r=[q for q in R if q['f']==ff and (q['yr']<lo or q['yr']>hi) and q['t']>=30 and q['file'] in F]; r.sort(key=lambda q:-min(q['t'],120)+(0 if 60<q['x']<1986 and 60<q['y']<4034 else 200))
                b=next((q for q in r if any(abs(q['yr']-z['ref'])<.0007 for z in C[i] if 'ref' in z)),None); o=[q for q in r if b and q['e']!=b['e'] and abs(q['yr']-b['yr'])>.01]
                if not o: continue
                A,ax,ay,ea,_=cut(o[0],F[o[0]['file']]['md5sum'],a,d); B,bx,by,ec,_=cut(b,F[b['file']]['md5sum'],a,d); Z,U,Rf,q,M=diff(A,B,(ax,ay),(bx,by),math.radians((ea-ec+180)%360-180)*math.sin(math.radians(d))); fl,s_,off=measure(Z,ax,ay,M); res.append(dict(f=ff,yr=round(o[0]['yr'],4),ref=round(b['yr'],4),snr=round(fl/s_,1),off=[round(v*.263,2) for v in off],n=q['n'],resid=round(q['resid'],3))); break
        except Exception as e: res.append(dict(err=repr(e)[:80]))
        with lk: O[i]=res; json.dump(O,open(f,'w')); print(N.get(i,i),res,round(time.time()-t0),flush=True)
    todo=[i for i in C if any('snr' in q for q in C[i]) and not any('snr' in q for q in O.get(i,[]))]; print(len(todo),'to do',flush=True)
    with TP(3) as p: list(p.map(job,todo))
    print('END',flush=True)
