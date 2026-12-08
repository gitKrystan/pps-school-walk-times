"""ArcGIS-friendly exports: dissolved closest-school areas and minute bands (default schools on)."""
import json, sys, numpy as np, geopandas as gpd
sys.path.insert(0, '.'); from schools import NOT_68
from shapely.geometry import box
OUT = sys.argv[1]
meta = json.load(open(f'{sys.argv[2]}/meta.json')); g = meta['grid']
full = np.load('full_times.npz')
BANDS = {"walk": [5, 10, 15, 20, 25, 30, 45, 60], "bike": [3, 6, 9, 12, 15, 20, 30, 45]}
cells = [box(g['lon0']+q*g['dlon'], g['lat0']+r*g['dlat'], g['lon0']+(q+1)*g['dlon'], g['lat0']+(r+1)*g['dlat'])
         for r in range(g['nr']) for q in range(g['nc'])]
for lv, L in meta['levels'].items():
    S = L['schools']; on = np.array([s['on'] for s in S], bool)
    for mode in ('walk', 'bike'):
        T = full[f'{lv}_{mode}'][on] / 60.0
        k = np.argmin(T, axis=0); m = T[k, np.arange(T.shape[1])]
        ok = np.isfinite(m) & (m <= BANDS[mode][-1])
        names = np.array([s['name'] for s in S])[on]
        gdf = gpd.GeoDataFrame({'school': names[k[ok]], 'minutes': m[ok]}, geometry=[cells[i] for i in np.where(ok)[0]], crs=4326)
        reg = gdf.dissolve(by='school', aggfunc={'minutes': 'max'}).reset_index().rename(columns={'minutes': 'max_minutes'})
        reg['geometry'] = reg.geometry.simplify(0.00005)
        reg.to_file(f'{OUT}/{lv}_{mode}_closest_school.geojson', driver='GeoJSON')
        edges = [0] + BANDS[mode]
        gdf['band'] = np.digitize(gdf.minutes, BANDS[mode], right=True)
        gdf['band_label'] = [f"{edges[b]}-{edges[b+1]} min" for b in gdf.band]
        bands = gdf.dissolve(by='band_label', aggfunc={'band': 'first'}).reset_index()
        bands['geometry'] = bands.geometry.simplify(0.00005)
        bands.sort_values('band').to_file(f'{OUT}/{lv}_{mode}_minute_bands.geojson', driver='GeoJSON')
        print(lv, mode, len(reg), 'areas', len(bands), 'bands', flush=True)
    pts = gpd.GeoDataFrame([{k: s[k] for k in ('id', 'name', 'cat', 'on', 'note')} for s in S if not (lv == 'middle' and s['id'] in NOT_68)],
                           geometry=gpd.points_from_xy([s['lon'] for s in S if not (lv == 'middle' and s['id'] in NOT_68)], [s['lat'] for s in S if not (lv == 'middle' and s['id'] in NOT_68)]), crs=4326)
    pts.rename(columns={'cat': 'category', 'on': 'default_on'}).to_file(f'{OUT}/{lv}_schools.geojson', driver='GeoJSON')
