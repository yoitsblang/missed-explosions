import sys,csv,json,time,math; sys.path.insert(0,'DATA/misfit'); from sq import q; from load import *
O=json.load(open('sv5.json')); ids={x['sdss_id']:k for k,v in O.items() for x in v}; print(q("SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME='boss_vi_results'",60).split()[1:40]); R={}
for tb in('spAll_epoch','spAll_allepoch'):
    L=list(ids)
    for a in range(0,len(L),50):
        for k in range(4):
            try: r=q(f"SELECT sdss_id,mjd,class,z,zwarning,sn_median_all FROM {tb} WHERE sdss_id IN ({','.join(L[a:a+50])})",120); break
            except Exception as e: r=''; print(tb,a,repr(e)[:100]); time.sleep(6)
        if 'rror' in r[:200]: print(r[:300]); break
        for x in csv.DictReader(l for l in r.splitlines() if l and l[0]!='#'): R.setdefault(ids[x['sdss_id']],[]).append((x['class'],round(float(x['z']),4),x['zwarning'],round(float(x['sn_median_all']),1),x['mjd'],tb[6:9]))
json.dump(R,open('spall.json','w')); D={t['ID']:t for t in T}; n=g=0
for k in sorted(R,key=lambda k:-fl(D[k]['beta-max'])):
    z=fl(D[k]['z']); v=sorted(set(R[k])); n+=1; ok=z is not None and any(abs(math.log((1+x[1])/(1+z)))<.01 for x in v if x[0]!='STAR'); g+=ok
    if not ok: print(k,D[k]['OName'],'beta',D[k]['beta-max'],'z',z,v)
print(n,g)
