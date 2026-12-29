# light of all 49 jets with the lines marked -> evidence_1.png ... in the public folder
import json,csv,numpy as np; from search import *; from sheet2 import panel; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S=np.load('sp.npz'); Q=np.load('sdssv/sv.npz'); a=json.load(open('cand_sv.json')); si={str(i):k for k,i in enumerate(S['I'])}; qi={str(i):k for k,i in enumerate(Q['I'])}; R=list(csv.DictReader(open('jets.csv',encoding='utf8'))); O='REPO/jets/'; n=0
for s in range(0,len(R),13):
    P=R[s:s+13]; fig,ax=plt.subplots(len(P),1,figsize=(15,2.5*len(P)),squeeze=False)
    for x,r in zip(ax.ravel(),P):
        i=r['fermi_name']; d=r['light_from'].startswith('DESI'); D,k=(S,si[i]) if d else (Q,qi[a[i]['sid']]); z=float(r['redshift']); panel(x,D['F'][k].astype(float),D['V'][k].astype(float),z,T0,EL,AL,f"{i}   {r['counterpart']}   redshift {'at least ' if 'limit' in r['kind'] else ''}{z:.4f}{'  (probable)' if 'probable' in r['kind'] else ''}   light: {'DESI DR1' if d else 'SDSS-V'}")
        [t.set_clip_on(True) for t in x.texts]
        if 'limit' in r['kind']: x.set_xlim(2250,3300)
    ax.ravel()[-1].set_xlabel('wavelength at the source in angstroms.  Black: measured light divided by the smooth glow of the jet.  Red: the average old galaxy.  Green: gas that shines.  Violet: gas that absorbs.',fontsize=9)
    n+=1; plt.tight_layout(h_pad=.4); plt.savefig(O+f'evidence_{n}.png',dpi=75); plt.close(fig)
print(n)
