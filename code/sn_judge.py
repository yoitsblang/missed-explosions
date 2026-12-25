# final verdict per event: curve + both-channel test + not skipped.  judge.cls(slope), judge.keep()
import json,numpy as np; P='F:/Clusters/nova/sn/'; J=lambda n:json.load(open(P+n))
def cls(a):
    if not a or not np.isfinite(a[0]): return 'too few points'
    s,e,n=a; e=max(e,.05)
    if s-2*e>0 and s+2*e>.8 and s-2*e<2.2 and e<.6: return 'yes'
    return 'no' if s+2*e<.8 or s-2*e>2.2 else 'unclear'
def run():
    S=J('slope.json')['ours']; SK=J('skip.json'); K=J('checked.json'); N=J('names.json'); o={}
    for x in J('table.json'):
        if x['st']!='pass': continue
        i=x['id']; c=cls(S.get(i)); pk=min(v[1] for v in x['V']); o[i]=dict(both=c,pk=pk,gal=x['gal'][0],keep=i not in SK and not K.get(i,'').startswith('KNOWN') and (c=='yes' or (pk<19 and c!='no')),looked=i in K,name=N.get(i))
    json.dump(o,open(P+'verdict.json','w')); return o
if __name__=='__main__':
    o=run(); k=[i for i in o if o[i]['keep']]; print('keep',len(k),'looked up',sum(o[i]['looked'] for i in k)); d=[l.split('|')[0] for l in open(P+'lookup_done.txt')]; t=[l.split()[0].split('|')[0] for l in open(P+'lookup.txt') if l.strip()]; r=[i for i in t if i not in d]; skip=[i for i in r if not (i in o and o[i]['keep'])]; print('left to look up',len(r),'can skip',len(skip)); open(P+'lookup_skip.txt','w').write('\n'.join(skip)); print([n for n in (o[i]['name'] for i in o if not o[i]['keep']) if n])
