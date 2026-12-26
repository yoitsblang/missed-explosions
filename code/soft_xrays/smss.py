# SkyMapper DR4 photo-by-photo brightness of a place: cone service for the object number, then the TAP table by number
import urllib.request,urllib.parse,csv,io,sys,time
def get(u,d=None,t=60):
    e=None
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,d,{'User-Agent':'research script'}),timeout=t).read().decode('utf8','replace')
        except Exception as x: e=x; time.sleep(3*(k+1))
    raise RuntimeError(repr(e)[:300])
def q(s,t=60):
    b=get('https://api.skymapper.nci.org.au/public/tap/sync',urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s)).encode(),t)
    if '<VOTABLE' in b[:300]: raise RuntimeError(b[300:700])
    return list(csv.DictReader(io.StringIO(b)))
def lc(ra,de,r=2):
    b=get(f'https://skymapper.anu.edu.au/sm-cone/public/query?CATALOG=dr4.master&RA={ra}&DEC={de}&SR={r/3600:.6f}&RESPONSEFORMAT=CSV&VERB=3'); M=list(csv.DictReader(io.StringIO(b)))
    if not M: return []
    P=q(f"SELECT filter,image_id,mag_psf,e_mag_psf,mag_apc05,e_mag_apc05,flags,fwhm,nimaflags FROM dr4.photometry WHERE object_id IN ({','.join(m['object_id'] for m in M)})")
    if not P: return []
    I={x['image_id']:x for x in q(f"SELECT image_id,date,exp_time,img_qual FROM dr4.images WHERE image_id IN ({','.join({p['image_id'] for p in P})})")}
    return sorted((dict(p,**I.get(p['image_id'],{})) for p in P),key=lambda x:(x['filter'],x.get('date','')))
if __name__=='__main__':
    for x in lc(float(sys.argv[1]),float(sys.argv[2])): print(x['filter'],x.get('date'),'psf',x['mag_psf'],x['e_mag_psf'],'ap5',x['mag_apc05'],x['e_mag_apc05'],'flag',x['flags'],x['nimaflags'],'fwhm',x['fwhm'],x.get('exp_time'))
