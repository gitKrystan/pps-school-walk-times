"""Write dli_{level}_{mode}.txt: travel times from every grid square to each DLI school.
Input: full_times.npz from analyze_city.py (seconds, inf = unreachable) and site/meta.json.
Output: base64 of gzip of uint8 rows (one row per DLI school, in the order of meta.json "dli" ids),
each value a half-minute count (255 = not reachable within the cutoff)."""
import sys, json, gzip, base64, numpy as np
full, site = sys.argv[1], sys.argv[2]
DLI = {'elem': ['ainsworth','beach','chavez','jamesjohn','sitton','atkinson','lent','rigler','scott','king','woodstock','clark','richmond','kelly','rosecitypark','vestal'],
       'middle': ['westsylvan','ockley','chavez','george','kellogg','beaumont','roseway','tubman','harrison','mttabor','brentwood']}
z = np.load(full)
meta = json.load(open(f'{site}/meta.json'))
for lv, ids in DLI.items():
    order = [s['id'] for s in meta['levels'][lv]['schools']]
    assert z[f'{lv}_walk'].shape[0] == len(order)
    for mode in ('walk', 'bike'):
        T = z[f'{lv}_{mode}'][[order.index(i) for i in ids]]
        half = np.where(np.isfinite(T), np.minimum(np.round(T / 30), 254), 255).astype(np.uint8)
        raw = gzip.compress(half.tobytes(), 9, mtime=0)
        open(f'{site}/dli_{lv}_{mode}.txt', 'w').write(base64.b64encode(raw).decode())
        print(lv, mode, half.shape, 'reachable per school', (half < 255).sum(1).tolist(), len(raw))
    meta['levels'][lv]['dli'] = ids
json.dump(meta, open(f'{site}/meta.json', 'w'), ensure_ascii=False, separators=(',', ':'))
