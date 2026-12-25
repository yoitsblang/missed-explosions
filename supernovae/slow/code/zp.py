import sys,re,json,html,math,numpy as np; sys.path[:0]=['F:/Clusters/nova/sn']; from chance import *; import noir,fz
s=open(P+'slow/cat2.html',encoding='utf8').read(); T={}
for tr in re.findall(r'<tr>(.*?)</tr>',s,re.S):
    h=re.search(r'<th>(.*?)</th>',tr,re.S)
    if h: T[h[1].strip()]=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<td>(.*?)</td>',tr,re.S)]
fl=lambda k:np.array([float(x) if x not in('','None') else np.nan for x in T[k]]); ra,de=fl('ra'),fl('dec'); ty=np.array(T['type']); print(len(ra))
C=json.load(open(P+'slow/cover.json')); O=json.load(open(P+'slow/series.json')); ref=dict(r='2018-02-14',i='2018-02-14',g='2018-02-14',z='2018-01-25')
for b in 'rgiz':
    q=[c for c in C if c[0]==ref[b] and c[1]==b and c[7].split('_')[-1][:2] in('v1','vx')]
    if not q: continue
    import os
    c=q[0]; p=[f for f in (P+f'exp/{c[8][:10]}_{h}.fits.fz' for h in(c[3],c[3]-1)) if os.path.exists(f)]
    if not p: print(b,'no ref yet'); continue
    h=int(p[0].split('_')[-1].split('.')[0]); I,x0,y0,_,_=cut(dict(h=h),c[8],64.6798,-53.5449); hd=fz.hdus(p[0])[1][-1][0]; cx,cy=sky2pix(hd,64.6798,-53.5449); D_=[]
    for r_,d_,t,f in zip(ra,de,ty,fl('flux_'+b)):
        if t!='PSF' or not 10<f<2000: continue   # stars of mag 14.2 to 20
        x,y=sky2pix(hd,r_,d_); x+=x0-cx; y+=y0-cy
        if min(x,y)<15 or max(x,y)>2*W-15: continue
        yy,xx=np.mgrid[int(y)-14:int(y)+15,int(x)-14:int(x)+15]; J=I[int(y)-14:int(y)+15,int(x)-14:int(x)+15]
        if not np.isfinite(J).all() or J.max()>30000: continue
        rr=np.hypot(xx-x,yy-y); a=np.sum((J-np.median(J[rr>10]))[rr<5]); 
        if a>0: D_.append(22.5-2.5*math.log10(f)+2.5*math.log10(a))
    z=np.median(D_); print(b,'stars',len(D_),'zero %.3f +- %.3f'%(z,1.48*np.median(abs(np.array(D_)-z))))
    for k,o in O.items():
        if o['band']==b and 'snr' in o: f,e=float(o['flux_ref_units']),float(o['err']); print('  ',o['date'],b,'mag %.2f +- %.2f'%(z-2.5*math.log10(f),1.0857*e/f) if f>5*e else 'fainter than %.1f (3 sigma)'%(z-2.5*math.log10(3*e+max(0,f))),'snr',round(f/e,1))
