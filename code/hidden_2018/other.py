# other transient lists -> table of (dec,ra,list,name,date).  other.near([(id,ra,dec)],R) -> {id:[(arcsec,list,name,date)]}: Catalina (CSS, MLS, SSS, CRTS-II), MASTER, SNAD, ZTF bright list, CBAT supernovae
import re,csv,math,os,glob,datetime,pickle,numpy as np
P='F:/Clusters/nova/holes/'; B='F:/Clusters/nova/sn/brk2/dl/'; f=P+'other.pkl'
def build():
    T=[]; n={}
    for g in glob.glob(P+'dl/crts_*.html'):
        s=open(g,encoding='latin1').read(); k=0
        for r in re.split(r'<tr',s,flags=re.I)[1:]:
            c=[re.sub(r'<[^>]+>','',x).replace('&nbsp;',' ').strip() for x in re.split(r'<td[^>]*>',r,flags=re.I)[1:]]
            for i in range(len(c)-1):
                if re.fullmatch(r'\d{1,3}\.\d{3,}',c[i]) and re.fullmatch(r'[-+]?\d{1,2}\.\d{3,}',c[i+1]):
                    d=next((x for x in c[i+2:] if re.fullmatch(r'20\d{6}\.\d+',x)),''); d=d if '-' in d or not d else f'{d[:4]}-{d[4:6]}-{d[6:]}'; T.append((float(c[i+1]),float(c[i]),'Catalina',c[0][:40],d)); k+=1; break
        n[os.path.basename(g)]=k
    for r in csv.DictReader(open(P+'dl/snad.csv',encoding='utf8')):
        try: T.append((float(r['Dec.']),float(r['R.A.']),'SNAD',r['Name']+' '+r['TNS/VSX']+' '+r['Type'],r['Discovery date (UT)'][:10])); n['snad']=n.get('snad',0)+1
        except ValueError: pass
    M={m:i+1 for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
    s=re.sub(r'<br>','\n',open(B+'master.html',encoding='utf8',errors='replace').read(),flags=re.I); s=re.sub(r'<[^>]+>',' ',s).replace('\u2212','-').replace('\u2013','-').replace('&nbsp;',' ')
    for l in s.split('\n'):
        m=re.search(r'J\s*(\d\d)(\d\d)(\d\d\.?\d*)\s*([+-])\s*(\d\d)(\d\d)(\d\d\.?\d*)\s+(\d{4})[\s.-]*([A-Z][a-z]{2})\w*[\s.-]*([\d.]+)',l) if 'MASTER' in l else None
        if m and m[9] in M: T.append(((-1 if m[4]=='-' else 1)*(int(m[5])+int(m[6])/60+float(m[7])/3600),15*(int(m[1])+int(m[2])/60+float(m[3])/3600),'MASTER',re.sub(r'\s+',' ',l.strip())[:90],f'{m[8]}-{M[m[9]]:02d}-{m[10][:2]}')); n['master']=n.get('master',0)+1
    def sx(a,d):
        a=[float(x) for x in a.split(':')]; g=-1 if d.strip()[0]=='-' else 1; d=[abs(float(x)) for x in d.split(':')]; return g*(d[0]+d[1]/60+d[2]/3600),15*(a[0]+a[1]/60+a[2]/3600)
    for r in csv.DictReader(open(B+'bts.csv',encoding='utf8').read().strip().split('\n')):
        try: d,a=sx(r['RA'],r['Dec']); T.append((d,a,'ZTF bright list',r['ZTFID']+' '+r['IAUID'],(datetime.date(1858,11,17)+datetime.timedelta(58000+float(r['peakt']) if r['peakt'] else 0)).isoformat())); n['bts']=n.get('bts',0)+1
        except Exception: pass
    s=re.sub(r'<[^>]+>','',open(B+'cbat_Supernovae.html',encoding='latin1').read())
    for l in s.split('\n'):
        m=re.match(r'(\d{4}\w{1,4})\s.*?(\d{4}) (\d\d) (\d\d)',l); q=re.search(r'(\d\d) (\d\d) (\d\d\.\d+)\s+([+-])(\d\d) (\d\d) (\d\d\.?\d*)',l)
        if m and q: T.append(((-1 if q[4]=='-' else 1)*(int(q[5])+int(q[6])/60+float(q[7])/3600),15*(int(q[1])+int(q[2])/60+float(q[3])/3600),'CBAT','SN '+m[1],f'{m[2]}-{m[3]}-{m[4]}')); n['cbat']=n.get('cbat',0)+1
    T.sort(); pickle.dump(T,open(f,'wb')); print(n); return T
def near(L,R=10):
    T=pickle.load(open(f,'rb')) if os.path.exists(f) else build(); D=np.array([t[0] for t in T]); A=np.array([t[1] for t in T]); H={}
    for i,a,d in L:
        p,q=np.searchsorted(D,[d-R/3600,d+R/3600]); s=np.hypot(((A[p:q]-a+180)%360-180)*math.cos(math.radians(d)),D[p:q]-d)*3600
        for k in np.nonzero(s<R)[0]: H.setdefault(i,[]).append((round(float(s[k]),2),)+T[p+k][2:])
        if i in H: H[i].sort()
    return H
if __name__=='__main__':
    import json,collections; T=build(); print('total',len(T),collections.Counter(t[2] for t in T)); c=[t[4] for t in T if t[2]=='Catalina']; print('Catalina dates',min(x for x in c if x),max(c),sum(not x for x in c),'without'); print(collections.Counter(x[:4] for x in c))
    R=json.load(open('C:/Users/HP-Omen/Documents/Sky Hunt/drafts/tns_reports/reports.json')); R=R if isinstance(R,list) else list(R.values()); print(len(R),str(R[0])[:500])
