# colour picture around every near pair (centre between the two) -> pic/<a>_<b>.png, pic.json
import json,urllib.request,io,os,time,numpy as np
from PIL import Image
N=json.load(open('near.json')); lines=set(); ent=json.load(open('../rocks/ent.json'))
for k in json.load(open('../lines/lines.json')):
    for n in k: lines.add(ent[n][0])
ty=lambda q:bool(q) and q.startswith(('SN','SLSN','TDE'))
W={frozenset((o['a'],o['b'])) for o in json.load(open('../twonames/twin.json'))}
if os.path.exists('twins.json'): W|={frozenset((o['a'][0],o['b'][0])) for o in json.load(open('twins.json')) if o['k'].startswith('twin')}
J=json.load(open('pic.json')) if os.path.exists('pic.json') else {}
def op(u):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=50).read()
        except Exception as e: time.sleep(3)
for o in N:
    a,b=o['a'],o['b']
    if a[0] in lines or b[0] in lines: continue
    if not((ty(a[1]) and ty(b[1])) or frozenset((a[0],b[0])) in W): continue
    g=f"pic/{a[0]}_{b[0]}.png".replace(' ',''); 
    if os.path.exists(g): continue
    r0,d0=(a[2]+b[2])/2,(a[3]+b[3])/2; w=max(36,min(240,3.2*o['s']+20)); im=None; src=None
    for lay in('ls-dr10','ls-dr9'):
        q=op(f'https://www.legacysurvey.org/viewer/jpeg-cutout?ra={r0:.6f}&dec={d0:.6f}&layer={lay}&pixscale={w/360:.4f}&size=360')
        if q:
            i=Image.open(io.BytesIO(q)).convert('RGB'); m=np.asarray(i,float)
            if m[120:240,120:240].std()>3 and (m.reshape(-1,3)==m[0,0]).all(1).mean()<.3: im=i; src='Legacy Surveys'; break
        time.sleep(.7)
    if im is None:
        s='CDS/P/PanSTARRS/DR1/color-i-r-g' if d0>-30 else 'CDS/P/DSS2/color'; q=op(f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips={s}&width=360&height=360&fov={w/3600:.7f}&projection=TAN&coordsys=icrs&ra={r0:.6f}&dec={d0:.6f}&format=jpg')
        if q: im=Image.open(io.BytesIO(q)).convert('RGB'); src='Pan-STARRS1' if d0>-30 else 'DSS2'
    if im: im.save(g); J[g]=dict(a=a[0],b=b[0],r0=r0,d0=d0,w=w,src=src); json.dump(J,open('pic.json','w'))
    print(g,src,round(w),flush=True); time.sleep(.7)
print('END')
