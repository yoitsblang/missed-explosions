# final list of the jets project -> jets.csv
import json,csv,math
c=json.load(open('cand.json')); a=json.load(open('cand_sv.json')); lo=json.load(open('lit3_o.json')); mt={r['4FGL']:r for r in json.load(open('match.json'))}; fb={r['fgl_name'].replace('4FGL ',''):r for r in csv.DictReader(l for l in open('sdssv/fermi_blazar.csv',encoding='utf8') if l[0]!='#')}
had=set('J0958.8+7039 J0703.2+6809 J0812.3+1143 J1136.3-0501 J1738.8+3822 J0748.3+4928 J1901.0+6208 J0149.6-0734 J0207.5-1049 J1706.1+1000 J1812.9+4249 J2034.9-0450'.split())
F='J0831.5+1747 J2101.3+0912 J0958.8+7039 J2300.8-0736 J1638.0+0042 J0703.2+6809 J1234.7-0434 J0015.9+2440 J2359.9+3145 J1927.5+6117 J0043.6+2223 J1209.4+7608 J2215.4+0544 J2311.0+0205 J1019.7+0511 J2319.6-0456 J0812.3+1143 J0237.3+2000 J1136.3-0501 J1738.8+3822 J0239.5+1326 J0748.3+4928 J1901.0+6208 J0149.6-0734 J0207.5-1049 J0348.6-1609 J1706.1+1000 J1812.9+4249 J2034.9-0450'.split()
G=[('J2355.7-3351',.8936,'distance'),('J2105.2-5143',.5468,'probable'),('J2353.8-3911',.7312,'lower limit'),('J0003.3-1928',1.4781,'lower limit'),('J0513.9-3746',1.2112,'lower limit'),('J0717.7-5519',1.1796,'lower limit'),('J0733.6+3649',1.2334,'lower limit'),('J0756.3-6431',1.3329,'lower limit'),('J1405.3-0640',1.0294,'lower limit'),('J0359.4-0236',1.067,'probable lower limit'),('J1322.3-0606',.6676,'probable lower limit')]
LD='J2056.5-0202 J1616.7+3327 J1149.1+2819 J0409.8-0359 J1841.0+6115 J0741.0+3226 J0019.6+2022 J0914.8+5846 J0215.9+0300'.split()
def lb(z,n=2000): h=z/n; return 13.968*sum(h/((1+(k+.5)*h)*math.sqrt(.31*(1+(k+.5)*h)**3+.69)) for k in range(n))*70/70   # 977.8/70 = 13.97 billion years
O=[]
for i in F: r=c[i]; O.append([i,r.get('assoc',''),r['ra'],r['dec'],round(r['z'],4),'probable' if i=='J1209.4+7608' else 'distance','DESI DR1','DESI table has it too' if i in had else 'DESI table: %.4f'%r['desi']])
for i in LD: r=c[i]; O.append([i,r.get('assoc',''),r['ra'],r['dec'],round(r['z'],4),'lower limit','DESI DR1',''])
for i,z,t in G:
    r=lo.get(i) or a.get(i) or {}; m=mt.get(i,{}); q=c.get(i,{}); ra=r.get('ra') or m.get('ra'); de=r.get('dec') or m.get('dec'); O.append([i,q.get('assoc') or r.get('name') or fb[i]['sdss_name'],ra,de,z,t,'SDSS-V'+(' and DESI' if i in('J0359.4-0236','J1322.3-0606') else ''),'table of Nlowie 2026: %s, flag %s'%(fb[i]['z_fit'],fb[i]['z_flag']) if i in fb else ''])
w=csv.writer(open('jets.csv','w',newline='',encoding='utf8')); w.writerow('fermi_name counterpart ra dec redshift kind light_from note light_travel_billion_years'.split())
for o in O: w.writerow(o+[round(lb(o[4]),2)]); print(*o,round(lb(o[4]),2),sep=' | ')
print(len(O))
