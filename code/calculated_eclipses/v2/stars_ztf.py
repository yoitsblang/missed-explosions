# normal brightness and telescope fields of every star in ZTF (SNAD, DR24), needed by make_observations.py
import csv
from blind import *
R=[]
for i,w in W.items():
    s=star(i,w['w'])
    if not s: print('none',i);continue
    ra=[r for f in('calculated_eclipses/stars.csv','second_witness/second_witness.csv') for r in read(P+f) if r['gaia_dr4']==i][0]
    R.append(dict(gaia_dr4=i,ra=ra['ra'],dec=ra['dec'],normal_g=f"{s[0].get(1,float('nan')):.3f}",normal_r=f"{s[0].get(2,float('nan')):.3f}",fields_g=' '.join(map(str,sorted(s[1][1]))),fields_r=' '.join(map(str,sorted(s[1][2])))))
w=csv.DictWriter(open('stars_ztf.csv','w',newline=''),list(R[0]));w.writeheader();w.writerows(R);print(len(R),R[0])
