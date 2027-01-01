import json,numpy as np,collections as C
K=json.load(open('key.json'));M=dict(np.load('mq.npz'));T=dict(np.load('settled.npz'));G=np.load('gaia.npz')
b='4 6 8 9 11 12 14 21 22 23 24 28 29 30 31 34 35 38 39 42 43 44 46 47 48 49 53 56 59 62 63 64 69 72 75 76 77 79 82 84 85 86 88 89 90 93 94 102 103 104 107 108 111 113 114 118 120 121 123 124 126 130 131 134 135 141 143 149 150 152 154 159 160 163 167 171 173 174'
r='1 2 3 5 7 10 13 15 16 19 20 25 26 27 32 36 37 40 50 51 54 55 57 58 60 65 66 67 70 71 73 74 80 81 83 87 91 95 96 98 99 100 105 106 109 112 115 116 117 119 122 128 129 132 137 138 139 140 145 146 147 151 153 156 158 161 165 169 172'
n='17 33 52 68 78 92 97 101 127 133 136 142 166'
J={**{int(x):'blue' for x in b.split()},**{int(x):'red' for x in r.split()},**{int(x):'neither' for x in n.split()}};json.dump(J,open('blind_answers.json','w'))
R=C.Counter();bad=[]
for k in K:
    i=abs(k['i']);a=J.get(k['n'],'unclear');kind='plant' if k['i']<0 else 'rejected' if T['rej'][i] else 'two' if '+' not in T['basis'][i] else 'gaia'
    v=a if a in('unclear','neither') else 'new' if a==k['new'] else 'old';big=abs(k['zn']-k['zo'])/(1+k['zo'])>.03
    R[kind,'big' if big else 'small',v]+=1
    if kind in('two','gaia') and v in('old','neither') or kind=='rejected' or (kind=='plant' and v!='neither'):bad.append((k['n'],kind,v,M['name'][i],M['ref'][i],M['rmag'][i],'old',k['zo'],'new',round(k['zn'],4),'gaia',round(float(G['zq'][i]),3),str(T['basis'][i])))
for x in sorted(R.items()):print(x)
for x in bad:print(*x)
