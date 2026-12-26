# how many ZTF names lie on the path of each fast star -> track.json
import json,urllib.request,math,time
O=json.load(open('ghosts2.json')); S={}
for o in O:
    if o['pm']>=.9 and o['sde']>-31: S.setdefault(o['gaia'],o)
R=json.load(open('track.json')) if __import__('os').path.exists('track.json') else {}
for g,o in S.items():
    if g in R: continue
    y0=2022.5; c=math.cos(math.radians(o['sde'])); a=o['sra']+o['pmra']*(y0-2016)/3.6e6/c; d=o['sde']+o['pmde']*(y0-2016)/3.6e6; rad=int(o['pm']*5+5)
    try: j=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.alerce.online/ztf/v1/objects/?ra={a:.6f}&dec={d:.6f}&radius={rad}&page_size=300',headers={'User-Agent':'research script'}),timeout=60))
    except Exception as e: print(g,repr(e)[:80]); continue
    H=[]
    for x in j['items']:
        y=2018+((x['firstmjd']+x['lastmjd'])/2-58119)/365.25; pa=o['sra']+o['pmra']*(y-2016)/3.6e6/c; pd=o['sde']+o['pmde']*(y-2016)/3.6e6; s=math.hypot((x['meanra']-pa)*c,x['meandec']-pd)*3600
        if s<2: H.append((x['oid'],x['ndet'],round(y,2),round((x['lastmjd']-x['firstmjd'])),round(s,2),x['meanra'],x['meandec']))
    R[g]=dict(tot=len(j['items']),on=sorted(H,key=lambda h:h[2])); print(o['tns'],g,'pm',o['pm'],'names',len(H),'of',len(j['items']),'detections',sum(h[1] for h in H),flush=True); json.dump(R,open('track.json','w')); time.sleep(.3)
print('sum names',sum(len(r['on']) for r in R.values()),'stars',len(R))
