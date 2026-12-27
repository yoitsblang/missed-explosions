#!/usr/bin/env python3
"""Makes observations.csv for score2.py from public ZTF data that come fast: the list of pictures (public about 61 days after the night) and the alerts
(public the next day). A star that loses light raises an alert of "missing light"; about half of the dark pictures do (measured on 611 dark pictures
of 2018 to 2025: 49.8 %; and 87.8 % of the pictures in the list are usable: together 0.437). Alerts with an error over 0.12 mag are left out: they come from
cloudy pictures, in which many stars seem to lose light at the same time.

usage:  python make_observations.py forecast.csv observations.csv [first MJD] [last MJD]
        python make_observations.py forecast.csv --hits           only the alerts inside windows that have opened, no list of pictures needed
Needs stars_ztf.csv in the same folder, numpy and an internet connection.
"""
import collections, csv, json, sys, time, urllib.request
SHARE = 0.437; WORST = 0.12

def get(u, tries=5):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'eclipse forecast scoring'}), timeout=280).read().decode()
        except Exception as e: err = e; time.sleep(8 * (k + 1))
    raise err

def exposures(a, b):
    """public pictures in green or red light: {field: [(mjd, filter)]} and the last date in the list"""
    F = collections.defaultdict(list); last = 0
    while a < b:
        c = min(a + 30, b)
        u = ('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?ct=csv&COLUMNS=obsjd,fid,field,ipac_gid'
             f'&WHERE=ccdid=6+AND+qid=1+AND+obsjd%3E={a + 2400000.5}+AND+obsjd%3C{c + 2400000.5}')
        for r in csv.DictReader(get(u).splitlines()):
            if r['fid'] in ('1', '2') and r['ipac_gid'] == '1': t = float(r['obsjd']) - 2400000.5; last = max(last, t); F[int(r['field'])].append((t, 'gr'[int(r['fid']) - 1]))
        a = c
    return F, last

def missing(s):
    """alerts of missing light within 2.5 arcseconds: [(mjd, filter, loss in magnitudes)]"""
    out = []
    for x in json.loads(get(f"https://api.alerce.online/ztf/v1/objects?ra={s['ra']}&dec={s['dec']}&radius=2.5&page_size=30"))['items']:
        for z in json.loads(get(f"https://api.alerce.online/ztf/v1/objects/{x['oid']}/lightcurve"))['detections']:
            f = {1: 'g', 2: 'r'}.get(z['fid'])
            if f and z['sigmapsf'] < WORST and str(z['isdiffpos']) in ('-1', 'f', '0') and s['normal_' + f] != 'nan':
                gone = 10 ** (-.4 * (z['magpsf'] - float(s['normal_' + f])))
                if gone < .99: out.append((z['mjd'], f, -2.5 * __import__('math').log10(1 - gone)))
    return sorted(set(out))

def main(fc, out, a=None, b=None):
    E = list(csv.DictReader(open(fc, encoding='utf8'))); S = {r['gaia_dr4']: r for r in csv.DictReader(open('stars_ztf.csv'))}; now = time.time() / 86400 + 40587
    if out == '--hits':
        for g in sorted({e['gaia_dr4'] for e in E if float(e['window_start_mjd']) < now} & set(S)):
            A = missing(S[g])
            for e in E:
                if e['gaia_dr4'] != g: continue
                for t, f, m in A:
                    if float(e['window_start_mjd']) <= t <= float(e['window_end_mjd']): print(g, e['mid_ut'], f'{24 * (t - float(e["mid_mjd_utc"])):+.1f} h', f, f'darker by {m:.3f} mag, listed {float(e["depth_" + f + "_mag"]):.3f}', 'HIT' if m >= .5 * float(e[f'depth_{f}_mag']) else 'too little')
        return
    a = float(a or min(float(e['window_start_mjd']) for e in E) - 5); b = float(b or min(now, max(float(e['window_end_mjd']) for e in E) + 5)); F, last = exposures(a, b); print(f'list of pictures reaches MJD {last:.1f}'); n = d = 0
    with open(out, 'w', newline='') as h:
        w = csv.writer(h); w.writerow('gaia_dr4 mjd_utc filter dmag err source share'.split())
        for g in sorted({e['gaia_dr4'] for e in E} & set(S)):
            A = missing(S[g])
            for f in 'gr':
                if S[g]['normal_' + f] == 'nan': continue
                for t in sorted({t for x in S[g]['fields_' + f].split() for t, k in F.get(int(x), []) if k == f}):
                    m = max([x[2] for x in A if x[1] == f and abs(x[0] - t) < .0006], default=0.); w.writerow([g, f'{t:.5f}', f, f'{m:.4f}', .01, 'ZTF alerts', SHARE]); n += 1; d += m > 0
    print(n, 'pictures,', d, 'with an alert of missing light')

if __name__ == '__main__': main(*sys.argv[1:])
