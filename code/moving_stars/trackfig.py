import json,math,os,urllib.request,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
O=json.load(open('ghosts2.json')); R=json.load(open('track.json')); OUT=__import__('sys').argv[1]
G,A=plt.subplots(2,2,figsize=(13,13.4)); N=700
for a,(g,n,yc,W) in zip(A.flat,(('3864972938605115520','Wolf 359, 7.9 light-years away',2018.6,84),('35227046884571776',"Teegarden's Star, 12.5 light-years",2019.4,92),('3098328182579892096','Ross 619, 22 light-years',2018.8,92),('3139847906307949696',"Luyten's Star, 12.3 light-years",2017.5,72))):
    E=[o for o in O if o['gaia']==g]; o=E[0]; cd=o['sde']+o['pmde']*(yc-2016)/3.6e6; cs=math.cos(math.radians(cd)); ca=o['sra']+o['pmra']*(yc-2016)/3.6e6/cs; f=f'pic_{g}.png'
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS/P/PanSTARRS/DR1/color-i-r-g&width={N}&height={N}&fov={W/3600:.6f}&projection=TAN&coordsys=icrs&ra={ca:.6f}&dec={cd:.6f}&format=png',headers={'User-Agent':'research script'}),timeout=90).read())
    a.imshow(Image.open(f).convert('RGB')); k=W/N; X=lambda ra,de:((N-1)/2-(ra-ca)*cs*3600/k,(N-1)/2-(de-cd)*3600/k); P=lambda y:X(o['sra']+o['pmra']*(y-2016)/3.6e6/cs,o['sde']+o['pmde']*(y-2016)/3.6e6)
    a.plot(*zip(P(2010),P(2027)),'-',color='w',lw=1,alpha=.8); nx,ny=np.array(P(2027))-np.array(P(2010)); L=math.hypot(nx,ny); nx,ny=-ny/L,nx/L
    if nx<0: nx,ny=-nx,-ny
    for y in range(2010,2028,2 if o['pm']<4 else 1):
        x,z=P(y); a.plot([x-4*nx,x+4*nx],[z-4*ny,z+4*ny],'w-',lw=1)
        if y%5==0: a.text(x-9*nx,z-9*ny,str(y),color='w',fontsize=11,ha='right',va='center')
    T=R.get(g,{'on':[]})['on']; a.plot(*zip(*[X(t[5],t[6]) for t in T]),'o',color='#00e5ff',ms=5,alpha=.9)
    for e in E:
        x,z=X(e['ra'],e['dec']); a.plot(x,z,'s',mfc='none',mec='#ffea00',ms=15,mew=2); a.text(x+16*nx,z+16*ny+{'AT 2024xxb':12,'AT 2024dum':-8}.get(e['tns'],0),f"{e['tns']}",color='#ffea00',fontsize=11.5,weight='bold',va='center')
    a.plot([20,20+10/k],[N-22]*2,'w-',lw=2.5); a.text(20,N-32,'10″',color='w',fontsize=11); a.axis('off'); a.set_xlim(0,N); a.set_ylim(N,0); a.set_title(n,fontsize=14)
plt.tight_layout(); plt.savefig(OUT,dpi=80,pil_kwargs=dict(quality=89))
