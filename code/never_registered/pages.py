# evidence pages: 40 per page, in the order of the list.  pages.py list.csv probable
import sys,json,csv,os,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
P='F:/Clusters/nova/unrep/'; Q=P+'out/'; L=list(csv.DictReader(open(Q+sys.argv[1],encoding='utf8'))); C=5; N=40; n=0
plt.rcParams['font.family']='DejaVu Sans'
for p in range(0,len(L),N):
    I=L[p:p+N]; r=-(-len(I)//C); F,A=plt.subplots(r,2*C,figsize=(22,2.15*r+.3),gridspec_kw=dict(width_ratios=[2.5,1]*C),squeeze=False); [a.axis('off') for a in A.flat]
    for j,x in enumerate(I):
        o=x['ztf_object']; a,b=A[j//C,2*(j%C):2*(j%C)+2]; a.axis('on'); J=json.load(open(P+f'd/{o}.json')); y=[]
        for fid,k in((3,'#c9a227'),(1,'#2a9d50'),(2,'#d1495b')):
            D=[q for q in J['det'] if q['fid']==fid and q['isdiffpos'] in(1,'1','t')]; a.errorbar([q['mjd'] for q in D],[q['magpsf'] for q in D],[q['sigmapsf'] for q in D],fmt='o',color=k,ms=2.6,lw=.7); y+=[q['magpsf'] for q in D]
            U=[z for z in J['non'] if z[1]==fid and z[2] and z[2]>18.5]; a.plot([z[0] for z in U],[z[2] for z in U],'v',color=k,ms=2,alpha=.35)
        t=[q['mjd'] for q in J['det']]; a.set_xlim(min(t)-35,max(t)+35); a.set_ylim(21.3,min(y)-.25); a.tick_params(labelsize=6.5,length=2); [a.spines[s].set_visible(False) for s in('top','right')]
        a.set_title(f"{o}  {x['brightest_seen']}"+('  (G)' if x['also_in_Garretson_2021']=='yes' else '')+('  (V)' if x['also_in_van_Velzen_2024']!='no' else '')+('  (A)' if x['also_in_Anilkumar_2026']!='no' else ''),fontsize=8.5,loc='left')
        f=P+f'pic/{o}.jpg'
        if os.path.exists(f):
            im=Image.open(f); w=im.size[0]; b.imshow(im); c=w/2; b.plot([c-w*.1,c-w*.045],[c,c],'w-',lw=1.1); b.plot([c,c],[c-w*.1,c-w*.045],'w-',lw=1.1)
    n+=1; plt.tight_layout(pad=.4); plt.savefig(Q+f'{sys.argv[2]}_{n:02d}.jpg',dpi=80,pil_kwargs=dict(quality=80)); plt.close(); print(n,I[0]['ztf_object'],I[-1]['ztf_object'],os.path.getsize(Q+f'{sys.argv[2]}_{n:02d}.jpg')//1000,'kB',flush=True)
