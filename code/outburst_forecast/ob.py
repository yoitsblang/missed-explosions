# outbursts and coverage of each dwarf nova from ALeRCE light curves
import json,glob,os,numpy as np
def load(o):
    d=json.load(open(f'lc/{o}.json'));P=[]
    for t,f,m,s,mc,e,dn in d['det']:
        if f not in(1,2): continue
        pos=s in(1,'1','t'); P.append((t,f,m if pos else 99.,pos))          # difference brightness: new light only
    N=[(t,f,l) for t,f,l in d['non'] if f in(1,2)]
    return sorted(P),sorted(N)
def bursts(P,N,q=None):                         # an outburst = new light brighter than thr, separated by > gap days
    b=[(t,m) for t,f,m,p in P if p and m<90]
    if len(b)<8: return None
    m=np.array([x[1] for x in b]);pk=np.percentile(m,5);thr=pk+1.5       # within 1.5 mag of the usual top
    hi=[x for x in b if x[1]<thr];E=[]
    for t,mm in hi:
        if E and t-E[-1][1]<10: E[-1][1]=t;E[-1][2]=min(E[-1][2],mm);E[-1][3]+=1
        else: E.append([t,t,mm,1])
    ob=np.unique(np.concatenate([[int(t) for t,_,l in N if l>thr],[int(x[0]) for x in P]]).astype(int))   # nights on which a burst would have been seen
    return dict(thr=float(thr),pk=float(pk),E=E,obs=ob.tolist())
if __name__=='__main__':
    R={}
    for f in glob.glob('lc/*.json'):
        o=os.path.basename(f)[:-5];r=bursts(*load(o))
        if r: R[o]=r
    json.dump(R,open('ob.json','w'));n=[len(r['E']) for r in R.values()];print(len(R),np.percentile(n,[5,25,50,75,95]))
    g=[np.median(np.diff([e[0] for e in r['E']])) for r in R.values() if len(r['E'])>4];print('median spacing',np.percentile(g,[5,25,50,75,95]).round(0))
    print('observed nights per year',np.percentile([len(r['obs'])/7.5 for r in R.values()],[5,50,95]).round(0)); print('last night',max(r['obs'][-1] for r in R.values()))
