# second Webb version: all galaxies of the selection with |H|>0.4, his own list left out (P1), one entry per place on the sky, random order, blind names
import csv,glob,pickle,random,json,os,numpy as np
from PIL import Image
R=[r for f in sorted(glob.glob('jw/*grizli*.csv')) for r in csv.DictReader(open(f)) if not r['name'].startswith('his_') and float(r['m2'])<23 and float(r['r50'])>.30 and float(r['sn'])>12 and abs(float(r['H']))>.4]
print('rows',len(R)); K=[]; P=np.zeros((0,2))
for r in R:
    a,d=float(r['ra']),float(r['dec'])
    if len(P) and (np.hypot((P[:,0]-a)*np.cos(np.radians(d)),P[:,1]-d)*3600<.6).any(): continue
    K.append(r); P=np.vstack([P,[a,d]])
print('one per place',len(K)); used={n[:-4] for n in open('eyex_names.txt').read().split('\n')}
random.Random(2812).shuffle(K); json.dump([dict(r,used=r['name'] in used) for r in K],open('w_map.json','w')); print('seen before in the first check',sum(r['name'] in used for r in K))
B={}
for f in glob.glob('jw/*.pkl'):
    for o in pickle.load(open(f,'rb')): B[o['name']]=o['im']
for i,r in enumerate(K): Image.fromarray(B[r['name']]).save(f'eyew/w{i:04d}.png')
open('eyew_names.txt','w').write('\n'.join(f'w{i:04d}.png' for i in range(len(K))))
