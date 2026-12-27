# final lists for the page: wrong year (A), one name for two explosions (B), two names for one (C)
import json,csv,re,numpy as np,subprocess,zipfile,io
O='../../'
B={x['n']:x for x in json.load(open('birth.json'))}; G=list(csv.DictReader(open('../../gemini/G22_checks.csv',encoding='utf8')))
day=lambda m:str(np.datetime64('1858-11-17')+np.timedelta64(int(m),'D')) if m else ''
z=zipfile.ZipFile('../sn/tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); f.readline(); T={r['name_prefix']+' '+r['name']:r for r in csv.DictReader(f)}
bts={r['IAUID']:r for r in csv.DictReader([l for l in open('../../gemini/g05_lit/ztf_bts_quality_y.csv') if l.strip()])}; dr2={r['ztfname']:r for r in csv.DictReader(open('../../gemini/g05_lit/ztf_snia_dr2_snia_data.csv'))}
E=np.load('../rocks/ent.npz')['e']; M=json.load(open('../rocks/ent.json')); aster={r['name']:r for r in csv.DictReader(open(O+'../asteroids_in_register/birthdays.csv',encoding='utf8'))}
def twins(n,lo):      # other register entries within 3.2" that were discovered near the real date
    t=T[n]; ra,de=float(t['ra']),float(t['declination']); s=np.hypot((E[:,1]-ra)*np.cos(np.radians(de)),E[:,2]-de)*3600; o=[]
    for i in np.where(s<3.2)[0]:
        m=M[i][0]
        if m==n: continue
        d=E[i,0]-2400000.5
        if lo and abs(d-lo)<70: o.append((round(float(s[i]),2),m,M[i][1]))
    return sorted(o)
A=[]
for g in G:
    if g['claim'].startswith('A') and g['verdict'].startswith('HOLDS'):
        b=B[g['tns_name']]; tw=twins(b['n'],b['start']); t=T[b['n']]
        A.append(dict(name=b['n'],type=b['t'],redshift=b['z'],ra=t['ra'],dec=t['declination'],date_in_register=b['disc'],real_start_in_ztf=day(b['start']),years_too_early=round((b['start']-(np.datetime64(b['disc'])-np.datetime64('1858-11-17')).astype(int))/365.25,1),filed=b['rec'],brightest=round(b['mb'],2),ztf_nights_at_the_old_date=b['nights'],cause='asteroid '+aster[b['n']]['asteroid'] if b['n'] in aster else ('one stray point' if b['nights']<2 else 'two stray nights'),second_entry_with_the_real_year=' / '.join(f'{m} ({k or "untyped"}, {s}")' for s,m,k in tw),in_ztf_bts_quality_sample='yes' if b['n'].replace(' ','').replace('TDE','AT') in bts or 'SN'+b['n'].split()[1] in bts else '',ztf=' '.join(b['oid'])))
for n,start,mag,src in(('SN 2024adr','2025-08-15',18.29,'one ATLAS point'),('SN 2024jrn','2025-07-29',17.87,'one ATLAS point'),('SN 2017baq','2021-10-22',18.61,'one iPTF point'),('SN 2023aeej',None,None,None)):
    if n in {a['name'] for a in A}: continue
    t=T[n]
    if n=='SN 2023aeej': r=aster[n]; start,mag,src=r['real_first_ztf'],r['real_brightest'],'asteroid '+r['asteroid']
    d=(np.datetime64(start)-np.datetime64(t['discoverydate'][:10])).astype(int); A.append(dict(name=n,type=t['type'],redshift=t['redshift'],ra=t['ra'],dec=t['declination'],date_in_register=t['discoverydate'][:10],real_start_in_ztf=start,years_too_early=round(d/365.25,1),filed=t['time_received'][:10],brightest=mag,ztf_nights_at_the_old_date='',cause=src,second_entry_with_the_real_year='',in_ztf_bts_quality_sample='yes' if n.replace(' ','') in bts else '',ztf=t['internal_names']))
A.sort(key=lambda a:-a['years_too_early']); w=csv.DictWriter(open(O+'wrong_year.csv','w',newline='',encoding='utf8'),list(A[0])); w.writeheader(); w.writerows(A)
print(len(A),'wrong year; with second entry',sum(bool(a['second_entry_with_the_real_year']) for a in A),'in BTS',sum(bool(a['in_ztf_bts_quality_sample']) for a in A),'years',np.percentile([a['years_too_early'] for a in A],[0,50,100]),{c:sum(a['cause'].startswith(c) for a in A) for c in('asteroid','one stray','two stray','one ATLAS','one iPTF')})
for a in A: print(a['name'],a['type'],a['date_in_register'],a['real_start_in_ztf'],a['years_too_early'],a['brightest'],a['cause'],'|',a['second_entry_with_the_real_year'],'|',a['in_ztf_bts_quality_sample'])
json.dump(A,open('A.json','w'))
A=[a for a in A if a['years_too_early']>1.05 and a['name']!='SN 2018lqi']; w=csv.DictWriter(open(O+'wrong_year.csv','w',newline='',encoding='utf8'),list(A[0])); w.writeheader(); w.writerows(A)
S=lambda a:sum(a)
print('KEPT',len(A),'second entry',S(bool(a['second_entry_with_the_real_year']) for a in A),'BTS',S(bool(a['in_ztf_bts_quality_sample']) for a in A),'Ia',S('Ia' in a['type'] for a in A),'TDE',S('TDE' in a['type'] for a in A),'median',np.median([a['years_too_early'] for a in A]),{c:S(a['cause'].startswith(c) for a in A) for c in('asteroid','one stray','two stray','one ATLAS','one iPTF')})
R={}
for fn in('clslc.json','nlc.json','lablc.json'): R.update({k:v for k,v in json.load(open(fn)).items() if v})
def eps(n):
    D=sorted((q[0],q[1],q[2],q[7],q[8],i) for i,l in R[n].items() for q in l['det'] if q[4] in(1,'1','t')); e=[[D[0]]]
    for d in D[1:]:
        if d[0]-e[-1][-1][0]>60: e.append([d])
        else: e[-1].append(d)
    e=[x for x in e if len({int(d[0]) for d in x})>=4]; return e
BB=[('SN 2021sic','sure','type II (spectrum of 2021)','type Ia (spectrum of 2025)'),('SN 2021uuv','sure','no type','type Ia'),('SN 2022ack','sure','no type','type Ia'),('SN 2022fzx','sure','no type','type II'),('SN 2023fsi','sure','no type','type Ia'),('SN 2021gqu','sure','no type','type Ia-pec'),('SN 2019czs','sure','no type','type Ia'),('SN 2022qtn','sure','no type','type Ia'),('SN 2020wnx','sure','type II','no type (GOTO24ezl)'),('SN 2021aicr','probable, in the core','no type','type Ia'),('SN 2019seq','probable, in the core','no type','type Ia'),('SN 2021qtn','probable, in the core','no type','typed'),('SN 2019wno','probable, in the core','type Ia','no type')]
rows=[]
for n,sure,t1,t2 in BB:
    try: e=eps(n)
    except Exception as x: print(n,x); continue
    if len(e)<2:
        D=sorted((q[0],q[1],q[2],q[7],q[8],i) for i,l in R[n].items() for q in l['det'] if q[4] in(1,'1','t')); g=np.argmax(np.diff([d[0] for d in D])); e=[D[:g+1],D[g+1:]]
    a,b=e[0],e[-1]; p=lambda x:(np.median([d[3] for d in x]),np.median([d[4] for d in x])); pa,pb=p(a),p(b); s=float(np.hypot((pa[0]-pb[0])*np.cos(np.radians(pa[1])),pa[1]-pb[1])*3600); ea=1.1*np.hypot(np.std([d[3] for d in a])*np.cos(np.radians(pa[1])),np.std([d[4] for d in a]))*3600/len(a)**.5; eb=1.1*np.hypot(np.std([d[3] for d in b])*np.cos(np.radians(pa[1])),np.std([d[4] for d in b]))*3600/len(b)**.5
    nn=lambda x:len({int(d[0]) for d in x}); rows.append(dict(name=n,how_sure=sure,type_in_register=T[n]['type'],redshift=T[n]['redshift'],first_start=day(a[0][0]),first_brightest=round(min(d[2] for d in a),2),first_nights=nn(a),first_type=t1,second_start=day(b[0][0]),second_brightest=round(min(d[2] for d in b),2),second_nights=nn(b),second_type=t2.replace('typed','type '+T[n]['type']) if t2=='typed' else t2,years_apart=round((b[0][0]-a[0][0])/365.25,1),arcsec_apart=round(s,2),error_arcsec=round(float(np.hypot(ea,eb)),2),ra=round(pb[0],6),dec=round(pb[1],6),ztf=' '.join(sorted({d[5] for d in a+b})),certificates=T[n]['Class_ADS_bibcodes']))
w=csv.DictWriter(open(O+'two_in_one.csv','w',newline='',encoding='utf8'),list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print(list(r.values())[:16])
json.dump(rows,open('Bfin.json','w'))
# C
C={}; 
for l in open('../twonames/dup.txt',encoding='utf8'):
    if 'one source' not in l: continue
    m=re.match(r'([\d.]+) (\S+ \S+) (.*?) (\S+ \d{4}\w+) (.*?) ([\d.]+) (\d+) ([\d.]+) one source',l)
    if m: C[frozenset((m[2],m[4]))]=float(m[1])
for g in G:
    if g['claim'].startswith('C'): C[frozenset((g['tns_name'],g['paired_tns_name']))]=float(g['sep_arcsec'])
for a in A:
    for s in filter(None,a['second_entry_with_the_real_year'].split(' / ')): C[frozenset((a['name'],s.split(' (')[0]))]=float(re.search(r'([\d.]+)"\)',s)[1])
for r in csv.DictReader(open(O+'../asteroids_in_register/birthdays.csv',encoding='utf8')):
    for x,y,s in(('AT 2021aief','SN 2026alvk',.22),('AT 2019aaxg','SN 2025afth',.45),('AT 2020afiu','AT 2025afhs',.27),('AT 2020afir','AT 2025akxw',.35),('AT 2019aavy','AT 2024afve',.09)): C[frozenset((x,y))]=s
L=[]
for k,s in C.items():
    a,b=sorted(k,key=lambda n:T[n]['time_received'] or T[n]['creationdate']); L.append(dict(first_filed=a,first_type=T[a]['type'],first_date=T[a]['discoverydate'][:10],filed=T[a]['time_received'][:10],second_filed=b,second_type=T[b]['type'],second_date=T[b]['discoverydate'][:10],filed_2=T[b]['time_received'][:10],arcsec_apart=round(s,2),ra=T[a]['ra'],dec=T[a]['declination'],labels=T[a]['internal_names']+' | '+T[b]['internal_names']))
L.sort(key=lambda r:r['arcsec_apart']); w=csv.DictWriter(open(O+'two_names.csv','w',newline='',encoding='utf8'),list(L[0])); w.writeheader(); w.writerows(L)
print('two names',len(L),'typed twice',S(bool(r['first_type']) and bool(r['second_type']) for r in L),'typed once',S(bool(r['first_type'])!=bool(r['second_type']) for r in L),'neither',S(not r['first_type'] and not r['second_type'] for r in L))
print([ (r['first_filed'],r['second_filed'],r['arcsec_apart']) for r in L if r['first_type'] and r['second_type']])
