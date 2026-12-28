# Gaia DR4 coarse spectra per visit -> calibrated flux on one log-wavelength grid (400-980 nm). load(id) -> list of (year, n visits, flux, error) grouped within 12 days
import csv,sys,os,numpy as np; csv.field_size_limit(10**9); GX='F:/Clusters/gx/'
D=np.genfromtxt(GX+'TabulatedDispersionFunction-DR4-v461zv198u.csv',delimiter=',',skip_header=2); RB=np.load(GX+'bp_dr4_v461z-q15_response.npz')['data']; RR=np.load(GX+'rp_dr4_v198u-q18_response.npz')['data']
X=np.arange(np.log(400),np.log(985),.004); WL=np.exp(X); SPL=645.
def pw(b): c=1 if b=='bp' else 2; m=np.isfinite(D[:,c]); return np.interp(WL,D[m,0],D[m,c])
U={b:pw(b) for b in('bp','rp')}; J={b:abs(np.gradient(U[b],WL)) for b in U}; RS={'bp':np.interp(WL,RB[0],RB[1]),'rp':np.interp(WL,RR[0],RR[1])}
def arr(s): return np.array([float(x) if x not in('','null') else np.nan for x in s.strip('"[]() ').replace(';',',').split(',')])
def visits(i):
    V=[]
    for r in csv.DictReader(open(f'F:/Clusters/pn/exp/{i}.csv')):
        o={}
        for b in('bp','rp'):
            if not r.get(b+'_flux') or not r.get(b+'_obs_time'): continue
            p,F,E=arr(r[b+'_pseudo_wavelength']),arr(r[b+'_flux']),arr(r[b+'_flux_error'])
            if len(p)!=len(F): continue
            q=np.argsort(p); p,F,E=p[q],F[q],E[q]; g=np.isfinite(F)&np.isfinite(E)&(E>0)&(E<50*np.nanmedian(E)); 
            if g.sum()<35: continue
            k=J[b]/RS[b]; o[b]=(np.interp(U[b],p[g],F[g],np.nan,np.nan)*k,np.interp(U[b],p[g],E[g],np.nan,np.nan)*k); o['t']=2010+float(r[b+'_obs_time'])/365.25
        if 'bp' in o or 'rp' in o: V.append(o)
    return sorted(V,key=lambda o:o['t'])
def comb(L):   # error-weighted mean with one round of outlier rejection
    A=np.array([l[0] for l in L]); E=np.array([l[1] for l in L]); m=np.nanmedian(A,0)
    if len(A)>2: A=np.where(abs(A-m)>6*E+.5*abs(np.nanmedian(m)),np.nan,A)
    w=np.where(np.isfinite(A),1/E**2,0); s=w.sum(0); f=np.where(s>0,np.nansum(np.nan_to_num(A)*w,0)/np.maximum(s,1e-30),np.nan); return f,np.where(s>0,1/np.sqrt(np.maximum(s,1e-30)),np.nan)
def load(i,gap=12):
    V=visits(i); G=[]
    for v in V:
        if G and (v['t']-G[-1][0]['t'])*365.25<gap: G[-1].append(v)
        else: G.append([v])
    out=[]
    for g in G:
        b=[v['bp'] for v in g if 'bp' in v]; r=[v['rp'] for v in g if 'rp' in v]
        if not b or not r: continue
        (fb,eb),(fr,er)=comb(b),comb(r); ov=(WL>635)&(WL<662); f=np.where(WL<SPL,fb,fr); e=np.where(WL<SPL,eb,er); out.append((float(np.mean([v['t'] for v in g])),len(g),f,e))
    return out
