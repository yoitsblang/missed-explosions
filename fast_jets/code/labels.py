def lab(i,rr,txt,x,y,ha='center'):
    a,b,n=A[i]; ax.annotate(txt,(rr*math.cos(a),rr*math.sin(a)),(x,y),color='#fff',fontsize=15.5,ha=ha,va='center',zorder=14,bbox=dict(fc=BG,ec='#59627a',pad=6,lw=.8),arrowprops=dict(arrowstyle='-',color='#c3c9d6',lw=1))
lab('2121+053',35.1,'OX 036\n35 becomes 15',34,28.5); lab('1717+178',15.7,'PKS 1717+177\n4 becomes 16 (probable)',19.5,36)
lab('1920-211',9.5,'OV-235\n12 becomes 10',2,36.5); lab('1716+686',18.2,'S4 1716+68\n18 becomes 9',34.5,-25)
ax.text(-45,44.6,'How fast are the fastest jets?',color='#fff',fontsize=27,va='top',ha='left',weight='bold')
ax.text(-45,40.9,'Each ray is the jet of one black hole. Its length\nis how fast the jet seems to move. Nothing really\nbeats light: these jets race almost straight at us.',color='#c3c9d6',fontsize=15,va='top',ha='left',linespacing=1.45)
for k,(c,t) in enumerate((('#257de0','a public spectrum confirms the distance'),('#69728a','no usable public spectrum'),('#f47230','listed distance is wrong, true speed shown'),('#00b894','listed distance is wrong, new one probable'))):
    y=-36.5-2.3*k; ax.plot([-45,-42],[y,y],c=c,lw=3.4); ax.scatter([-42],[y],s=55,c=c); ax.text(-40.8,y,t,color='#e4e7ee',fontsize=14.5,va='center')
y=-45.7; ax.scatter([-42],[y],s=85,fc=BG,ec='#fff',lw=1.6); ax.text(-40.8,y,'speed with the listed distance',color='#e4e7ee',fontsize=14.5,va='center')
ax.text(45.5,-45.7,'359 jets, MOJAVE radio survey. Direction: longitude in the Milky Way.',color='#8a93a6',fontsize=11.5,ha='right',va='center')
