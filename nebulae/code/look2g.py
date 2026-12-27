import math
def eq(l,b):
    l,b=math.radians(l),math.radians(b); ag,dg,ln=math.radians(192.85948),math.radians(27.12825),math.radians(122.93192)
    d=math.asin(math.sin(b)*math.sin(dg)+math.cos(b)*math.cos(dg)*math.cos(ln-l)); a=ag+math.atan2(math.cos(b)*math.sin(ln-l),math.sin(b)*math.cos(dg)-math.cos(b)*math.sin(dg)*math.cos(ln-l)); return math.degrees(a)%360,math.degrees(d)
if __name__=='__main__': print(eq(0,0),'should be 266.405 -28.936')
