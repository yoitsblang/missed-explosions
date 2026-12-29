import json,io,urllib.request,urllib.parse,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
BG='#0b0d12'; INK='#e8eaf0'; SUB='#b7bdca'; plt.rcParams.update({'font.family':'Segoe UI','font.size':13,'text.color':INK,'axes.labelcolor':SUB,'xtick.color':SUB,'ytick.color':SUB})
ra,de=227.58673,-62.66771
def cut(h,fov,n=700,**e):
    for b in('alasky','alaskybis')*2:
        try: return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://{b}.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=n,height=n,fov=fov/60,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='jpg',**e)),headers={'User-Agent':'research script'}),timeout=90).read())).convert('RGB')
        except Exception as x: s=x
    raise s
P=[('CDS/P/DECaPS/DR2/color',2.0,{},'Visible and near infrared (DECaPS)'),('CDS/P/SHS',2.0,dict(stretch='asinh',cmap='gray'),'Red hydrogen light (SHS)'),('CDS/P/allWISE/W4',2.0,dict(stretch='asinh',cmap='inferno'),'Warm dust, 22 micrometres (WISE)'),('CSIRO/P/RACS/mid/I',2.0,dict(stretch='linear',cmap='viridis'),'Radio (ASKAP, RACS)')]
fig=plt.figure(figsize=(14.4,10.6),facecolor=BG); g=fig.add_gridspec(2,4,left=.05,right=.985,top=.80,bottom=.075,hspace=.24,wspace=.04,height_ratios=[1,1.35])
for i,(h,f,e,t) in enumerate(P):
    a=fig.add_subplot(g[0,i]); a.imshow(cut(h,f,**e)); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]; a.set_title(t,fontsize=12.5,color=INK,loc='left',pad=6); c=350
    a.plot([c-150,c-70],[c,c],color='#ffcc33',lw=1.6); a.plot([c,c],[c-150,c-70],color='#ffcc33',lw=1.6)
    if i==0: a.plot([40,40+700/120*20],[655,655],color='w',lw=2); a.text(42,640,'20 arcseconds',color='w',fontsize=11,va='bottom')
a=fig.add_subplot(g[1,:]); a.set_facecolor(BG); D=np.array([l[:3] for l in json.load(open('../../lens/spx/pn227.json'))]); x,f,e=D.T; f=f/1000; e=e/1000; o=np.argsort(x); x,f,e=x[o],f[o],e[o]
a.errorbar(x,f,e,fmt='o',ms=4,lw=.8,color='#5aa5ff',zorder=3); R=np.where(x<2.42,41,np.where(x<3.82,35,np.where(x<4.42,110,130)))
exec(open('model.py').read()); a.plot(gx,gy,color='#f47230',lw=1.3,zorder=2)
a.set_xscale('log'); a.set_xlim(.74,5.05); a.set_yscale('function',functions=(lambda v:np.sqrt(np.clip(v,0,None)),lambda v:v**2)); a.set_ylim(0.05,27); a.set_yticks([.5,1,2,5,10,20]); a.set_yticklabels(['0.5','1','2','5','10','20']); a.set_xticks([.8,1,1.5,2,3,4,5]); a.set_xticklabels(['0.8','1','1.5','2','3','4','5']); a.minorticks_off(); [a.spines[s].set_visible(False) for s in('top','right')]; [a.spines[s].set_color('#3a4152') for s in('left','bottom')]; a.set_xlabel('Colour of the light, micrometres (infrared)'); a.set_ylabel('Brightness, thousandths of a jansky'); a.grid(axis='y',color='#1d2330',lw=.8); a.set_axisbelow(True)
for l,n,y,dx,ha in((.9531,'sulphur',2.7,0,'center'),(1.0833,'helium',4.1,0,'center'),(1.2818,'hydrogen',3.7,0,'center'),(1.8751,'hydrogen',13,0,'center'),(2.1661,'hydrogen',2.9,0,'center'),(2.6259,'hydrogen',3.7,0,'center'),(3.7406,'hydrogen',2.5,0,'center'),(4.0523,'hydrogen',22.5,0,'center'),(4.6538,'hydrogen',7.6,0,'center')): a.text(l*np.exp(dx),y,n,ha=ha,fontsize=11.5,color=INK,linespacing=1.15)
fig.text(.05,.945,'For 32 years it was listed as a young star. It looks like the cloud of a dying one.',fontsize=21,weight='bold'); fig.text(.05,.868,'[MO94] 16 in Circinus, seen by four surveys (above) and by NASA’s SPHEREx (below). Blue dots: single measurements. Orange line: gas lines on a weak\nglow. There is no sign of a normal star, only hot gas: hydrogen, helium and sulphur.',fontsize=13,color=SUB,linespacing=1.35)
fig.savefig('mo94_16.jpg',dpi=120,facecolor=BG,pil_kwargs=dict(quality=92))
