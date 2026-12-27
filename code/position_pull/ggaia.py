import sys,json; sys.path.insert(0,'../../unrep/tde'); import urllib.request,uuid
def up(L,cat='gaia_dr3_source',rad=2.5,t=600,cols='source_id,ra,dec,pm,parallax,phot_g_mean_mag'):
    T='|%-14s|%-13s|%-13s|\n|%-14s|%-13s|%-13s|\n'%('name','ra','dec','char','double','double')+''.join(' %-14s %-13.7f %-13.7f \n'%x for x in L); b=uuid.uuid4().hex; F=dict(catalog=cat,spatial='Upload',uradius=str(rad),uradunits='arcsec',outfmt='1',selcols=cols)
    body=b''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k,v in F.items())+f'--{b}\r\nContent-Disposition: form-data; name="filename"; filename="t.tbl"\r\nContent-Type: text/plain\r\n\r\n{T}\r\n--{b}--\r\n'.encode()
    return urllib.request.urlopen(urllib.request.Request('https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query',data=body,headers={'User-Agent':'research script','Content-Type':'multipart/form-data; boundary='+b}),timeout=t).read().decode('utf8','replace')
if __name__=='__main__':
    L=json.load(open('qso_list.json')); s=up([(o,v[0],v[1]) for o,v in list(L.items())[:20]],t=100); print('\n'.join(x[:200] for x in s.split('\n') if x and x[0] not in '\\')[:2500] or s[:500])
