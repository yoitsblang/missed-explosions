import sys,json,re,time; sys.path[:0]=['F:/Clusters']; import tap
P='F:/Clusters/nova/sn/'; N=json.load(open(P+'names.json')); L=list(N)+['4779395527741126272','1019051600243651712','3936459851747679744']
def q(s):
    for k in range(4):
        o=tap.q(s)
        if not o.startswith('ERR'): return o
        t=re.sub(r'<[^>]+>|\s+',' ',o); print('try',k,t[t.find('h2 {')+200:][-300:],flush=True); time.sleep(8)
    return ''
import urllib.request,urllib.parse,urllib.error
def raw(s):
    d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s)).encode()
    try: return urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/tap-server/tap/sync',data=d,headers={'User-Agent':'research script'}),timeout=100).read().decode()
    except urllib.error.HTTPError as e: b=e.read().decode('utf8','replace'); return 'ERR '+re.sub(r'\s+',' ',re.sub(r'<style.*?</style>|<[^>]+>','',b,flags=re.S))[:500]
if __name__=='__main__':
    for s in ("SELECT TOP 1 * FROM gaiadr4.qso_candidates","SELECT source_id,in_crf4,in_qso_candidates FROM gaiadr4.gaia_source WHERE source_id=4779395527741126272","SELECT TOP 2 * FROM gaiadr4.gaia_crf4_external_names"): print(raw(s)[:1500]); time.sleep(2)
