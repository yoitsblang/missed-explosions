import urllib.request,urllib.parse,sys,re
def cat(k): 
    u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-meta.all':1,'-words':k,'-meta':1}); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read().decode('utf8','replace')
def rows(src,mx=99999):
    u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':src,'-out.max':mx,'-out.all':1}); t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=150).read().decode('utf8','replace'); O={}; n=0
    for b in re.split(r'\n\s*\n',t):
        L=[l.split('\t') for l in b.splitlines() if l and l[0]!='#']
        if len(L)>3 and set(L[2][0])<=set('- '): n+=1; H=L[0]; O[n]=[dict(zip(H,[x.strip() for x in r])) for r in L[3:]]
    return O
if __name__=='__main__':
    for w in sys.argv[1:]:
        t=cat(w); print('##',w); R=re.findall(r'#RESOURCE=(\S+)|#Name: (\S+)\s*\n#Title: (.*)',t); print(sorted({(a or b,c[:110]) for a,b,c in R})[:40])
