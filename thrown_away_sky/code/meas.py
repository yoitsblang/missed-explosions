# line strengths of every sky -> lines.npz ; meas.py
import numpy as np,glob,json,os
D=1e-4*np.log(10); L0=np.log(3650.); N=int((np.log(10350)-L0)/D)+1; W=np.exp(L0+np.arange(N)*D); dW=W*D
LN=dict(O6300=6300.3,O6364=6363.8,O5577=5577.3,N5199=5199.5,N2p4278=4278.,Na5893=5892.,OH8885=8885.,OH7276=7276.,Ha6563=6562.8,Hg5461=5460.7,Hg4358=4358.3,N2p3914=3914.,O7774=7774.); CT=dict(c4500=(4470,4530),c5100=(5080,5150),c5300=(5280,5330),c5950=(5930,5970),c7100=(7080,7150),c6000=(5985,6080))
def one(s):
    o=[]
    for a in LN.values():
        hw=14 if a==5892. else 11 if a<8000 else 14; k=(W>a-hw)&(W<a+hw); b=((W>a-40)&(W<a-hw-4))|((W>a+hw+4)&(W<a+40)); c=np.nanmedian(s[b]); o.append(np.nansum((s[k]-c)*dW[k]))
    for a,b in CT.values(): o.append(np.nanmedian(s[(W>a)&(W<b)]))
    return o
if __name__=='__main__':
    R=[]
    for f in sorted(glob.glob('old/*.npz')):
        z=np.load(f)
        for s,k,t in zip(z['s'],z['k'],z['t']): R.append((0 if 'SDSS' in f else 1,k[0],k[1],*one(s)))
    for f in glob.glob('new/*.npz'):
        z=np.load(f); o,m,fi=os.path.basename(f)[:-4].split('_'); R.append((2 if o=='APO' else 3,float(fi),float(m),*one(z['s'])))
    R=np.array(R); np.savez('lines.npz',R=R,names=np.array(['src','plate','mjd',*LN,*CT])); print(R.shape,'by source',[int((R[:,0]==i).sum()) for i in range(4)])
