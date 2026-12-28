# Gaia DR4 single positions: read, linear solution, residual against orbit model
import csv,numpy as np
def rd(F):
    o=[]
    p=lambda s:[None if x.strip() in('NaN','','null') else (x.strip()=='true' if x.strip() in('true','false') else float(x)) for x in s.strip('()').split(',')]
    for r in csv.DictReader(open(F)):
        if not r['parallax_factor_al'] or not r['centroid_pos_al']: continue
        T,ps,cf,w,e,u=[p(r[k]) for k in('obs_time_tcb','scan_pos_angle','colour_factor_al','centroid_pos_al','centroid_pos_error_al','used_by_agis_al')]; pf=float(r['parallax_factor_al'])
        bc=float(r['obs_time_bary_corr'] or 0)/86400e9
        for i in range(len(T)):
            if u[i] and w[i] is not None and e[i]: o.append((55197+T[i]/86400e9+bc,np.radians(ps[i]),pf,cf[i],w[i],e[i],int(r['transit_id'])%2**31))
    return np.array(o)
D=rd('g_EPOCH_ASTROMETRY.csv'); t,psi,pf,cf,w,e,tr=D.T; ty=(t-57936.375)/365.25  # 2017.5
exn=.0
BL=np.c_[np.sin(psi),np.cos(psi),np.sin(psi)*ty,np.cos(psi)*ty,pf,cf]
def lin(extra=None,jit=.03,scale=1.,y=None):
    y=w if y is None else y; s=np.hypot(e,jit); A=BL if extra is None else np.c_[BL,extra]; c,_,_,_=np.linalg.lstsq(A/s[:,None],y/s,rcond=None); r=(y-A@c)/s; return c,r,np.linalg.inv((A/s[:,None]).T@(A/s[:,None]))
if __name__=='__main__':
    c,r,C=lin(); print('n',len(t),'years',ty.min()+2017.5,ty.max()+2017.5,'straight path chi2 %.0f'%(r**2).sum(),'plx %.3f pm %.3f %.3f'%(c[4],c[2],c[3]))
    q=np.c_[np.sin(psi)*ty**2/2,np.cos(psi)*ty**2/2]; c,r,C=lin(q); print('+ curve chi2 %.0f acc'%(r**2).sum(),c[6:],np.sqrt(np.diag(C))[6:])
    q=np.c_[q,np.sin(psi)*ty**3/6,np.cos(psi)*ty**3/6]; c,r,C=lin(q); print('+ jerk chi2 %.0f'%(r**2).sum(),c[4:],np.sqrt(np.diag(C))[4:])
