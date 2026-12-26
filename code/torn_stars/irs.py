# infrared history (NEOWISE visits): from my bulk search or the single queries -> array mjd, W1 uJy, err, W2 uJy, err
import json,os,re,glob,numpy as np
def ir(o):
    f=f'echo/v/{o}.json'
    if os.path.exists(f): v=json.load(open(f)); return np.array([((x[0]+x[1])/2 if x[1]>50000 else x[0],x[3],max(x[4],.01*x[3]),x[5],max(x[6],.012*x[5])) for x in v if x[2]>4])
    for t in('neo6.txt','neo5.txt','neo4.txt'):
        if not os.path.exists(t): continue
        s=open(t).read()
        if '== '+o not in s: continue
        s=s.split('== '+o)[1].split('== ')[0].split('neowiser')[-1]; R=[(float(p),float(q),float(r),float(d or .03),int(n)) for p,q,r,d,n in re.findall(r'(\d{5}):([\d.]+)/([\d.]+)±([\d.]+)\((\d+)\)',s)]
        if R: return np.array([(p,309.54e6*10**(-.4*q),max(d,.012)*309.54e6*10**(-.4*q),171.79e6*10**(-.4*r),max(d,.012)*1.3*171.79e6*10**(-.4*r)) for p,q,r,d,n in R if n>4])
    return None
if __name__=='__main__':
    import sys
    for o in sys.argv[1:] or json.load(open('zlist.json')):
        a=ir(o)
        if a is None: print(o,'no infrared yet'); continue
        q=a[:,0]<58200; b1,b2=np.median(a[q,1]),np.median(a[q,3]); s1,s2=[1.48*np.median(abs(a[q,k]-np.median(a[q,k]))) for k in(1,3)]; i=a[:,3].argmax(); print(o,'before W1 %.0f±%.0f W2 %.0f±%.0f  W1-W2 %.2f'%(b1,s1,b2,s2,2.5*np.log10(b2/171.79/(b1/309.54))),' top W2 %.0f±%.0f in %.1f (x%.2f), W1 x%.2f; last W1 x%.2f W2 x%.2f'%(a[i,3],a[i,4],2018+(a[i,0]-58119)/365.25,a[i,3]/b2,a[:,1].max()/b1,a[-1,1]/b1,a[-1,3]/b2))
