import sys,io,csv; sys.path.insert(0,'TOOLS'); import sq,numpy as np,time
O=[]
E=[2.45,2.55,2.65,2.75,2.9,3.1,3.4,4.25]
for a,b in zip(E,E[1:]):
    for k in range(5):
        try:
            t=sq.q(f"select ra,dec,z,plate,mjd,fiberid,sn_median_all,bal_prob,bi_civ,ai_civ,psfmag_g,psfmag_r,psfmag_i,nspec from mos_sdss_dr16_qso where z>={a} and z<{b} and sn_median_all>=4",280); L=t.splitlines(); assert 'ra,dec' in L[1],t[:200]; r=list(csv.reader(L[2:])); break
        except Exception as e: print(a,repr(e)[:100],flush=True); time.sleep(8)
    O+=r; print(a,b,len(r),len(O),flush=True); time.sleep(1)
A=np.array([[float(x or -1) for x in r] for r in O]); np.save('sloan.npy',A); print(A.shape)
