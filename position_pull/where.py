# Could this ZTF alert sit in the galaxy core after all?
#   python where.py RCID EXTRA_MAG CORE_MAG EAST NORTH
# RCID      quarter of the camera, 0-63 (field "rcid" of the alert; or the two digits before the last two of "pid")
# EXTRA_MAG brightness of the new light (magpsf), CORE_MAG brightness of the core (magnr)
# EAST NORTH  how far the alert sits from the core, in arcseconds (east and north positive)
import csv, os, sys
q, extra, core, e, n = int(sys.argv[1]), *map(float, sys.argv[2:6])
ratio = 10 ** (0.4 * (extra - core))
rows = [r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pull_table.csv'))) if int(r['rcid']) == q]
r = next((r for r in rows if float(r['core_over_extra_from']) <= ratio < float(r['core_over_extra_to'])), None)
print(f'The core is {ratio:.1f} times brighter than the new light.')
if r is None: sys.exit('No measurement for this quarter and this ratio.')
f = lambda k: float(r[k])
print(f"On quarter {q} a light that really sits in the core is usually placed {f('east_middle'):+.2f} arcsec east of it (90% between {f('east_5pct'):+.2f} and {f('east_95pct'):+.2f}); measured with {r['cores']} active cores.")
ok = f('east_5pct') <= e <= f('east_95pct') and f('north_5pct') <= n <= f('north_95pct')
print('So yours ' + ('CAN sit in the core.' if ok else 'is farther out than the camera explains: probably really beside the core.'))
