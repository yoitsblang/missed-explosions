#!/usr/bin/env python3
"""Scores the outburst forecast. Written and published before the windows opened; the rules are in README.md.

usage:  python score.py forecast_2026-12-27.csv            (from about 1 March 2027 on: the telescope's exposure
                                                            list becomes public about 45 days after each night)

Needs numpy and an internet connection. Everything is public:
  alerts     https://api.alerce.online/ztf/v1/objects/<ztf>/lightcurve
  exposures  https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci
"""
import csv, json, os, sys, time, urllib.request
import numpy as np

def get(u, tries=5):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'outburst forecast scoring'}), timeout=280).read().decode()
        except Exception as e: err = e; time.sleep(10)
    raise err

def exposures(a, b):
    """nights on which each field was photographed in green or red light in the public survey: {field: [(mjd, depth)]}"""
    u = ('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?ct=csv&COLUMNS=obsjd,fid,field,maglimit,ipac_gid'
         f'&WHERE=ccdid=6+AND+qid=1+AND+obsjd%3E={a + 2400000.5}+AND+obsjd%3C{b + 2400000.5}')
    F = {}
    for r in csv.DictReader(get(u).splitlines()):
        if r['fid'] in ('1', '2') and r['ipac_gid'] == '1': F.setdefault(int(r['field']), []).append((float(r['obsjd']) - 2400000.5, float(r['maglimit'])))
    return F

def starts(ztf, limit, folder='lc'):
    """first bright point of every outburst: new light above the limit after more than 10 days without any"""
    os.makedirs(folder, exist_ok=True); p = f'{folder}/{ztf}.json'
    if os.path.exists(p): d = json.load(open(p))
    else:
        d = json.loads(get(f'https://api.alerce.online/ztf/v1/objects/{ztf}/lightcurve'))
        with open(p, 'w') as h: json.dump(d, h)
    d = d['detections']
    t = sorted(x['mjd'] for x in d if x['fid'] in (1, 2) and x['isdiffpos'] in (1, '1', 't') and x['magpsf'] < limit)
    S = []; last = -1e9
    for x in t:
        if x - last >= 10: S.append(x)
        last = x
    return S

def watched(F, fields, limit, a, b, least, longest):
    n = sorted({int(t) for f in fields for t, m in F.get(f, []) if a <= t < b and m > limit + .3})
    return len(n) >= least and max(np.diff([a] + n + [b])) <= longest

def report(name, p, q, y):
    d = (q - y) ** 2 - (p - y) ** 2; rng = np.random.default_rng(1); n = len(y)
    b = np.array([d[rng.integers(0, n, n)].mean() for _ in range(4000)]); lo, hi = np.percentile(b, [2.5, 97.5])
    print(f'{name}: {n} stars decided, {int(y.sum())} had an outburst, forecast expected {p.sum():.0f}')
    print(f'   Brier score: forecast {np.mean((p - y) ** 2):.4f}, average rate only {np.mean((q - y) ** 2):.4f}, gain {d.mean():+.4f} (95 %: {lo:+.4f} to {hi:+.4f})')
    for a in np.arange(0, 1, .2):
        k = (p >= a) & (p < a + .2)
        if k.any(): print(f'   said {a:.1f}-{a + .2:.1f}: {k.sum():4d} stars, mean said {p[k].mean():.2f}, happened {y[k].mean():.2f}')

if __name__ == '__main__':
    R = list(csv.DictReader(open(sys.argv[1], encoding='utf8'))); T = float(R[0]['window_start_mjd'])
    F = exposures(T, T + 95); O = []
    for i, r in enumerate(R):
        lim = float(r['limit_mag']); fl = [int(x) for x in r['ztf_fields'].split()]; S = [x for x in starts(r['ztf'], lim) if x >= T]; o = dict(ztf=r['ztf'])
        for w, least in ((14, 4), (30, 6)): o[f'd{w}'] = (int(bool(S and S[0] < T + w)) if watched(F, fl, lim, T, T + w, least, w / 2) else '')
        if r['next_to_mjd']:
            hi = float(r['next_to_mjd'])
            if hi - T <= 90 and watched(F, fl, lim, T, hi, 4, 9): o['in_range'] = int(bool(S and float(r['next_from_mjd']) <= S[0] <= hi)); o['first'] = round(S[0], 2) if S else ''
        O.append(o)
        if i % 100 == 0: print(i, len(R), file=sys.stderr)
    K = ['ztf', 'd14', 'd30', 'first', 'in_range']
    w = csv.DictWriter(open('outcome.csv', 'w', newline=''), K); w.writeheader(); w.writerows(O)
    for wd in (14, 30):
        k = [j for j, o in enumerate(O) if o[f'd{wd}'] != '']
        if k: report(f'{wd} days', *(np.array([float(R[j][c]) for j in k]) for c in (f'p_{wd}d', f'rate_only_{wd}d')), np.array([O[j][f'd{wd}'] for j in k], float))
    k = [o['in_range'] for o in O if o.get('in_range', '') != '']
    if k: print(f'date ranges: {len(k)} decided, {sum(k)} came inside the 80 % range ({100 * np.mean(k):.0f} %)')
