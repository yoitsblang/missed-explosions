"""Corrected table and picture, 1 Jan 2027: one row per galaxy, and who is right is said only where something decides it."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import csv,collections,numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
p=np.load("gal_pairs.npy"); g=np.load("gal_group.npy"); k=p[2]==0; REACH=9824/3728.5-1
R=list(csv.DictReader(open("gal_oii_halpha.csv")))
if "decided" not in R[0]: os.replace("gal_oii_halpha.csv","gal_oii_halpha_108pairs.csv")
R=list(csv.DictReader(open("gal_oii_halpha_108pairs.csv")))
ix={("%.6f"%a,"%.6f"%d,"%.5f"%z):g[i] for i,(a,d,z) in enumerate(zip(p[9],p[10],p[0])) if k[i]}
G=collections.OrderedDict()
for r in R: G.setdefault(ix[(r["ra"],r["dec"],r["z_desi"])],[]).append(r)
out=[]
for q in G.values():
    r=dict(q[0]); v=r.pop("colours_prefer"); assert len({x["colours_prefer"] for x in q})==1
    if float(r["z_desi"])>REACH: r["decided"]="SDSS"; r["by"]="[O II] would lie outside DESI's range; red colours"
    elif v in("DESI","SDSS"): r["decided"]=v; r["by"]="colours"
    else: r["decided"]="open"; r["by"]=""
    r["pairs"]=len(q); out.append(r)
c=collections.Counter((r["decided"],r["by"]) for r in out); print(len(out),c,"reach z=%.3f"%REACH)
assert all(float(r["z_desi"])>float(r["z_sdss"]) for r in out)
with open("gal_oii_halpha.csv","w",newline="\n",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
o=np.load("gal_pairs_one.npy"); r=(1+np.maximum(o[0],o[1]))/(1+np.minimum(o[0],o[1])); r=r[r>1.01]
fig,ax=plt.subplots(figsize=(9.5,4.6),dpi=150); b=np.exp(np.arange(np.log(1.01),np.log(1.9),.0025))
ax.hist(r,bins=b,color="#4C78A8"); ax.set_xlim(1,1.9); ax.set_ylim(0,110)
for x,y,t,h in((1.7612,98,"oxygen line read as hydrogen\n104 found, 3 expected","right"),(1.0121,60,"two oxygen lines swapped\n30 found, 8 expected","left"),(1.3425,40,"21 found, 4 expected","center")):
    ax.text(x+(-.012 if h=="right" else .004 if h=="left" else 0),y,t,ha=h,va="center",fontsize=8.5,color="#C44E52")
ax.set_xlabel("how far apart the two answers are: (1+z) of the higher one divided by (1+z) of the lower one"); ax.set_ylabel("galaxies")
ax.set_title("{:,} galaxies where DESI and SDSS disagree and both call the measurement good".format(len(r)),fontsize=10)
for s in("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig("fig/gal_fingerprint.png"); print(len(r))
