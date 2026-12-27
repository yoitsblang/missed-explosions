# small synchronous Gaia query: gq.py "ADQL" [out.csv]
import sys,urllib.request,urllib.parse,time
def q(s,t=110):
    d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s)).encode()
    try: return urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/tap-server/tap/sync',data=d,headers={'User-Agent':'research script'}),timeout=t).read().decode()
    except urllib.error.HTTPError as e:
        import re; return 'ERR '+' '.join(re.sub(r'(?s)<style.*?<.style>|<[^>]+>',' ',e.read().decode()).split())[-400:]
if __name__=='__main__':
    r=q(sys.argv[1]); print(r[:3000]) if len(sys.argv)<3 else open(sys.argv[2],'w').write(r)
