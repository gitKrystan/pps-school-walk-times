"""Write k8_{mode}.txt: travel times from every grid square to each K-8 school (grades 6-8 rows).
Input: full_times.npz from analyze_city.py (seconds, inf = unreachable) and site/meta.json.
Output: base64 of gzip of uint8 rows (one row per K-8, in the order of meta.json levels.middle "k8" ids),
each value a half-minute count (255 = not reachable within the cutoff). Same format as dli_times.py."""
import sys, json, gzip, base64, numpy as np
full, site = sys.argv[1], sys.argv[2]
# Schools that teach K-8 in at least one scenario (Odyssey is hidden on the map; ACCESS is a TAG program by application).
# Creston and Marysville are K-5, not K-8.
K8 = ['astor','skyline','winterhaven','mlc','cleary','laurelhurst','sunnyside','faubion','vernon','chavez','bridger']
z = np.load(full)
meta = json.load(open(f'{site}/meta.json'))
order = [s['id'] for s in meta['levels']['middle']['schools']]
assert z['middle_walk'].shape[0] == len(order)
for mode in ('walk', 'bike'):
    T = z[f'middle_{mode}'][[order.index(i) for i in K8]]
    half = np.where(np.isfinite(T), np.minimum(np.round(T / 30), 254), 255).astype(np.uint8)
    raw = gzip.compress(half.tobytes(), 9, mtime=0)
    open(f'{site}/k8_{mode}.txt', 'w').write(base64.b64encode(raw).decode())
    print(mode, half.shape, 'reachable per school', (half < 255).sum(1).tolist(), len(raw))
meta['levels']['middle']['k8'] = K8
json.dump(meta, open(f'{site}/meta.json', 'w'), ensure_ascii=False, separators=(',', ':'))
