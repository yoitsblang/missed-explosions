# light version of h20.py: keeps only alerts that outshine their place (x1.8) with reliability >= .8; one line per kept alert, memory stays small. hs.py tag out.json step start end
import json,time,sys,datetime as D; from fk import g
tag,out,step=sys.argv[1],sys.argv[2],float(sys.argv[3]); a,end=[D.datetime.fromisoformat(x) for x in sys.argv[4:6]]
C='r:diaObjectId,r:diaSourceId,r:midpointMjdTai,r:band,r:psfFlux,r:psfFluxErr,r:scienceFlux,r:templateFlux,r:reliability,r:ra,r:dec,r:extendedness,f:xm_milliquas_type,f:xm_vsx_Type'
O={}; nA=nK=0; t=time.time()
def span(a,b):
    global nA,nK
    r=g('/api/v1/tags',dict(tag=tag,n=5000,startdate=a.isoformat(' ')[:19],stopdate=b.isoformat(' ')[:19],columns=C),180,60)
    if len(r)>=5000 and (b-a).total_seconds()>120: m=a+(b-a)/2; del r; span(a,m); span(m,b); return
    nA+=len(r)
    for x in r:
        if (x['r:psfFlux'] or 0)<1.8*max(30,x['r:templateFlux'] or 30) or (x['r:reliability'] or 0)<.8: continue
        nK+=1; o=O.setdefault(str(x['r:diaObjectId']),dict(p=[],i={})); o['p'].append([x['r:midpointMjdTai'],x['r:band'],x['r:psfFlux'],x['r:psfFluxErr'],x['r:scienceFlux'],x['r:templateFlux'],x['r:reliability'],x['r:ra'],x['r:dec'],x['r:extendedness'],str(x['r:diaSourceId'])]); o['i'].update({k[2:]:v for k,v in x.items() if k[0]=='f' and v is not None})
while a<end:
    b=min(end,a+D.timedelta(days=step)); span(a,b); a=b; print(a.isoformat(' ')[:16],nA,'alerts, kept',nK,len(O),'objects',round(time.time()-t),'s',flush=True)
json.dump(O,open(out,'w')); print('saved')
