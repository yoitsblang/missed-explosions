# all six bands for one place -> table by date. full.py <name> <ra> <dec>
import sys; from two import *
nm,ra,dec=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); L,e=run(nm+'_all',ra,dec,['D1','D2','D3','D4','D5','D6']); print(len(L),'errors',len(e)); L=sorted(L,key=lambda r:r[1]); last=0
for r in L:
    if r[1]-last>.3: print('\n%.2f'%r[1],end=': ')
    last=r[1]; print('%s %.3f:%.2f'%(r[0],r[2],r[3]),end='  ')
