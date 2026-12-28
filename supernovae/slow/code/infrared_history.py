# infrared history done properly: detections within 5" per half-year, against a steady reference star in the same frames (= how many exposures there were)
import sys,urllib.request,urllib.parse,csv,collections,math,json
P='../../../../missed-explosions/supernovae/'; R={r['name']:r for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(P+f,encoding='utf8'))}
def gator(cat,a,d,rad,cols):
    u='https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?'+urllib.parse.urlencode(dict(catalog=cat,spatial='cone',objstr=f'{a} {d}',radius=rad,outfmt=1,selcols=cols)); t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=280).read().decode(); H=[h.strip() for h in next(l for l in t.split('\n') if l.startswith('|')).strip('|').split('|')]; return [dict(zip(H,l.split())) for l in t.split('\n') if l and l[0] not in '\\|' and len(l.split())>=len(H)]
half=lambda m:round((2000+(float(m)-51544.5)/365.25)*2)/2
for n in sys.argv[1:]:
    r=R[n]; a,d=float(r['ra_deg']),float(r['dec_deg']); s=lambda q:math.hypot((float(q['ra'])-a)*math.cos(math.radians(d)),float(q['dec'])-d)*3600
    W=gator('allwise_p3as_psd',a,d,300,'ra,dec,w1mpro,w2mpro,cc_flags'); W.sort(key=s); print('==',n,'allwise near:',[(round(s(q),1),q['w1mpro'],q['w2mpro'],q['cc_flags']) for q in W[:4]]); ref=[q for q in W if 11<float(q['w1mpro'])<13 and s(q)<290 and q['cc_flags'][:2]=='00' and all(q is x or math.hypot((float(q['ra'])-float(x['ra']))*math.cos(math.radians(d)),float(q['dec'])-float(x['dec']))*3600>15 for x in W)][0]
    A=gator('neowiser_p1bs_psd',a,d,5,'ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags'); B=gator('neowiser_p1bs_psd',ref['ra'],ref['dec'],3,'ra,dec,mjd,w1mpro,w1sigmpro'); N=collections.Counter(half(q['mjd']) for q in B); D=collections.defaultdict(list)
    for q in A:
        if q['w1mpro']!='null': D[half(q['mjd'])].append((float(q['w1mpro']),float(q['w2mpro']) if q['w2mpro']!='null' and q['w2sigmpro']!='null' else None))
    O=[]
    for y in sorted(N):
        w=sorted(x[0] for x in D[y]); w2=sorted(x[1] for x in D[y] if x[1]); O.append((y,len(w),N[y],w[len(w)//2] if w else None,w2[len(w2)//2] if w2 else None,len(w2))); print('  ',y,'seen on %d of %d'%(len(w),N[y]),'W1',O[-1][3],'W2',O[-1][4],'(%d)'%len(w2))
    json.dump(O,open(f'wise_{n}.json','w'))
