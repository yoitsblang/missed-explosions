# distance from five colours: nearest SDSS galaxies with measured distance (r, g-r, r-i, i-z, r-W1 AB, all freed from dust)
import urllib.request,urllib.parse,json,math,statistics as S
def q(s):
    u='https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch?'+urllib.parse.urlencode({'cmd':s,'format':'json'}); r=urllib.request.Request(u,headers={'User-Agent':'research script'}); return json.load(urllib.request.urlopen(r,timeout=150))[0]['Rows']
C={'cand3':((18.0676,17.2176,16.8533,16.6244,17.2866),.0466,None),'cand2':((16.1579,15.2857,14.9027,14.6385,14.7799),.07,.1069),'cand1':((19.32,18.3206,17.9027,17.6297,17.8633),.08,None),'cand4':((17.8696,16.8394,16.3892,16.1037,16.0124),.06,None)}
for n,(m,e,z0) in C.items():
    g,r,i,z,w=[a-k*e for a,k in zip(m,(3.21,2.17,1.59,1.21,.18))]
    s=f"select top 6000 s.z,p.dered_g-p.dered_r gr,p.dered_r-p.dered_i ri,p.dered_i-p.dered_z iz,p.dered_r r,w.w1_nanomaggies w from SpecPhotoAll s join PhotoObjAll p on p.objid=s.objid join wiseForcedTarget w on w.objid=p.objid where s.class='GALAXY' and s.zWarning=0 and p.dered_g-p.dered_r between {g-r-.08:.3f} and {g-r+.08:.3f} and p.dered_r-p.dered_i between {r-i-.06:.3f} and {r-i+.06:.3f} and p.dered_r between {r-.5:.2f} and {r+.4:.2f} and w.w1_nanomaggies>0 and s.z between 0.003 and 0.4"
    try: R=q(s)
    except Exception as x: print(n,'FAULT',str(x)[:100]); continue
    K=sorted((((a['gr']-g+r)/.03)**2+((a['ri']-r+i)/.03)**2+((a['iz']-i+z)/.04)**2+((a['r']-(22.5-2.5*math.log10(a['w']))-r+w)/.1)**2+((a['r']-r)/.4)**2,a['z']) for a in R)[:150]
    Z=sorted(k[1] for k in K); print(n,'colours %.2f %.2f %.2f r-W1 %.2f'%(g-r,r-i,i-z,r-w),len(R),'nearest 150: 5/16/50/84/95 %:',[round(Z[int(len(Z)*x)],3) for x in (.05,.16,.5,.84,.95)],'worst distance %.1f'%K[-1][0],'measured',z0)
