# final decision per selected hole: 'in' or the reason why it goes to the less certain list
import json,absm
P='F:/Clusters/nova/holes/'
def all():
    U=json.load(open(P+'sel.json')); E=json.load(open(P+'eye.json')); S=json.load(open(P+'cross.json')); Q=json.load(open(P+'pos.json')); absm.G=None; out=[]
    for u in U:
        o=u['oid']; h=absm.host(o); w=u['w']; why=None; m=absm.snmag(u['f']); mh=min(x['mag'] for x in w['H']); A=round(min(m or 99,mh)-absm.dm(h['z']),1) if h and h['z'] and h['z']>.005 and h['R']<=4 else None
        if o in E and E[o]!='ok': why=E[o]
        elif S.get(o,'FAIL'): why='star or active core catalogue: '+S.get(o,'not asked')[-60:]
        elif any(x[5]=='True' for x in Q.get(o,[])): why='ZTF also has it as new light'
        elif h is None or h['R']>4:
            if E.get(o)!='ok' and not (h is None and w['gr'] and 0<w['gr']<20.5 and w['gd']<8): why='no galaxy of sufficient size at the spot in the catalogue'
        elif h['r']>21: why='galaxy fainter than magnitude 21'
        out.append(dict(u,h=h,sn=m,mh=mh,A=A,why=why))
    return out
if __name__=='__main__':
    V=all(); print('in',sum(not v['why'] for v in V),'less certain',sum(bool(v['why']) for v in V))
    for v in V:
        if v['why'] or v['h'] is None or v['oid'][3:5]!='18': print(v['oid'][3:],v['why'],'| ps1 r',v['w']['gr'],'at',round(v['w']['gd'],1),'| host',v['h'] and (v['h']['r'],v['h']['R'],v['h']['sep']),'first',round(v['w']['first']),'t0',v['f']['t0'],v['f']['kind'],v['f']['ss'],'master',[ (h['start'],h['end']) for h in v['w']['H']][:2])
