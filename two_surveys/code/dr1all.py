"""All 198 self-disagreeing DESI positions asked again with data_release pinned to DESI-DR1:
are the two rows really two observations, and how many rows does the service mark primary?"""
import csv, sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spg
D=0.0005; S="C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/two_surveys/data/self_disagree.csv"
pos=[]
for r in csv.DictReader(open(S,encoding='utf8')):
    k=[c for c in r if c.lower() in('ra','ra_deg')][0]; m=[c for c in r if c.lower() in('dec','dec_deg')][0]; t=(float(r[k]),float(r[m]))
    if t not in pos: pos.append(t)
print(len(pos),'positions',flush=True); out={}
f='dr1all.json'
if os.path.exists(f): out=json.load(open(f))
for ra,de in pos:
    q='%.6f %+.6f'%(ra,de)
    if q in out: continue
    b={"outfields":["redshift","redshift_warning","specprimary","survey","program","exptime","specid","data_release","spectype"],"search":[["ra",ra-D,ra+D],["dec",de-D,de+D],["data_release","DESI-DR1","DESI-DR1"]]}
    try: res=spg.post("find",{"limit":30},b,90,0)
    except Exception as e: print(q,repr(e)[:90],flush=True); time.sleep(5); continue
    out[q]=[x for x in (res.get("records",res) if isinstance(res,dict) else res) if isinstance(x,dict) and "redshift" in x]
    json.dump(out,open(f,'w'))
print('END',len(out),flush=True)
