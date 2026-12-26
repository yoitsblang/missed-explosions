import json,math
def rd(p,h=0):
    L=[l.split('\t') for l in open(p,encoding='utf8').read().splitlines() if l and l[0]!='#']; H=[x.strip() for x in L[0]]; return [dict(zip(H,[c.strip() for c in l])) for l in L[3:]]
C={c['GaiaDR3']:c for c in rd('cns5.tsv') if c.get('GaiaDR3')}; H=rd('lhs.tsv'); P=rd('pc10.tsv'); O=json.load(open('ghosts2.json')); N={}
FAM={'3864972938605115520':'Wolf 359','35227046884571776':"Teegarden's Star",'3098328182579892096':'Ross 619','3139847906307949696':"Luyten's Star",'3519785523672576384':'Ross 695','6412596012146801152':'Epsilon Indi B'}
for o in O:
    g=o['gaia']; 
    if g in N: continue
    n=[]; c=C.get(g)
    if g in FAM: n.append(FAM[g])
    if c and c['GJ'] and float(''.join(x for x in c['GJ'] if x in '0123456789.') or 0)<10000: n.append('GJ '+c['GJ']+c['Comp'])
    for h in H:
        try: a,d,pm=float(h['_RAJ2000']),float(h['_DEJ2000']),float(h['pm'])
        except Exception: continue
        if abs(d-o['sde'])<.03 and abs((a-o['sra'])*math.cos(math.radians(d)))<.03 and abs(pm-o['pm'])<.15*o['pm']: n.append('LHS '+h['LHS']+((' = '+h['Disc']) if h['Disc'] else '')); break
    for p in P:
        if p['_RA.icrs'] and abs(float(p['_DE.icrs'])-o['sde'])<.004 and abs(float(p['_RA.icrs'])-o['sra'])<.004 and p['Name'] not in n: n.append(p['Name'])
    N[g]=n
json.dump(N,open('names.json','w'),ensure_ascii=False)
for o in sorted(O,key=lambda o:-o['pm']):
    if o['pm']>.5: print(o['tns'],o['pm'],o['x'],N[o['gaia']])
