import json,numpy as np,collections as C
K=json.load(open('key2.json'));M=dict(np.load('mq.npz'));T=dict(np.load('settled.npz'));G=np.load('gaia.npz')
n={7,16,40,66,108,109,132,145,187,205,261,265,268,295};u={123,193}
r={1,4,6,14,17,18,20,23,24,28,29,30,31,33,35,36,38,39,41,44,45,46,48,52,55,57,59,60,61,62,64,68,69,71,74,75,84,85,87,90,94,95,96,98,101,104,105,106,107,110,112,113,114,116,117,119,121,124,125,126,130,134,135,138,140,142,143,144,147,148,149,150,152,154,156,157,158,160,162,164,165,167,169,170,174,175,183,184,186,192,194,197,198,199,200,202,203,204,211,216,219,221,222,223,226,227,228,230,231,233,234,236,239,240,244,245,246,247,248,250,255,256,258,260,263,264,270,272,274,275,276,277,278,281,283,285,286,288,289,291,294}
J={k['n']:'neither' if k['n'] in n else 'unclear' if k['n'] in u else 'red' if k['n'] in r else 'blue' for k in K};json.dump(J,open('blind_answers2.json','w'))
R=C.Counter();out={}
for k in K:
    i=abs(k['i']);a=J[k['n']];v=a if a in('unclear','neither') else 'new' if a==k['new'] else 'old';p=k['i']<0;R['plant' if p else 'two' if '+' not in T['basis'][i] else 'gaia',v]+=1
    if not p:out[i]=v
    if p and v!='neither' or not p and v!='new':print(k['n'],'PLANT' if p else '',v,M['name'][i],M['ref'][i],M['rmag'][i],'old',k['zo'],'new',round(k['zn'],4),'gaia',round(float(G['zq'][i]),3),T['basis'][i])
print(R)
# merge with first look
A=json.load(open('blind_answers.json'))
for k in json.load(open('key.json')):
    if k['i']>0:
        a=A.get(str(k['n']),'unclear');out[k['i']]=a if a in('unclear','neither') else 'new' if a==k['new'] else 'old'
json.dump({str(a):b for a,b in out.items()},open('eye.json','w'));print(C.Counter(out.values()))
