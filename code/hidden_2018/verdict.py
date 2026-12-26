# final decision per selected hole: 'in' or the reason why it goes to the less certain list
import json,absm,os,hsum
P='F:/Clusters/nova/holes/'
def all():
    U=json.load(open(P+'sel.json')); E=json.load(open(P+'eye.json')); S=json.load(open(P+'cross.json')); N1=json.load(open(P+'hnames.bak_r1.json')); E2=json.load(open(P+'eye2.json')); R2=json.load(open(P+'r2.json')); Q=json.load(open(P+'pos.json')); absm.G=None; out=[]
    for u in U:
        o=u['oid']; h=absm.host(o); w=u['w']; why=None; m=absm.snmag(u['f']); mh=min(x['mag'] for x in w['H']); A=round(min(m or 99,mh)-absm.dm(h['z']),1) if h and h['z'] and h['z']>.005 and h['R']<=4 else None
        if o in E and E[o]!='ok': why=E[o]
        elif S.get(o,'FAIL'): why='star or active core catalogue: '+S.get(o,'not asked')[-60:]
        elif any(x[5]=='True' for x in Q.get(o,[])): why='ZTF also has it as new light'
        elif h is None or h['R']>4:
            if E.get(o)!='ok' and not (h is None and w['gr'] and 0<w['gr']<20.5 and w['gd']<8): why='no galaxy of sufficient size at the spot in the catalogue'
        elif h['r']>21: why='galaxy fainter than magnitude 21'
        if o not in N1:   # second round (25 Dec 2026): needs a dot on the photos; checks in r2.json
            r=R2.get(o); st=hsum.state(hsum.get(o)); why=None; wi=r and r['wise']
            if o in E and E[o]!='ok': why=E[o]
            elif st!='dot' or not r: why={'weak':'the dot on the photos is weak','odd':'the difference of the photos is not clean','dot elsewhere':'the dot on the photos is not at the spot'}.get(st,'no photos to compare')
            elif o in E2: why=E2[o]
            elif r['mine']: why='already published as '+r['mine'][0][0].split(':')[1]+' (filed_as_stars)'
            elif any(x[0]=='milliquas' for x in r['xm']): why='active core (Milliquas)'
            elif any(' UG' in ' '+x[3] or x[3].startswith('UG') for x in r['xm']): why='dwarf nova (VSX)'
            elif wi and wi[0] and wi[1] and wi[0]-wi[1]>=.5 and wi[2]<.2: why='infrared colour of an active core'
            elif any(x[5]=='True' for x in Q.get(o,[])): why='ZTF also has it as new light'
            elif h is None or h['R']>4:
                if not (h is None and w['gr'] and 0<w['gr']<20.5 and w['gd']<8): why='no galaxy of sufficient size at the spot in the catalogue'
            elif h['r']>21: why='galaxy fainter than magnitude 21'
        out.append(dict(u,h=h,sn=m,mh=mh,A=A,why=why))
    return out
if __name__=='__main__':
    V=all(); print('in',sum(not v['why'] for v in V),'less certain',sum(bool(v['why']) for v in V))
    for v in V:
        if v['why'] or v['h'] is None or v['oid'][3:5]!='18': print(v['oid'][3:],v['why'],'| ps1 r',v['w']['gr'],'at',round(v['w']['gd'],1),'| host',v['h'] and (v['h']['r'],v['h']['R'],v['h']['sep']),'first',round(v['w']['first']),'t0',v['f']['t0'],v['f']['kind'],v['f']['ss'],'master',[ (h['start'],h['end']) for h in v['w']['H']][:2])
