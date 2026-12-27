# parallax of the telescope: offsets left after moving the observer from the centre of the Earth to the telescope -> cand.json
import numpy as np,json,collections,sys; from ana import load,Z
SITE=dict(P48=(-116.863,33.356,1712),PS=(-156.256,20.707,3055),HKO=(-156.256,20.707,3055),MLO=(-155.576,19.536,3397),SAAO=(20.8105,-32.38,1766),CHL=(-70.763,-30.471,1545),TEN=(-16.511,28.299,2390),CTIO=(-70.806,-30.169,2207),WFST=(93.895,38.607,4200),LAP=(-17.8925,28.758,2327),SSO=(149.066,-31.273,1165),LAST=(35.041,30.053,415),LSST=(-70.749,-30.244,2647),LCO=(-70.7,-29.01,2380),LS=(-70.73,-29.26,2400),XL=(117.577,40.393,900),AMUR=(127.48,50.32,250),TUNKA=(103.07,51.81,700),KISL=(42.67,43.75,2067),URAL=(59.54,57.04,260),OAFA=(-69.33,-31.8,2430),XOSS=(87.18,43.47,2080),GEM=(-70.737,-30.241,2722))
GR={'ZTF':['P48'],'iPTF':['P48'],'Pan-STARRS':['PS'],'YSE':['PS'],'ATLAS':['HKO','MLO','SAAO','CHL','TEN'],'DESIRT':['CTIO'],'DESGW':['CTIO'],'DECam-GROWTH':['CTIO'],'DES':['CTIO'],'WFST':['WFST'],'GOTO':['LAP','SSO'],'LAST':['LAST'],'Rubin':['LSST'],'Swope SN Survey':['LCO'],'BlackGEM':['LS'],'MASTER':['AMUR','TUNKA','KISL','URAL','SAAO','OAFA','TEN'],'XOSS':['XOSS'],'GW-MMADS':['CTIO']}
def site(jd,s):
    lo,la,h=SITE[s]; la,lo=np.radians(la),np.radians(lo); f=1/298.257; C=1/np.sqrt(np.cos(la)**2+(1-f)**2*np.sin(la)**2); S=(1-f)**2*C; R=6378.137; x=(R*C+h/1000)*np.cos(la); z=(R*S+h/1000)*np.sin(la); d=jd-2451545.0; th=np.radians(280.46061837+360.98564736629*d)+lo; return np.array([x*np.cos(th),x*np.sin(th),z])/149597870.7
def go(tag):
    O=load(tag); out=[]
    for x in O:
        jd,ra,de=Z[x['n'],:3]; a,d=np.radians(ra),np.radians(de); u=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]); e=np.array([-np.sin(a),np.cos(a),0]); b=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
        # precession of the date is ignored for the telescope vector (0.35 deg: under 0.05 arcsec)
        best=None
        for s in GR.get(x['src'],[]):
            g=site(jd,s); E=x['e']+g@e/x['dl']*206265; N=x['nn']+g@b/x['dl']*206265; al=np.degrees(np.arcsin(g@u/np.linalg.norm(g)))   # entry minus asteroid: observer moved by g -> asteroid seems moved by -g
            if al>5 and (best is None or np.hypot(E,N)<np.hypot(*best[:2])): best=(round(float(E),2),round(float(N),2),s,round(float(al)))
        x['top']=best; out.append(x)
    return out
if __name__=='__main__':
    for tag in sys.argv[1:]:
        O=go(tag); T=[x for x in O if x['top']]; s=np.array([np.hypot(*x['top'][:2]) for x in T]); dm=np.array([x['mag']-x['V'] for x in T]); b=[0,.5,1,1.5,2,3,4,6,8,10,12,15]; print(tag,len(O),len(T),'\n edges',b,'\n all',np.histogram(s,b)[0],'\n mag',np.histogram(s[abs(dm+.15)<1],b)[0]); one=[x for x in T if len(GR[x['src']])==1]; s1=np.array([np.hypot(*x['top'][:2]) for x in one]); print(' one-site',np.histogram(s1,b)[0]); json.dump(O,open(f'cand_{tag}.json','w'),default=float)
