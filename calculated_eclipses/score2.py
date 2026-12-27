#!/usr/bin/env python3
"""Second scoring program for the two eclipse forecasts (calculated_eclipses and second_witness).
Published before the first eclipse of the forecasts. The forecasts are not changed; score.py stays as it was and will be run too.
Why a second one: see CORRECTIONS.md. The first program loses short eclipses in long series of pictures, can hardly ever say MISS, and its test
pretends that pictures have no noise and that length, shape and depth are known exactly.

usage:  python score2.py forecast.csv observations.csv        python score2.py forecast.csv --selftest

observations.csv, one line per picture:
  gaia_dr4, mjd_utc (middle of the exposure, at the telescope, UTC), filter (g, r, i or other), dmag, err, source, share (may be missing)
  dmag = magnitudes fainter than the star's normal light. Normal light = median of all good pictures of the same telescope and filter that lie outside
  every window of this file. err = error of the picture, not smaller than the usual scatter of the star in that telescope and filter.
  Every picture that exists goes in, also those where nothing happens. Whoever makes the file says how.
  share = chance that a dark star would have been noticed on this picture at all; 1 for measured brightnesses. It is 0.437 for the alerts of ZTF
  (make_observations.py): there "no alert" does not prove "not dark". Once the measured brightnesses of the same nights are public they replace the alerts.

THE RULES
1. Look = pictures in one filter that follow each other within a quarter of the half-depth length of the eclipse; value = median, error = largest of
   (median error / sqrt(n)), (scatter / sqrt(n)), 0.004 mag. Pictures with a share below 1 are not put together. A look is GOOD if 3 errors are smaller than half of the listed depth. Only good looks count.
   A look is DARK if it is fainter by at least half of the listed depth.
2. What the forecast says about a look is worked out with 4,000 invented skies: the date is off by the listed error (the same for all eclipses of one star
   and kind, growing with the listed error), the real depth is the listed one times a factor (0.95 +- 0.20), the shape of the eclipse lies anywhere between a V
   and an almost flat floor, and every look has its own error. Chance of a look = share of skies in which it is seen to be dark.
3. Single eclipses.  HIT: at least one look inside the window is dark.  MISS: none is dark, although at least one would have been in 95 % of the skies.
   OPEN: everything else.
4. The verdict uses every good look nearer to a date than 4 errors + one length of the eclipse. A series of many looks at one eclipse counts like four looks.
   SUCCESS: (a) the weighted number of dark looks lies in the middle 95 % of the invented skies, and (b) the squared error is smaller than that of an
   opponent who knows only how much of its time the star spends in eclipse. FAILURE: with 20 or more eclipses looked at, (a) or (b) does not hold.
   With fewer than 20 eclipses looked at the answer is TOO EARLY.
5. Two stars of calculated_eclipses are short eclipsing pairs besides (3.2 and 7.6 days) and can be dark in a window by that alone. The verdict is given
   with all stars; a second line gives it without these two.
"""
import collections, csv, sys
import numpy as np
N = 4000
INNER = {'2054766303501360896', '4163496148049014144'}

def trapezoid(x, length, flat):
    """part of the full loss at distance x from the middle; flat = share of the length at the bottom"""
    x = np.abs(x); a, b = length * flat / 2, length / 2
    return np.clip((b - x) / np.maximum(b - a, 1e-6), 0, 1)

def looks(P, gap):
    """P: [(t, dmag, err)] of one filter -> [(t, value, error)]"""
    P = sorted(P); G = []
    for p in P:
        if G and p[0] - G[-1][0][0] <= gap: G[-1].append(p)
        else: G.append([p])
    out = []
    for g in G:
        t, d, e = np.array(g).T; n = len(g); s = 1.4826 * np.median(np.abs(d - np.median(d))) if n > 3 else 0
        out.append((t.mean(), float(np.median(d)), max(np.median(e) / n ** .5, s / n ** .5, .004)))
    return out

def read(f): return [{k: v for k, v in r.items()} for r in csv.DictReader(open(f, encoding='utf8'))]

