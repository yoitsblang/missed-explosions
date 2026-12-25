# ask SIMBAD again, slowly, for every candidate that is not beside a bright star; only answered places count -> simbad.json['_asked2']
import json,sys,os,time; sys.path.append('F:/Clusters/nova/holes'); import simbad
P='F:/Clusters/nova/holes/sr/'; O={o['id']:o for o in json.load(open(P+'pool.json'))}
def run(sec=100):
    t0=time.time(); C=json.load(open(P+'cand.json')); B=json.load(open(P+'brt.json')); F=P+'simbad.json'; Q=json.load(open(F)); A=set(Q.get('_asked2',[])); T=[i for i in C if i not in A and i in B and not any(b[0]<10.5 for b in B[i])]; print('to ask',len(T))
    for k in range(0,len(T),12):
        if time.time()-t0>sec: break
        S=T[k:k+12]; h=simbad.ask([('CTL',187.27792,2.05239)]+[(i,O[i]['ra'],O[i]['dec']) for i in S],8,30,13)
        if h.pop('CTL',None) and not simbad.BAD: Q=json.load(open(F)); Q.update(h); A|=set(S); Q['_asked2']=sorted(A); json.dump(Q,open(F+'.t','w')); os.replace(F+'.t',F)
        time.sleep(1)
    print('answered',len(A),'left',len([i for i in T if i not in A]))
if __name__=='__main__': run(float(sys.argv[1]))
