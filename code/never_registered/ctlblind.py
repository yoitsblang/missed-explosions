import json,os,sys,random,shutil,subprocess; sys.path+=['F:/Clusters/nova/holes','F:/Clusters/nova/unrep','F:/Clusters']
P='F:/Clusters/nova/unrep/'; Q=P+'ctl_shape/'; C=json.load(open(P+'ctl.json')); Z=json.load(open(P+'ctl_shape.json')); T=C['T']; R=Z['R']
sn=lambda o:T[o][0].startswith(('SN','SLSN')); random.seed(77); A=[o for o in Z['G'] if not sn(o) and not T[o][0].startswith('TDE')]; S=random.sample([o for o in Z['G'] if sn(o)],60); L=A+S; random.shuffle(L); M={f'BT{i:03d}':o for i,o in enumerate(L)}; json.dump(M,open(Q+'key.json','w')); print(len(L),len(A))
json.dump({b:R[o] for b,o in M.items()},open(Q+'shape.json','w')); json.dump(list(M),open(Q+'good.json','w'))
for b,o in M.items(): shutil.copy(P+f'ctl/{o}.json',Q+f'd/{b}.json')
import cross2; cross2.run([(b,R[o]['ra'],R[o]['dec']) for b,o in M.items()],Q+'cross.json')
for f in('host.py','gaia.py','sheet.py','judge.py','getpic.py'):
    s=open(P+f,encoding='utf8').read().replace("'F:/Clusters/nova/unrep/'","'F:/Clusters/nova/unrep/ctl_shape/'").replace("pics.P='F:/Clusters/nova/unrep/'","pics.P='F:/Clusters/nova/unrep/ctl_shape/'"); open(Q+f,'w',encoding='utf8').write(s)
shutil.copy(P+'lists.py',Q+'lists.py')
for f in('host.py','gaia.py','judge.py','getpic.py'): print('==',f,flush=True); print(subprocess.run(['py','-3.12','-X','utf8',Q+f],cwd=Q,capture_output=True,text=True).stdout[-700:],flush=True)
