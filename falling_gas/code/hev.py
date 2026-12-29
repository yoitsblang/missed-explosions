# after the key was open: speed of helium itself for every kept one, same rule for both directions
import json,pickle,numpy as np; from scipy.ndimage import gaussian_filter1d
C=299792.458; D=2.3e-4; G0=np.log(2560.); M=3050
R={a['t']:dict(a,g=g) for g in range(6) for a in json.load(open(f'r_real_{g}.json'))['out']}; S={}
for g in range(6): S.update(pickle.load(open(f'r_real_{g}.pkl','rb')))
Y=json.load(open('kept.json')); B=np.load('bright.npy'); BI={int(t):i for i,t in enumerate(B['TARGETID'])}; out=[]
for k in Y:
    x=R[k['t']]; r,iv=[a.astype(float) for a in S[k['t']][:2]]; g=gaussian_filter1d(r*iv,2)/np.maximum(gaussian_filter1d(iv,2),1e-9); vs=[]
    for l in (3889.75,3188.67):
        v=C*(np.exp(np.arange(M)*D+G0-np.log(l)-x['dz']/C)-1); hw=max(600,x['w']/2+300); u=np.where((abs(v-x['v'])<hw)&(iv>0))[0]
        if len(u)<5: vs.append(None); continue
        i=u[g[u].argmin()]; q=np.arange(max(0,i-4),min(M,i+5)); w=np.maximum(-g[q],0); vs.append((float((w*v[q]).sum()/max(w.sum(),1e-9)),float(-g[i])))
    b=B[BI[k['t']]]; out.append(dict(t=k['t'],ra=float(b['TARGET_RA']),dec=float(b['TARGET_DEC']),z=x['z'],mag_r=round(22.5-2.5*np.log10(float(b['FLUX_R'])),2),zero=x['line'],v_box=round(x['v']),w=round(x['w']),v_he3889=vs[0] and round(vs[0][0]),d3889=vs[0] and round(vs[0][1],2),v_he3188=vs[1] and round(vs[1][0]),d3188=vs[1] and round(vs[1][1],2),he=round(x['he'] or 0,1),mg=round(x['mgd'],2)))
out.sort(key=lambda o:o['v_he3889']); json.dump(out,open('final.json','w'),indent=0)
for o in out: print(o['v_he3889'],o['v_he3188'],o['v_box'],o['d3889'],o['d3188'],'he',o['he'],'z %.3f'%o['z'],'r',o['mag_r'],o['zero'],'%.4f %.4f'%(o['ra'],o['dec']))
v=np.array([o['v_he3889'] for o in out]); print('out',(v<-300).sum(),'rest',(abs(v)<=300).sum(),'in',(v>300).sum(),np.percentile(-v,[10,25,50,75,90]).round())
d=np.hypot((B['TARGET_RA']-340.75125)*np.cos(np.radians(10.7622)),B['TARGET_DEC']+10.7622); print('J2243 nearest',d.min()*3600)
