import urllib.request,urllib.parse,io,sys,numpy as np; from concurrent.futures import ThreadPoolExecutor; from PIL import Image,ImageDraw,ImageFont
out,ra,de,fov=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); N=330
H=['CDS/P/DECaPS/DR2/color','CDS/P/PanSTARRS/DR1/color-i-r-g','CDS/P/VPHAS/DR4/Halpha','CDS/P/SHS','CDS/P/DECaPS/DR2/r','CDS/P/2MASS/color','CDS/P/VISTA/VVV/DR4/ColorJYZ','CDS/P/allWISE/W1','CDS/P/allWISE/W2','CDS/P/allWISE/W3','CDS/P/allWISE/W4','CSIRO/P/RACS/low/I','CSIRO/P/RACS/mid/I','CSIRO/P/RACS/high/I','CDS/P/SUMSS','CDS/P/GLIMPSE360','CDS/P/SPITZER/color','CDS/P/NVSS','CDS/P/DSS2/red','CDS/P/IPHAS/DR2/halpha']
def one(h):
    e={} if 'olor' in h else {'stretch':'asinh','cmap':'magma' if 'RACS' in h or 'SUMSS' in h or 'NVSS' in h else 'gray'}
    for b in('alasky','alaskybis'):
        try:
            im=Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://{b}.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=N,height=N,fov=fov/60,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='jpg',**e)),headers={'User-Agent':'research script'}),timeout=60).read())).convert('RGB'); return h,(im if np.asarray(im).std()>1.5 else None)
        except Exception as x: pass
    return h,None
with ThreadPoolExecutor(5) as ex: R=[r for r in ex.map(one,H) if r[1]]
c=5; W=Image.new('RGB',(c*(N+5),-(-len(R)//c)*(N+22)),'#111'); d=ImageDraw.Draw(W); f=ImageFont.truetype('segoeui.ttf',14)
for i,(h,im) in enumerate(R): x,y=(i%c)*(N+5),(i//c)*(N+22); W.paste(im,(x,y+20)); d.text((x+3,y+1),h.split('/P/')[1],font=f,fill='#ddd'); q=N/2; d.line([x+q-30,y+20+q,x+q-14,y+20+q],fill='#ffcc33',width=2); d.line([x+q,y+20+q-30,x+q,y+20+q-14],fill='#ffcc33',width=2)
W.save(out); print(len(R))
