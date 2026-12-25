# all unlisted events near galaxies with a fetched curve: judge them
import sys,json,os,datetime; sys.path[:0]=['F:/Clusters/nova/sn']; import vis,cand,numpy as np
MC={'4584235993385708416','1048679216654277376','1111742736860747008','3288591935255940992','4529488526309607040','1443723745830922752'}
def run():
    O=[x for x in json.load(open('F:/Clusters/nova/sn/cand.json')) if x['gal'] and not x['known'] and x['id'] not in MC]; out=[]
    for x in sorted(O,key=lambda x:x['mn']):
        if not os.path.exists(f"F:/Clusters/pn/ep/{x['id']}.csv"): x['st']='no curve'; out.append(x); continue
        V=vis.visits(x['id']); 
        if len(V)<3: x['st']='short'; out.append(x); continue
        i=int(V[:,1].argmin()); post=V[i:,1]; back=float(max(post[k]-post[k:].min() for k in range(len(post)))); fade=float(post[-1]-post[0]); steps=int((np.diff(post)>.15).sum()); before=float(V[:i,1].max()-V[i,1]) if i else 0
        ok=fade>=1.4 and back<.5 and (post<post.max()-.7).sum()>=2; x.update(st='pass' if ok else 'fail',V=[[float(a),float(b),int(c)] for a,b,c in V],fade=fade,back=back,peak=float(V[i,1]),t=float(V[i,0]),pre=i,gap=float(V[i+1,0]-V[i,0])*365 if i+1<len(V) else 0); out.append(x)
    json.dump(out,open('F:/Clusters/nova/sn/table.json','w')); return out
if __name__=='__main__':
    out=run(); import collections; print(collections.Counter(x['st'] for x in out))
    for x in out:
        if x['st'] in('pass','fail'): print(x['st'].upper(),x['id'],'%.5f %.5f'%(x['ra'],x['dec']),x['cl'] or '-','gal %.0f" of %.0f"'%x['gal'][:2] if False else 'gal %.0f"/%.0f"'%(x['gal'][0],x['gal'][1]),' '.join('%.2f:%.1f'%(v[0],v[1]) for v in x['V'][:12]))
