import urllib.request,urllib.parse,sys
ra,de,r=sys.argv[1],sys.argv[2],sys.argv[3]
for s,o in(('II/328/allwise','AllWISE,RAJ2000,DEJ2000,W1mag,W2mag,W3mag,W4mag,ex,ccf'),('II/125/main','IRAS,Fnu_12,Fnu_25,Fnu_60,Fnu_100'),('II/126/sources','*'),('II/297/irc','*'),('II/298/fis','*'),('V/114/msx6_main','*'),('V/114/msx6_gp','*'),('VIII/81B/sumss212','*'),('VIII/82/mgpscat','*'),('J/other/PASA/38.58/gausscut','*'),('J/other/PASA/41.3/components','*'),('J/other/PASA/42.38/comp','*'),('II/246/out','2MASS,Jmag,Hmag,Kmag'),('II/376/vvv4','*'),('I/355/gaiadr3','Source,RA_ICRS,DE_ICRS,Gmag,BP-RP,Plx,pmRA,pmDE'),('II/371/des_dr2','*'),('V/127A/mash1','*'),('V/84/main','*')):
    u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':s,'-c':f'{ra} {de}','-c.rs':r,'-out.max':8,'-out':o,'-out.add':'_r'})
    try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode('utf8','replace')
    except Exception as e: print('##',s,repr(e)[:60]); continue
    L=[l for l in t.splitlines() if l and l[0]!='#']; print('##',s,max(0,len(L)-3)); 
    if len(L)>3: H=L[0].split('\t'); [print('   ',' '.join(f'{h}={v.strip()}' for h,v in zip(H,x.split('\t')) if v.strip())[:520]) for x in L[3:9]]
