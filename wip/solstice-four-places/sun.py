from skyfield import api, almanac
from skyfield.api import wgs84
import datetime as dt, json
from zoneinfo import ZoneInfo
ts=api.load.timescale(); eph=api.load('de421.bsp'); sun=eph['sun']; earth=eph['earth']
C=[('LONDON',51.5072,-0.1276,'Europe/London'),('TROMSO',69.6496,18.9560,'Europe/Oslo'),('SINGAPORE',1.3521,103.8198,'Asia/Singapore'),('SYDNEY',-33.8688,151.2093,'Australia/Sydney')]
out={}
for n,la,lo,tz in C:
  z=ZoneInfo(tz); loc=earth+wgs84.latlon(la,lo); alt=[];az=[]
  for m in range(0,24*60+1,5):
    t=ts.from_datetime(dt.datetime(2026,12,21,tzinfo=z)+dt.timedelta(minutes=m))
    a,b,_=loc.at(t).observe(sun).apparent().altaz(); alt.append(round(a.degrees,2)); az.append(round(b.degrees,1))
  out[n]={'alt':alt,'az':az}; print(n,max(alt),min(alt))
json.dump(out,open('/home/user/beyondatom-media/tools/img/solstice-sun.json','w'))
