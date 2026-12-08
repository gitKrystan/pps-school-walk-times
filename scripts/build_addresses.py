import json, re, geopandas as gpd, numpy as np
from shapely.prepared import prep
from shapely.geometry import Point
d=json.load(open('addr/raw.json'))
pps=gpd.read_file('bnd/cur.geojson').to_crs(4326).geometry.union_all().buffer(0.0005); P=prep(pps)
DIR={'north':'n','south':'s','east':'e','west':'w','northeast':'ne','northwest':'nw','southeast':'se','southwest':'sw'}
recs={}
for e in d['elements']:
    t=e['tags']; num=t.get('addr:housenumber',''); st=t.get('addr:street','')
    m=re.match(r'^(\d+)',num)
    if not m or not st: continue
    c=e.get('center',e); lat,lon=c['lat'],c['lon']
    if not P.contains(Point(lon,lat)): continue
    recs.setdefault(st,{})[int(m.group(1))]=(lat,lon)
LAT0,LON0=45.43,-122.88
lines=[]; n=0
for st in sorted(recs):
    items=sorted(recs[st].items()); pn=pl=pq=0; parts=[]
    for num,(lat,lon) in items:
        a=round((lat-LAT0)*1e5); b=round((lon-LON0)*1e5)
        parts.append(f'{num-pn},{a-pl},{b-pq}'); pn,pl,pq=num,a,b; n+=1
    lines.append(st+'|'+';'.join(parts))
open('addr/addresses.txt','w').write('\n'.join(lines))
print(len(recs),'streets',n,'addresses')
