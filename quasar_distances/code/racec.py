# faint control group: ten false values each (from the B2 list), same race
import re; S=open('race.py').read().split("for j in [j")[0].replace("m,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=json.load","i,n=int(sys.argv[1]),int(sys.argv[2]); m='c'; L=json.load").replace("{'cal':'list.json','run':'list.json','r':'listr.json','b2':'list2.json'}[m]","'listc.json'").replace("B=[j for j in L if j['set']=='B']","B=json.load(open('../zaudit/list2.json'))")
exec(S)
for j in L[i::n]:
    try: g=gains(j['id'])
    except Exception as ex: print(j['id'],type(ex).__name__); continue
    if len(g[0])<100: continue
    p,zp=best(g,j['z'],.03); rnd=random.Random(j['id']); alt=[a['zq'] for a in rnd.sample(B,60) if abs(np.log((1+a['zq'])/(1+j['z'])))>.15][:10]; out.append(dict(id=j['id'],name=j['name'],z=j['z'],zb=zp,G=j['G'],p=p,alt=[(a,)+best(g,a,.03) for a in alt]))
json.dump(out,open(f'../zaudit/race_c_{i}.json','w'))
