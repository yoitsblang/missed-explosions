import json,sys,glob
R=[json.loads(l) for f in glob.glob('spx/t6A_?.jsonl') for l in open(f)]; bad=[r for r in R if 'err' in r]; R=[r for r in R if 'err' not in r]; print('fits',len(R),'errors',len(bad),[b['name'] for b in bad][:9]); R.sort(key=lambda r:-r['gain'])
ok=lambda r:abs(r['zl']-r['zt'])<=.05*(1+r['zt'])
A=[r for r in R if r['gain']>=1000 and r['hi']-r['lo']<=.12]
print('RULE: %d of %d right'%(sum(map(ok,A)),len(A)),'| galaxies below 0.6: %d of %d'%(sum(ok(r) for r in A if r['zt']<=.6),sum(r['zt']<=.6 for r in A)),'| found below .6: %d of %d'%(sum(ok(r) for r in A if r['zl']<=.6),sum(r['zl']<=.6 for r in A)))
for r in R[:45]: print('%-18s zs %.2f true %.3f mine %.2f (%.2f-%.2f) d %+.3f gain %5d chi %.2f gal %.0f qso %.0f %s %s'%(r['name'],r['zs'],r['zt'],r['zl'],r['lo'],r['hi'],(r['zl']-r['zt'])/(1+r['zt']),r['gain'],r['chi'],r['galH'],r['qsoH'],'ok' if ok(r) else 'WRONG','' if r['gain']>=1000 and r['hi']-r['lo']<=.12 else '-'))
for lo,hi in((300,1000),(100,300),(0,100)): S=[r for r in R if lo<=r['gain']<hi]; print(lo,hi,sum(map(ok,S)),'of',len(S))
