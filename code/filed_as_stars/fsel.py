# verdicts for the misfiled stars -> sr/fsel.json ; names F1.. stay fixed in sr/fnames.json
import json,os,sys,math; sys.path.append('F:/Clusters/nova/holes'); import absm,brt
P='F:/Clusters/nova/holes/sr/'
def good(x): return bool(x) and x.get('k')=='ok' and x['sn']>=7 and x.get('fw') and 1.0<=x['fw']<=3.6 and x['neg']<max(5,.35*x['sn']) and x.get('e') is not None and math.hypot(x['e'],x['n'])<=2.5
gx=lambda L:any(max(q for q in(s[2],s[4],-9) if q is not None)>.1 and min(q for q in(s[2],s[4],9) if q is not None)>-.2 for s in L if s[0]<=1.5) or (not any(s[0]<=1.5 and (s[1] or s[3]) for s in L) and any((s[4] or s[2] or 0)>.1 for s in L))   # Pan-STARRS: psf minus Kron magnitude = extended
pmag=lambda x:round(x['mag']-.26,2)   # the fitted bell shape misses the outer light: total = 1.27 times the fit (median of 31 bright dots, aperture 5 pixels)
def all():
    O={o['id']:o for o in json.load(open(P+'pool.json'))}; R=json.load(open(P+'shape.json')); C=json.load(open(P+'cand.json')); H=json.load(open(P+'listed.json')); X=json.load(open(P+'cross2.json')); B=json.load(open(P+'brt.json')); E=json.load(open(P+'eye.json')) if os.path.exists(P+'eye.json') else {}; S=json.load(open(P+'simbad.json')); WI=json.load(open(P+'../wise.json')); XT=json.load(open(P+'ext.json')); AS=set(S.get('_asked2',[])); absm.G=None; out=[]
    for i in C:
        o,r=O[i],R[i]; f=P+f'../df/{i}.json'; x=json.load(open(f)) if os.path.exists(f) else None; h=absm.host(i); why=None
        if i in H: why='in a list: '+H[i][0]
        elif any(b[0]<10.5 for b in B.get(i,[])): why='glare of a bright star'
        elif i not in X: why='WAIT lists'
        elif i not in AS: why='WAIT SIMBAD'
        elif any(z[0]=='aavsovsx' and not z[2].startswith('ZTF J') and z[1]<3 for z in X[i]): why='known variable star: '+' '.join([z for z in X[i] if z[0]=='aavsovsx' and not z[2].startswith('ZTF J')][0][2:]).replace(' null','')
        elif any(z[0]=='milliquas' for z in X[i]): why='known active core: '+[z for z in X[i] if z[0]=='milliquas'][0][2]
        elif any(z[2] in('QSO','AGN','Sy1','Sy2','SyG','BLL','Bla','rG','CV*','No*') for z in S.get(i,[]) if z[0]<3): why='SIMBAD: '+str([z for z in S[i] if z[0]<3][0][1:3])
        elif brt.ghost(B.get(i,[])) and O[i]['T']==6: why='camera ghost of a bright star'
        elif WI.get(i) and None not in WI[i][:2] and WI[i][2]<=.15 and WI[i][0]-WI[i][1]>=.6: why='the galaxy has the infrared colour of an active core (WISE W1-W2 = %.2f)'%(WI[i][0]-WI[i][1])
        elif E.get(i)!='ok': why=E.get(i,'WAIT look by eye')
        elif r['k']!='single' or r['sn']<8: why='weak or too short a light curve'
        elif x is None: why='WAIT pictures'
        elif x['k']!='ok': why='no pictures to compare'
        elif not good(x): why='no sharp new point of light in the pictures'
        elif not(h and h['R']<=4 and h['psf']>.8) and i not in XT: why='WAIT galaxy or star'
        elif not(h and h['R']<=4 and h['psf']>.8) and not gx(XT[i]): why='the object there looks like a point, so an outburst of a star of our own galaxy is possible'
        m=pmag(x) if x and good(x) else r.get('mp'); z=h and h['R']<=4 and h['z'] and h['z']>.005 and h['z']; A=round(min(m,r['mp'])-absm.dm(z),1) if z else None; odd=A if A is not None and h['q']=='phot' and not -21<=A<=-16 else None; A=None if odd is not None else A   # an estimated distance that gives an impossible brightness is not used
        out.append(dict(id=i,ra=o['ra'],dec=o['dec'],o=o,r=r,x=x,h=h,A=A,odd=odd,why=why,vsx=next((v for v in X.get(i,[]) if v[0]=='aavsovsx' and v[1]<1.5),None)))
    return out
if __name__=='__main__':
    import collections,numpy as np
    V=all(); print(len(V),collections.Counter((v['why'] or 'IN').split(':')[0] for v in V).most_common()); I=[v for v in V if not v['why']]; c=[v['x']['core'] for v in I if v['x'].get('core') is not None]
    if I: print('in',len(I),'offset from the core',np.percentile(c,[10,25,50,75,90]).round(2),'closer than 0.25"',sum(q<.25 for q in c),'true brightness',np.percentile([v['A'] for v in I if v['A']],[5,25,50,75,95]).round(1),'with distance',sum(v['A'] is not None for v in I)); print('S/N',np.percentile([v['x']['sn'] for v in I],[0,25,50,75]))
