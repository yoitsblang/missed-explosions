# chance photos: text + table + picture from chance.json / chctl.json -> extra.md, supernovae/chance_photos.csv, chance_photos.jpg
import json,csv,os,glob,datetime,numpy as np; from PIL import Image,ImageDraw,ImageFont
P='F:/Clusters/nova/sn/'; D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; O=json.load(open(P+'chance.json')); N=json.load(open(P+'names.json')); K=json.load(open(P+'chctl.json')) if os.path.exists(P+'chctl.json') else {}
good=lambda q:'snr' in q and q['snr']>8 and max(abs(v) for v in q['off'])<=.5 and q['n']>=8
day=lambda y:(datetime.datetime(2000,1,1,12)+datetime.timedelta(days=(y-2000)*365.25)).strftime('%Y-%m-%d')
EYE={('S2','g'),('S59','z')}  # clear by eye, but only 6 and 7 stars to line up the photos
def dip(i,q):   # dark pixels (5 noise below) right beside the spot: a core that did not subtract cleanly
    for nm in(i,N.get(i,i)):
        f=P+f"exp/{nm}_{q['f']}_{q['yr']:.3f}.png"
        if os.path.exists(f): I=np.asarray(Image.open(f).convert('L'),float)[:,500:743][1::3,1::3]; b=np.median(I); n=1.48*np.median(abs(I-b)); return int((I[33:48,33:48]<b-5*max(n,1)).sum())
    return 0
def gap(V,t):   # photo in a long hole between two visits of very different brightness: Gaia cannot say how bright it was
    b=[z for z in V if z[0]<=t][-1:]; a=[z for z in V if z[0]>t][:1]; return bool(a and b and a[0][0]-b[0][0]>.35 and abs(a[0][1]-b[0][1])>1)
def rows():
    LC={}
    for f in('light_curves.csv','small_galaxies_light_curves.csv'):
        if os.path.exists(D+f): [LC.setdefault(r['gaia_dr4'],[]).append((float(r['decimal_year']),float(r['G']))) for r in csv.DictReader(open(D+f))]
    R=[]
    for i,v in O.items():
        if i not in LC: continue
        V=LC[i]; k=min(range(len(V)),key=lambda j:V[j][1]); fa=[z[0] for z in V[:k] if z[1]>V[k][1]+1.5]; a=max(fa) if fa else V[0][0]-.003; first=V[0][0]
        for q in v:
            if 'snr' not in q or q['flux']==0: continue  # flux 0: the spot lies beyond the edge of the chip
            t=q['yr']; when='before' if t<a else 'during'; g=float(np.interp(t,[z[0] for z in V],[z[1] for z in V])) if t>=first-.003 and not gap(V,t) else None; res='seen' if good(q) and dip(i,q)<5 else 'nothing there' if when=='before' and q['snr']<8 else 'not clear'
            if (N[i],q['f']) in EYE: res='seen by eye'
            R.append(dict(name=N[i],gaia_dr4=i,photo_date=day(t),filter=q['f'],days_from_first_gaia_visit=round((t-first)*365.25),gaia_G_that_day='%.1f'%g if g else '',result=res,significance=round(q['snr']) if res!='seen by eye' else '',arcsec_from_gaia_place='%.2f'%np.hypot(*q['off']) if res=='seen' else '',comparison_photo=day(q['ref']),_y=t))
    return sorted(R,key=lambda r:(int(r['name'][1:]),r['_y']))
