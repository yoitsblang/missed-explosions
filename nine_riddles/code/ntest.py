# the frozen test for bright sources: neighbour clipping, free search, H-alpha at the found place, mirrored spectrum as a false alarm check
import sys,os; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'TOOLS/misfit'); import irtest as I,numpy as np,json,glob
KN={'J2343-4519':.813,'J2149+1827':.878,'J2344-1121':.65,'J2321-1521':.665,'J2234-6757':.365,'J2316-1941':.99}
def clip(n):      # drop exposures more than 5 scatters from the running median of their neighbours in wavelength -> file brc_
    L=sorted(json.load(open(f'spx/br_{n}.json'))); x=np.array([l[0] for l in L]); f=np.array([l[1] for l in L]); lx=np.log(x); keep=[]
    for i in range(len(x)):
        j=np.argsort(abs(lx-lx[i]))[1:9]; m=np.median(f[j]); s=1.4826*np.median(abs(f[j]-m))+.02*abs(m); keep.append(abs(f[i]-m)<5*s)
    L=[l for l,k in zip(L,keep) if k]; json.dump(L,open(f'spx/brc_{n}.json','w')); return len(x),len(L)
if __name__=='__main__':
    N=sys.argv[1:] or [os.path.basename(f)[3:-5] for f in glob.glob('spx/br_J*.json')]
    for n in N:
        c=clip(n); P=I.prep('brc_'+n); z,s,z2,s2=I.free2(P); t=I.test(P,z); firm=s>=6 and (t or {}).get('sig') and t['sig']>=5 and s-s2>=2
        x,f,e,r,Q,y=P; Pm=(x,f,e,r,Q,y[::-1]*1.); m=I.free2(Pm)
        print(n,'known',KN.get(n),c,'free z %.3f %.1f sigma, second %.3f %.1f'%(z,s,z2,s2),'| Ha',t and (float(t['z']),t.get('sig'),t.get('ew')),'|',t and t.get('oth'),'| mirrored %.1f'%m[1],'FIRM' if firm else '-',flush=True)
