# redshifts NED, Sloan, DESI (through SPARCL) and Milliquas hold for the nine
import json,urllib.request,urllib.parse,time,math,sys; import xml.etree.ElementTree as ET; sys.path.insert(0,'TOOLS/misfit'); from sq import q as sq
N={'J0304-6020':(46.1515,-60.3482),'J1728+0916':(262.2476,9.2697),'J2309-1512':(347.4918,-15.2019),'J2331-0836':(352.8658,-8.6121),'J0219+4828':(34.9536,48.4683),'J0712+3142':(108.2353,31.7060),'J1040+6711':(160.1677,67.1917),'J1418+6702':(214.6939,67.0424),'J2330+3937':(352.6161,39.6210)}
B='https://ned.ipac.caltech.edu/NED::API/'
def vot(u):
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read(); x=ET.fromstring(t); ns=lambda s:s.split('}')[-1]; fl=[e.get('name') for e in x.iter() if ns(e.tag)=='FIELD']; return [dict(zip(fl,[(c.text or '').strip() for c in tr])) for tr in x.iter() if ns(tr.tag)=='TR']
H,M=json.load(open('TOOLS/misfit/mqall.json')); O={}
v=','.join(f"('{n}',{a},{d})" for n,(a,d) in N.items())
try: print('Sloan:',sq(f"SELECT t.q,s.class,s.z,s.zWarning FROM (VALUES {v}) t(q,ra,dec) CROSS APPLY dbo.fGetNearbySpecObjEq(t.ra,t.dec,0.05) n JOIN SpecObjAll s ON s.specObjID=n.specObjID",100)[:600])
except Exception as e: print('sloan',repr(e)[:90])
for n,(a,d) in N.items():
    try:
        c=vot(B+'ConeSearchByPosition?'+urllib.parse.urlencode(dict(LON=f'{a}d',LAT=f'{d}d',RADIUS=.07))); r=[(g['Object Name'],g.get('Phys Type'),g.get('Redshift'),g.get('Reference')) for g in c]
        zz=[(z.get('Redshift (z)'),z.get('Refcode') or z.get('Reference') or '') for g in c if str(g.get('Redshift') or '0') not in ('0','') for z in vot(B+'RedshiftsOfObject?'+urllib.parse.urlencode(dict(TARGET=g['Object Name'])))]
    except Exception as e: r=repr(e)[:90]; zz=[]
    print(n,r,zz,'| Milliquas',[m for m in M if abs(float(m[1])-d)<.001 and abs((float(m[0])-a)*math.cos(math.radians(d)))<.001],flush=True); time.sleep(.5)
