# extended (galaxy) or point (star)?  Pan-STARRS1 DR2 mean + stack: psf minus Kron magnitude; galaxy when > 0.05 in r or i -> sr/ext.json
import sys,json,os,csv,io,math,time,urllib.request; sys.path.append('F:/Clusters/nova/holes'); sys.path.append('F:/Clusters/nova/holes/sr'); import fsel
F='F:/Clusters/nova/holes/sr/ext.json'; O=json.load(open(F)) if os.path.exists(F) else {}
def ps(a,d,R=5):
    u=f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack.csv?ra={a}&dec={d}&radius={R/3600:.6f}&columns=[raMean,decMean,gPSFMag,rPSFMag,iPSFMag,gKronMag,rKronMag,iKronMag,primaryDetection,nDetections]"
    s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode(); L=[]
    for r in csv.DictReader(io.StringIO(s)):
        f=lambda k:float(r[k]) if r.get(k) and float(r[k])>0 else None; q=math.hypot((float(r['raMean'])-a)*math.cos(math.radians(d)),float(r['decMean'])-d)*3600
        L.append([round(q,2),f('rPSFMag'),f('rPSFMag') and f('rKronMag') and round(f('rPSFMag')-f('rKronMag'),2),f('iPSFMag'),f('iPSFMag') and f('iKronMag') and round(f('iPSFMag')-f('iKronMag'),2),r.get('primaryDetection')])
    return sorted(L,key=lambda x:x[0])
if __name__=='__main__':
    N=json.load(open('F:/Clusters/nova/holes/sr/fnames.json')) if os.path.exists('F:/Clusters/nova/holes/sr/fnames.json') else {}
    print('CTL star (Landolt-like)',ps(210.9000,54.2000,20)[:2]); 
    for v in fsel.all():
        h=v['h']
        if v['why'] and not v['why'].startswith('WAIT galaxy'): continue
        if (h and h['R']<=4 and h['psf']>.8) or v['id'] in O: continue
        try: O[v['id']]=ps(v['ra'],v['dec']); json.dump(O,open(F,'w'))
        except Exception as e: print(v['id'],repr(e)[:100])
        time.sleep(.5); print(N.get(v['id']),v['id'],'b',v['o']['b'],'LS point at',h and h['psf'],'|',O.get(v['id'],[])[:3])
