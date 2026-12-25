# my own published Gaia list (S numbers): near(L,R) -> {id:[(sep,name)]}
import csv,math
D='repo/missed-explosions/supernovae/'
T=[(float(r['ra_deg']),float(r['dec_deg']),r['name']) for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(D+f,encoding='utf8'))]
def near(L,R=3):
    H={}
    for o,a,d in L:
        for x,y,n in T:
            s=math.hypot(((x-a+180)%360-180)*math.cos(math.radians(d)),y-d)*3600
            if s<R: H.setdefault(o,[]).append((round(s,2),n))
    return H
