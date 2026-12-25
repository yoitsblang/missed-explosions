# all sky: vari_summary rows with a huge, orderly range; in slices because anonymous jobs are cut at 60 s
import sys,os,csv,time; sys.path.insert(0,'F:/Clusters'); import ajob; from concurrent.futures import ThreadPoolExecutor as TP
N=int(sys.argv[1]); TOT=6917529027641081856; W=TOT//N; which=eval(sys.argv[2]) if len(sys.argv)>2 else range(N)
C="v.source_id,g.ra,g.dec,g.l,g.b,g.phot_g_mean_mag,g.bp_rp,g.parallax,g.parallax_error,g.pmra,g.pmdec,g.ruwe,g.phot_variable_best_class,g.astrometric_matched_transits,v.num_selected_g_fov,v.range_mag_g_fov,v.trimmed_range_mag_g_fov,v.min_mag_g_fov,v.max_mag_g_fov,v.median_mag_g_fov,v.skewness_mag_g_fov,v.abbe_mag_g_fov,v.range_mag_bp,v.range_mag_rp,v.time_duration_g_fov,v.in_vari_microlensing,v.in_vari_yso,v.in_vari_agn"
def go(i):
    n=f'nw_{N}_{i}'
    if os.path.exists(f'pn/{n}.csv'): return
    q=f"select {C} from gaiadr4.vari_summary v join gaiadr4.gaia_source g on g.source_id=v.source_id where v.source_id between {i*W} and {(i+1)*W-1} and v.range_mag_g_fov between 1.5 and 3.5 and v.abbe_mag_g_fov<0.6 and v.time_duration_g_fov<800 and v.min_mag_g_fov between 14.5 and 19.6 and v.in_vari_long_period_variable='false'"
    try: ajob.run(n,q,wait=200)
    except Exception as e: print(n,repr(e)[:100],flush=True)
with TP(2) as p: list(p.map(go,which))
print('END',sum(os.path.exists(f'pn/nw_{N}_{i}.csv') for i in range(N)),'of',N)
