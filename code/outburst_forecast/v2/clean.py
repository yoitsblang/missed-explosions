# objects that are no dwarf novae: VSX type with !QSO/!AGN/!GAL/!YSO, Milliquas within 2 arcsec, and what was thrown out by hand before
import json,re,os
HAND={'ZTF18aapsloa','ZTF18acfdnqs','ZTF18aazlonz','ZTF18actblnz','ZTF18abasdhf','ZTF19aaqwqtj','ZTF18aagqibq'}
def bad():
    G=json.load(open('groups.json'));S={s[0]:s for s in json.load(open('../sel.json'))};Q=set(json.load(open('milliquas.json'))) if os.path.exists('milliquas.json') else set();B={}
    for g in G:
        ty=' '.join(str(S[a][2])+' '+str(S[a][3]) for a in g['o2'] if a in S)
        if re.search(r'QSO|AGN|GAL|YSO|BLLAC|SN\b',ty): B[g['o']]=ty
        elif set(g['o2'])&HAND: B[g['o']]='by hand'
        elif g['o'] in Q: B[g['o']]='Milliquas'
    return B
if __name__=='__main__':
    B=bad();print(len(B));[print(k,v) for k,v in B.items()]
