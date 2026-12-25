import sys,os,json,numpy as np; sys.path[:0]=['F:/Clusters','F:/Clusters/nova']; import ep
def visits(s,b='g',z=25.6874):
    x=ep.lc(s,b); 
    if not len(x): return np.zeros((0,3))
    x=x[x[:,1]>0]; x=x[np.argsort(x[:,0])]; t=x[:,0]; m=z-2.5*np.log10(x[:,1]); g=np.cumsum(np.r_[0,np.diff(t)>5]); return np.array([(2010+t[g==k].mean()/365.25,np.median(m[g==k]),(g==k).sum()) for k in range(g[-1]+1)]) if len(t) else np.zeros((0,3))
def judge(V):
    i=V[:,1].argmin(); post=V[i:,1]; back=max(post[k]-post[k:].min() for k in range(len(post))); fade=post[-1]-post[0]; mid=(post<post.max()-1).sum(); return dict(ok=bool(len(V)>=3 and fade>=2 and back<.7 and mid>=2),i=int(i),fade=fade,back=back,mid=int(mid))
if __name__=='__main__':
    P={o['id']:o for o in json.load(open('F:/Clusters/nova/sn/free.json'))}; T=[i for i in open('F:/Clusters/nova/sn/short.txt').read().split() if os.path.exists(f'F:/Clusters/pn/ep/{i}.csv')]; n=0; L=[]
    for s in T:
        V=visits(s)
        if len(V)<3: continue
        j=judge(V)
        if j['ok']: L.append(s); o=P[s]; print(s,o['cl'] or '-','%.5f %.5f l %.1f b %.1f'%(o['ra'],o['dec'],o['l'],o['b']),'pre',j['i'],' '.join('%.2f:%.1f'%(v[0],v[1]) for v in V[:14]))
    print(len(T),'curves,',len(L),'pass'); open('F:/Clusters/nova/sn/pass.txt','w').write('\n'.join(L))
