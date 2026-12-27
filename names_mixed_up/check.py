# Does a name in the register fit the light?   python check.py RA DEC 2018-11-12
# Lists every flare that ZTF sent alerts about within 2 arcseconds of the place (through the ALeRCE broker) and looks at the date in the register.
import sys, json, datetime as dt, urllib.request
ra, de, date = float(sys.argv[1]), float(sys.argv[2]), dt.date.fromisoformat(sys.argv[3][:10])
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request('https://api.alerce.online/ztf/v1/objects' + u, headers={'User-Agent': 'name check'}), timeout=90))
day = lambda m: dt.date(1858, 11, 17) + dt.timedelta(int(m))
new, gone = [], []
for o in get(f'?ra={ra}&dec={de}&radius=2&page_size=20')['items']:
    for d in get(f"/{o['oid']}/lightcurve")['detections']:
        (new if d['isdiffpos'] in (1, '1', 't') else gone).append((d['mjd'], d['magpsf'], o['oid']))
if not new and not gone: sys.exit('ZTF has no public alert at this place.')
flares = []
for d in sorted(new):
    if flares and d[0] - flares[-1][-1][0] < 60: flares[-1].append(d)
    else: flares.append([d])
print('Flares (new light, gaps under 60 days):')
for f in flares:
    n = len({int(d[0]) for d in f}); print(f"  {day(f[0][0])} to {day(f[-1][0])}   {n:3d} nights   brightest {min(d[1] for d in f):.1f}   {', '.join(sorted({d[2] for d in f}))}{'   <-- only a stray point?' if n < 3 else ''}")
near = lambda L: [d for d in L if abs((day(d[0]) - date).days) <= 2]
real = [f for f in flares if len({int(d[0]) for d in f}) >= 3 and (day(f[0][0]) - date).days <= 30 and (date - day(f[-1][0])).days <= 2]
if real: print(f'Date in the register, {date}: fits a real flare.')
elif near(new): print(f'Date in the register, {date}: only a stray point of light.')
elif near(gone): print(f'Date in the register, {date}: not a new light but missing light. Probably a false start.')
else: print(f'Date in the register, {date}: no public ZTF alert within 2 days.')
if sum(len({int(d[0]) for d in f}) >= 4 for f in flares) > 1: print('More than one real flare here: two explosions, an active core or a variable star.')
