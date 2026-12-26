# radio and X-ray lists around a place through VizieR (VLASS epoch 1 comp., RACS low/mid, LoTSS DR2, eRASS1, 4XMM, 2SXPS)
import sys,json,urllib.request,urllib.parse
T=dict(VLASS1='J/ApJS/255/30/comp',RACSlow='J/other/PASA/38.58/gausscut',RACSmid='J/other/PASA/41.3/gaussian',LoTSS='J/A+A/659/A1/catalog',eRASS1='J/A+A/682/A34/erass1-m',eRASS1hard='J/A+A/682/A34/erass1-h',SXPS='IX/58/2sxps',XMM='IX/69/xmm4d13s')
P={o:(v['ra'],v['dec']) for o,v in json.load(open('off.json')).items()}
for o in sys.argv[1:] or P:
    a,d=P[o]; R=[]
    for n,t in T.items():
        try:
            s=urllib.request.urlopen(urllib.request.Request('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':t,'-c':f'{a:.6f} {d:+.6f}','-c.rs':'15' if 'eRASS' in n else '5','-out.max':'3','-out.add':'_r'}),headers={'User-Agent':'research script'}),timeout=60).read().decode()
            L=[l for l in s.split('\n') if l and not l.startswith('#')]; e=[l for l in s.split('\n') if 'Error' in l or 'No table' in l or '****' in l][:1]; R.append(f"{n}:{'HIT '+' '.join(L[0].split(chr(9))[:14])+' | '+' '.join(L[3].split(chr(9))[:14]) if len(L)>3 else '0' if '#Table' in s or '#Name' in s or not e else e[0][:60]}")
        except Exception as e: R.append(f'{n}:{repr(e)[:40]}')
    print(o,R,flush=True)
