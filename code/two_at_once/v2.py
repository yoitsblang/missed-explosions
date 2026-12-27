import json,numpy as np
n=json.load(open('nlc.json'))
G={'SN 2026bzj':'ZTF26aaedgej','SN 2026bzn':'ZTF26aaeomtu','SN 2025ewa':'ZTF25aajhxtl','SN 2025gzd':'ZTF25aalrums','SN 2026lba':'ZTF19aaloljd','AT 2026pqx':'ZTF26abcmgtf','SN 2025cuf':'ZTF25aahrlwa'}
def lc(k):
    d=[x for x in n[k][G[k]]['det'] if x[4]==1 and (x[5] or 0)>.6];return {b:np.array([[x[0],x[2],x[3]] for x in d if x[1]==b]) for b in(1,2)}
if __name__=='__main__':
    for k in G:
        L=lc(k);print(k,{b:(len(v),[ (round(a,1),round(m,2)) for a,m,e in v]) for b,v in L.items()})
    print([ (round(x[0],1),x[1],x[2]) for x in n['SN 2025cuf']['ZTF25aahrlwa'].get('non',[])][-20:])
