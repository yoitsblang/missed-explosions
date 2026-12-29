import sys,csv,io,time; sys.path.insert(0,'DATA/misfit'); from sq import q
def Q(s,t=300):
    for k in range(4):
        try:
            r=q(s,t)
            if 'error' in r[:300].lower(): print(r[:300])
            return r
        except Exception as e: print(repr(e)[:80]); time.sleep(8)
print(Q("SELECT z_conf,class_person,COUNT(*) n,SUM(CASE WHEN z_vi>0.01 THEN 1 ELSE 0 END) nvi,SUM(CASE WHEN z_qn>0.01 THEN 1 ELSE 0 END) nqn,SUM(CASE WHEN zwarning=0 THEN 1 ELSE 0 END) ok FROM mos_sdss_dr16_qso GROUP BY z_conf,class_person ORDER BY z_conf,class_person"))
for nm,c in (('pipe','z_pipe'),('qn','z_qn')):
    print(nm,Q(f"SELECT COUNT(*) n,SUM(CASE WHEN ABS(LOG((1+{c})/(1+z_vi)))>0.05 THEN 1 ELSE 0 END) bad FROM mos_sdss_dr16_qso WHERE z_vi>0.01 AND {c}>0.01 AND z_conf=3"))
    r=Q(f"SELECT sdss_name,ra,dec,plate,mjd,fiberid,z,z_vi,z_pipe,z_qn,z_conf,zwarning,class_person,is_qso_qn FROM mos_sdss_dr16_qso WHERE z_vi>0.01 AND {c}>0.01 AND z_conf=3 AND ABS(LOG((1+{c})/(1+z_vi)))>0.05"); open(nm+'.csv','w').write(r); print(r[:400],len(r.splitlines()))
