def tab(b):
    L=[l for l in b.split('\n') if '|' in l]
    if not L: return []
    h=[x.strip() for x in L[0].split('|')]; return [dict(zip(h,[x.strip() for x in l.split('|')])) for l in L[1:]]
