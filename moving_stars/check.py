#!/usr/bin/env python3
"""Is my new light just a fast star that moved?

usage:  python check.py RA DEC YYYY-MM-DD      (degrees, J2000; date of the measurement)
e.g.    python check.py 164.0938 6.9961 2024-10-10

Looks through fast_stars.csv (all Gaia DR3 stars that move faster than 0.5 arcsec a year),
winds each star to the day you give, and prints those within 5 arcsec.
Needs nothing but Python. Data: ESA/Gaia/DPAC.
"""
import csv, datetime, math, os, sys

def near(ra, dec, day, radius=5.0, path=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fast_stars.csv')):
    d = datetime.date.fromisoformat(day)
    years = d.year + (d.timetuple().tm_yday - 1) / 365.25 - 2016.0      # Gaia DR3 places are for 2016.0
    out = []
    for r in csv.DictReader(open(path, encoding='utf8')):
        sd = float(r['dec_2016'])
        if abs(sd - dec) > 0.2: continue
        c = math.cos(math.radians(sd))
        x = ((float(r['ra_2016']) - ra + 540) % 360 - 180) * c * 3600 + float(r['pmra_mas_yr']) / 1000 * years
        y = (sd - dec) * 3600 + float(r['pmdec_mas_yr']) / 1000 * years
        s = math.hypot(x, y)
        if s <= radius: out.append((s, r))
    return sorted(out, key=lambda t: t[0])

if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    hits = near(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
    if not hits: print('no fast star there on that day')
    for s, r in hits:
        pm = math.hypot(float(r['pmra_mas_yr']), float(r['pmdec_mas_yr'])) / 1000
        print(f"{s:.1f} arcsec away: Gaia DR3 {r['gaia_dr3']}  G = {r['G'] or '?'}  moves {pm:.2f} arcsec a year")
