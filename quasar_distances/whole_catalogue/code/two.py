import numpy as np,collections as C,itertools,csv,glob
exec(open('count.py').read().split("print('P',P.sum())")[0])
G={'S':['Q16','SPQ','SPG','SPS'],'V':['VQ','VG','VS'],'D':['DQ','DRQ','DRG','DRS']}
Z={r:A[r+'_z'] for r in R};n=len(z)
def near(a,b):return np.abs(a-b)/(1+b)<=.01
sup=np.zeros(n,bool)
for r in R:sup|=near(Z[r],z)
best=np.full(n,np.nan);who=np.full(n,'',dtype='U3')
for g,h in itertools.combinations('SVD',2):
    for a in G[g]:
        for b in G[h]:
            k=near(Z[a],Z[b])&~near(Z[a],z)&~near(Z[b],z);f=k&np.isnan(best);best[f]=((Z[a]+Z[b])/2)[f];who[k&(who=='')]=g+h
star=np.abs(best)<.003
P=M['grp']=='P';w=P&~np.isnan(best);t=w&~sup;u=w&sup
print('two surveys agree against Milliquas',w.sum(),'| no reading supports the catalogue',t.sum(),'| some reading supports the catalogue',u.sum(),'| of t, star value',(t&star).sum())
print('by pair',C.Counter(who[t]));print('by citation',C.Counter(M['ref'][t]).most_common(40))
d=np.abs(best-z)/(1+z);print('size',[(a,int((t&(d>a)).sum())) for a in(.01,.02,.05,.1,.3,1)])
# already sent
S={}
for f in glob.glob(r'..\..\*.csv'):
    H=list(csv.DictReader(open(f,encoding='utf8')));print(f.split('\\')[-1],len(H),list(H[0])[:12]);S[f.split('\\')[-1]]=H
np.savez('two.npz',best=best,who=who,t=t,u=u,sup=sup)
for i in np.where(t)[0][::max(1,t.sum()//25)]:print(M['name'][i],M['typ'][i],M['rmag'][i],z[i],M['ref'][i],'|',*[f'{r}={Z[r][i]:.4f}' for r in R if Z[r][i]==Z[r][i]])
