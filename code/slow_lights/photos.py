import numpy as np,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P='F:/Clusters/nova/holes/df/'; OUT='../../slow_lights/'
L=[('slow_ZTF19abdcamt_r','ZTF19abdcamt, June 2018'),('slow_ZTF19abydehy_r','ZTF19abydehy, December 2018'),('slow_ZTF20aboekxt_r446','ZTF20aboekxt, July 2018'),('slow_C19_r396','the same, a year later (July and August 2019)')]
z=np.load(P+L[0][0]+'.npz'); print({k:z[k].shape for k in z.files}); F,A=plt.subplots(4,3,figsize=(6.6,9.3))
for r,(n,t) in zip(A,L):
    z=np.load(P+n+'.npz'); k=z.files
    for a,m,h in zip(r,(z['a'] if 'a' in k else z[k[0]],z['b'] if 'b' in k else z[k[1]],z['d'] if 'd' in k else z[k[2]]),('while it shone','later','difference')):
        q=np.nanmedian(m); s=1.48*np.nanmedian(abs(m-q)); d=h=='difference'; a.imshow(m,origin='lower',cmap='gray',vmin=q-3*s,vmax=q+(12 if d else 25)*s); a.axis('off'); a.set_title((t+'\n' if h=='while it shone' else '\n')+h,fontsize=8.5,loc='left')
plt.tight_layout(pad=.5); plt.savefig(OUT+'photos.jpg',dpi=110,pil_kwargs=dict(quality=88))
