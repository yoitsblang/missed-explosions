import sys,json,urllib.request,urllib.parse; sys.path.insert(0,'F:/Clusters/nova/holes'); import known,cross2; sys.path.append('F:/Clusters'); import dl
P='F:/Clusters/nova/holes/'; o,a,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
def u(x,t=60):
    try: return urllib.request.urlopen(urllib.request.Request(x,headers={'User-Agent':'research script'}),timeout=t).read().decode()
    except Exception as e: return 'ERR '+repr(e)[:150]
print('known',known.best([('x',a,d)],60)); print('gaia',json.load(open(P+'gaia.json')).get(o),json.load(open(P+'gsum.json')).get(o)); print('r2',[x for x in [json.load(open(P+'r2.json')).get(o)]]); print('gal',json.load(open(P+'gal.json')).get(o)); print('x',json.load(open(P+'cross2.json')).get(o))
print('desi',dl.dl(f"select targetid,z,zwarn,spectype,subtype,mean_fiber_ra,mean_fiber_dec from desi_dr1.zpix where q3c_radial_query(mean_fiber_ra,mean_fiber_dec,{a},{d},0.0014)",60)[:400])
for t in('ls_dr9','ls_dr10'): print(t,dl.dl(f"select ra,dec,type,mag_g,mag_r,mag_z,mag_w1,mag_w2,snr_g,snr_r,snr_z,mjd_min,mjd_max,nobs_g,nobs_r,nobs_z,shape_r,dchisq_1,dchisq_2,dchisq_3 from {t}.tractor where q3c_radial_query(ra,dec,{a},{d},0.0028)",60)[:900])
q='select top 5 p.objid,p.ra,p.dec,p.type,p.modelMag_u,p.modelMag_g,p.modelMag_r,p.modelMag_i,p.modelMag_z,p.mjd,z.z as zp,z.zErr from PhotoObj p join dbo.fGetNearbyObjEq(%f,%f,0.12) n on n.objid=p.objid left join Photoz z on z.objid=p.objid'%(a,d)
print('sdss',u('https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch?'+urllib.parse.urlencode(dict(cmd=q,format='csv'))))
print('ps1',u(f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack.csv?ra={a}&dec={d}&radius=0.0014&columns=%5BraStack,decStack,gPSFMag,rPSFMag,iPSFMag,zPSFMag,gKronMag,rKronMag,iKronMag,zKronMag%5D"))
