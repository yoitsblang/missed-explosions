# before/after test of an X-ray galaxy's core on public Dark Energy Camera photos.  auto.py [6 digits ...] -> dq/auto/<n>.json
# relative photometry only: everything is measured against the stars of the same chip; the other galaxies of the chip show how far a quiet galaxy strays
import sys,json,os,math,urllib.request,warnings,numpy as np; warnings.filterwarnings('ignore'); from scipy import ndimage as nd
sys.path.insert(0,'../../sn'); import noir,fz,fzn; A_='https://astroarchive.noirlab.edu/api/'; HD={'Content-Type':'application/json','User-Agent':'research script'}; os.makedirs('dq/auto',exist_ok=True)
HF='dq/hdu2.json'; HC=json.load(open(HF)) if os.path.exists(HF) else {}
def hdu(m,a,d):
    k=f'{m}_{a:.3f}'
    if k not in HC:
        b=json.dumps({"outfields":["md5sum","hdu:hdu_idx","hdu:ra_min","hdu:ra_max","hdu:dec_min","hdu:dec_max"],"search":[["md5sum",m]]}).encode()
        for t in range(3):
            try: r=json.loads(urllib.request.urlopen(urllib.request.Request(A_+'adv_search/find/?rectype=hdu&limit=100',b,HD),timeout=90).read())[1:]; break
            except Exception as e:
                if t==2: raise
        HC[k]=[q['hdu:hdu_idx'] for q in r if q.get('hdu:ra_min') and float(q['hdu:ra_min'])<a<float(q['hdu:ra_max']) and float(q['hdu:dec_min'])<d<float(q['hdu:dec_max'])]; json.dump(HC,open(HF+'.t','w')); os.replace(HF+'.t',HF)
    return HC[k]
class WCS:
    def __init__(s,h):
        s.a0,s.d0=math.radians(h['CRVAL1']),math.radians(h['CRVAL2']); s.M=np.array([[h['CD1_1'],h['CD1_2']],[h['CD2_1'],h['CD2_2']]]); s.I=np.linalg.inv(s.M); s.c=(h['CRPIX1']-1,h['CRPIX2']-1); s.p=[[float(h.get(f'PV{k}_{n}',1. if n==1 else 0.)) for n in range(11)] for k in (1,2)]
    def f(s,x,y):
        r=np.hypot(x,y); A=[1,x,y,r,x*x,x*y,y*y,x**3,x*x*y,x*y*y,y**3]; B=[1,y,x,r,y*y,x*y,x*x,y**3,y*y*x,y*x*x,x**3]; return sum(p*q for p,q in zip(s.p[0],A)),sum(p*q for p,q in zip(s.p[1],B))
    def sky(s,X,Y):
        u=s.M@np.array([np.asarray(X,float)-s.c[0],np.asarray(Y,float)-s.c[1]]); x,y=s.f(u[0],u[1]); x,y=np.radians(x),np.radians(y); r=np.hypot(x,y); c=np.arctan(r); sc=np.where(r>0,np.sin(c)/np.where(r>0,r,1),1); d=np.arcsin(np.cos(c)*math.sin(s.d0)+y*sc*math.cos(s.d0)); a=s.a0+np.arctan2(x*sc,math.cos(s.d0)*np.cos(c)-y*sc*math.sin(s.d0)); return np.degrees(a),np.degrees(d)
    def pix(s,ra,dec):
        a,d=np.radians(ra),np.radians(dec); c=math.sin(s.d0)*np.sin(d)+math.cos(s.d0)*np.cos(d)*np.cos(a-s.a0); X=np.degrees(np.cos(d)*np.sin(a-s.a0)/c); Y=np.degrees((math.cos(s.d0)*np.sin(d)-math.sin(s.d0)*np.cos(d)*np.cos(a-s.a0))/c); x,y=X.copy(),Y.copy()
        for _ in range(12): u,v=s.f(x,y); x=x+X-u; y=y+Y-v
        q=s.I@np.array([x,y]); return q[0]+s.c[0],q[1]+s.c[1]
def mom(I,x,y):
    X0,Y0=int(round(x)),int(round(y))
    if X0<14 or Y0<14 or X0>I.shape[1]-15 or Y0>I.shape[0]-15: return None
    c=I[Y0-12:Y0+13,X0-12:X0+13]
    if not np.isfinite(c).all() or c.max()>40000: return None
    Y,X=np.mgrid[-12:13,-12:13]; cx,cy,s2=x-X0,y-Y0,5.
    for _ in range(20):
        w=np.exp(-((X-cx)**2+(Y-cy)**2)/2/s2); T=(c*w).sum()
        if T<=0: return None
        cx,cy=(c*w*X).sum()/T,(c*w*Y).sum()/T; m=(c*w*((X-cx)**2+(Y-cy)**2)).sum()/T/2; s2=min(40,max(1,1/(1/m-1/s2) if m<s2 else 2*m))
        if abs(cx)>4 or abs(cy)>4: return None
    return s2,X0+cx,Y0+cy
