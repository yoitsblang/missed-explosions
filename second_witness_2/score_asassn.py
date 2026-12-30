#!/usr/bin/env python3
"""Checks forecast.csv against ASAS-SN Sky Patrol V3 (public, no key). Written and fixed on 27 December 2026, before the first eclipse of the forecast.

usage:  python score_asassn.py [forecast.csv] [out.csv]

For every eclipse whose window closed more than two days ago:
 - measurements within a quarter of the eclipse length from the calculated middle are used (detected, error 0.15 mag or less, none of the warning bits 0x617)
 - normal light = median of the same camera and filter over the 400 days before and after, without the eclipse itself (at least 20 points)
 - all these measurements together (weighted mean, each error at least 0.02 mag):
     dark     fainter by at least half of depth_asassn_mag and by at least 4 times the error of the mean
     normal   fainter by less than a quarter of the depth, and the error of the mean is under an eighth of the depth
     unclear  everything between;  none = no measurement
 - control: the same at eight wrong times, 2 to 9 eclipse lengths away
The forecast is called GOOD if at least 80 % of (dark + normal) are dark, BAD if under 50 %, counted for the grades A, B and C separately.
Times in the forecast are UTC at the Earth, ASAS-SN gives BJD: up to 10 minutes apart, not corrected, small against every eclipse here.
"""
import csv, io, json, statistics as st, sys, time, urllib.error, urllib.request
BASE = 'https://asassn-v3.ifa.hawaii.edu/v3/'; last = [0.]

def get(path):
    for k in range(8):
        time.sleep(max(0, 2.2 - (time.time() - last[0]))); last[0] = time.time()
        try: return urllib.request.urlopen(urllib.request.Request(BASE + path, headers={'User-Agent': 'eclipse forecast scoring'}), timeout=120).read().decode('utf8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504): raise
            wait = float(e.headers.get('Retry-After') or 5 * (k + 1))
            if wait > 600: raise SystemExit(f'the daily allowance of Sky Patrol is used up, try again in {wait / 3600:.1f} hours')
            time.sleep(min(180, wait))
        except OSError: time.sleep(5 * (k + 1))
    raise RuntimeError('no answer: ' + path)

def curve(gaia):
    m = json.loads(get(f'stars/gaia/dr4/{gaia}')).get('matches') or []
    if not m: return []
    out = []
    for r in csv.DictReader(l for l in io.StringIO(get(f"stars/{m[0]['star_id']}/lc?format=csv")) if not l.startswith('#')):
        if r['detected'] != '1' or int(r['quality']) & 0x617 or not r['mag'] or not r['mag_err'] or float(r['mag_err']) > .15: continue
        out.append((float(r['bjd']) - 2400000.5, float(r['mag']), max(float(r['mag_err']), .02), r['camera'] + r['band']))
    return out

def look(C, mid, D, depth, eclipse):
    inner = [c for c in C if abs(c[0] - mid) <= D / 4]; v = []
    for t, m, e, cam in inner:
        ref = [c[1] for c in C if c[3] == cam and abs(c[0] - mid) < 400 and abs(c[0] - eclipse) > D]
        if len(ref) >= 20: v.append((m - st.median(ref), e))
    if not v: return 'none', 0, 0., 0.
    w = sum(1 / e ** 2 for _, e in v); mean = sum(d / e ** 2 for d, e in v) / w; err = w ** -.5
    if mean >= .5 * depth and mean >= 4 * err: return 'dark', len(v), mean, err
    if mean < .25 * depth and err < depth / 8: return 'normal', len(v), mean, err
    return 'unclear', len(v), mean, err

def main(fc='forecast.csv', out='result.csv'):
    # Fixed 30 December 2026, 11:43 ET, after the first eclipse whose
    # window had closed came back with no measurement and before any
    # eclipse had been scored at all. The clock rule "two days after the
    # window closes" was wrong: Sky Patrol's public light curves run
    # behind. Measured on the first seven stars of the forecast, the last
    # published point was 2.3, 9.4, 12.2, 18.7, 42.7, 60.7 and 81.9 days
    # old, median 18.7. So an eclipse is scored when THAT STAR's own curve
    # actually reaches past it, not when the calendar says so. Nothing
    # about what counts as dark, normal or unclear is touched.
    now = time.time() / 86400 + 40587
    F = [r for r in csv.DictReader(open(fc, encoding='utf8')) if float(r['window_end_mjd']) < now - 2]
    CUR = {}; R = []; ctrl = {}; waiting = []
    for r in F:
        g = r['gaia_dr4']; CUR.setdefault(g, None); CUR[g] = curve(g) if CUR[g] is None else CUR[g]; mid, D, d = float(r['mid_mjd_utc']), float(r['length_h']) / 24, float(r['depth_asassn_mag'])
        reach = max((c[0] for c in CUR[g]), default=0.0)
        if reach < float(r['window_end_mjd']) + 2:
            waiting.append((r['gaia_dr4'], r['mid_ut'], round(float(r['window_end_mjd']) + 2 - reach, 1)))
            continue
        k, n, m, e = look(CUR[g], mid, D, d, mid); R.append(dict(tic=r['tic'], grade=r['grade'], mid_ut=r['mid_ut'], result=k, measurements=n, fainter_by_mag=round(m, 3), error=round(e, 3), listed_mag=d))
        for s in (-9, -7, -5, -3, 2, 4, 6, 8): c = look(CUR[g], mid + s * D, D, d, mid)[0]; ctrl[c] = ctrl.get(c, 0) + 1
    if R:
        with open(out, 'w', newline='', encoding='utf8') as h: w = csv.DictWriter(h, list(R[0])); w.writeheader(); w.writerows(R)
    print(len(F), 'eclipse windows have closed;', len(R), 'of them the data reaches,',
          len(waiting), 'still waiting for Sky Patrol to publish')
    for g, mid, short in waiting:
        print('   waiting: %s  eclipse %s  the curve is %.1f days short' % (g, mid, short))
    print('wrong times:', ctrl)
    for g in 'ABC':
        a = [r['result'] for r in R if r['grade'] == g]; dk, nm = a.count('dark'), a.count('normal')
        print('grade', g, {k: a.count(k) for k in ('dark', 'normal', 'unclear', 'none')}, '->', 'too few' if dk + nm < 5 else 'GOOD' if dk >= .8 * (dk + nm) else 'BAD' if dk < .5 * (dk + nm) else 'between')

if __name__ == '__main__': main(*sys.argv[1:])
