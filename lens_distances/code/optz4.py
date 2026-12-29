import numpy as np,optz
M=optz.M; print({k:M[k] for k in ('J0259-2338','J2124+1632')})
# DES filters differ a little from Pan-STARRS (same central widths to ~0.01 micron): used as they are, 0.08 mag floor
M['J0501-4118']=[(21.08,.02),(19.52,.01),(18.94,.01),(18.52,.01),(18.48,.01)]
for n,a,d in (('J0259-2338',44.8897,-23.6338),('J0501-4118',75.4413,-41.3003),('J2124+1632',321.0703,16.5383),('J2305+3714',346.4827,37.2393)):
    if n in M: e,b,lo,hi,k=optz.oz(n,a,d); print(n,'E %.2f colours alone z %.2f (%.2f-%.2f) %s chi2 %.1f'%(e,b[1],lo,hi,b[2],b[0]))
