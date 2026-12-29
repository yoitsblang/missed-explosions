import re,math; from astropy.cosmology import FlatLambdaCDM; D=FlatLambdaCDM(71,.27).comoving_distance
L=[l.rstrip('\n').split('\t') for l in open('DATA/fastjets/xix/t.tsv',encoding='utf8') if l.strip() and l[0]!='#']; i=[k for k,r in enumerate(L) if 'Gamma' in r][0]; h=[x.strip() for x in L[i]]; R=[dict(zip(h,[v.strip() for v in r])) for r in L[i+1:] if len(r)>30 and re.match(r'\d{4}[+-]\d',r[h.index('ID')])]
f=lambda s: float(s) if s else None; S=sorted([r for r in R if f(r['Gamma'])],key=lambda r:-f(r['Gamma'])); print(len(R),len(S))
for k,r in enumerate(S,1):
    if k<13 or r['ID'] in('2121+053','1716+686','1717+178','1920-211'): print(k,r['ID'],r['Alias'],r['z'],'beta',r['Beta-max'],r['Beta-med'],r['Beta-close'],'d',r['l_delta'],r['delta'],'G',r['Gamma'],'th',r['theta'],'Tb',r['Tb-med'])
Z={'2121+053':.5891,'1716+686':.3357,'1717+178':.6645,'1920-211':.874}; g=sorted([f(r['Gamma']) for r in S],reverse=True)
for r in R:
    if r['ID'] in Z and f(r['delta']) and f(r['Beta-max']):
        z0=f(r['z']); z=Z[r['ID']]; q=float(D(z)/D(z0)); d=f(r['delta'])*(1+z)/(1+z0)
        for nm in('Beta-max','Beta-close'):
            if f(r[nm]): b0=f(r[nm]); b=b0*q; F=lambda b,d:((b*b+d*d+1)/(2*d),math.degrees(math.atan2(2*b,b*b+d*d-1))); n=F(b,d); print(r['ID'],nm,b0,'->',round(b,1),'delta',f(r['delta']),'->',round(d,1),'Gamma/theta',[round(x,1) for x in F(b0,f(r['delta']))],'->',[round(x,1) for x in n],'rank',sum(x>f(r['Gamma'])for x in g)+1,'->',sum(x>n[0] for x in g)+1)
