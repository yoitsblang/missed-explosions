# contact sheet: colour picture with the spot marked + light curve, for every event that passed
import sys,json,os,io,time,urllib.request,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
C=json.load(open('F:/Clusters/nova/sn/checked.json')); T={x['id']:x for x in json.load(open('F:/Clusters/nova/sn/table.json'))}; D='F:/Clusters/nova/sn/img/'
def pic(x):
    p=D+x['id']+'.jpg'
    if not os.path.exists(p):
        for L in(('ls-dr10','decaps2','ls-dr9') if x['dec']<33 else ('ls-dr9','unwise-neo7')):
            try: b=urllib.request.urlopen(urllib.request.Request(f"https://www.legacysurvey.org/viewer/cutout.jpg?ra={x['ra']}&dec={x['dec']}&layer={L}&pixscale=0.262&size=300",headers={'User-Agent':'research script'}),timeout=60).read()
            except Exception as e: print(x['id'],L,repr(e)[:60]); continue
            time.sleep(1); a=np.asarray(Image.open(io.BytesIO(b)).convert('L')).astype(float)
            if a.std()>4: open(p,'wb').write(b); open(p[:-4]+'.txt','w').write(L); break
    return Image.open(p).convert('RGB') if os.path.exists(p) else None
def sheet(ids,out,nc=4,dpi=60):
    nr=-(-len(ids)//nc); f,ax=plt.subplots(nr,nc*2,figsize=(nc*5.6,nr*2.7)); ax=np.atleast_2d(ax)
    for a in ax.ravel(): a.axis('off')
    for k,i in enumerate(ids):
        x=T[i]; a,b=ax[k//nc,2*(k%nc)],ax[k//nc,2*(k%nc)+1]; im=pic(x)
        if im: a.imshow(im); n=im.width/2; a.add_patch(plt.Circle((n,n),n*.06,fill=False,color='#ff5030',lw=1.5))
        a.set_title(f"{i}\n{x['ra']:.4f} {x['dec']:.4f}",fontsize=7); V=np.array(x['V']); b.axis('on'); b.plot(V[:,0],V[:,1],'o-',ms=4,lw=1); b.invert_yaxis(); b.tick_params(labelsize=6); b.grid(alpha=.3); b.set_title(('TNS '+C.get(i,'not looked up'))[:40],fontsize=7); b.ticklabel_format(useOffset=False)
    plt.tight_layout(); plt.savefig(out,dpi=dpi); plt.close()
if __name__=='__main__':
    import table; table.run(); T.update({x['id']:x for x in json.load(open('F:/Clusters/nova/sn/table.json'))}); extra=['5369457719932938880','5843625407951388672']
    import vis
    for e,a,d in((extra[0],176.03201,-52.21005),(extra[1],200.26901,-70.75295)):
        if e not in T or 'V' not in T[e]: V=vis.visits(e); T[e]=dict(id=e,ra=a,dec=d,st='pass',V=[[float(q) for q in v] for v in V],mn=float(V[:,1].min()))
    L=[i for i,x in T.items() if x.get('V') and (x['st']=='pass' or i in C) and not C.get(i,'').startswith('KNOWN')]; L.sort(key=lambda i:T[i]['mn']); print(len(L)); n=int(sys.argv[1]) if len(sys.argv)>1 else 0; [sheet(L[k:k+16],f'F:/Clusters/nova/sn/sheet_{k//16}.png') for k in range(0,len(L),16)]; json.dump(L,open('F:/Clusters/nova/sn/pass.json','w'))
