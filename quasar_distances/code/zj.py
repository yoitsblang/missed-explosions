import re,glob,json,numpy as np
L={j['id']:j for j in json.load(open('list.json'))}; R=[]
for f in glob.glob('zq_*.txt'):
    for l in open(f,encoding='utf8'):
        m=re.search(r'^(\w+): points (\d+) \(left out (\d+), errors x([\d.]+)\) best z ([\d.]+) \(([\d.]+)-([\d.]+)\) better than no lines by (-?[\d.]+), next best z ([\d.]+) with (-?[\d.]+) \| true ([\d.]+) \| (.*)$',l)
        if not m: print('??',l[:120].strip()); continue
        ln={a.rsplit(' ',1)[0]:float(a.rsplit(' ',1)[1]) for a in m[12].split(', ') if a}; j=L[m[1]]; z=float(m[5]); g=float(m[8]); lead=g-float(m[10]); ha=ln.get('Ha',0); inr=.6565*(1+z)<5
        R.append(dict(id=m[1],set=j['set'],zp=j['z'],z=z,gain=g,lead=lead,ha=ha,ln=ln,G=j['G'],ref=j['rz'],name=j['name'],ra=j['ra'],dec=j['dec'],zq=j['zq'],n=int(m[2]),ok=lead>=21 and g>=60 and (ha>=2 or not inr),d=np.log((1+z)/(1+j['z']))))
json.dump(R,open('res.json','w'))
if __name__=='__main__':
    for s in 'AB':
        S=[r for r in R if r['set']==s]; O=[r for r in S if r['ok']]; C=[r for r in O if abs(r['d'])>.03]; print(s,'measured',len(S),'SPHEREx has an answer',len(O),'agree',len(O)-len(C),'clash',len(C))
        for r in sorted(C,key=lambda r:-r['lead']): print('  ',r['id'],r['name'],'G %.1f'%r['G'],'%.4f %+.4f'%(r['ra'],r['dec']),'published',r['zp'],'('+r['ref']+')','SPHEREx %.3f'%r['z'],'Quaia %.2f'%r['zq'],'gain %.0f lead %.0f'%(r['gain'],r['lead']),{k:v for k,v in r['ln'].items() if v>1})
