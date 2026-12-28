import urllib.request,re,html,json
t=urllib.request.urlopen(urllib.request.Request('https://arxiv.org/html/2502.18781v1',headers={'User-Agent':'research script'}),timeout=60).read().decode(); open('jw/paper.html','w',encoding='utf8').write(t)
O=[]
for tb in re.findall(r'<table.*?</table>',t,re.S):
    c=[re.sub(r'\s+','',html.unescape(re.sub(r'<annotation.*?</annotation>|<[^>]+>','',x,flags=re.S))).replace('−','-') for x in re.findall(r'<td[^>]*>(.*?)</td>',tb,re.S)]
    for i in range(len(c)-2):
        if re.fullmatch(r'\d{1,3}',c[i]) and re.fullmatch(r'\d+\.\d{4,}',c[i+1]) and re.fullmatch(r'-\d+\.\d{4,}',c[i+2]): O.append((int(c[i]),float(c[i+1]),float(c[i+2])))
O=sorted(set(O)); print(len(O),O[:2],O[-2:],'missing',set(range(1,264))-{o[0] for o in O})
json.dump(O,open('jw/his263.json','w'))
i=t.find('expected'); 
for w in('Ganalyzer','inspect','manual','mirror','redshift of','galactic pole','F444W'): 
    for m in list(re.finditer(w,t))[:2]: print(w,'::',len(t[m.start()-1:m.start()+1]))
