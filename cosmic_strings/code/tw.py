import numpy as np,glob,os,sys
def rd(I,keys=None):
    O=[]
    for i in I:
        f=f'DATA/cracks/pairs/{i:04d}.npz'
        if os.path.exists(f):
            z=np.load(f,allow_pickle=True); O.append({k:z[k] for k in z.files if k not in('H','cu','cc','hs','n0','n') and not k.startswith('g_')}); O[-1]['part']=np.full(len(z['ra']),i,'i2')
    return {k:np.concatenate([o[k] for o in O]) for k in O[0]}
SV=.024;SN=.115
def diff(D):
    # differences between the two members in units of their expected error
    r={}
    v1,v2=D['flux_vis_2fwhm_aper_a'],D['flux_vis_2fwhm_aper_b']; m1,m2=23.9-2.5*np.log10(np.clip(v1,1e-4,None)),23.9-2.5*np.log10(np.clip(v2,1e-4,None)); r['m']=(m1+m2)/2; r['dm']=m1-m2; r['sm']=1.0857*np.hypot(SV/v1,SV/v2)
    for b in 'yjh':
        n1,n2=D[f'flux_{b}_2fwhm_aper_a'],D[f'flux_{b}_2fwhm_aper_b']; r['c'+b]=n1/v1-n2/v2; r['sc'+b]=np.sqrt((SN/v1)**2+(SN/v2)**2+(n1*SV/v1**2)**2+(n2*SV/v2**2)**2); r['q'+b]=(n1/v1+n2/v2)/2
    r['dt']=-2.5*np.log10(np.clip(D['flux_detection_total_a'],1e-4,None)/np.clip(D['flux_detection_total_b'],1e-4,None)); r['da']=np.log(D['semimajor_axis_a']/D['semimajor_axis_b']); r['df']=np.log(np.clip(D['fwhm_a'],.01,None)/np.clip(D['fwhm_b'],.01,None)); r['dmu']=D['mumax_minus_mag_a']-D['mumax_minus_mag_b']
    e1,e2=D['ellipticity_a'],D['ellipticity_b']; p1,p2=np.radians(D['position_angle_a']),np.radians(D['position_angle_b']); r['de']=np.hypot(e1*np.cos(2*p1)-e2*np.cos(2*p2),e1*np.sin(2*p1)-e2*np.sin(2*p2)); r['e']=(e1+e2)/2; return r
if __name__=='__main__':
    D=rd(range(0,768,20)); r=diff(D); print(len(D['ra']),'pairs'); ok=r['m']<24.5; print('mean<24.5',ok.sum())
    for lo,hi in((.35,.7),(.7,1),(1,1.5),(1.5,2),(2,3),(3,4)):
        k=ok&(D['s']>lo)&(D['s']<hi); q=lambda x:np.nanpercentile(x[k],[16,50,84]).round(2)
        print(lo,hi,k.sum(),'dm',q(r['dm']),'cY',q(r['cy']/np.hypot(r['scy'],.07*r['qy'])),'da',q(r['da']),'df',q(r['df']),'dmu',q(r['dmu']),'de',q(r['de']),'sameparent',D['same_parent'][k].mean().round(2),'ptlike',np.nanmean(D['point_like_prob_a'][k]>.5).round(2))
