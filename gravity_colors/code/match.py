# Gaia minus radio for every lens image (mas). Uses frozen rules (RULES.md).
import json,math
from names import rows
R=json.load(open('rfc.json')); G=json.load(open('g4.json'))
out=[]
for n,a,d in rows:
    cd=math.cos(math.radians(d))
    rad=[x for x in R if math.hypot((x[0]-a)*cd,x[1]-d)*3600<30]
    for x in rad:
        c=x[2]; ea,ed,co=float(c[59:65]),float(c[66:72]),float(c[75:81])
        best=None
        for g in G.get(n,[]):
            dx=(float(g['ra'])-x[0])*3.6e6*cd; dy=(float(g['dec'])-x[1])*3.6e6
            r=math.hypot(dx,dy)
            if r<150 and (best is None or r<best[0]): best=(r,dx,dy,g)
        o=dict(lens=n,img=c[:14].strip(),ra=x[0],dec=x[1],era=ea*cd,edec=ed,nobs=int(c[82:89]))
        if best:
            g=best[3]; o.update(dx=best[1],dy=best[2],gx=float(g['ra_error']),gy=float(g['dec_error']),gc=float(g['ra_dec_corr'] or 0),G=float(g['phot_g_mean_mag'] or 99),ps=g['astrometric_params'],exn=float(g['astrometric_excess_noise'] or 0),gra=float(g['ra']),gdec=float(g['dec']))
        out.append(o)
json.dump(out,open('match.json','w'),indent=0)
if __name__=='__main__':
    for o in out:
        s=f"{o['lens']:12s} {o['img']:15s} radio err {o['era']:.2f},{o['edec']:.2f} n{o['nobs']}"
        if 'dx' in o: s+=f" | Gaia-radio {o['dx']:+7.2f} {o['dy']:+7.2f}  gaia err {o['gx']:.2f},{o['gy']:.2f} G{o['G']:.2f} p{o['ps']} exn{o['exn']:.2f}"
        print(s)
