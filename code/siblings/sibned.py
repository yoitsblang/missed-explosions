# hosts of the 33 sibling systems, asked again from NED (own check of Gemini's G15). -> sibned.json
import csv,json,time,urllib.request,urllib.parse,math
P='../../siblings/families.csv'; R=list(csv.DictReader(open(P,encoding='utf8'))); out={}
for r in R:
    k=r['our_object']
    if k in out: continue
    ra=(float(r['ra_deg'])+float(r['partner_ra_deg']))/2; de=(float(r['dec_deg'])+float(r['partner_dec_deg']))/2; rad=(float(r['separation_arcsec'])/2+35)/3600
    q=f"SELECT prefname,prefphytype,ra,dec,z,zunc,z_bibcode,zflag,n_crosref FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{ra},{de},{rad}))=1"
    for t in range(3):
        try: x=urllib.request.urlopen(urllib.request.Request('https://ned.ipac.caltech.edu/tap/sync?'+urllib.parse.urlencode(dict(QUERY=q,LANG='ADQL',REQUEST='doQuery',FORMAT='csv')),headers={'User-Agent':'research script'}),timeout=40).read().decode(); break
        except Exception as e: x='ERR '+repr(e)[:100]; time.sleep(3)
    L=[]
    if not x.startswith('ERR'):
        for o in csv.DictReader(x.splitlines()):
            try: d=lambda a,b:round(math.hypot((float(o['ra'])-a)*math.cos(math.radians(b)),float(o['dec'])-b)*3600,1)
            except: continue
            if o.get('prefphytype') in('G','GPair','GTrpl','QSO') or o.get('z'): L.append((o['prefname'],o.get('prefphytype'),o.get('z'),o.get('zflag'),d(float(r['ra_deg']),float(r['dec_deg'])),d(float(r['partner_ra_deg']),float(r['partner_dec_deg'])),o.get('n_crosref')))
    else: print(k,x)
    L.sort(key=lambda z:-(int(z[6] or 0))); out[k]=L; print(k,r['galaxy'],r['redshift'],'|',L[:4],flush=True); time.sleep(.2)
json.dump(out,open('./sibned.json','w'),indent=1)
