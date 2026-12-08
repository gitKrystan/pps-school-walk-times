import json,sys
from shapely.geometry import shape,Point
g=json.load(open('bnd/rs.geojson'))
polys=[]
for f in g['features']:
  p=f['properties']
  if p['FutureType']!='High School':continue
  if p['scenario']=='Jefferson Rising' or (p['scenario'].startswith('No Change') and p['School'] in('Lincoln','Wells-Barnett','Franklin','Cleveland')):
    polys.append((p['School'],shape(f['geometry'])))
R={'Cleveland':'cf','Franklin':'cf','Jefferson':'jr','Roosevelt':'jr','Grant':'gm','McDaniel':'gm','Lincoln':'wl','Wells-Barnett':'wl'}
m=json.load(open(sys.argv[1]))
out={}
for lv in m['levels']:
  for s in m['levels'][lv]['schools']:
    pt=Point(s['lon'],s['lat']);hit=[n for n,pg in polys if pg.contains(pt)]
    if not hit: hit=[min(polys,key=lambda x:x[1].distance(pt))[0]+'*']
    print(lv,s['id'],hit)
    out[s['id']]=R[hit[0].rstrip('*')]
json.dump(out,open('regions.json','w'),indent=0)
