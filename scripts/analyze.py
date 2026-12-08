"""Network weighting shared by analyze_city.py: walk/bike speeds and crossing delays for busy streets."""
import json, base64, math, sys
import numpy as np, networkx as nx, osmnx as ox, geopandas as gpd
from sklearn.neighbors import BallTree
from shapely.geometry import Point
from shapely.prepared import prep
from shapely.ops import unary_union

ROAD_RANK = {"residential":1,"unclassified":1,"living_street":1,"service":0,
             "tertiary":2,"tertiary_link":2,"secondary":3,"secondary_link":3,
             "primary":4,"primary_link":4,"trunk":4,"trunk_link":4}
# crossing delay seconds by [rank][type]; type: 0 signal, 1 marked, 2 unmarked
PEN = {"walk": {4:(45,50,90),3:(35,35,60),2:(20,15,25)},
       "bike": {4:(40,45,75),3:(30,30,50),2:(15,10,15)}}
WALK_KMH, BIKE_KMH = 2.4 * 1.609344, 8 * 1.609344  # walk: MUTCD crosswalk timing (3.5 ft/s); bike: AASHTO signal-timing speed for slower riders
KID_NOLANE = False  # bike: students walk their bikes on busy streets with no bike lane

def first(v):
    return v[0] if isinstance(v, list) else v

def hw_rank(d):
    h = d.get("highway"); hs = h if isinstance(h, list) else [h]
    return max(ROAD_RANK.get(x, -1) for x in hs)

def ctype(val):
    v = str(val or "")
    if "traffic_signals" in v: return 0
    if "marked" in v.replace("unmarked","") or "uncontrolled" in v or "zebra" in v: return 1
    return 2

def m_xy(lat, lon):
    return np.c_[np.radians(lat), np.radians(lon)]

def build(mode):
    G = ox.load_graphml(f"{mode}.graphml")
    # node rank = max rank of incident car roads
    rank = {n: 0 for n in G}
    for u, v, d in G.edges(data=True):
        r = hw_rank(d)
        if r > 0:
            rank[u] = max(rank[u], r); rank[v] = max(rank[v], r)
    # control points: signals and marked crossings (nodes + crossing-edge midpoints)
    pts, typ = [], []
    for n, d in G.nodes(data=True):
        t = 0 if str(d.get("highway")) == "traffic_signals" else (ctype(d.get("crossing")) if d.get("crossing") else None)
        if t is not None and t < 2: pts.append((d["y"], d["x"])); typ.append(t)
    for u, v, d in G.edges(data=True):
        if d.get("crossing"):
            t = ctype(first(d["crossing"]) if not isinstance(d["crossing"], list) else ";".join(d["crossing"]))
            if t < 2:
                pts.append(((G.nodes[u]["y"]+G.nodes[v]["y"])/2, (G.nodes[u]["x"]+G.nodes[v]["x"])/2)); typ.append(t)
    pts = np.array(pts); typ = np.array(typ)
    tree = BallTree(m_xy(pts[:,0], pts[:,1]), metric="haversine")
    nodes = [n for n in G if rank[n] >= 2]
    ny = np.array([G.nodes[n]["y"] for n in nodes]); nx_ = np.array([G.nodes[n]["x"] for n in nodes])
    dist, idx = tree.query(m_xy(ny, nx_), k=3)
    ntype = {}
    for i, n in enumerate(nodes):
        near = [typ[j] for dd, j in zip(dist[i], idx[i]) if dd*6371000 < 30]
        ntype[n] = min(near) if near else 2

    spd = (WALK_KMH if mode == "walk" else BIKE_KMH) / 3.6
    pen = PEN[mode]
    for u, v, k, d in G.edges(keys=True, data=True):
        L = float(d["length"]); hs = d.get("highway"); hs = hs if isinstance(hs, list) else [hs]
        s = spd
        if mode == "walk" and "steps" in hs: s = spd / 2
        if mode == "bike":
            r = hw_rank(d)
            has_lane = any(str(d.get(t, "no")) not in ("no", "None", "nan", "separate") for t in
                           ("cycleway","cycleway:left","cycleway:right","cycleway:both"))
            # one riding speed everywhere; on busy streets with no bike lane, students walk their bikes
            if r >= 3 and not has_lane and KID_NOLANE: s = WALK_KMH / 3.6
        t = L / s
        er = hw_rank(d)
        if d.get("crossing"):
            # crossing way, split at the road it crosses: half the delay on each half
            r = max(rank[u], rank[v])
            if r >= 2:
                ct = ctype(d["crossing"] if not isinstance(d["crossing"], list) else ";".join(d["crossing"]))
                t += pen[r][ct] / 2
        elif rank[v] >= 2 and rank[v] > max(er, 0) and "footway" not in hs:
            # arriving from a smaller street/path at a busier street: assume you cross it
            t += pen[rank[v]][ntype.get(v, 2)]
        d["tt"] = t
    return G
