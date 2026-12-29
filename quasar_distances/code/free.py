# free.py i n : best value over all redshifts against the published one, for controls (A, C) and suspects (B, B2)
import os; S=open('race.py').read().split("for j in [j")[0].replace("m,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=json.load","i,n=int(sys.argv[1]),int(sys.argv[2]); m='run'; L=json.load"); exec(S)
J=[j for f in('list.json','list2.json','listc.json','listr.json') for j in json.load(open('../zaudit/'+f))]
def ha(x,f,e,z):
    u=np.log(x/(.6565*(1+z))); a=abs(u)<.022; c=(abs(u)>.045)&(abs(u)<.16)
    if a.sum()<1 or c.sum()<8: return None
    p=np.polyfit(u[c],f[c],1); R=f-np.polyval(p,u); s=max(1.4826*np.median(abs(R[c]-np.median(R[c]))),np.median(e[c])); return float(np.mean(R[a])/s*a.sum()**.5)
for j in J[i::n]:
    if not os.path.exists(f"spx/{j['id']}.json"): continue
    try: g=gains(j['id'])
    except Exception as ex: continue
    x,f,e,r,Z,D,sc,c0=g
    if len(x)<100: continue
    p,zp=best(g,j['z'],.03); u=np.log((1+Z)/(1+j['z'])); o=abs(u)>.03; b=np.where(o)[0][np.argmax(D[o])]; q,zf=best(g,float(Z[b]),.01); u2=np.log((1+Z)/(1+zf)); o2=o&(abs(u2)>.03); sec=float(D[o2].max()); out.append(dict(id=j['id'],set=j['set'],z=j['z'],p=p,zpb=zp,f=q,zf=zf,second=sec,ha=ha(x,f,e,zf),W=q-p))
json.dump(out,open(f'../zaudit/free_{i}.json','w'))
