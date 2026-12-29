import json,sys,glob,numpy as np; sys.stdout.reconfigure(encoding='utf8')
L={m['id']:m for m in json.load(open(sys.argv[1],encoding='utf8'))}; R=[json.loads(l) for f in sys.argv[2:] for l in open(f)]
def verdict(r):
    b=r['bands']; ok=[k for k,v in b.items() if v['snG']>5 and min(v['dA'],v['dB'])>25 and v['d2']>25]; al,ac=r['along'],r['across']
    betw=0<al<1 and abs(ac)<=.25 and min(al,1-al)>=.08 and min(np.hypot(al,ac),np.hypot(1-al,ac))*r['sep']>=.15; V,H='VIS','H' if 'H' in b else [k for k in b][-1]
    c=lambda k,x='': (b[V][k]-b[H][k]) if V in b and b[V].get(k) is not None and b[H].get(k) is not None else None
    cA,cB,cG=c('A'),c('B'),c('G'); red=cG is None and b[H]['G'] is not None or (cG is not None and cA is not None and cG>cA); same=cA is not None and cB is not None and abs(cA-cB)<=.3
    dc=None if cA is None or cB is None else round(cB-cA,2)
    return dict(n=ok,betw=betw,red=bool(red),dc=dc,gal=len(ok)>=2 and betw and red,lens=len(ok)>=2 and betw and red and same,cA=cA,cG=cG,ext=r['re'])
if __name__=='__main__':
    for r in sorted(R,key=lambda r:list(L).index(r['id'])):
        m=L[r['id']]; t=(m.get('txt') or m.get('lem') or f"{'/'.join(m['src'])} {m.get('dg','')}{m.get('hg','')} sep {str(m.get('sep'))[:4]}")
        if 'err' in r: print(r['id'],'ERR',r['err'][:60],t[-40:]); continue
        v=verdict(r); b=r['bands'].get('H') or list(r['bands'].values())[-1]; print(f"{r['id']:15s} sep {r['sep']:.2f} al {r['along']:6.2f} ac {r['across']:6.2f} re {r['re']:.2f} {'GAL ' if v['gal'] else '    '}{'LENS' if v['lens'] else '    '} bands {len(v['n'])} dcol {v['dc']} H: A {b['A']} B {b['B']} G {b['G']} sn {b['snG']} dA {b['dA']:.0f} dB {b['dB']:.0f} dP {b['dP']:.0f} c2 {b['c2']} | {t[-44:]}")
