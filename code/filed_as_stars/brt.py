# bright stars (Gaia G < 15) within 40" of a list of places, from Data Lab -> brt.json {oid:[[G, east offset, north offset]]}.  brt.py [file]
import json,csv,io,os,math,sys; sys.path.append('F:/Clusters'); from dl import dl
P='F:/Clusters/nova/holes/'; F=P+'brt.json'
def run(L,F=F,n=60):
    O=json.load(open(F)) if os.path.exists(F) else {}; L=[l for l in L if l[0] not in O]
    for k in range(0,len(L),n):
        R=L[k:k+n]; D={r[0]:r for r in R}; s=dl(' union all '.join(f"(select '{o}' as oid,ra,dec,phot_g_mean_mag as m from gaia_dr3.gaia_source where q3c_radial_query(ra,dec,{a:.6f},{d:.6f},0.0111) and phot_g_mean_mag<15)" for o,a,d in R),50)
        if not s.startswith('oid'): print(k,s[:200]); continue
        for r in R: O[r[0]]=[]
        for r in csv.DictReader(io.StringIO(s)): o=r['oid']; a,d=D[o][1:]; O[o].append([round(float(r['m']),1),round((float(r['ra'])-a)*math.cos(math.radians(d))*3600,1),round((float(r['dec'])-d)*3600,1)])
        json.dump(O,open(F+'.t','w')); os.replace(F+'.t',F)
    return O
ghost=lambda S:[s for s in S if s[0]<14.5 and abs(s[2])<4 and 8<abs(s[1])<30]
if __name__=='__main__': print('have',len(run([tuple(x) for x in json.load(open(sys.argv[1] if len(sys.argv)>1 else 'sel_pos.json'))])))
