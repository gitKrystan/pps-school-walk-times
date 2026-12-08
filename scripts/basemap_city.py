import json, osmnx as ox, geopandas as gpd
def rnd(c): return [[round(x,5),round(y,5)] for x,y in c]
import networkx as nx
G=ox.load_graphml('bike.graphml')
for x in ('nw','nw2'): G=nx.compose(G,ox.load_graphml(f'bike_{x}.graphml'))
E=ox.graph_to_gdfs(G,nodes=False)
cls={'primary':3,'trunk':3,'secondary':2,'tertiary':1}
roads=[]; seen=set()
for (u,v,k),r in E.iterrows():
    h=r.highway; h=h[0] if isinstance(h,list) else h
    if h not in cls or (v,u) in seen: continue
    seen.add((u,v)); nm=r.get('name'); nm=nm[0] if isinstance(nm,list) else nm
    roads.append([cls[h], nm if isinstance(nm,str) else '', rnd(r.geometry.simplify(0.00008).coords)])
M=gpd.read_file('motorway.geojson')
for geom in M.geometry:
    if geom.geom_type=='LineString': roads.append([4,'',rnd(geom.simplify(0.00012).coords)])
def polys(f,tol,minarea,named=False):
    g=gpd.read_file(f); g=g[g.geom_type.isin(['Polygon','MultiPolygon'])]; out=[]
    for _,r in g.iterrows():
        gs=r.geometry.geoms if r.geometry.geom_type=='MultiPolygon' else [r.geometry]
        for p in gs:
            if p.area<minarea: continue
            c=rnd(p.simplify(tol).exterior.coords)
            out.append([r['name'] if isinstance(r.get('name'),str) else '',c] if named else c)
    return out
json.dump({'roads':roads,'water':polys('water.geojson',0.00006,2e-7),'parks':polys('parks.geojson',0.00006,3e-6,True)},open('out/basemap.json','w'),separators=(',',':'))
print(len(roads))
