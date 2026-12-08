import osmnx as ox, geopandas as gpd, json, sys
ox.settings.overpass_url='https://maps.mail.ru/osm/tools/overpass/api'
ox.settings.requests_timeout=900; ox.settings.overpass_settings='[out:json][timeout:{timeout}]{maxsize}'
ox.settings.useful_tags_way += ['crossing','cycleway','cycleway:left','cycleway:right','cycleway:both','bicycle','bridge']
ox.settings.useful_tags_node += ['highway','crossing']
bb=(-122.84,45.43,-122.53,45.625)
for nt in ['walk','bike']:
    for attempt in range(4):
        try:
            G=ox.graph_from_bbox(bb, network_type=nt, simplify=True); break
        except Exception as e:
            print('retry',nt,attempt,str(e)[:200],flush=True)
            import time; time.sleep(30*(attempt+1))
    ox.save_graphml(G, f'city/{nt}.graphml'); print(nt,len(G),G.number_of_edges(),flush=True)
def feat(tags,name):
    for attempt in range(4):
        try:
            g=ox.features_from_bbox(bb,tags); g=g[g.geom_type.isin(['Polygon','MultiPolygon','LineString'])]
            cols=[c for c in ['geometry','name','highway'] if c in g.columns]; g[cols].to_file(f'city/{name}.geojson'); print(name,len(g),flush=True); return
        except Exception as e:
            print('retry',name,str(e)[:200],flush=True); import time; time.sleep(30)
feat({'natural':'water','waterway':'riverbank'},'water')
feat({'leisure':'park'},'parks')
feat({'highway':['motorway']},'motorway')
feat({'amenity':'school'},'schools')
