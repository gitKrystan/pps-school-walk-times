import osmnx as ox, geopandas as gpd, pandas as pd, time
ox.settings.overpass_url='https://maps.mail.ru/osm/tools/overpass/api'
ox.settings.requests_timeout=900; ox.settings.overpass_settings='[out:json][timeout:{timeout}]{maxsize}'
bb=(-122.95,45.53,-122.80,45.72)
def get(tags):
    for a in range(4):
        try: return ox.features_from_bbox(bb,tags)
        except Exception as e: print('retry',str(e)[:150],flush=True); time.sleep(30*(a+1))
def merge(f,new,types,cols):
    old=gpd.read_file(f); new=new[new.geom_type.isin(types)]
    new=new[[c for c in cols if c in new.columns]].reset_index(drop=True)
    # drop features already present (same geometry)
    seen=set(g.wkb for g in old.geometry); new=new[[g.wkb not in seen for g in new.geometry]]
    out=pd.concat([old,new],ignore_index=True); gpd.GeoDataFrame(out,geometry='geometry',crs=old.crs).to_file(f); print(f,len(old),'+',len(new),flush=True)
merge('water.geojson',get({'natural':'water','waterway':'riverbank'}),['Polygon','MultiPolygon','LineString'],['geometry','name','highway'])
merge('parks.geojson',get({'leisure':'park'}),['Polygon','MultiPolygon','LineString'],['geometry','name','highway'])
merge('rail.geojson',get({'railway':['rail']}),['LineString'],['geometry','name','railway','usage','service','bridge','tunnel','layer'])
