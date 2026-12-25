import sys,json,math,os,numpy as np; sys.path[:0]=['F:/Clusters/nova/sn']; from chance import *; import noir,fz
S=P+'slow/'; ra,dec=64.6798,-53.5449; C=json.load(open(S+'cover.json')); f=S+'series.json'; O=json.load(open(f)) if os.path.exists(f) else {}
want=dict(r=['2013-12-06','2016-12-22','2013-12-01','2016-02-06','2018-11-09','2012-12-04'],i=['2014-01-21','2013-10-03','2016-12-03','2016-02-06','2012-12-06'],g=['2013-12-06','2016-12-03','2012-12-08','2016-02-06','2018-12-02'],z=['2013-12-14','2016-12-22','2012-12-06']); ref=dict(r='2018-02-14',i='2018-02-14',g='2018-02-14',z='2018-01-25')
def right(q,m):   # the chip's number in the file shifts when a dead chip is left out: go by its name
    for h in (q['h'],q['h']-1,q['h']+1):
        try: n=fz.hdus(noir.chip(m,h))[1][-1][0].get('EXTNAME')
        except Exception as e: print('chip',h,repr(e)[:60],flush=True); n=None
        if n==q['e']: q['h']=h; return q,m
    raise ValueError('no chip '+q['e']+' in '+q['file'])
def get(d,b):
    q=[c for c in C if c[0]==d and c[1]==b]; q.sort(key=lambda c:({'d1':0,'v1':0,'vx':0}.get(c[7].split('_')[-1].split('.')[0],1))); c=q[0]; return right(dict(h=c[3],file=c[7],e=c[4]),c[8])
B={}
for b in sys.argv[1]:
    q,m=get(ref[b],b); R=cut(q,m,ra,dec)
    for d in want[b]:
        if b+d in O and 'snr' in O[b+d]: continue
        try:
            q,m=get(d,b); A=cut(q,m,ra,dec); Z,U,Rf,k,M=diff(A[0],R[0],(A[1],A[2]),(R[1],R[2]),math.radians((A[3]-R[3]+180)%360-180)*math.sin(math.radians(dec))); fl,s,off=measure(Z,A[1],A[2],M)
            # scale: flux of matched stars in the reference photo (ratio applied) so all nights are on the reference's zero point
            O[b+d]=dict(date=d,band=b,file=q['file'],flux_ref_units=round(fl/k['ratio'],1),err=round(s/k['ratio'],1),snr=round(fl/s,1),off=[round(v*.263,2) for v in off],n=k['n'],ratio=round(k['ratio'],3))
            h=40; cx,cy=int(round(A[1])),int(round(A[2])); n=1.48*np.nanmedian(abs(Z)); mm=np.nanpercentile(U[cy-h:cy+h+1,max(0,cx-h):cx+h+1],99.3); t=lambda I,lo,hi:Image.fromarray((255*np.clip((np.nan_to_num(I[cy-h:cy+h+1,cx-h:cx+h+1])-lo)/(hi-lo),0,1)).astype('uint8')).transpose(1).resize((243,243),0); X=Image.new('L',(750,243),255); [X.paste(t(I,lo,hi),(250*j,0)) for j,(I,lo,hi) in enumerate(((U,-3*n,mm),(Rf,-3*n,mm),(Z,-6*n,12*n)))]; X.save(S+f'{b}_{d}.png')
        except Exception as e: O[b+d]=dict(date=d,band=b,err_=repr(e)[:90])
        json.dump(O,open(f,'w'),indent=0); print(O[b+d],flush=True)
