import numpy as np
JR=np.array([2,2,2,2,3,3,3,3,4,4,4,4]); JP=np.array([1,3,5,7,0,2,4,6,1,3,5,7])
def _c(v):
    v=v&0x5555555555555555; v=(v|v>>1)&0x3333333333333333; v=(v|v>>2)&0x0f0f0f0f0f0f0f0f; v=(v|v>>4)&0x00ff00ff00ff00ff; v=(v|v>>8)&0x0000ffff0000ffff; v=(v|v>>16)&0xffffffff; return v
def nest2ang(ns,p):
    p=np.asarray(p,'i8'); f=p//(ns*ns); q=p%(ns*ns); x=_c(q); y=_c(q>>1); jr=JR[f]*ns-x-y-1; nr=np.full(p.shape,ns); z=(2*ns-jr)*2/(3*ns); ks=(jr-ns)&1
    n=jr<ns; s=jr>3*ns; nr=np.where(n,jr,np.where(s,4*ns-jr,ns)); z=np.where(n,1-nr**2/(3*ns**2),np.where(s,-1+nr**2/(3*ns**2),z)); ks=np.where(n|s,0,ks)
    jp=(JP[f]*nr+x-y+1+ks)//2; jp=np.where(jp>4*ns,jp-4*ns,jp); jp=np.where(jp<1,jp+4*ns,jp); ph=(jp-(ks+1)*.5)*(np.pi/2/nr); return np.degrees(ph),np.degrees(np.arcsin(z))   # ra, dec (deg)
def gal(ra,dec):
    r,d=np.radians(ra),np.radians(dec); a0,d0,l0=np.radians([192.85948,27.12825,122.93192]); b=np.arcsin(np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(r-a0)); l=l0-np.arctan2(np.cos(d)*np.sin(r-a0),np.sin(d)*np.cos(d0)-np.cos(d)*np.sin(d0)*np.cos(r-a0)); return np.degrees(l)%360,np.degrees(b)
def ecl(ra,dec):
    e=np.radians(23.4392911); r,d=np.radians(ra),np.radians(dec); return np.degrees(np.arctan2(np.sin(r)*np.cos(e)+np.tan(d)*np.sin(e),np.cos(r)))%360,np.degrees(np.arcsin(np.sin(d)*np.cos(e)-np.cos(d)*np.sin(e)*np.sin(r)))
