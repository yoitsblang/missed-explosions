# the 12 new stars (and 3 controls) in the Villanova TESS EB list, and on GitHub (code, issues), by TIC and Gaia number
import json,urllib.request,urllib.parse,re,time
R=json.load(open('recheck.json')); N="4605162414082930944 1349593696384699904 180631313562035840 2051159252524205312 527837878522460160 4188121776841496704 1994228327145665280 1089815794942005376 3559883269628596736 542705509111001344 1704665205455062400 4314937317737007872".split()
def tic(s):
    r=R.get(s) if isinstance(R,dict) else next((q for q in R if str(q.get('id') or q.get('source') or q.get('s'))==s),None); m=re.findall(r'"(?:tic|TIC|ID)"\s*:\s*"?(\d+)',json.dumps(r)); return m[0] if m else None
def get(u,h={}):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script',**h}),timeout=40).read().decode('utf8','replace')
    except Exception as e: return 'ERR '+repr(e)[:80]
if __name__=='__main__':
    print(json.dumps(next(iter(R.items())) if isinstance(R,dict) else R[0])[:500])
    for s in N+['control 219006972','control 350743714','control 256640669']:
        t=s.split()[1] if s.startswith('c') else tic(s); 
        if not t: print(s,'no TIC'); continue
        x=re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',get(f'https://tessebs.villanova.edu/{t}'))); i=x.find('TIC '+t+' ',60); print(s,t,'|',x[i:i+170] if i>0 else x[:150]); time.sleep(1)
