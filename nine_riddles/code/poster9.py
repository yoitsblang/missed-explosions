import json,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
BG='#0b0d12'; FG='#e8eaf0'; plt.rcParams.update({'font.family':'Segoe UI','text.color':FG,'axes.edgecolor':'#3a4150','xtick.color':'#aab2c0','ytick.color':'#aab2c0'})
R=[('J0304-6020',.777,'ls','6.7 billion years','My written forecast was 0.77. The data said 0.777.'),('J1040+6711',.716,'ls','6.4 billion years','The astronomers had called their own guess "speculative".'),('J2309-1512',.541,'ls','5.3 billion years','The astronomers wrote "possible 0.54". They were right.'),('J2331-0836',.648,'ls','6.0 billion years','My written forecast was 0.64. The data said 0.648.'),('J0712+3142',2.345,'hips','10.7 billion years','Their guess was 0.72. It is far more distant, and about as bright as 330 trillion Suns.')]
LN=[('hydrogen',.6563),('oxygen',.8446),('hydrogen',1.2822),('hydrogen',1.8756)]
fig=plt.figure(figsize=(13,17),facecolor=BG); fig.text(.045,.972,'Five answered riddles',fontsize=27,fontweight='bold',va='center'); fig.text(.045,.948,'Bright points of light that astronomers observed and could not identify. Their infrared light gives them away.',fontsize=13.5,color='#aab2c0',va='center')
for k,(n,z,src,lt,note) in enumerate(R):
    y=.765-k*.176; a=fig.add_axes([.045,y,.17,.13]); m=Image.open(f'cut_{n}_{src}.jpg'); w=m.size[0]; m=m.crop((w//4,w//4,3*w//4,3*w//4)).resize((460,460),Image.LANCZOS); a.imshow(m); a.set_xticks([]); a.set_yticks([]); [s.set_color('#3a4150') for s in a.spines.values()]
    a.plot([250,275],[230,230],c=FG,lw=1.2); a.plot([230,230],[185,210],c=FG,lw=1.2)
    b=fig.add_axes([.275,y,.695,.13],facecolor=BG); L=np.array([l[:3] for l in json.load(open(f'TOOLS/lens/spx/brc_{n}.json'))],float); x,f=L[:,0],L[:,1]/1e3/L[:,0]; b.plot(x,f,'.',ms=3.5,c='#4a5568')
    g=np.exp(np.arange(np.log(.75),np.log(5),.022)); X,Y=[],[]
    for lo,hi in zip(g,g[1:]):
        i=(x>=lo)&(x<hi)
        if i.sum()>=2: X.append((lo*hi)**.5); Y.append(np.median(f[i]))
    b.plot(X,Y,c='#5aa7ff',lw=1.8); lo,hi=np.percentile(f,.5),np.percentile(f,99.5); b.set_ylim(lo-.08*(hi-lo),hi+.24*(hi-lo)); b.set_xscale('log'); b.set_xlim(.75,5); b.set_xticks([.8,1,1.5,2,3,4,5]); b.set_xticklabels(['0.8','1','1.5','2','3','4','5']); b.minorticks_off(); b.tick_params(labelsize=10); b.set_yticks([]); b.set_ylabel('energy',fontsize=10,color='#8a93a3')
    for nm,l in LN:
        l*=1+z
        if .78<l<4.9:
            main=abs(l/(1+z)-.6563)<.001; b.axvline(l,c='#f47230' if main else '#7a5a48',lw=1.4 if main else .9,ls='--',ymax=.86); b.text(l,hi+.12*(hi-lo),nm,fontsize=10.5 if main else 9,color='#f9a06c' if main else '#a98a78',ha='center',va='bottom')
    [b.spines[s].set_visible(False) for s in ('top','right')]
    b.text(0,1.135,n,transform=b.transAxes,fontsize=14.5,fontweight='bold',va='center'); b.text(.155,1.135,f'light on its way for {lt}  (redshift {z:.2f})',transform=b.transAxes,fontsize=12.5,color='#f9a06c',va='center'); b.text(0,1.035,note,transform=b.transAxes,fontsize=11,color='#aab2c0',va='center')
    if k==4: b.set_xlabel('wavelength in microns (infrared light, SPHEREx)',fontsize=11.5,color='#aab2c0')
fig.text(.045,.014,'Photos: Legacy Surveys (DESI, NOIRLab, LBNL) and Pan-STARRS (J0712+3142), one arcminute wide. Infrared light: SPHEREx, NASA/JPL-Caltech. The objects were found and first observed by the\nAllBRICQS team (Onken and colleagues 2023, Choi and colleagues 2025).',fontsize=9.2,color='#8a93a3',va='center',linespacing=1.4)
fig.savefig('page/nine_riddles.png',dpi=110,facecolor=BG); print(Image.open('page/nine_riddles.png').size)
