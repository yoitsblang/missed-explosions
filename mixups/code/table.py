"""every wrong distance behind the page, one row each -> misread_distances.csv"""
import csv,numpy as np
from pairs import load,P,PV
R='../../'; O=[]
def add(reader,name,ra,dec,spec,zt,zw,w,src):
    lr=np.log((1+zw)/(1+zt)); d=abs(lr-PV); i=int(d.argmin()); hit=d[i]<w
    O.append([reader,name,ra,dec,spec,zt,zw,'%.4f'%np.exp(lr),P[i][1] if hit else '',P[i][2] if hit else '','%.4f'%np.exp(P[i][0]) if hit else '',src]); return hit
H={}
for f,c,nm in(('pipe.csv','z_pipe','computer program (SDSS pipeline)'),('qn.csv','z_qn','neural network (QuasarNET)')):
    a,b,L=load(f,c); H[nm]=[add(nm,r['sdss_name'],r['ra'],r['dec'],'%s-%s-%s'%(r['plate'],r['mjd'],r['fiberid']),float(r['z_vi']),float(r[c]),.006,'SDSS DR16Q') for r in L]
C=list(csv.DictReader(open(R+'quasar_distances/corrected_quasars.csv',encoding='utf8'))); k=C[0].keys(); n=[x for x in k if x in('name','Name','object')][0]; ra=[x for x in k if x.lower().startswith('ra')][0]; de=[x for x in k if x.lower().startswith('de')][0]
t=lambda x:abs(np.log((1+float(x['z_published']))/(1+float(x['z_new']))))
H['people (old surveys)']=[add('people (old surveys)',x[n],x[ra],x[de],'',float(x['z_new']),float(x['z_published']),.012,'Milliquas v8; see quasar_distances') for x in C]
for a,h in H.items(): print(a,len(h),'on a pair %.1f%%'%(100*np.mean(h)))
with open('misread_distances.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow('reader,name,ra_deg,dec_deg,plate_mjd_fiber,redshift_right,redshift_read,stretch_ratio,true_line,taken_for,line_ratio,source'.split(',')); w.writerows(O)
print(len(O),'rows'); print(len({o[1] for o in O}),'names')
import collections; T=collections.Counter((o[0][:8],o[8],o[9]) for o in O if o[8]); G=collections.Counter((o[8],o[9]) for o in O if o[8])
with open('mixup_counts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['true_line','taken_for','people','computer_program','neural_network']); [w.writerow([a,b,T[('people (',a,b)],T[('computer',a,b)],T[('neural n',a,b)]]) for (a,b),_ in G.most_common()]
