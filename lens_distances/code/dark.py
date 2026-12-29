# part 9: weight inside the ring against infrared starlight
import json,glob,re,math,sys; from two_light import *
DL=lambda z:[0]; c_=299792.458
def Dc(z,n=1500): x=(np.arange(n)+.5)*z/n; return (1/np.sqrt(.3*(1+x)**3+.7)).sum()*z/n*c_/70
CAM=json.load(open('gral/cam_rows.json')); GR=json.load(open('gral/gral.json'))[0]; ih=GR[0].index
MAN={'J0907+6224':2.49,'J2213-5926':2.59,'m0911':2.52}
def sep(ra,de):
    for q in CAM:
        if math.hypot((q[1]-ra)*math.cos(math.radians(de)),q[2]-de)*3600<9:
            try: return float(re.sub('[^0-9.]','',q[5])),q[0]
            except Exception: pass
    for x in GR[1][1:]:
        try:
            if math.hypot((float(x[ih('RAcdeg')])-ra)*math.cos(math.radians(de)),float(x[ih('DEcdeg')])-de)*3600<9: return float(x[ih('MaxSep')]),x[ih('Name')]
        except Exception: pass
    return None,None
L=[]
for l in open('tpl/f1.txt'):
    if l.strip(): n,ra,de,zs,zl=l.split()[:5]; L.append((n,float(ra),float(de),float(zs),float(zl)))
OK1={'m0247','m0310','m0347','m0635','m0643','m0911','m0918','m0924','m1003','m1233','m1307','m1326','m2106'}; J=[(n,n,ra,de,zs,zl,'control') for n,ra,de,zs,zl in L if n in OK1]
for n,ra,de,zs,zl in (('l1155',178.8226,63.7727,2.89,.176),('l1332',203.0941,3.7944,1.445,.191),('l1406',211.6034,61.4447,2.13,.27),('l1654',253.6742,13.7726,1.74,.25)): J.append((n,n,ra,de,zs,zl,'control'))
D=json.load(open('tpl/t6.json'))
for f in glob.glob('spx/t6A_?.jsonl'):
    for l in open(f):
        x=json.loads(l)
        if 'err' in x or x['gain']<1000 or x['hi']-x['lo']>.1201: continue
        q=D['A'][int(x['id'][3:])]; J.append((x['id'],x['name'],q[1],q[2],x['zs'],float(re.sub('[^0-9.]','',str(x['zt']))),'control'))
import csv
ID={}; 
for k in json.load(open('tpl/nozl.json')): ID[k]='n_'+k.replace('+','p').replace('-','m')
for i,q in enumerate(D['B']): ID[re.sub(r'^PSJ|^DESJ|^SDSSJ','J',q[0])]='t6B%02d'%i
for r in csv.DictReader(open('REPO/lens_distances/galaxy_distances.csv',encoding='utf8')):
    if r['status']!='proven lens' or r['lens']=='J1025-2246': continue
    n=ID.get(r['lens']) or ('o_c0906_m436' if r['lens']=='J0602-4335' else None)
    J.append((n,r['lens'],float(r['ra_deg']),float(r['dec_deg']),float(r['quasar_redshift']),float(r['galaxy_redshift_this_work']),'published too' if r['published_galaxy_redshift'] else 'new'))
def light(n,zs,zl):
    b,_=run(n,zs,ZL=[zl]); t=min(b,key=lambda t:t[0]); g,y=G[t[2]]; f=t[3][0]*float(np.interp(1.6,g,y)); d=Dc(zl)*(1+zl)*3.0857e24; Ln=4*math.pi*d*d*f*1e-29/(1+zl); return Ln/(4*math.pi*(3.0857e19)**2*10**(-.4*(4.66+48.6))),t[2]
O=[]
for n,name,ra,de,zs,zl,k in J:
    s,cn=sep(ra,de)
    if name in MAN: s=MAN[name]; cn=cn or name
    if not n or not s: print('left out',name,n,s); continue
    try: lh,t=light(n,zs,zl)
    except Exception as e: print('error',name,repr(e)[:80]); continue
    O.append(dict(id=n,name=name if k!='control' or name[0] not in 'lm' else cn,kind=k,zs=zs,zl=zl,sep=s,LH=lh,tpl=t)); print(O[-1],flush=True)
json.dump(O,open('spx/dark.json','w'))
