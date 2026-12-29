import urllib.request,urllib.parse,sys
def q(s,t=300):
    u='https://skyserver.sdss.org/dr20/SkyServerWS/SearchTools/SqlSearch?'+urllib.parse.urlencode({'cmd':s,'format':'csv'}); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=t).read().decode('utf8','replace')
if __name__=='__main__': print(q(sys.argv[1])[:int(sys.argv[2]) if len(sys.argv)>2 else 3000])
