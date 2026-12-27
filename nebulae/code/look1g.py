import math
def gal(a,d):
    a,d=map(math.radians,(a,d)); ag,dg=math.radians(192.85948),math.radians(27.12825)
    b=math.asin(math.sin(d)*math.sin(dg)+math.cos(d)*math.cos(dg)*math.cos(a-ag)); l=math.radians(122.93192)-math.atan2(math.cos(d)*math.sin(a-ag),math.sin(d)*math.cos(dg)-math.cos(d)*math.sin(dg)*math.cos(a-ag)); return math.degrees(l)%360,math.degrees(b)
