# T3: ONE run of the frozen rule 3 on the register entries without a type (T3_rules.md). Refuses to run twice or on an incomplete download.
import sys; sys.argv=['x']; src=open('F:/Clusters/nova/cls/v3/rule3.py',encoding='utf8').read().split("if __name__=='__main__':")[0]; exec(src)
import hashlib; assert hashlib.sha256(open(HERE+'v3/rule3.py','rb').read()).hexdigest().startswith('d16094d0')
F=HERE+'big/run3.json'; assert not os.path.exists(F),'already run'
A=json.load(open(HERE+'big/at.json',encoding='utf8')); miss=[a['id'] for a in A if not os.path.exists(XP+a['id']+'.csv') and not os.path.exists(XP+a['id']+'.none')]; assert not miss,f'{len(miss)} spectra not loaded yet'
C=known3([c['id'] for c in json.load(open(HERE+'controls.json'))]); T=bank(C); B={c['id'] for c in C}; assert not B&{a['id'] for a in A}; O=[]
for a in A:
    q=None
    if os.path.exists(XP+a['id']+'.csv'):
        try: q=judge3(load(a['id']),T,a['id'])
        except Exception as e: a['err']=repr(e)[:80]
    O.append({**{k:a.get(k) for k in('id','name','ra','dec','l','b','date','rep','intern','known','gal','err')},'G':a['G'],**(q or dict(ok=False,type=None))})
json.dump(O,open(F,'w'),default=str); P=[o for o in O if o['ok']]; print('entries',len(O),'judged',sum(o['type'] is not None for o in O),'errors',sum(bool(o.get('err')) for o in O),'ANSWERS',len(P),Counter(o['type'] for o in P))
print('below z 0.004 (no type published):',[(o['name'],o['type'],o['z']) for o in P if o['z']<.004]); print('within 1.5" of my own galaxy table:',sum(bool(o['gal']) and o['gal'][0]<=1.5 for o in P))
for lo,hi in((0,16.5),(16.5,17.5),(17.5,18.5),(18.5,21)): k=[o for o in O if lo<=o['G']<hi]; print('G',lo,hi,len(k),'answers',sum(o['ok'] for o in k))
