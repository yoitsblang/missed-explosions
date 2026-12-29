import re,sys
R=[]
for l in open(sys.argv[1],encoding='utf8'):
    m=re.search(r'^(\w+): points (\d+) \(left out (\d+), errors x([\d.]+)\) best z ([\d.]+).*by ([\d.]+), next best z ([\d.]+) with (-?[\d.]+)(?: \| true ([\d.]+))?',l)
    if m: R.append((m[1],int(m[2]),int(m[3]),float(m[5]),float(m[9] or -1),float(m[6]),float(m[6])-float(m[8]),float(m[4])))
    else: print('??',l[:160])
R.sort(key=lambda r:-r[6]); g=0
for i,r in enumerate(R): ok=abs(r[3]-r[4])/(1+r[4])<.02; g+=ok; print(r[0],'n',r[1],'out',r[2],'best',r[3],'true',r[4],'OK' if ok else '--','D %.0f lead %.0f x%.2f'%(r[5],r[6],r[7]),'| right so far %d of %d'%(g,i+1))
