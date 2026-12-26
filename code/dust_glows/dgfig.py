# figures + table for the page "the flashes behind the dust glows"   (run in xs/)
import json,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import irplot as P
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'}); yr=lambda t:2018+(np.asarray(t)-58119)/365.25; G,Rr,I1,I2='#2a9d50','#d1495b','#e0913a','#7b3f9e'
C=json.load(open('ir/class.json')); N=json.load(open('ir/neo.json')); short=lambda n:n.split()[-1]
for d in C:
    if d['n'].split()[-1][:5] in('J1348','J0347','J1755','J1338') and d['cls']=='A': d['cls']='W'   # too few points to call clean
def best(d):  # significance of the flash: weighted peak over the scatter of the quiet years
    s=[d[b]['peak']/max(d[b]['late_rms'] or 5,d[b]['err']) for b in 'gr' if b in d]; return max(s) if s else 0
def sheet(L,out,nc=4):
    nr=-(-len(L)//nc); H=2.55*nr+.35; F=plt.figure(figsize=(4.1*nc,H))
    for i,d in enumerate(L):
        r,c=divmod(i,nc); x0=.038*4/nc+c*.97/nc; w0=.848/nc; y0=1-(r+1)*2.55/H+.32/H; h1,h2=1.18/H,.80/H
        B=F.add_axes([x0,y0,w0,h2]); A=F.add_axes([x0,y0+h2+.02/H,w0,h1],sharex=B); n=d['n']; q=lambda t,i0=d['ir']:(yr(t)>i0+2.2)|(yr(t)<i0-1.3); Z=P.ztf(n,15,q)
        for b,col in(('r',Rr),('g',G)):
            if b not in Z: continue
            v=Z[b][0]; v=v[(v[:,3]>1)&(v[:,2]<12)]; A.errorbar(yr(v[:,0]),v[:,1],v[:,2],fmt='o',ms=2.4,lw=.5,color=col)
        w=max(d[b]['peak'] for b in 'gr' if b in d); A.set_ylim(-.35*w,1.45*w); A.axhline(0,color='#999',lw=.6)
        x=N[n]
        for j,col in((3,I1),(5,I2)):
            k=np.array([(u[0],u[j],u[j+1]) for u in x if u[j]]); p=yr(k[:,0])<d['ir']-.3; b0=np.median(k[p,1]) if p.sum()>1 else np.median(k[-2:,1]); B.errorbar(yr(k[:,0]),(k[:,1]-b0)/1000,k[:,2]/1000,fmt='o-',ms=2.6,lw=.8,color=col)
        B.axhline(0,color='#999',lw=.6)
        for a in(A,B): a.axvline(d['ir'],color='#555',ls=':',lw=1); a.set_xlim(2014,2026); a.set_xticks(range(2014,2027,2)); [a.spines[s].set_visible(False) for s in('top','right')]; a.tick_params(labelsize=8)
        A.tick_params(labelbottom=False); A.set_title(n.split()[-1][:19],loc='left',fontsize=9.5,fontweight='bold',pad=2)
        if c==0: A.set_ylabel('visible (µJy)',fontsize=8.5); B.set_ylabel('infrared (mJy)',fontsize=8.5)
    F.savefig('dg_out/'+out,dpi=80,pil_kwargs=dict(quality=88)); plt.close(F)
if __name__=='__main__':
    A=sorted([d for d in C if d['cls']=='A'],key=lambda d:-best(d)); W=sorted([d for d in C if d['cls']=='W'],key=lambda d:-best(d)); print(len(A),len(W))
    sheet(A[:20],'flashes_1.jpg'); sheet(A[20:],'flashes_2.jpg')
    # timing: brightest 30 days of green light minus the start of the glow, all 101; chance = same flashes with the starts shuffled
    D=[]
    for d in C:
        Z=P.ztf(d['n'],30)
        if 'g' not in Z or 'r' not in Z: continue
        g=Z['g'][0]; q=g[g[:,3]>=4]; q=q if len(q)>=5 else g; D.append((float(yr(q[q[:,1].argmax(),0])),d['ir'],bool(d['tns'])))
    t=np.array([x[0] for x in D]); s=np.array([x[1] for x in D]); T=np.array([x[2] for x in D]); u=t-s; rng=np.random.default_rng(1); sh=np.array([t-rng.permutation(s) for _ in range(20000)]); k=lambda v:((v>-1)&(v<.7)).sum(-1); h=lambda v:(abs(v)<=.5).sum(-1); print(len(D),'in -1..+.7:',k(u),'chance',k(sh).mean(),k(sh).max(),'| within .5:',h(u),'chance',h(sh).mean(),h(sh).max(),'| median',np.median(u))
    F,a=plt.subplots(figsize=(8.6,3.9)); b=np.arange(-4,8.01,.5); a.hist([u[~T],u[T]],b,stacked=True,color=['#d1495b','#8a9bb0'],label=['not in the register','in the register'],rwidth=.92); a.step(b,np.r_[np.array([np.histogram(x,b)[0] for x in sh[:4000]]).mean(0),0],where='post',color='k',lw=1.4,label='expected if they had nothing to do with each other'); a.axvline(0,color='#555',ls=':'); a.set_xlabel('brightest visible light minus start of the infrared glow (years)'); a.set_ylabel('number of galaxies'); [a.spines[z].set_visible(False) for z in('top','right')]; a.legend(frameon=False); F.tight_layout(); F.savefig('dg_out/timing.jpg',dpi=110,pil_kwargs=dict(quality=90))
    # table
    AL=json.load(open('ir/al.json')); M=json.load(open('maj.json')); import datetime
    day=lambda y:(datetime.date(int(y),1,1)+datetime.timedelta(days=(y%1)*365.25)).strftime('%Y-%m'); w=csv.writer(open('dg_out/flashes.csv','w',newline='',encoding='utf8')); w.writerow('name,ra_deg,dec_deg,group,redshift,infrared_glow_began,flash_brightest,band,flash_microjansky,error,flash_magnitude,infrared_3.4um_times_normal,wise_w1_minus_w2_before,register,van_velzen_2024,anilkumar_2026,majumdar_2026,ztf_alert_names'.split(',')); cnt=[0,0]; R=[]
    for d in sorted(C,key=lambda d:('AWQT'.index(d['cls']),-best(d))):
        n=d['n'].split()[-1]; f=max((b for b in 'gr' if b in d),key=lambda b:d[b]['peak']/d[b]['err'],default=None); q=d.get(f) or {}; al=[x for k,v in AL.items() if k.split()[-1]==n for x in v]; mj=[m[0] for m in M if abs(m[3]-d['de'])<.001 and abs(m[2]-d['ra'])<.002]
        r=[n,round(d['ra'],5),round(d['de'],5),dict(A='clean',W='weak',Q='active core',T='already registered')[d['cls']],d['z'],day(d['ir']),day(q['year']) if q else '',f or '',q.get('peak',''),q.get('err',''),round(23.9-2.5*np.log10(q['peak']),1) if q and q['peak']>0 else '',d.get('w1x',''),d['w12'],' '.join(x[0] for x in d['tns']),' '.join(x[0] for x in d['vv']),' '.join(x[0] for x in d['an']),' '.join(mj),' '.join(x[0] for x in al)]; w.writerow(r); R.append(r)
        if d['cls'] in 'AW': cnt[d['cls']=='W']+=not(d['vv'] or d['an'] or mj)
    print('in no list: clean',cnt[0],'weak',cnt[1])
    for r in R:
        if r[3]=='clean': print('|'.join(map(str,r)))
