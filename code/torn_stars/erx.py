# every flare I know (mine + all of Anilkumar) against eRASS1: X-ray source within 3 sigma, softness, time since the flare.  erx.py -> erx.json
import json,glob,math,numpy as np,csv
P='../../unrep/'; A=[]
for f in sorted(glob.glob('ero/ra_*.tsv')):
    for r in csv.DictReader(open(f),delimiter='\t'):
        try: A.append([float(r[k].strip() or 'nan') for k in('RA_ICRS','DE_ICRS','posErr','MJD','EXTLike','DetLike0','MLcts1','MLFlux1','MLctsP1','MLctsP2','MLctsP3','MLctsP4')]+[r['IAUName'].strip()])
        except Exception: pass
X=np.array([a[:12] for a in A]); N=[a[12] for a in A]; i=np.argsort(X[:,1]); X=X[i]; N=[N[k] for k in i]; print('X-ray sources',len(X))
L={}
for o,v in json.load(open(P+'shape.json')).items(): L[o]=(v['ra'],v['dec'],'mine')
for o,r in json.load(open(P+'anil.json')).items(): L[o]=(float(r['RA']),float(r['DEC']),r.get('classification') or 'unk',r.get('TNS_Name'))
LF={x['oid']:x['firstmjd'] for x in json.load(open(P+'left.json'))}; R=[]
for o,v in L.items():
    a,d=v[:2]; j,k=np.searchsorted(X[:,1],[d-.005,d+.005]); Y=X[j:k]; s=np.hypot((Y[:,0]-a)*math.cos(math.radians(d)),Y[:,1]-d)*3600; m=np.where(s<np.minimum(3*Y[:,2],15))[0]
    for q in m: y=Y[q]; R.append(dict(o=o,kind=v[2],tns=v[3] if len(v)>3 else None,sep=round(float(s[q]),1),err=round(float(y[2]),1),mjd=float(y[3]),like=round(float(y[5]),1),cts=round(float(y[6]),1),flux=float(y[7]),p=[round(float(t),1) for t in y[8:12]],first=LF.get(o),name=N[j+q],ra=a,dec=d))
json.dump(R,open('erx.json','w'),indent=0); print('flares',len(L),'with an X-ray source',len(R))
soft=lambda r:(np.nan_to_num(r['p'][2])+np.nan_to_num(r['p'][3]))/max(1e-3,sum(np.nan_to_num(r['p'])))
for r in sorted(R,key=soft):
    if soft(r)<.15 and r['cts']>5: print(r['o'],r['kind'],r['tns'],'sep',r['sep'],'err',r['err'],'cts',r['cts'],'bands',r['p'],'like',r['like'],'flux %.1e'%r['flux'],'first',r['first'] and round(2018+(r['first']-58119)/365.25,2),r['name'])
