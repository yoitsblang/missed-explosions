# Was it only an asteroid?   python check.py RA DEC "2018-09-10 09:04:19" [observatory code, default I41 = Palomar/ZTF]
# Asks SkyBoT (IMCCE, Paris) which known asteroids, comets and dwarf planets were within 2 arcminutes of that place at that minute (UT).
import sys, datetime as dt, urllib.parse, urllib.request
ra, de = sys.argv[1], sys.argv[2]; site = sys.argv[4] if len(sys.argv) > 4 else 'I41'
jd = (dt.datetime.fromisoformat(sys.argv[3].strip()[:19]) - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400 + 2451545
u = 'https://ssp.imcce.fr/webservices/skybot/api/conesearch.php?' + urllib.parse.urlencode({'-ep': '%.6f' % jd, '-ra': ra, '-dec': de, '-rd': '0.034', '-observer': site, '-mime': 'text', '-output': 'basic', '-filter': '0', '-objFilter': '110', '-refsys': 'EQJ2000'})
t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'asteroid check'}), timeout=120).read().decode()
if '# Flag: -1' in t: sys.exit('The server had an error, so this says nothing. Try again:\n' + t[:300])
rows = [[c.strip() for c in l.split('|')] for l in t.splitlines() if '|' in l and not l.startswith('#')]
if not rows: print('Nothing known within 2 arcminutes.' + ('' if not t.strip() else ' Answer of the server:\n' + t[:300]))
for r in sorted(rows, key=lambda r: float(r[7])):
    print(f'{float(r[7]):7.1f} arcsec   {('' if r[0] in ('', '-') else '(' + r[0] + ') ') + r[1]:32s} {r[4]:18s} expected magnitude {r[5]}', '  <-- this is it' if float(r[7]) < 2.5 else '')
