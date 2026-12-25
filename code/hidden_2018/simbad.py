# SIMBAD objects near a list of places (TAP upload).  simbad.ask([(id,ra,dec)],arcsec) -> {id:[(sep,name,type,z)]}
import urllib.request,csv,io,uuid,json,sys
def ask(L,R=5,t=40,n=25):
    import urllib.parse,time,math
    H={}; bad=[]
    for k in range(0,len(L),n):
        Q=L[k:k+n]; q="SELECT ra,dec,main_id,otype,rvz_redshift FROM basic WHERE "+' OR '.join(f"1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{a:.6f},{d:.6f},{R/3600:.6f}))" for o,a,d in Q)
        for j in range(3):
            try: s=urllib.request.urlopen(urllib.request.Request('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync',data=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(),headers={'User-Agent':'research script'}),timeout=t).read().decode('utf8','replace'); break
            except Exception as e: s=repr(e); time.sleep(3)
        if not s.startswith('ra,'): bad+=[o for o,_,_ in Q]; print('FAIL',k,s[:120].replace('\n',' ')); continue
        for r in csv.DictReader(io.StringIO(s)):
            a,d=float(r['ra']),float(r['dec'])
            for o,x,y in Q:
                p=math.hypot((a-x)*math.cos(math.radians(y)),d-y)*3600
                if p<R: H.setdefault(o,[]).append((round(p,2),r['main_id'],r['otype'],r['rvz_redshift'][:7]))
        time.sleep(.3)
    print('asked',len(L),'failed',len(bad),bad[:5]); return {k:sorted(v) for k,v in H.items()}
if __name__=='__main__':
    C=[('CTL_3C273',187.27792,2.05239),('CTL_SN2011fe',210.77421,54.27372)]
    H=ask(C+[tuple(x) for x in json.load(open('sel_pos.json'))]); print('new ones',len(H)); [print(k,v[:4]) for k,v in H.items()]
    import csv as c; D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; R=[(r['name'],float(r['ra_deg']),float(r['dec_deg'])) for f in('list.csv','small_galaxies.csv') for r in c.DictReader(open(D+f,encoding='utf8'))]
    H=ask(C+R,3); print('published',len(R),'with something within 3"',len(H)); json.dump(H,open('simbad_pub.json','w'))
    for k,v in H.items():
        w=[x for x in v if x[2] not in('G','rG','LSB','GiG','GiC','GiP','BiC','PaG','IG','EmG','H2G','SBG')]
        if w: print(k,w[:4])
