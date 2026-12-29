import sys,io,csv,json,math,time,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
from names import rows
def one(r):
    n,a,d=r; rad=20 if n.startswith('J1004') else 8
    q=f"select source_id,ra,dec,ra_error,dec_error,ra_dec_corr,phot_g_mean_mag,astrometric_params,astrometry_origin,unreliable_astrometry,blended,astrometric_excess_noise,ipd_frac_multi_peak,ipd_gof_harmonic_amplitude,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,ref_epoch,astrometric_matched_transits from gaiadr4.gaia_source where 1=CONTAINS(POINT(ra,dec),CIRCLE({a:.6f},{d:.6f},{rad/3600:.6f}))"
    b=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(); e=''
    for k in range(12):
        try:
            t=urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/tap-server/tap/sync',b,{'User-Agent':'research script'}),timeout=60).read().decode()
            return n,list(csv.DictReader(io.StringIO(t)))
        except urllib.error.HTTPError as x:
            if x.code==400: return n,'400 '+x.read().decode('utf8','replace')[150:700]
            e=str(x.code)+x.read().decode('utf8','replace')[:300]
        except Exception as x: e=repr(x)
        time.sleep(4+k)
    return n,e
if __name__=='__main__':
    try: out=json.load(open('g4.json'))
    except Exception: out={}
    todo=[r for r in rows if not out.get(r[0])]
    with ThreadPoolExecutor(4) as p:
        for n,g in p.map(one,todo):
            if isinstance(g,str): print('ERR',n,g[:300].replace('\n',' ')); continue
            out[n]=g
    json.dump(out,open('g4.json','w'),indent=0)
    for n,a,d in rows:
        print(n,' | '.join(f"G{float(g['phot_g_mean_mag'] or 99):.2f} e{float(g['ra_error']):.2f},{float(g['dec_error']):.2f} p{g['astrometric_params']} n{float(g['astrometric_excess_noise'] or 0):.1f} {(float(g['ra'])-a)*3600*math.cos(math.radians(d)):+.2f},{(float(g['dec'])-d)*3600:+.2f}" for g in out.get(n,[])))
