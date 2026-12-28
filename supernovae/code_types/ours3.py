# one application of the frozen rule 3 to our 211 Gaia supernovae (allowed since exam 2 passed). Nothing is tuned here.
import sys; sys.argv=['x']; src=open('F:/Clusters/nova/cls/v3/rule3.py',encoding='utf8').read().split("if __name__=='__main__':")[0]; exec(src)
import csv,math
PP='../'; T=bank(known3([c['id'] for c in json.load(open(HERE+'controls.json'))])); O=[]
for f in('list.csv','small_galaxies.csv'):
    for r in csv.DictReader(open(PP+f,encoding='utf8')):
        i=r['gaia_dr4']; q=judge3(load(i),T,i)
        O.append(dict(name=r['name'],id=i,G=float(r['G_brightest']),host=r['redshift'],galaxy=r['galaxy'],reg=r['register_name'],by=r['registered_by'],first=r['first_visit'],best=r['brightest_visit'],note=r['note'],**(q or dict(ok=False,type=None))))
json.dump(O,open(HERE+'v3/ours3.json','w'))
P=[o for o in O if o['ok']]; print('events',len(O),'with spectra',sum(o['type'] is not None for o in O),'answers',len(P),Counter(o['type'] for o in P))
H=[o for o in P if o['host']]; print('with a published galaxy redshift',len(H),'agree within 0.02:',sum(abs(o['z']-float(o['host']))<=.02 for o in H))
for o in sorted(P,key=lambda o:int(o['name'][1:])):
    import math as m; z=o['z']; dm=5*m.log10(3e5*z/70*(1+.5*(1+.55)*z)*1e5) if z>0 else 0; print(o['name'],o['reg'],'G%.2f'%o['G'],o['type'],'z',o['z'],'host',o['host'][:7],'M %.1f'%(o['G']-dm),'r',o['r'],'margin',o['margin'],'lr',o['lr'],'a',o['a'],'sn',o['sn'],'nsp',o['nsp'],o['galaxy'][:28],'|',o['note'][:50])
