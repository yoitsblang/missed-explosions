import re
def tables(f):
    out=[]
    for b in re.split(r'\n\s*\n',open(f,encoding='utf8').read()):
        L=[l.split('\t') for l in b.splitlines() if l and l[0]!='#']
        if len(L)>3 and set(L[2][0])<=set('- '): out.append([dict(zip(L[0],[v.strip() for v in r])) for r in L[3:]])
    return out
T=[t for t in tables('DATA/fastjets/lister.tsv') if 'beta-max' in t[0]][0]
fl=lambda s:float(s) if s not in('',None) else None
