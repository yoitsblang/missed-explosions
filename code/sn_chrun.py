import sys,json,time,os,csv; sys.path[:0]=['F:/Clusters/nova/sn']; from chance import *; import fz; from concurrent.futures import ThreadPoolExecutor as TP
def pick(R,V):
    a,b=V[0][0],V[-1][0]; dur=[q for q in R if a-.12<q['yr']<b+.12]; ref=[q for q in R if q['yr']<a-.3 or q['yr']>b+.8]; o=[]
    G=lambda t:np.interp(t,[v[0] for v in V],[v[1] for v in V])+(6 if t<a-.003 else 0)
    for f in sorted({q['f'] for q in dur}):
        d=sorted([q for q in dur if q['f']==f and q['t']>=30],key=lambda q:G(q['yr'])+(0 if 60<q['x']<1986 and 60<q['y']<4034 else 3))[:1]; r=sorted([q for q in ref if q['f']==f and q['t']>=30],key=lambda q:-min(q['t'],120)+(0 if 60<q['x']<1986 and 60<q['y']<4034 else 200))[:1]
        if d and r: o+=[(x,r[0]) for x in d]
    edge=lambda q:0 if 60<q['x']<1986 and 60<q['y']<4034 else 1
    o.sort(key=lambda p:(edge(p[0])+edge(p[1]),G(p[0]['yr'])+{'r':0,'i':.1,'g':.2,'z':.6}.get(p[0]['f'],2)))
    return o[:3]
def mz(m,h):
    try: H=fz.hdus(P+f'exp/{m[:10]}_{h}.fits.fz')[1]; return [q[0]['MAGZERO'] for q in H if 'MAGZERO' in q[0]][0]
    except Exception as e: return repr(e)[:40]
def one(i,a,d,V,name):
    R=page(i,a,d); L=pick(R,V); out=[]
    if not L: return out
    F=noir.find(a,d); need={q['file']:q for p in L for q in p}; ok={k:F[k]['md5sum'] for k in need if k in F}
    def g(k):
        try: return noir.chip(ok[k],need[k]['h'])
        except Exception as e: return repr(e)
    for x,r in L:
        if any(q.get('flux') for q in out): break
        with TP(2) as p: list(p.map(g,[k for k in(x['file'],r['file']) if k in ok]))
        if x['file'] not in ok or r['file'] not in ok: out.append(dict(f=x['f'],yr=x['yr'],err='not in archive')); continue
        try:
            A,ax,ay,ea,eb=cut(x,ok[x['file']],a,d); B,bx,by,ec,ed=cut(r,ok[r['file']],a,d); Z,U,Rf,q,M=diff(A,B,(ax,ay),(bx,by),math.radians((ea-ec+180)%360-180)*math.sin(math.radians(d))); f,s,off=measure(Z,ax,ay,M); o=dict(f=x['f'],yr=round(x['yr'],4),ref=round(r['yr'],4),mz=mz(ok[x['file']],x['h']),snr=round(f/s,1),flux=round(f),off=[round(v*.263,2) for v in off],**{k:(round(v,3) if isinstance(v,(int,float)) else v) for k,v in q.items()}); out.append(o)
            h=40; cx,cy=int(round(ax)),int(round(ay)); t=lambda I,lo,hi:Image.fromarray((255*np.clip((np.nan_to_num(I[cy-h:cy+h+1,cx-h:cx+h+1])-lo)/(hi-lo),0,1)).astype('uint8')).transpose(1).resize((243,243),0); n=1.48*np.nanmedian(abs(Z)); m=np.nanpercentile(U[cy-h:cy+h+1,cx-h:cx+h+1],99.3); S=Image.new('L',(750,243),255); [S.paste(t(I,lo,hi),(250*k,0)) for k,(I,lo,hi) in enumerate(((U,-3*n,m),(Rf,-3*n,m),(Z,-6*n,max(12*n,.5*np.nanmax(Z[cy-5:cy+6,cx-5:cx+6])))))]; S.save(D+f"{name}_{x['f']}_{x['yr']:.3f}.png")
        except Exception as e: out.append(dict(f=x['f'],yr=round(x['yr'],3),err=repr(e)[:80]))
    return out
if __name__=='__main__':
    f=P+'chance.json'; O=json.load(open(f)) if os.path.exists(f) else {}; E=json.load(open(P+'expo.json')); N=json.load(open(P+'names.json')); X={x['id']:x for x in json.load(open(P+'far_ok.json'))}; T={x['id']:x for x in json.load(open(P+'table.json'))}; t0=time.time(); only=sys.argv[2:]
    LC={}; [LC.setdefault(r['gaia_dr4'],[]).append((float(r['decimal_year']),float(r['G']))) for r in csv.DictReader(open('C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/light_curves.csv'))]; PO={r['gaia_dr4']:(float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open('C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/list.csv',encoding='utf8'))}
    import threading; lk=threading.Lock()
    def job(i):
        if (i in O and not only) or time.time()-t0>float(sys.argv[1]): return
        V=LC.get(i) or [v[:2] for v in X[i]['V']]; a,d=PO.get(i) or (X[i]['ra'],X[i]['dec'])
        if not any(q[6]=='decam' and V[0][0]-.12<q[4]<V[-1][0]+.12 for q in E.get(i,[])): return
        try: r=one(i,a,d,V,N.get(i,i))
        except Exception as e: print(N.get(i,i),repr(e)[:100],flush=True); return
        with lk: O[i]=json.loads(json.dumps(r))+([q for q in O.get(i,[]) if 'snr' in q and q['yr'] not in[round(z.get('yr',0),3) for z in r]] if only else []); json.dump(O,open(f,'w')); print(N.get(i,i),round(time.time()-t0),*O[i],sep='  ',flush=True)
    with TP(2) as p: list(p.map(job,only or sorted([i for i in E if i in LC or i in X],key=lambda i:min(v[1] for v in (LC.get(i) or X[i]['V'])))))
    print('END',flush=True)
