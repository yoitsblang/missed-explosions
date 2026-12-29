import json,sys; from sdssq import *
T=[(j['id'],j['ra'],j['dec']) for f in('list.json','list2.json','listr.json') for j in json.load(open(f)) if j['set']!='A']; print(len(T)); R=near(T,'dr20','spAll_allepoch'); json.dump(R,open('sdss20.json','w')); print('DR20 hits',len(R),len({r[0] for r in R}))
