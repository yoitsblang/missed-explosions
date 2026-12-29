import json,glob,numpy as np,sys; from ang import tile; from scipy.spatial import cKDTree; import collections
import sys; sys.path.insert(0,"DATA/glow"); from hpx import *
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
T=[json.loads(l) for f in glob.glob('out/c_*.jsonl') for l in open(f)]; C=[dict(c,l=t['l'],b=t['b']) for t in T for c in t['c']]; K=json.load(open('../pn/known2.json')); kn=[k[0] for k in K]; kr=np.array([k[1] for k in K]); kd=np.array([k[2] for k in K]); kt=cKDTree(V(kr,kd)); cr=np.array([c['ra'] for c in C]); cd=np.array([c['de'] for c in C]); ct=cKDTree(V(cr,cd)); AS=np.pi/648000
if __name__=='__main__':
    done=set(t['tile'] for t in T); n,y,x=tile(kr,kd); ins=np.array([a in done for a in n]); print('tiles',len(T),'candidates',len(C),'both',sum(c['m']=='both' for c in C),'known objects inside',ins.sum()); fam=np.array([s.split()[0] for s in kn])
    for f,m in collections.Counter(fam[ins]).most_common(14):
        i=np.nonzero(ins&(fam==f))[0]; d,j=ct.query(V(kr[i],kd[i])); h=d<45*AS; d2,_=ct.query(V((kr[i]+.1)%360,kd[i])); print(f,m,'found within 45": %d'%h.sum(),'by luck (shifted): %d'%(d2<45*AS).sum())
    d,j=kt.query(V(cr,cd)); b=np.array([c['m']=='both' for c in C]); q=np.array([min(c['zp'],c['zb']) for c in C]); ew=np.array([c['B']/(c['cb']+.05) for c in C])
    for t in (4,5,6,8,10,15): s=b&(q>t); print('min z >',t,'cands',s.sum(),'near known (45")',(d[s]<45*AS).sum(),'with line>half continuum',(s&(ew>.5)).sum())
    o=np.nonzero(b&(d>90*AS))[0]; o=o[np.argsort(-q[o])][:25]
    for i in o: c=C[i]; print(c['ra'],c['de'],'l %.1f b %.1f'%(c['l'],c['b']),'z',c['zp'],c['zb'],'line',c['P'],c['B'],'cont',c['cp'],c['cb'],'bg',c['Kp'],c['Kb'],'nearest known',kn[j[i]][:28],'%.0f"'%(d[i]/AS))
    print('--- ratio test'); R=np.array([c['B']/max(c['P'],1e-3) for c in C]); nb=b&(d<30*AS); print('known ones: ratio 5-50-95%',np.round(np.percentile(R[nb&(q>6)],[5,25,50,75,95]),2),'n',(nb&(q>6)).sum()); fb=b&(d>120*AS); print('others z>6: ',np.round(np.percentile(R[fb&(q>6)],[5,25,50,75,95]),2),(fb&(q>6)).sum())
    eb=np.array([ecl(c['ra'],c['de'])[1] for c in C]); lowr=fb&(q>8)&(R<1)
    from collections import Counter; print('low-ratio ones by distance from the zodiac (0-20-40-60-90):',np.histogram(abs(eb[lowr]),[0,20,40,60,90])[0],'tiles there',np.histogram(abs(np.array([ecl(*nest2ang(32,np.array([t['tile']])))[1][0] for t in T])),[0,20,40,60,90])[0])
    g=b&(R>1.1)&(R<25)
    for t in (4,5,6,8,10): s=g&(q>t); print('ratio ok, min z>',t,s.sum(),'known 45"',(s&(d<45*AS)).sum(),'known 5\'',(s&(d<300*AS)).sum())
    o=np.nonzero(g&(q>5)&(d>45*AS))[0]; o=o[np.argsort(-q[o])][:40]
    for i in o: c=C[i]; print(c['ra'],c['de'],'l %.1f b %.1f'%(c['l'],c['b']),'z',c['zp'],c['zb'],'line',c['P'],c['B'],'r %.1f'%R[i],'cont',c['cp'],c['cb'],'bg',c['Kb'],kn[j[i]][:24],'%.0f"'%(d[i]/AS))
