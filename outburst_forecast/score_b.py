#!/usr/bin/env python3
"""Scores issue 1b of the outburst forecast. Published before the window opened; the rules are in ISSUE_1b.md.

usage:  python score_b.py forecast_2026-12-27b.csv         (from about 30 March 2027 on: the telescope's list of
                                                            pictures becomes public about 61 days after each night)

Needs numpy and an internet connection. Everything is public:
  alerts     https://api.alerce.online/ztf/v1/objects
  exposures  https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci
"""
import csv, json, os, sys, time, urllib.request
import numpy as np

LEAST = {14: 4, 30: 6}          # nights with a deep picture needed in the window

def get(u, tries=5):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'outburst forecast scoring'}), timeout=280).read().decode()
        except Exception as e: err = e; time.sleep(8 * (k + 1))
    raise err

def exposures(a, b, step=60):
    """pictures of the public survey in green or red light: {field: [(mjd, depth)]} and the last date in the list"""
    F = {}; last = 0
    while a < b:
        c = min(a + step, b)
        u = ('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?ct=csv&COLUMNS=obsjd,fid,field,maglimit,ipac_gid'
             f'&WHERE=ccdid=6+AND+qid=1+AND+obsjd%3E={a + 2400000.5}+AND+obsjd%3C{c + 2400000.5}')
        for r in csv.DictReader(get(u).splitlines()):
            if r['fid'] in ('1', '2') and r['ipac_gid'] == '1':
                t = float(r['obsjd']) - 2400000.5; last = max(last, t); F.setdefault(int(r['field']), []).append((t, float(r['maglimit'])))
        a = c
    return F, last

def alerts(name, ra, dec, folder='lc_b'):
    """all real alerts (green, red) of new light within 2.5 arcseconds, under whatever number: [(mjd, mag)]"""
    os.makedirs(folder, exist_ok=True); p = f'{folder}/{name}.json'
    if os.path.exists(p): return json.load(open(p))
    o = {name} | {x['oid'] for x in json.loads(get(f'https://api.alerce.online/ztf/v1/objects?ra={ra}&dec={dec}&radius=2.5&page_size=30'))['items']}; A = []
    for q in sorted(o):
        for z in json.loads(get(f'https://api.alerce.online/ztf/v1/objects/{q}/lightcurve'))['detections']:
            real = z.get('has_stamp') or (z.get('candid') and not z.get('parent_candid'))
            if real and z['fid'] in (1, 2) and z['isdiffpos'] in (1, '1', 't'): A.append((round(z['mjd'], 5), round(z['magpsf'], 3)))
    A.sort()
    with open(p, 'w') as h: json.dump(A, h)
    return A

def first(A, deep, limit, T):
    """first new outburst from T on: alert above the limit, more than 10 days after the one before,
    with at least one night in between on which a deep picture shows nothing above the limit"""
    t = np.array([x[0] for x in A if x[1] < limit]); nights = set(t.astype(int).tolist()); old = t[t < T]; last = old[-1] if len(old) else -1e9
    for x in t[t >= T]:
        if x - last > 10 and any(int(last) < n < int(x) and n not in nights for n in deep): return float(x)
        last = x
    return None

def watched(deep, a, b, least, longest):
    a, b = int(a), int(b); n = [x for x in deep if a <= x < b]
    return len(n) >= least and max(np.diff([a] + n + [b])) <= longest

def report(name, p, q, y):
    d = (q - y) ** 2 - (p - y) ** 2; rng = np.random.default_rng(1); n = len(y)
    b = np.array([d[rng.integers(0, n, n)].mean() for _ in range(4000)]); lo, hi = np.percentile(b, [2.5, 97.5])
    print(f'{name}: {n} stars decided, {int(y.sum())} had an outburst, forecast expected {p.sum():.0f} (ratio {y.sum() / p.sum():.2f})')
    print(f'   Brier score: forecast {np.mean((p - y) ** 2):.4f}, average rate only {np.mean((q - y) ** 2):.4f}, gain {d.mean():+.4f} (95 %: {lo:+.4f} to {hi:+.4f})')
    for a in np.arange(0, 1, .2):
        k = (p >= a) & (p < a + .2)
        if k.any(): print(f'   said {a:.1f}-{a + .2:.1f}: {k.sum():4d} stars, mean said {p[k].mean():.2f}, happened {y[k].mean():.2f}')

def main(path, out='outcome_b.csv', folder='lc_b'):
    R = list(csv.DictReader(open(path, encoding='utf8'))); T = float(R[0]['window_start_mjd']); F, last = exposures(T - 400, T + 100)
    print(f'list of pictures reaches MJD {last:.1f}; the 30-day window ends at {T + 30:.0f}')
    if last < T + 30: sys.exit('Too early: the list of pictures does not cover the whole window yet.')
    O = []
    for i, r in enumerate(R):
        lim = float(r['limit_mag']); deep = sorted({int(t) for f in r['ztf_fields'].split() for t, m in F.get(int(f), []) if m > lim + .3})
        x = first(alerts(r['ztf'], r['ra'], r['dec'], folder), deep, lim, T); o = dict(ztf=r['ztf'], first=round(x, 2) if x else '')
        for w in (14, 30): o[f'd{w}'] = int(bool(x and x < T + w)) if watched(deep, T, T + w, LEAST[w], w / 2) else ''
        if r.get('next_to_mjd'):
            lo, hi = float(r['next_from_mjd']), float(r['next_to_mjd'])
            if hi + 1 < last and watched(deep, T, hi + 1, 4, 9): o['in_range'] = int(bool(x and lo <= x <= hi))
        O.append(o)
        if i % 100 == 0: print(i, len(R), file=sys.stderr)
    w = csv.DictWriter(open(out, 'w', newline=''), ['ztf', 'd14', 'd30', 'first', 'in_range']); w.writeheader(); w.writerows(O)
    for wd in (14, 30):
        k = [j for j, o in enumerate(O) if o[f'd{wd}'] != '']
        print(f'{wd} days: {len(R) - len(k)} of {len(R)} not decided')
        if k: report(f'{wd} days', *(np.array([float(R[j][c]) for j in k]) for c in (f'p_{wd}d', f'rate_only_{wd}d')), np.array([O[j][f'd{wd}'] for j in k], float))
    k = [o['in_range'] for o in O if o.get('in_range', '') != '']
    if k: print(f'date ranges: {len(k)} decided, {sum(k)} hold')

if __name__ == '__main__': main(sys.argv[1])
