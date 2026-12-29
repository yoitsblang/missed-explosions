# list of candidates for the blind reading: real pairs, controls with a wrong distance, fakes come from inj5.py
import json; from w4 import *
rng=np.random.default_rng(29)
def busyset():
    H=np.load('hits4.npz')['H']; b_=set(H[(H[:,10]>1424)&(H[:,10]<1549),0].astype(int)); c={}
    for i in H[:,0].astype(int): c[i]=c.get(i,0)+1
    return b_|{i for i,n in c.items() if n>4}
def load():
    z=np.load('joint4.npz'); return z['T'],z['C'],busyset()
