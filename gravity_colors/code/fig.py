# two_rulers.jpg : left Hubble picture (ACS, programme 10569), right: radio against visible light
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle, ConnectionPatch
BG='#0b0d12'; INK='#e8eaf0'; SUB='#b7bdca'; BL='#4c9cf0'; OR='#f47230'
plt.rcParams.update({'font.family':'Segoe UI','font.size':13,'text.color':INK,'axes.labelcolor':SUB,'xtick.color':SUB,'ytick.color':SUB})
im=plt.imread('acs_big.jpg'); A=(912,291); B=(790,897)
f=plt.figure(figsize=(14.4,9.0),facecolor=BG)
f.text(.035,.945,'Gravity bends radio waves and visible light by the same amount',fontsize=23,weight='bold')
f.text(.035,.862,'One quasar, seen twice, because the gravity of the galaxy in front bends its light around both sides. More than half of that gravity comes from dark matter.\nWe compared how far apart the two images stand in radio waves (1980s, many dishes joined into one) and in visible light (Gaia satellite).',fontsize=13.5,color=SUB,linespacing=1.45)
a=f.add_axes([.035,.075,.455,.735]); a.imshow(im); a.set_xlim(330,1290); a.set_ylim(1180,205); a.set_aspect('auto'); a.set_xticks([]); a.set_yticks([])
for k in a.spines.values(): k.set_visible(False)
o=(150,30); p,q=(A[0]+150,A[1]+30),(B[0]+150,B[1]+30)
a.annotate('',xy=(A[0]+118,A[1]+24),xytext=(B[0]+118,B[1]+24),arrowprops=dict(arrowstyle='<->',color=INK,lw=1.6,shrinkA=0,shrinkB=0))
a.text(1000,640,'radio 6.17499"\nvisible 6.17501"',fontsize=14.5,color=INK,va='center',linespacing=1.4)
a.text(A[0]-75,A[1]-12,'image A',ha='right',fontsize=13,color=INK); a.text(B[0]-80,B[1]+75,'image B',ha='right',fontsize=13,color=INK); a.text(700,778,'galaxy',ha='right',fontsize=13,color='#ffd9a0')
a.text(345,1163,'Q0957+561, Hubble Space Telescope',fontsize=11.5,color=SUB)
b=f.add_axes([.56,.115,.415,.695],facecolor=BG); L=7.6
b.set_xlim(L,-L); b.set_ylim(-2.2,8.0)
b.axhline(0,color='#262b36',lw=1); b.axvline(0,color='#262b36',lw=1)
for k in ('top','right'): b.spines[k].set_visible(False)
for k in ('left','bottom'): b.spines[k].set_color('#3a4150')
v=np.array([-1.25254,6.04662])
b.plot(*v,'o',mfc='none',mec=SUB,ms=13,mew=1.8); b.plot([0,v[0]],[0,v[1]],ls=(0,(4,4)),color='#5a6272',lw=1.3)
b.text(v[0]-.45,v[1],'here, if gravity bent\nvisible light 0.1 % more',ha='left',va='center',fontsize=13,color=INK,linespacing=1.35)
b.plot(0,0,'o',color=OR,ms=13); b.plot(.0693,.0318,'o',color=BL,ms=6)
b.set_xlabel('Shift of image A against image B, thousandths of an arcsecond'); b.set_ylabel('')
b.set_title('Where visible light finds image A, compared with radio',fontsize=14.5,loc='left',pad=10,color=INK)
# zoom
z=f.add_axes([.597,.455,.165,.264],facecolor='#11141b'); z.set_xlim(.26,-.26); z.set_ylim(-.26,.26); z.set_xticks([-.2,0,.2]); z.set_yticks([-.2,0,.2]); z.tick_params(labelsize=10.5,direction='in',pad=-16,length=3); z.set_yticks([]); z.set_xticks([-.2,0,.2]); z.set_xticklabels(['','','']); z.plot([-.05,.05],[-.21,-.21],color=SUB,lw=1.5); z.text(0,-.195,'0.1',color=SUB,fontsize=11,ha='center')
for k in z.spines.values(): k.set_color('#5a6272')
z.add_patch(Ellipse((0,0),.08,.08,fc=OR,alpha=.35,ec=OR)); z.plot(0,0,'o',color=OR,ms=6)
z.add_patch(Ellipse((.0693,.0318),.088,.088,fc=BL,alpha=.35,ec=BL)); z.plot(.0693,.0318,'o',color=BL,ms=6)
z.text(-.055,-.075,'radio',color=INK,fontsize=12.5,ha='left'); z.text(.12,.095,'visible',color=INK,fontsize=12.5,ha='center')
z.set_title('12 times closer',fontsize=12,color=SUB,pad=5)
b.add_patch(Rectangle((-.26,-.26),.52,.52,fill=False,ec='#5a6272',lw=1))
for c1,c2 in (((.26,.26),(0,0)),((-.26,.26),(1,0))): 
    con=ConnectionPatch(xyA=(c1[0],c1[1]),coordsA=b.transData,xyB=c2,coordsB=z.transAxes,color='#5a6272',lw=.9); f.add_artist(con)
f.savefig('two_rulers.jpg',dpi=120,facecolor=BG,pil_kwargs=dict(quality=93))
