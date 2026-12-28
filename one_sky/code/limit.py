import sys; sys.argv=['x','p600','x']
import json,csv,numpy as np,std; std.mode='p600'
from dip import *
o,p,r,e,N,z,two=prep(sample()); D,V=fit(r,e,N,z,two); rng=np.random.default_rng(5); Vi=np.linalg.inv(V)
# upper limit on the size: posterior with a flat prior per direction and size
G=rng.normal(size=(400000,3)); G/=np.linalg.norm(G,axis=1)[:,None]; A=rng.uniform(0,.3,400000); X=A[:,None]*G; q=np.einsum('ij,jk,ik->i',X-D,Vi,X-D); w=np.exp(-.5*(q-q.min())); i=np.argsort(A); c=np.cumsum(w[i])/w.sum(); print('size below (95%%) %.3f mag = %.1f%% in the Hubble constant'%(A[i][np.searchsorted(c,.95)],A[i][np.searchsorted(c,.95)]*np.log(10)/5*100))
for n,a0,s,l,b in CL: a,v=fit(r,e,N,z,two,lb(l,b)); print(n,'95%% upper limit along the arrow %.3f'%(a[0]+1.645*v[0,0]**.5))
def ang(a,b): return np.degrees(np.arccos(np.clip(a@b/np.linalg.norm(a)/np.linalg.norm(b),-1,1)))
print('angle to celestial pole %.0f, ecliptic pole %.0f'%(ang(D,np.array([0,0,1.])),ang(D,np.array([0,-np.sin(np.radians(23.4393)),np.cos(np.radians(23.4393))]))),[f'{n[:9]} {ang(D,lb(l,b)):.0f}' for n,_,_,l,b in CL])
W=[]; R=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]])
for x,rr,ee,n,zz in zip(o,r,e,N,z):
    s=S[x['id']]; g=R@n; v=np.array(x['cov']); W.append([s['name'],x['id'],round(s['ra'],5),round(s['dec'],5),round(float(np.degrees(np.arctan2(g[1],g[0]))%360),2),round(float(np.degrees(np.arcsin(g[2]))),2),x['ty'],s['z'],{'galaxy':'measured galaxy'}.get(s['zq'],'register, rough' if s['zq']=='register' else 'register'),round(float(zz),5),round(x['ebv'],3),len(x['ph']),{'':'Gaia only','ztf':'ZTF alerts','pan':'Pantheon+','osc':'Open Supernova Catalog'}[x['dsrc']],round(x['mB'],3),round(2.5*v[1][1]**.5,3),round(x['x1'],2),round(v[2][2]**.5,2),round(x['c'],3),round(v[3][3]**.5,3),round(float(rr),3),round(float(ee),3)])
W.sort(key=lambda w:w[2])
with open('one_sky.csv','w',newline='',encoding='utf8') as f: c=csv.writer(f); c.writerow('name gaia_dr4 ra_deg dec_deg gal_l gal_b type z_sun z_source z_cmb dust_ebv gaia_nights date_from mB mB_err x1 x1_err colour colour_err brightness_left_over_mag total_err_mag'.split()); c.writerows(W)
print(len(W),W[0])
