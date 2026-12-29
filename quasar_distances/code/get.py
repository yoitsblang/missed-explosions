import urllib.request,urllib.parse,sys,time,json
from concurrent.futures import ThreadPoolExecutor
def q(src,**p):
    u='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':src,'-out.max':60000,**p})
    for k in range(4):
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=170).read().decode('utf8','ignore'); break
        except Exception as e: print('again',repr(e)[:60],flush=True); time.sleep(8); t=''
    L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#']; return (L[0],[[x.strip() for x in r] for r in L[3:] if len(r)==len(L[0])]) if len(L)>3 else ([],[])
if __name__=='__main__':
    H,R=q('VII/294/catalog',**{'RAJ2000':'150..152','Rmag':'<18.0','-out':'*'}); print(H,len(R)); print(R[:3])
    H,R=q('I/356/qsocand',**{'RA_ICRS':'150..151','-out':'*','-out.max':3}); print(H); print(R[:2])
