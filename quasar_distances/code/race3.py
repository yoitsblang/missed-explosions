import os; S=open('race.py').read().split("for j in [j")[0].replace("m,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=json.load","m='run'; L=json.load"); exec(S)
F=json.load(open('../zaudit/final.json')); l=lambda a,b:abs(np.log((1+a)/(1+b)))
for k in F:
    for r in F[k]:
        for nm in('desi','sdss20'):
            v=r.get(nm)
            if v and l(v,r['zp'])>=.03 and l(v,r.get('mine',r['za']))>=.03:
                g=gains(r['id']); Z,D=g[4],g[5]; b=int(np.argmax(D)); print(k,r['id'],r['name'],'| published',r['zp'],'%.0f'%best(g,r['zp'],.03)[0],'| Gaia rough %.2f'%r['zq'],'%.0f'%best(g,r['zq'],.03)[0],'|',nm,round(v,3),'%.0f'%best(g,v,.03)[0],'| free best',round(float(Z[b]),3),'%.0f'%D[b])
