# are the two bursts at different places?  offset with error, + all that pass the shape test -> two4.json
import json,os,numpy as np,collections
P='../../unrep/'; O=json.load(open('two2.json')); G3=set(json.load(open('two3.json'))); out={}
for o,r in O.items():
    F=next(P+k+'/'+o+'.json' for k in('dl','d') if os.path.exists(P+k+'/'+o+'.json')); D=json.load(open(F))['det']; q=[]
    for e in r['ep']:
        z=[z for z in D if z.get('magpsf') and z['isdiffpos'] in(1,'1','t') and e['t0']-.01<=z['mjd']<=e['t1']+.01]
        x=np.array([z['ra'] for z in z]); y=np.array([z['dec'] for z in z]); s=np.array([max(.06,.9*z['sigmapsf']) for z in z]); w=1/s**2; c=np.cos(np.radians(y[0]))
        # clip
        mx,my=np.median(x),np.median(y); k=np.hypot((x-mx)*c,y-my)*3600<1.2; 
        if k.sum()<3: break
        x,y,w=x[k],y[k],w[k]; mx,my=(x*w).sum()/w.sum(),(y*w).sum()/w.sum(); sx=np.sqrt((w*((x-mx)*c*3600)**2).sum()/w.sum()/(len(x)-1)); sy=np.sqrt((w*((y-my)*3600)**2).sum()/w.sum()/(len(x)-1)); q.append((mx,my,max(sx,.04),max(sy,.04),len(x)))
    if len(q)<2: continue
    a,b=q; dx=(b[0]-a[0])*np.cos(np.radians(a[1]))*3600; dy=(b[1]-a[1])*3600; sep=np.hypot(dx,dy); err=np.sqrt(((dx*np.hypot(a[2],b[2]))**2+(dy*np.hypot(a[3],b[3]))**2))/max(sep,1e-3); sig=np.sqrt((dx/np.hypot(a[2],b[2]))**2+(dy/np.hypot(a[3],b[3]))**2)
    r['off']=[round(float(sep),2),round(float(err),2),round(float(sig),1)]; out[o]=r
json.dump(out,open('two4.json','w'))
S=[o for o,r in out.items() if r['off'][0]>.35 and r['off'][2]>3.5 and min(q['pk'] for q in r['ch'])>16.5 and max(q['chi'] for q in r['ch'])<4 and min(q['sn'] for q in r['ch'])>=4 and min(q['len'] for q in r['ch'])>=6]
S.sort(key=lambda o:-out[o]['off'][2]); print(len(out),len(S)); json.dump(S,open('two4sel.json','w'))
import math
def gb(ra,de):
    ra,de=map(math.radians,(ra,de)); return math.degrees(math.asin(math.sin(de)*math.sin(math.radians(27.12825))+math.cos(de)*math.cos(math.radians(27.12825))*math.cos(ra-math.radians(192.85948))))
for o in S:
    r=out[o]; print(o,'%.5f %.5f b=%.0f'%(r['ep'][0]['ra'],r['ep'][0]['dec'],gb(r['ep'][0]['ra'],r['ep'][0]['dec'])),'off',r['off'],'gap',r['gap'],[(q['pk'],q['len'],q['n'],q['chi'],int(q['pre'])) for q in r['ch']],'nr',round(r['star'][3] or 9,1),r['x'].get('g_r_max'))