if __name__=='__main__':
    R=rows(); [print(*[v for k,v in r.items() if k not in('gaia_dr4','_y')]) for r in R]; du=[r for r in R if r['result'].startswith('seen')]; ev={r['name'] for r in du}; print('seen events',len(ev),'before',len({r['name'] for r in R if r['result']=='nothing there'}),'unclear',[(r['name'],r['photo_date'],r['gaia_G_that_day'],r['significance']) for r in R if r['result']=='not clear'])
    c=[(i,q) for i,v in K.items() for q in v if 'snr' in q]; print('control',len(c),'false',[(N.get(i,i),q['f'],q['snr'],q['off']) for i,q in c if good(q)])
    # which file: chance_photos.csv
    with open(D+'chance_photos.csv','w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,[k for k in R[0] if k!='_y'],extrasaction='ignore'); w.writeheader(); w.writerows(R)
    best={}
    for r in du:
        if r['name'] not in best or (r['significance'] or 999)>(best[r['name']]['significance'] or 999): best[r['name']]=r
    L=sorted(best.values(),key=lambda r:int(r['name'][1:])); W,H=420,162; nc=3; S=Image.new('RGB',(nc*W-20,-(-len(L)//nc)*H),'white'); d=ImageDraw.Draw(S); ft=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',15)
    for k,r in enumerate(L):
        nm=r['name'] if os.path.exists(P+f"exp/{r['name']}_{r['filter']}_{r['_y']:.3f}.png") else r['gaia_dr4']; q=P+f"exp/{nm}_{r['filter']}_{r['_y']:.3f}.png"; x,y=k%nc*W,k//nc*H
        if not os.path.exists(q): print('no picture',r['name'],q); continue
        S.paste(Image.open(q).convert('RGB').resize((400,130),3),(x,y+24)); d.text((x,y+1),f"{r['name']}   photo of {r['photo_date']}, compared with {r['comparison_photo']}",fill='black',font=ft)
    S.save(D+'chance_photos.jpg',quality=88); no=sorted({r['name'] for r in R if r['result']=='nothing there'},key=lambda s:int(s[1:])); lim=[(r['name'],-r['days_from_first_gaia_visit']) for r in R if r['result']=='nothing there' and r['days_from_first_gaia_visit']<0]
    J=lambda L:', '.join(L[:-1])+(' and ' if len(L)>1 else '')+L[-1] if L else 'none'; nd=len({r['name'] for r in R if r['result']!='nothing there' and not(r['result']=='not clear' and r['days_from_first_gaia_visit']<0)}); med=np.median([float(r['arcsec_from_gaia_place']) for r in du if r['arcsec_from_gaia_place']]); mx=max(float(r['arcsec_from_gaia_place']) for r in du if r['arcsec_from_gaia_place'])
    un=[r for r in R if r['result']=='not clear']; fc=[1 for i,q in c if good(q)]
    open(P+'extra.md','w',encoding='utf8').write(f"""## Caught twice: {len(ev)} of them are on photos from Chile

The strongest check I could think of: did any other telescope happen to look at the same spot at the right time? The Dark Energy Camera in Chile photographed large parts of the southern sky in those years, for other reasons, and its archive is public. For every event I looked for photos taken while Gaia saw it, subtracted a photo of the same spot from another year, and measured what was left.

**{len(ev)} events show a new point of light, on {len(du)} photos**: {J(sorted(ev,key=lambda s:int(s[1:])))}. It sits {med:.2f}″ from Gaia's place in the middle case and {mx:.2f}″ at most. So these are real new lights in the sky, seen by two telescopes, and not a fault in Gaia's data.

![photos of the events](chance_photos.jpg)

Each row of three: during the event, another year, the difference. Pictures are 21″ wide.

- **Photos from before.** For {J(no)} there is a photo from before the explosion, and the point is not there yet.{' The shortest gap: '+min(lim,key=lambda z:z[1])[0]+', '+str(min(z[1] for z in lim))+' days before Gaia first saw it.' if lim else ''}
- **Not clear:** {'; '.join(f"{r['name']} ({r['photo_date']}, "+('before Gaia saw it' if r['days_from_first_gaia_visit']<0 else 'Gaia had it at G '+r['gaia_G_that_day'] if r['gaia_G_that_day'] else 'in a long gap between two Gaia visits')+')' for r in un) or 'none'}. There the bright core of the galaxy does not subtract cleanly, or the light was already very faint.
- **How often this fools itself:** {f'the same steps with two photos that were both taken outside the event gave {len(fc)} false points in {len(c)} tries.' if c else 'not measured yet.'}

A point counts as seen when it stands out by more than 8 times the noise, lies within 0.5″ of Gaia's place in both directions, at least 8 stars line the two photos up, and there is no dark spot right beside it (that would mean the core moved or blurred between the two photos). S2 and S59 are judged by eye: the point is plain to see, but only 6 and 7 stars line their photos up. All measurements: [chance_photos.csv](chance_photos.csv).

""")