def judge(F, O, seed=1, verbose=True):
    rng = np.random.default_rng(seed); S = {}; count = collections.Counter(); Q = []; seen = 0; common = np.clip(rng.normal(.95, .10, N), .5, 1.4)
    for e in F:
        key = (e['gaia_dr4'], e['eclipse'])
        if e['gaia_dr4'] not in O: count['OPEN'] += 1; continue
        if key not in S:            # one set of invented skies for this star: date, depth factor, shape
            S[key] = (rng.standard_normal(N), common * np.clip(rng.normal(1, .175, N), .4, 1.6), rng.uniform(0, .85, N))
        z, k, q = S[key]; mid, err, half, full = (float(e[c]) for c in ('mid_mjd_utc', 'err_d', 'half_depth_length_d', 'length_h')); full /= 24; err = max(err, .002); a, b = float(e['window_start_mjd']), float(e['window_end_mjd']); L = []
        for f in sorted({p[1] for p in O[e['gaia_dr4']]}):
            dep = float(e.get(f'depth_{f}_mag') or e['depth_r_mag']) if f in ('g', 'r', 'i') else float(e['depth_r_mag'])
            near = [p for p in O[e['gaia_dr4']] if p[1] == f and abs(p[0] - mid) < 4 * err + full]
            for t, v, s, c in [(*x, 1.) for x in looks([(p[0], p[2], p[3]) for p in near if p[4] >= 1], half / 4)] + [(p[0], p[2], p[3], p[4]) for p in near if p[4] < 1]:
                if 3 * s < .5 * dep:
                    # length at half depth is what was measured; so a flatter eclipse is shorter in total
                    sky = k * dep * trapezoid(t - mid - z * err, 2 * half / (1 + q), q) + rng.standard_normal(N) * s >= .5 * dep
                    if c < 1: sky &= rng.random(N) < c
                    L.append((t, f, v, v >= .5 * dep, sky, c))
        if not L: count['OPEN'] += 1; continue
        seen += 1; W = [x for x in L if a <= x[0] <= b]; ch = float(np.any([x[4] for x in W], axis=0).mean()) if W else 0.
        v = 'HIT' if any(x[3] for x in W) else 'MISS' if ch >= .95 else 'OPEN'; count[v] += 1; w = min(1, 4 / len(L)); r = float(e['random_date_chance'])
        if verbose is True and W: print(e['gaia_dr4'], e['mid_ut'], v, f'chance of a dark look {ch:.2f};', len(W), 'looks in the window, dark:', sum(x[3] for x in W))
        Q += [(w, float(x[4].mean()), r * x[5], x[3], x[4]) for x in L]
    if not Q: return dict(count), None, None
    w, p, r, y = (np.array([q[j] for q in Q], float) for j in range(4)); sky = np.zeros(N)
    for q in Q: sky += q[0] * q[4]
    lo, hi = np.percentile(sky, [2.5, 97.5]); n = (w * y).sum(); B = [(w * (x - y) ** 2).sum() / w.sum() for x in (p, r)]; a, b = lo - 1e-9 <= n <= hi + 1e-9, B[0] < B[1]
    ans = 'TOO EARLY' if seen < 20 else 'SUCCESS' if a and b else 'FAILURE'
    if verbose: print(dict(count)); print(f'{seen} eclipses looked at, {len(Q)} good looks: dark {n:.1f}, expected {sky.mean():.1f} (95 % range {lo:.1f} to {hi:.1f}); squared error {B[0]:.4f}, opponent {B[1]:.4f}: {ans}')
    return dict(count), ans, (n, sky.mean(), lo, hi, *B, seen)

def observations(f):
    O = collections.defaultdict(list)
    for r in read(f): O[r['gaia_dr4']].append((float(r['mjd_utc']), r['filter'], float(r['dmag']), float(r['err']), float(r.get('share') or 1)))
    return O

def invent(F, rng, truth='good', every=2.5, series=.0, noise=.015):
    """an invented set of pictures: a survey that comes every few nights in two filters, sometimes a long series by an amateur"""
    O = collections.defaultdict(list); star = {}
    a, b = min(float(e['window_start_mjd']) for e in F) - 3, max(float(e['window_end_mjd']) for e in F) + 3; by = collections.defaultdict(list)
    for e in F: by[e['gaia_dr4']].append(e)
    for g, E in by.items():
        k = {e['eclipse']: (rng.normal(), rng.normal(.95, .2) if truth != 'shallow' else .7, rng.uniform(0, .85) if truth != 'V' else 0.) for e in E}; shift = rng.uniform(.15, .85) * float(E[0]['period_d']) if truth == 'wrong nights' else 0
        season = rng.uniform(0, 365); t = []; x = a
        while x < b:
            x += rng.exponential(every)
            if (x - season) % 365 < 230: h = np.floor(x) + rng.uniform(.1, .5); t += [(h, 'g')] * (rng.random() < .6) + [(h + rng.uniform(.01, .1), 'r')] * (rng.random() < .6)
        for e in E:
            if rng.random() < series: m = float(e['mid_mjd_utc']) + rng.normal(0, .05); t += [(m + d, 'gr'[j % 2]) for j, d in enumerate(np.arange(-.125, .125, 5 / 1440))]
        for tt, f in t:
            d = 0.
            for e in E:
                z, kk, q = k[e['eclipse']]; h = float(e['half_depth_length_d']); m = float(e['mid_mjd_utc']) + z * float(e['err_d']) * (4 if truth == 'errors 4 times larger' else 1) + shift
                if abs(tt - m) < 3 * h + 1 and truth != 'no eclipses': d += kk * float(e[f'depth_{f}_mag']) * trapezoid(tt - m, 2 * h / (1 + q), q)
            s = noise * rng.uniform(.7, 1.6); O[g].append((tt, f, float(d + rng.normal(0, s)), s, 1.))
    return O

if __name__ == '__main__':
    F = read(sys.argv[1])
    if sys.argv[2] == '--selftest':
        for truth, series in (('good', 0), ('good', .15), ('V', .1), ('shallow', .1), ('wrong nights', .1), ('no eclipses', .1), ('errors 4 times larger', .1)):
            c = collections.Counter(); T = collections.Counter(); n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
            for j in range(n):
                v, ans, x = judge(F, invent(F, np.random.default_rng(100 + j), truth, series=series), seed=j, verbose=False); c[ans] += 1; T.update(v)
            print(f'{truth:22s} long series at {series:.0%} of the eclipses: {dict(c)} | single eclipses per sky:', {k: round(v / n, 1) for k, v in T.items()}, flush=True)
    else:
        O = observations(sys.argv[2]); judge(F, O)
        if any(e['gaia_dr4'] in INNER for e in F): print('\nwithout the two short eclipsing pairs:'); judge([e for e in F if e['gaia_dr4'] not in INNER], O, verbose=2)
