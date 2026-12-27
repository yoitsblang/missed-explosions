import csv,sys,io,contextlib,collections,numpy as np
import score_old
from score2 import read,invent
P='../../../'
for d in('second_witness','calculated_eclipses'):
    f=P+d+'/forecast.csv';F=read(f)
    for truth,series in(('good',0),('good',.15),('V',.1),('shallow',.1)):
        c=collections.Counter()
        for j in range(12):
            O=invent(F,np.random.default_rng(100+j),truth,series=series)
            with open('obs_tmp.csv','w',newline='') as h: w=csv.writer(h);w.writerow('gaia_dr4 mjd_utc filter dmag err'.split());[w.writerow([g,*p[:4]]) for g,L in O.items() for p in L]
            with contextlib.redirect_stdout(io.StringIO()): r=score_old.main(f,'obs_tmp.csv')
            c[bool(r)]+=1
        print(d,truth,series,'old program says success:',c[True],'of 12',flush=True)
