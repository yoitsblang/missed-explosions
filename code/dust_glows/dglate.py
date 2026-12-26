# six glows that began after the Flaires catalogue ends: figure + csv (run in xs/)
import json,csv,numpy as np,dgfig as G; import irplot as P
F=[l.rstrip('\n').split('\t') for l in open('../lit/vz/flaires.tsv',encoding='utf8') if not l.startswith('#') and l.strip()]; m=[float(x[F[0].index('startW1')]) for x in F[3:] if x[F[0].index('startW1')].strip()]; print('last start in Flaires',2018+(max(m)-58119)/365.25, np.percentile([2018+(a-58119)/365.25 for a in m],99))
FL=[(float(x[2]),float(x[3])) for x in F[3:]]; J=json.load(open('../../judged.json')); yr=G.yr
S=[('ZTF23aabljkg',2023.1,32),('ZTF23abkgkae',2023.8,20),('ZTF23aacuzmi',2023.15,42),('ZTF22acaigpl',2023.0,62),('ZTF23aaxsejp',2023.5,24),('ZTF22aaylobi',2023.2,50)]
for o,_,_ in S:
    a,b=J[o]['ra'],J[o]['dec']; assert not any(abs(b-y)<.001 and abs(a-x)<.002 for x,y in FL),o
    G.N[o]=[(x if x[1]>5e4 else x) for x in json.load(open(f'../echo/v/{o}.json')) if x[2]>4 and x[3] and x[5]]
z=P.ztf; G.P.ztf=lambda n,step,q=None:z(n,step,(lambda t:yr(t)<2022.4))
G.sheet([dict(n=o,ir=t,g=dict(peak=p)) for o,t,p in S],'late_glows.jpg',3)
