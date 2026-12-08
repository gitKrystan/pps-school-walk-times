"""Write people.txt: which grid squares overlap a 2020 Census block with residents or housing units.
Input: Census 2020 block GeoJSON pages from TIGERweb (tigerWMS_Census2020 layer 10, fields GEOID, POP100, HU100), and site/meta.json for the grid.
A block counts as lived-in if it has at least 0.2 housing units per hectare (about one home per 12 acres) or at least 10 residents
per hectare (dorms and other group housing). This drops parks, the airport and industrial land even when their block has a
few homes or people counted there. A square counts as lived-in if at least 4 of 16 sample points (a 4x4 grid, about a quarter
of the square) fall in lived-in blocks.
Output: base64 of a bit array, one bit per square in row-major order (row 0 = south), 1 = lived-in."""
import sys, json, glob, base64, numpy as np, geopandas as gpd, pandas as pd
blocks_glob, site = sys.argv[1], sys.argv[2]
g = json.load(open(f'{site}/meta.json'))['grid']
B = pd.concat([gpd.read_file(f) for f in sorted(glob.glob(blocks_glob))], ignore_index=True)
B = B.drop_duplicates('GEOID')
ha = B.to_crs(32610).area / 1e4
live = B[(B.HU100 / ha >= 0.2) | (B.POP100 / ha >= 10)][['geometry']]
k = 4
r, q, a, b = np.meshgrid(np.arange(g['nr']), np.arange(g['nc']), np.arange(k), np.arange(k), indexing='ij')
lat = g['lat0'] + (r + (a + .5) / k) * g['dlat']; lon = g['lon0'] + (q + (b + .5) / k) * g['dlon']
cell = (r * g['nc'] + q).ravel()
P = gpd.GeoDataFrame({'cell': cell}, geometry=gpd.points_from_xy(lon.ravel(), lat.ravel()), crs='EPSG:4326')
hit = gpd.sjoin(P, live.set_crs('EPSG:4326', allow_override=True), predicate='within', how='inner')
N = g['nr'] * g['nc']; cnt = np.bincount(hit.cell.values, minlength=N)
for t in (1, 2, 4, 8): print('threshold', t, 'lived-in', int((cnt >= t).sum()))
m = cnt >= 4
open(f'{site}/people.txt', 'w').write(base64.b64encode(np.packbits(m, bitorder='little').tobytes()).decode())
print('blocks', len(B), 'lived-in blocks', len(live), 'squares lived-in', int(m.sum()), 'of', N)
