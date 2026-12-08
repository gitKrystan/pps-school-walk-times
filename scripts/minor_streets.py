# Smaller streets for zoomed-in views: residential, unclassified, living streets, plus bike/foot paths.
# Compact format: each line is a flat list of integer deltas in 1e-5 degrees (first point absolute from lon0/lat0).
import json, osmnx as ox, networkx as nx, sys
G=ox.load_graphml('walk.graphml')
for x in ('nw','nw2'): G=nx.compose(G,ox.load_graphml(f'walk_{x}.graphml'))
E=ox.graph_to_gdfs(G,nodes=False)
KEEP={'residential':0,'unclassified':0,'living_street':0,'cycleway':1,'path':1,'footway':1,'pedestrian':1,'track':1}
LON0,LAT0=-122.95,45.42
out={'0':[],'1':[]}; seen=set()
for (u,v,k),r in E.iterrows():
    h=r.highway; h=h[0] if isinstance(h,list) else h
    if h not in KEEP or (v,u) in seen: continue
    if h=='footway' and str(r.get('footway','')) in ('sidewalk','crossing'): continue
    seen.add((u,v))
    cs=list(r.geometry.simplify(0.00004).coords)
    pts=[(round((x-LON0)*1e5),round((y-LAT0)*1e5)) for x,y in cs]
    flat=[pts[0][0],pts[0][1]]
    for (a,b),(c,d) in zip(pts,pts[1:]): flat+= [c-a,d-b]
    out[str(KEEP[h])].append(flat)
json.dump({'lon0':LON0,'lat0':LAT0,'lines':out},open(sys.argv[1],'w'),separators=(',',':'))
print({k:len(v) for k,v in out.items()})
