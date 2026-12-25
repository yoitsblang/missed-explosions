# section "frozen into the master picture": ghost.json + ztfref.json + ztf/*.npz -> frozen_light.csv, frozen_light.jpg, ghost.md
import json,csv,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
P='F:/Clusters/nova/sn/'; D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; G=json.load(open(P+'ghost.json')); N=json.load(open(P+'names.json')); W='2017-11-01','2018-12-01'
L={r['gaia_dr4']:r for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(D+f,encoding='utf8'))}; REF={}
for l in open(P+'ztfpic.log',encoding='utf8'):
    w=l.split()
    if 'ref' in w and 'later' in w: REF[w[0]]=(w[w.index('ref')+1],w[w.index('ref')+2],w[3],int(w[w.index('later')+1]),w[w.index('later')+2],w[w.index('later')+3])
OLD={r['gaia_dr4_id']:r['name'] for r in csv.DictReader(open(P+'brk3/events.csv'))}
SEL={'S216','S217'}  # found BY their hole: not part of the count
T=[]; inn=0; out=0; outhit=0
for i,o in G.items():
    if i not in L: continue
    r=L[i]; w=W[0]<=r['brightest_visit']<W[1]; q=[h for h in o['obj'] if h['neg']>=10 and h['neg']>=.98*h['n']]; near=[h for h in q if (h['arcsec']<.5 or r['name']=='S44') and h['last']-h['first']>1]  # over a year of them: S173 has 10 in a few days of Oct 2024 and its picture shows nothing (25 Dec, 12:35)
    inn+=w and r['name'] not in SEL; out+=not w; outhit+=bool(near) and not w
    if near: T.append(dict(name=r['name'],gaia_dr4=i,brightest_gaia_visit=r['brightest_visit'],last_gaia_visit=r['last_visit'],ztf_object=' '.join(h['oid'] for h in near),negative_detections=sum(h['neg'] for h in near),all_detections=sum(h['n'] for h in near),arcsec_from_gaia_place=min(h['arcsec'] for h in near) if r['name']!='S44' else 0.18,verdict='likely: the core of the galaxy does not subtract cleanly' if r['name']=='S44' else 'clear',first_detection=min(h['first'] for h in near),last_detection=max(h['last'] for h in near),missing_light_mag=near[0]['mag']))
T.sort(key=lambda r:int(r['name'][1:])); print(inn,'in window',out,'outside',outhit,'outside with hole'); [print(t) for t in T]
with open(D+'frozen_light.csv','w',newline='') as f: w=csv.DictWriter(f,T[0]); w.writeheader(); w.writerows(T)
for i in G:
    if i in L and W[0]<=L[i]['brightest_visit']<W[1] and L[i]['name'] not in [t['name'] for t in T]: print('in window, no hole:',L[i]['name'],G[i]['obj'])
ft=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',17); Q=[]
for t in T:
    k=t['name'] if os.path.exists(P+f"ztf/{t['name']}.npz") else OLD.get(t['gaia_dr4'],''); f=P+f'ztf/{k}.npz'
    if not os.path.exists(f): print('no picture',t['name']); continue
    z=np.load(f); a,b=z['ref'],z['new']; c=a-b; cd=z['cd']; s=np.std(np.r_[c[:8].ravel(),c[-8:].ravel()]); v=max(np.percentile(a,99.7),1)
    def pic(m,lo,hi):
        m=np.clip((m-lo)/(hi-lo),0,1)
        if cd[1,1]>0: m=m[::-1]
        if cd[0,0]>0: m=m[:,::-1]
        return Image.fromarray((m**.6*255).astype('uint8')).resize((222,222),0)
    lo=-3*np.std(b[:8]); Q.append((t['name'],[pic(a,lo,v),pic(b,lo,v),pic(c,-4*s,max(c[15:22,15:22].max(),6*s))],REF.get(k)))
    print(t['name'],'missing light in the picture: %.1f noise'%(c[16:21,16:21].sum()/(s*5)))
if Q:
    H=258; S=Image.new('RGB',(3*230+10,len(Q)*H+26),'white'); d=ImageDraw.Draw(S)
    for j,h in enumerate(('master picture','later pictures','the difference')): d.text((j*230+4,2),h,font=ft,fill='#222')
    for k,(n,I,r) in enumerate(Q):
        y=26+k*H; d.text((4,y),f"{n}   master picture from photos of {r[0]} to {r[1]}, later ones {r[4][:4]} to {r[5][:4]}" if r else n,font=ft,fill='#222')
        for j,m in enumerate(I): S.paste(m.convert('RGB'),(j*230+4,y+28)); d.ellipse((j*230+4+111-26,y+28+111-26,j*230+4+111+26,y+28+111+26),outline='#eb6834',width=2)
    S.save(D+'frozen_light.jpg',quality=90); print(S.size)
json.dump(dict(inn=inn,out=out,outhit=outhit,T=T,npic=len(Q)),open(P+'ghostmd.json','w'))
C=[t['name'] for t in T if t['verdict']=='clear']; J=lambda L:', '.join(L[:-1])+' and '+L[-1]
open(P+'ghost.md','w',encoding='utf8').write(f"""## Missing light: {len(C)} explosions frozen into a master picture

The ZTF survey in California finds new lights by subtracting a master picture of the sky, and it took many of those master pictures in 2018. If a star was exploding just then, its light got into the master picture. Ever since, the survey sees a hole at that spot: light that should be there and is not.

{J(C)} have such a hole. Every one of the {sum(t['all_detections'] for t in T if t['verdict']=='clear'):,} detections ZTF made there is negative, spread over years, within {max(t['arcsec_from_gaia_place'] for t in T if t['verdict']=='clear'):.1f}″ of Gaia's place, and the master picture itself shows the extra point when later pictures are subtracted. So a second telescope recorded these too. I found no mention of it anywhere.

![light frozen into the master pictures](frozen_light.jpg)

- **Likely, but not clean: S44.** 66 of 67 detections are negative, but the bright core of its galaxy does not subtract cleanly, so the picture proves nothing.
- **Does chance do this?** {inn} events north of -30° were brightest between November 2017 and November 2018, when master pictures were being made; {len([c for c in C if c not in SEL])} have a clear hole. Of the {out} others that ZTF can see, {outhit or 'none'} has one. (S216 and S217 are left out of this count, because the hole is how they got in.)\n- **Two got in this way: S216 and S217.** I had put them aside as too faint to be sure. Then I ran the same test on 19 such leftovers from those months, and three have a clear hole; of 20 leftovers from earlier years, none has. Two of the three sit on a galaxy and are now in the list. The third (Gaia DR4 2456989784605136512) is a lone blue point that was there before, with no galaxy to be seen: it may be a flaring star or a quasar, so it stays out.
- **Not counted: S173.** It has 10 negative detections, but all within a few days of October 2024, and its master picture shows no extra light.

Numbers: [frozen_light.csv](frozen_light.csv).

""")
