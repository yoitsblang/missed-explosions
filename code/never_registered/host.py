# galaxy at each place: Legacy Surveys DR9 within 8" (type, r, forced infrared colour, photometric distance, measured distance) and SDSS spectra -> host.json {oid:[...]}
import sys,json,csv,io,math,os,time; sys.path.append('F:/Clusters'); from dl import dl
P='F:/Clusters/nova/unrep/'; F=P+'host.json'; O=json.load(open(F)) if os.path.exists(F) else {}; R=json.load(open(P+'shape.json')); G=[o for o in json.load(open(P+'good.json')) if o not in O]; n=int(sys.argv[1]) if len(sys.argv)>1 else 25; t0=time.time()
f=lambda x:float(x) if x not in('','nan','None') else None
for k in range(0,len(G),n):
    S=G[k:k+n]; s=dl(' union all '.join(f"(select '{o}' as oid,t.ra,t.dec,t.type,t.mag_g,t.mag_r,t.mag_z,t.flux_w1,t.flux_w2,t.flux_ivar_w1,t.flux_ivar_w2,t.shape_r,t.shape_e1,t.shape_e2,p.z_phot_median,p.z_phot_std,p.z_spec from ls_dr9.tractor t left join ls_dr9.photo_z p on t.ls_id=p.ls_id where q3c_radial_query(t.ra,t.dec,{R[o]['ra']},{R[o]['dec']},0.0033))" for o in S),110)
    if not s.startswith('oid'): print('FAIL',k,s[:140].replace('\n',' '),flush=True); time.sleep(5); continue
    D={o:[] for o in S}
    for r in csv.DictReader(io.StringIO(s)):
        o=r['oid']; a,d=R[o]['ra'],R[o]['dec']; e=(float(r['ra'])-a)*math.cos(math.radians(d))*3600; q=(float(r['dec'])-d)*3600; w1,w2=f(r['flux_w1']),f(r['flux_w2']); i1,i2=f(r['flux_ivar_w1']),f(r['flux_ivar_w2'])
        W=None
        if w1 and w2 and w1>0 and w2>0 and i1 and i2: W=[round(-2.5*math.log10(w1/w2)+(3.339-2.699)*1.0,2),round(1.0857*math.hypot(1/w1/i1**.5,1/w2/i2**.5),2)]   # AB to Vega: W1-W2(Vega)=AB+0.64
        D[o].append(dict(s=round(math.hypot(e,q),2),e=round(-e,2),n=round(-q,2),ty=r['type'],g=f(r['mag_g']),r=f(r['mag_r']),z=f(r['mag_z']),w=W,R=f(r['shape_r']),pz=f(r['z_phot_median']),pe=f(r['z_phot_std']),sz=f(r['z_spec'])))
    for o in S: O[o]=sorted(D[o],key=lambda x:x['s'])
    json.dump(O,open(F+'.t','w')); os.replace(F+'.t',F); print(k+len(S),'of',len(G),round(time.time()-t0),'s',flush=True)
