# whole eRASS:3 (DR2) main list (few columns) from the VizieR mirror in strips of RA -> ero/ra_XXX.tsv
import urllib.request,urllib.parse,os,time,sys
C='RA_ICRS,DE_ICRS,posErr,ExtLike,DetLike0,MLcts1,MLExp1,MLFlux1,MLctsP1,MLctsP2,MLctsP3,MLctsP4,UIdDR1,IAUName'
for k in range(0,360,2):
    f=f'ero3/ra_{k:03d}.tsv'
    if os.path.exists(f): continue
    u='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode([('-source','J/A+A/712/A171/erass3-m'),('RA_ICRS',f'{k}..{k+2}'),('-out.max','unlimited'),('-out',C)])
    for t in range(4):
        try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=300).read().decode(); assert '#END#' in s or 'RA_ICRS' in s; break
        except Exception as e: s=None; print(k,repr(e)[:70],flush=True); time.sleep(10)
    if s is None: continue
    L=[l for l in s.split('\n') if l and not l.startswith('#')]; open(f,'w').write('\n'.join(L[:1]+L[3:])); print(k,len(L)-3,flush=True)
print('END')
