import numpy as np
def Dc(z,n=1500): x=(np.arange(n)+.5)*z/n; return (1/np.sqrt(.3*(1+x)**3+.7)).sum()*z/n*299792.458/70
