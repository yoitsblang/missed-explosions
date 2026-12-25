# one round: judge new light curves -> cand.json (single flare, S/N >= 8, in no list) -> galaxy data, star/quasar lists, SIMBAD, pictures
import json,os,sys,time; sys.path.append('F:/Clusters/nova/holes'); sys.path.append('F:/Clusters/nova/holes/sr'); import shape,lists,gal,cross2,simbad,pics,brt,known
P='F:/Clusters/nova/holes/sr/'; t0=time.time(); O={o['id']:o for o in json.load(open(P+'pool.json'))}; f=P+'shape.json'; R=json.load(open(f)); 
for i in json.load(open(P+'order.json')):
    if i not in R and os.path.exists(P+f'sl/{i}.json'):
        try: R[i]=shape.one(i,O[i]['ra'],O[i]['dec'])
        except Exception as e: print(i,repr(e)[:80])
json.dump(R,open(f+'.t','w')); os.replace(f+'.t',f)
C=json.load(open(P+'cand.json')); S=[i for i,r in R.items() if r and ((r['k']=='single' and r['sn']>=8) or r['k']=='only the flare')]; H,_=lists.check([(i,O[i]['ra'],O[i]['dec']) for i in S]); json.dump(H,open(P+'listed.json','w')); C+=[i for i in S if i not in H and i not in C]; json.dump(C,open(P+'cand.json.t','w')); os.replace(P+'cand.json.t',P+'cand.json')
print(time.strftime('%H:%M'),'curves',len(R),'single flares',len(S),'listed',len(H),'candidates',len(C),flush=True); L=[(i,O[i]['ra'],O[i]['dec']) for i in C]
gal.run(L,150); cross2.run(L,P+'cross2.json'); brt.run(L,P+'brt.json'); import simfix; simfix.run(120)
BR=json.load(open(P+'brt.json')); L=[l for l in L if l[0] in BR and not any(b[0]<10.5 for b in BR[l[0]]) and not brt.ghost(BR[l[0]])]
for l in L:
    if time.time()-t0>float(sys.argv[1]): print('pictures: time up'); break
    if pics.one(*l)!='have': time.sleep(1)
print('round done',round(time.time()-t0),'s',flush=True)
