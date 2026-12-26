# every galaxy of the soft X-ray list against the target logs of Swift, XMM, Chandra and NICER at HEASARC (one TAP upload-free query each, controls included)
import urllib.request,urllib.parse,csv,json,time,sys
U='https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync'
def q(s,t=90):
    d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='text',QUERY=s)).encode()
    for k in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(U,d,{'User-Agent':'research script'}),timeout=t).read().decode('utf8','replace')
            if 'ERROR' in b[:3000].upper() and 'QUERY_STATUS' in b.upper(): raise RuntimeError(b[:300])
            return b
        except Exception as e: err=e; time.sleep(5*(k+1))
    return 'ERR %r'%err
if __name__=='__main__':
    print(q("SELECT name,obsid,ra,dec,start_time,xrt_exposure,uvot_exposure FROM swiftmastr WHERE obsid='00014137001'"))
    print(q("SELECT name,obsid,ra,dec,start_time,xrt_exposure FROM swiftmastr WHERE name LIKE 'eRASS%'")[:200000].count('\n'))
