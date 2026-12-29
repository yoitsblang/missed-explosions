# what the clock lenses say, simplest law: isothermal galaxy, delay = D/(2c) (rA^2-rB^2) (Witt, Mao & Keeton 2000)
import math,sys,json
c=299792.458; Mpc_d=3.0856776e19/c/86400; as2=(math.pi/180/3600)**2
def Dc(z,h,om=.3,n=2000): 
    s=0
    for i in range(n): x=(i+.5)*z/n; s+=1/math.sqrt(om*(1+x)**3+1-om)
    return s*z/n*c/h
def Ddt(zl,zs,h): a,b=Dc(zl,h),Dc(zs,h); return a*b/(b-a)      # (1+zl) Dl Ds/Dls, flat
if __name__=="__main__":
  pass
P=json.load(open('pos/clockpos.json')); H=[]
for n,zs,zl,A,B,dt,e,main in P:
    ra,rb=math.hypot(*A),math.hypot(*B); f=abs(ra*ra-rb*rb)/2; ang=math.degrees(math.acos((A[0]*B[0]+A[1]*B[1])/ra/rb))
    h=[70*Ddt(z,zs,70)*Mpc_d*as2*f/dt for z in zl]; z70=min((abs(70-70*Ddt(z/100,zs,70)*Mpc_d*as2*f/dt),z/100) for z in range(3,int(zs*100)-5))[1]
    if main: H.append(h[1])
    print(f'{n:12s} rA {ra:.2f} rB {rb:.2f} angle {ang:.0f} half diff {f:.2f}; Ddt(70) {Ddt(zl[1],zs,70):.0f} Mpc; delay {dt}+-{e}; H0 for zl {zl}: '+' '.join('%.0f'%x for x in h)+f'  | zl wanted by 70: {z70}')
H.sort(); m=sum(H)/len(H); s=math.sqrt(sum((x-m)**2 for x in H)/(len(H)-1)); print('four:',[round(x) for x in H],'median %.0f mean %.0f scatter %.0f error of mean %.0f'%((H[1]+H[2])/2,m,s,s/math.sqrt(len(H))))
