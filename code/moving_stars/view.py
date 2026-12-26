import json,numpy as np
O=json.load(open('ghosts.json')); 
for o in O:
    f=o['filt']; b={'r':'r','R':'r','g':'g','i':'i','orange':'r','cyan':'g','G':'G','Clear':'G','w':'r','z':'i','Other':'G'}.get(f,'G'); o['star']=o.get(b) or o['G']; o['dm']=round(float(o['mag'])-o['star'],2) if o['mag'] else None; o['mv']=round(o['pm']*(o['yr']-{'MASTER':2010,'Pan-STARRS':2012,'YSE':2012}.get(o['grp'],2018.3)),1)
json.dump(O,open('ghosts2.json','w'))
for o in sorted(O,key=lambda o:-o['pm']): print(o['tns'],o['type'],o['date'],o['filt'],o['mag'],o['grp'][:10],'pm',o['pm'],'star',round(o['star'],1),'dm',o['dm'],'moved',o['mv'],'sep',o['sep'],'col',o['x'],'pc',round(1000/o['plx'],1) if o['plx'] and o['plx']>1 else None)
