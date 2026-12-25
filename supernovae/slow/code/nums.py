import csv,numpy as np,datetime,json,math
def visits(i):
    R=sorted((float(r['g_obs_time']),float(r['g_mag'])) for r in csv.DictReader(open(f'F:/Clusters/pn/ep/{i}.csv')) if r['g_mag'] and int(r['g_n_obs'])>=5); V=[]
    for t,g in R:
        if V and t-V[-1][0]<3: V[-1][1].append(g)
        else: V.append([t,[g]])
    return np.array([(v[0],np.median(v[1]),len(v[1])) for v in V])
day=lambda t:(datetime.datetime(2010,1,1)+datetime.timedelta(days=float(t))).strftime('%Y-%m-%d')
if __name__=='__main__':
    A=visits('4779395527741126272'); t0=A[0,0]
    for a in A: print(day(a[0]),round(a[0]-t0),'%.2f'%a[1],int(a[2]))
    print('first year',A[A[:,0]-t0<357][-1][1]-A[0,1],'days',A[A[:,0]-t0<357][-1][0]-t0)
    for a,b in((40,140),(0,357),(350,520),(510,640)): m=(A[:,0]-t0>=a)&(A[:,0]-t0<=b); print(a,b,'slope mag/100d %.2f'%(np.polyfit(A[m,0],A[m,1],1)[0]*100),m.sum())
    # light given off in Gaia's band, for z .0375
    dL=.0375*299792.458/70*(1+.0375*.775)  # Mpc approx, q0=-.55
    DM=5*math.log10(dL)+25; print('dL %.0f Mpc DM %.2f M_G first %.2f plateau %.2f'%(dL,DM,A[0,1]-DM-.02,17.89-DM-.02)); 
    for z in(.03,.045): d=z*299792.458/70*(1+z*.775); print(z,'dL %.0f'%d,'M %.2f'%(A[0,1]-5*math.log10(d)-25))
    F0=2.5e-11*455; L=10**(-.4*A[:,1])*F0*4*math.pi*(dL*3.0857e22)**2*1e7; print('L erg/s',['%.1e'%l for l in L[[0,2,10,-1]]],'energy to last visit %.1e'%np.trapezoid(L,A[:,0]*86400),'first year %.1e'%np.trapezoid(L[:11],A[:11,0]*86400),'light travel Mly %.0f'%(dL/1.0375*3.2616))
    for age in(356,): print('cobalt: needs Ni56 mass (if exploded on day 0) at day 356: %.1f Msun'%(np.interp(356,A[:,0]-t0,L)/(1.45e43*math.exp(-356/111.3)+6.45e43*math.exp(-356/8.8))))
