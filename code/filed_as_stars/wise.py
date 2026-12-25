# infrared colour of the galaxy (AllWISE through Data Lab): W1-W2 >= 0.8 = active core (Stern+ 2012), 0.5-0.8 = doubtful -> wise.json {id:[W1,W2,errW1-W2,sep]}
import json,csv,io,os,math,sys,time; sys.path.append('F:/Clusters'); from dl import dl
P='F:/Clusters/nova/holes/'; F=P+'wise.json'
def run(L,n=50):
    O=json.load(open(F)) if os.path.exists(F) else {}; L=[l for l in L if l[0] not in O]
    for k in range(0,len(L),n):
        R=L[k:k+n]; D={r[0]:r for r in R}; s=dl(' union all '.join(f"(select '{o}' as oid,ra,dec,w1mpro as a,w2mpro as b,w1sigmpro as c,w2sigmpro as d from allwise.source where q3c_radial_query(ra,dec,{a:.6f},{d:.6f},0.00084))" for o,a,d in R),50)
        if not s.startswith('oid'): print('FAIL',k,s[:120].replace('\n',' ')); continue
        for r in R: O[r[0]]=None
        for r in csv.DictReader(io.StringIO(s)):
            o=r['oid']; a,d=D[o][1:]; f=lambda x:float(x) if x not in('','nan') else None; q=math.hypot((float(r['ra'])-a)*math.cos(math.radians(d)),float(r['dec'])-d)*3600; v=[f(r['a']),f(r['b']),round(math.hypot(f(r['c']) or 9,f(r['d']) or 9),2),round(q,1)]
            if O[o] is None or q<O[o][3]: O[o]=v
        json.dump(O,open(F+'.t','w')); os.replace(F+'.t',F); time.sleep(.3)
    return O
if __name__=='__main__':
    sys.path.append(P+'sr'); import fsel; V=[v for v in fsel.all() if not v['why'] or v['why'].startswith('WAIT')]; L=[('CTL_3C273',187.27792,2.05239)]+[(v['id'],v['ra'],v['dec']) for v in V]+[(u['oid'],u['ra'],u['dec']) for u in json.load(open(P+'sel.json'))]; W=run(L); print(W.get('CTL_3C273'))
    N=json.load(open(P+'hnames.json')); 
    for l,I in(('F',[v['id'] for v in V]),('H',list(N)),('new holes',[u['oid'] for u in json.load(open(P+'sel.json')) if u['oid'] not in N])):
        c=[(i,round(W[i][0]-W[i][1],2),W[i][2],W[i][0]) for i in I if W.get(i) and W[i][1] is not None and W[i][0] is not None]; print(l,len(I),'with WISE',len(c),'>=.5:',[(N.get(x[0],x[0]),)+x[1:] for x in c if x[1]>=.5])
