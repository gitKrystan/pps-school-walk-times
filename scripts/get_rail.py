import osmnx as ox
ox.settings.overpass_url='https://maps.mail.ru/osm/tools/overpass/api'
ox.settings.requests_timeout=900; ox.settings.overpass_settings='[out:json][timeout:{timeout}]{maxsize}'
bb=(-122.88,45.43,-122.53,45.64)
g=ox.features_from_bbox(bb,{'railway':['rail']})
g=g[g.geom_type=='LineString']
cols=[c for c in ['geometry','name','railway','usage','service','bridge','tunnel','layer'] if c in g.columns]
g=g[cols]; g.to_file('rail.geojson'); print(len(g)); print(g.drop(columns='geometry').fillna('-').value_counts(subset=[c for c in ['service','bridge','tunnel'] if c in g.columns]).head(20))
