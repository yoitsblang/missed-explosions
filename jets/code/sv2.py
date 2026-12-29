import csv,io,json,math
from tab import O
T={r['fgl_name'].replace('4FGL ','').strip():r for r in csv.DictReader(open('sdssv/fermi_blazar.csv',encoding='utf8').read().splitlines()[1:])}
L=json.load(open('sel.json')); N=json.load(open('newlist.json')); no={x[0] for k in('firm','lim') for x in N[k] if not x[4]}

if __name__=="__main__":
    for lab in('new','dif'):
        for i in L[lab]:
            if i in T:
                r=T[i]; o=O[i]; d=abs(math.log((1+float(r['z_fit']))/(1+o['z'])))
                print(lab,i,o['typ'],L['new'].get(i,''),'mine %.4f'%o['z'],'theirs',r['z_fit'],'flag',r['z_flag'],'sdss',r['z_sdss'][:7],r['best_model'],'snr',r['snr'][:4],'chi',r['rchi2_fit'],'SAME' if d<.004 else '---', 'NOWHERE-ELSE' if i in no else '')
    # agreement known
    from collections import Counter
    c=Counter()
    for i,o in O.items():
        if i in T and 'firm' in str(o.get('typ')): c[(T[i]['z_flag'],abs(math.log((1+float(T[i]['z_fit']))/(1+o['z'])))<.004)]+=1
    print(c)
