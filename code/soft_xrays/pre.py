# the soft list with what is already known.  -> xs/pre.json
import json,csv,math,re,sys,glob
sys.path.insert(0,'../../holes'); import known
R=json.load(open('xsoft.json')); E=[r for r in csv.DictReader(open('extra.tsv',encoding='utf8'),delimiter='\t') if re.match(r'\s*[\d.]+$',r['RA_ICRS'])]
E=[(float(r['RA_ICRS']),float(r['DE_ICRS']),r['ERO'].strip(),r['LCClass'].strip(),r['SName'].strip(),r['TNS'].strip(),r['Gamma'].strip()) for r in E]; print('ExTra',len(E))
# places named in the papers: Jhhmmss.s+ddmmss
T=''.join(open(f,encoding='utf8',errors='replace').read() for f in glob.glob('../lit/ero/*.txt')+glob.glob('../lit/*.txt')); T=re.sub('[−–‐]','-',T); P=set()
for h,m,s,sg,d,mm,ss in re.findall(r'J\s?(\d\d)(\d\d)(\d\d(?:\.\d)?)\s?([+-])\s?(\d\d)(\d\d)(\d\d)?',T): P.add((15*(int(h)+int(m)/60+float(s)/3600),(1 if sg=='+' else -1)*(int(d)+int(mm)/60+int(ss or 30)/3600),f'J{h}{m}{s}{sg}{d}{mm}{ss}'))
print('names in papers',len(P)); sep=lambda a,b,c,d:math.hypot((a-c)*math.cos(math.radians(b)),b-d)*3600
Q=[]
for r in R:
    b=r['b']; t=sum(b)
    if r['c3']<15 or b[0]<.6*b[1]: continue
    a,d=r['ra'],r['dec']; r['extra']=next((e[2:] for e in E if abs(e[1]-d)<.01 and sep(a,d,e[0],e[1])<20),None); r['paper']=next((p[2] for p in P if abs(p[1]-d)<.02 and sep(a,d,p[0],p[1])<45),None)
    Q.append(r)
json.dump(Q,open('pre.json','w')); print(len(Q),'ExTra',sum(bool(r['extra']) for r in Q),'papers',sum(bool(r['paper']) for r in Q))
