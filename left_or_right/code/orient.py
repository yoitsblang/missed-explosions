# is the Euclid picture package the sky as seen (north up, east left) or its mirror image? compare bright galaxies with an independent survey (Legacy Surveys / PanSTARRS), all 8 orientations
import tarfile,io,pickle,numpy as np,urllib.request,collections,json
from PIL import Image
from scipy.ndimage import zoom,gaussian_filter
W=json.load(open('bright.json')); t=tarfile.open('q1/vis.tar','r:'); C=collections.Counter(); n=0
def norm(a): a=gaussian_filter(a.astype(float),2); a=a-np.median(a); return a/np.sqrt((a*a).sum()+1e-9)
try:
    for m in t:
        t.members=[]; b=m.name.split('/')[-1]
        if b not in W or n>=26: 
            if n>=26: break
            continue
        im=np.array(Image.open(io.BytesIO(t.extractfile(m).read())).convert('L')); ra,de,f=W[b]; best=None
        w=im.shape[1]
        for px in (.1,):   # arcsec per pixel of the Euclid mosaic; the package pictures keep that scale
            size=min(256,int(w*px/.262)); u=f'https://www.legacysurvey.org/viewer/cutout.jpg?ra={ra}&dec={de}&layer=ls-dr10-grz&pixscale=0.262&size={size}'
            try: L=np.array(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=25).read())).convert('L'))
            except Exception as e: print(b[:30],repr(e)[:60]); continue
            if L.std()<3: continue
            E=np.array(Image.fromarray(im).resize((L.shape[1],L.shape[0]),3)); A=norm(L); R=[]
            for fl in(0,1):
                for r in range(4):
                    X=np.rot90(E[:,::-1] if fl else E,r); 
                    if X.shape!=A.shape: X=np.array(Image.fromarray(X).resize((A.shape[1],A.shape[0])))
                    R.append(((A*norm(X)).sum(),fl,r))
            R.sort(reverse=True); n+=1; C[(R[0][1],R[0][2])]+=1; k=[q for q in R if q[1]!=R[0][1]][0]; print(f,b[-60:-26],im.shape,'best mirror',R[0][1],'turn',R[0][2],round(R[0][0],3),'best with the other hand',round(k[0],3),flush=True)
except Exception as e: print('end',repr(e)[:80])
print(C)
