# single chips from the public NOIRLab archive (Dark Energy Camera).  noir.find(year, ra, dec, filter) ; noir.chip(md5, hdu) -> file with that chip only
import json,urllib.request,os,time,sys,datetime
D='F:/Clusters/nova/sn/exp/'; A='https://astroarchive.noirlab.edu/api/'; H={'Content-Type':'application/json','User-Agent':'research script'}
def find(ra,dec):
    import math; w=1.25/max(.05,math.cos(math.radians(dec)))
    b=json.dumps({"outfields":["md5sum","archive_filename","dateobs_center","ifilter","exposure"],"search":[["instrument","decam"],["proc_type","instcal"],["prod_type","image"],["ra_center",ra-w,ra+w],["dec_center",dec-1.25,dec+1.25]]}).encode()
    r=json.loads(urllib.request.urlopen(urllib.request.Request(A+'adv_search/find/?limit=5000',b,H),timeout=90).read())[1:]; return {q['archive_filename'].split('/')[-1]:q for q in r}
def chip(m,h):
    p=D+f'{m[:10]}_{h}.fits.fz'
    if not os.path.exists(p):
        b=urllib.request.urlopen(urllib.request.Request(A+f'retrieve/{m}/?hdus=0,{h}',headers=H),timeout=100).read(); open(p,'wb').write(b)
    return p