def load(x,ra,dec):
    h=hdu(x[4],ra,dec)
    if not h: return None
    p=noir.chip(x[4],h[0]+1); I,H=fzn.chip(p); P=fz.hdus(p)[1][0][0]; I=I.astype(float); B=I[4:-4:8,4:-4:8]; bg=nd.median_filter(np.where(np.isfinite(B),B,np.nanmedian(B)),31); bg=nd.zoom(bg,(I.shape[0]/bg.shape[0],I.shape[1]/bg.shape[1]),order=1)[:I.shape[0],:I.shape[1]]; I-=bg; w=WCS(H); px,py=w.pix(np.array([ra]),np.array([dec]))
    if not(35<px[0]<I.shape[1]-36 and 35<py[0]<I.shape[0]-36) or not np.isfinite(I[int(py[0])-9:int(py[0])+10,int(px[0])-9:int(px[0])+10]).all(): return None
    return dict(t=x[0],f=x[1],e=x[2],I=I,w=w,zp=H.get('MAGZERO') or P.get('MAGZERO') or P.get('MAGZPT'),file=x[3])
def run(n,ra,dec,lo,nref=4,nl=14,O=None):
    seen={}
    for x in O:
        if x[1] in 'griz' and x[2]>=30: seen.setdefault('_'.join(x[3].split('_')[1:3]),[]).append(x)
    X=[sorted(v,key=lambda x:'v1' not in x[3])[0] for v in seen.values()]; OUT=dict(n=n,bands={})
    for b in 'gri':
        ref=sorted([x for x in X if x[1]==b and x[0]<'2019-08'],key=lambda x:-x[2]); lat=[x for x in X if x[1]==b and lo<=x[0]<'2022-12-31']; aft=[x for x in X if x[1]==b and x[0]>='2023']
        if not lat or not(ref or aft): continue
        byn={}; [byn.setdefault(x[0][:10],[]).append(x) for x in sorted(lat,key=lambda x:-x[2])]; nights=sorted(byn)
        if len(nights)>nl: nights=[nights[int(i)] for i in np.linspace(0,len(nights)-1,nl).round()]
        E=[]
        def take(L,k,tag):
            c=0
            for x in L:
                if c>=k: break
                try: e=load(x,ra,dec)
                except Exception as z: print('   fail',x[0],x[1],repr(z)[:60],flush=True); continue
                if e: e['tag']=tag; E.append(e); c+=1
            return c
        take(ref,nref,'before'); take(aft,2,'after')
        if not E: continue
        for d_ in nights: take(byn[d_],2,'during')
        if not any(e['tag']=='during' for e in E): continue
        # sources from the first before-photo with the best depth
        for e in E:
            I=np.nan_to_num(e['I']); s=1.48*np.median(abs(I[::7,::7])); G=nd.gaussian_filter(I,1.6); e['pk']=np.argwhere((G==nd.maximum_filter(G,11))&(G>3*s)); e['sg']=s
        R0=min([e for e in E if e['tag']!='during'],key=lambda e:-len(e['pk'])); I=R0['I']; S=[]
        for y,x in R0['pk']:
            m=mom(I,x,y)
            if m and I[int(y)-1:int(y)+2,int(x)-1:int(x)+2].mean()>4*R0['sg']: S.append(m)
        S=np.array(S); fl=np.array([I[int(y)-5:int(y)+6,int(x)-5:int(x)+6].sum() for _,x,y in S]); br=fl>np.percentile(fl,60); h,ed=np.histogram(S[br,0],np.arange(1,20,.25)); s0=ed[h.argmax()]+.12; s0=np.median(S[abs(S[:,0]-s0)<.6,0]); SR,SD=R0['w'].sky(S[:,1],S[:,2]); star=(abs(S[:,0]-s0)<max(.35,.08*s0))&(fl>np.percentile(fl[abs(S[:,0]-s0)<.6],35)); gal=S[:,0]>1.35*s0
        sp=np.hypot((SR-ra)*math.cos(math.radians(dec)),SD-dec)*3600; 
        ra_=np.r_[ra,SR[sp>3]]; de_=np.r_[dec,SD[sp>3]]; st=np.r_[False,star[sp>3]]; ga=np.r_[False,gal[sp>3]]; F0=np.r_[0,fl[sp>3]]
        for e in E:
            x,y=e['w'].pix(ra_,de_); M=[(i,mom(e['I'],x[i],y[i])) for i in np.nonzero(st)[0][:400]]; M=[(i,m) for i,m in M if m and abs(m[1]-x[i])<3 and abs(m[2]-y[i])<3]
            if len(M)<8: e['s2']=99; continue
            e['s2']=float(np.median([m[0] for _,m in M])); dx,dy=np.median([m[1]-x[i] for i,m in M]),np.median([m[2]-y[i] for i,m in M]); e['P']=(x+dx,y+dy); e['fw']=2.355*e['s2']**.5*.263
        E=[e for e in E if e['s2']<60 and e['fw']<2.0]
        if not any(e['tag']!='during' for e in E) or not any(e['tag']=='during' for e in E): print('  ',b,'no usable pair'); continue
        T={}; smax=max(e['s2'] for e in E)+.05; Rr=5; V=[]
        for e in E:
            m=~np.isfinite(e['I']); J=nd.gaussian_filter(np.where(m,0,e['I']),max(.05,smax-e['s2'])**.5); mm=nd.binary_dilation(m,iterations=2); v=np.full(len(ra_),np.nan)
            for i,(x,y) in enumerate(zip(*e['P'])):
                if not(st[i] or ga[i] or i==0): continue
                X0,Y0=int(round(x)),int(round(y))
                if X0<32 or Y0<32 or X0>J.shape[1]-33 or Y0>J.shape[0]-33 or mm[Y0-8:Y0+9,X0-8:X0+9].any(): continue
                c=J[Y0-30:Y0+31,X0-30:X0+31]; Y,X_=np.mgrid[-30:31,-30:31]; rr=np.hypot(X_-(x-X0),Y-(y-Y0)); w=np.clip(Rr+.5-rr,0,1); v[i]=(c*w).sum()-np.median(c[(rr>20)&(rr<30)])*w.sum()
            V.append(v)
        V=np.array(V); V[V<=0]=np.nan; q=np.array([e['tag']!='during' for e in E]); base=np.nanmedian(V[q]/np.nanmedian(V[q]/V[np.argmax(q)],axis=1)[:,None],axis=0)
        for it in range(3):
            k=np.array([np.nanmedian((v/base)[st]) for v in V]); N=V/k[:,None]; base=np.nanmean(N[q],axis=0)
        tf=base[0]; rowz=[]
        for j,e in enumerate(E):
            bb=np.nanmean(N[q&(np.arange(len(E))!=j)],axis=0) if q[j] and q.sum()>1 else base; D=N[j]/bb-1; c=D[ga&np.isfinite(D)&(base>.35*tf)&(base<4*tf)]; s_=D[st&np.isfinite(D)&(base>.35*tf)&(base<20*tf)]; z=e['zp']; ujy=float((N[j][0]-bb[0])*k[j]/1*10**(-.4*(float(z)-23.9))) if z else None
            sc=float(1.48*np.median(abs(c-np.median(c)))) if len(c)>5 else None
            rowz.append(dict(t=e['t'],tag=e['tag'],exp=e['e'],seeing=round(e['fw'],2),change=float(D[0]) if np.isfinite(D[0]) else None,ctl=int(len(c)),ctl_med=float(np.median(c)) if len(c) else None,ctl_sc=sc,more=int((abs(c-np.median(c))>=abs(D[0]-np.median(c))).sum()) if len(c) else None,star_sc=float(1.48*np.median(abs(s_-np.median(s_)))) if len(s_)>5 else None,extra_ujy=ujy,file=e['file']))
        OUT['bands'][b]=rowz; print('  ',b,'before/after',int(q.sum()),'during',int((~q).sum()),flush=True)
        for r in sorted(rowz,key=lambda r:r['t']): print('     ',r['t'],r['tag'],'%.0fs'%r['exp'],'%.1f"'%r['seeing'],'change %+.3f'%r['change'] if r['change'] is not None else 'change -','| galaxies %s med %+.3f sc %.3f, as large %s'%(r['ctl'],r['ctl_med'] or 0,r['ctl_sc'] or 9,r['more']),'| stars %.3f'%(r['star_sc'] or 9),'extra %.1f uJy'%r['extra_ujy'] if r['extra_ujy'] is not None and r['change'] is not None else '',flush=True)
    json.dump(OUT,open(f'dq/auto/{n}.json','w')); return OUT
if __name__=='__main__':
    O=json.load(open('dec.json')); S1=json.load(open('scan1.json')); T=json.load(open('tab.json')); T.sort(key=lambda t:(t['known'],t['p0'])); a=sys.argv[1:]
    for t in T:
        k=t['n'].split('J')[1]
        if k not in O or (a and not any(k.startswith(z) for z in a)) or (not a and os.path.exists(f'dq/auto/{k}.json')): continue
        lo='2019-10' if t['c1']>5 else (S1.get(t['n']) or ['2020-03'])[0][:7]; print('==',k,'KNOWN' if t['known'] else '','%.0f(%.0f)'%(t['counts'],t['c1']),'r %.1f'%t['r'],flush=True)
        try: run(k,t['ra'],t['dec'],lo,O=O[k])
        except Exception as e: import traceback; print('  ERROR',repr(e)[:200],traceback.format_exc()[-300:],flush=True)
    print('END')
