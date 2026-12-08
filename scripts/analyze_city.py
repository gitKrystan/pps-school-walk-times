import json, math, sys, numpy as np, networkx as nx, osmnx as ox, geopandas as gpd
from sklearn.neighbors import BallTree
from shapely.geometry import Point, LineString
import shapely
from shapely.prepared import prep
from shapely.ops import unary_union
sys.path.insert(0,'..'); sys.path.insert(0,'.')
import analyze as A
from schools import levels, NOT_68
OUT=sys.argv[1]
K={"elem":(5,3),"middle":(4,2)}   # (slots for default-on schools, slots for default-off)
CUT={"walk":75*60,"bike":45*60}

_orig_load=ox.load_graphml
def load(mode):
    G=_orig_load(f'{mode}.graphml')
    for x in ('nw','nw2'): G=nx.compose(G,_orig_load(f'{mode}_{x}.graphml'))
    ox.save_graphml(G,f'/tmp/_{mode}.graphml') if False else None
    return G

def build(mode):
    A_load=ox.load_graphml
    ox.load_graphml=lambda p: load(mode)   # reuse analyze.build's weighting on the composed graph
    try: G=A.build(mode)
    finally: ox.load_graphml=A_load
    return densify(G)

def densify(G,step=100,minlen=200):
    # long rural segments have no nodes mid-block; add one about every 100 m so nearby squares can snap to the road
    add=0
    for u,v,k,d in list(G.edges(keys=True,data=True)):
        L=float(d['length'])
        if L<=minlen or u==v: continue   # loops (e.g. tracks) keep no mid nodes
        n=int(round(L/step)); geom=d.get('geometry')
        if geom is None: geom=LineString([(G.nodes[u]['x'],G.nodes[u]['y']),(G.nodes[v]['x'],G.nodes[v]['y'])])
        # both directions of a two-way street share the same mid-block nodes
        flip=str(u)>str(v); gc=geom.reverse() if flip else geom
        mid=[]
        for i in range(1,n):
            p=gc.interpolate(i/n,normalized=True); nid=('d',round(p.x,7),round(p.y,7))
            if nid not in G: G.add_node(nid,x=p.x,y=p.y)
            mid.append(nid)
        if flip: mid=mid[::-1]
        chain=[u]+mid+[v]
        G.remove_edge(u,v,k)
        for a_,b_ in zip(chain,chain[1:]): G.add_edge(a_,b_,tt=d['tt']/n,length=L/n)
        add+=n-1
    print('densify added nodes',add,flush=True)
    return G

lat0,lat1,lon0,lon1=45.430,45.712,-122.880-47*0.0009/math.cos(math.radians(45.53)),-122.530
dlat=0.0009; dlon=0.0009/math.cos(math.radians(45.53))
nr=int((lat1-lat0)/dlat); nc=int((lon1-lon0)/dlon); N=nr*nc
rows,cols=np.mgrid[0:nr,0:nc]
clat=lat0+(rows.ravel()+.5)*dlat; clon=lon0+(cols.ravel()+.5)*dlon
w=gpd.read_file('water.geojson'); w=w[w.geom_type.isin(['Polygon','MultiPolygon'])]
wet=prep(unary_union(w.geometry.values).buffer(0))
is_wet=np.array([wet.contains(Point(x,y)) for x,y in zip(clon,clat)])
print('grid',nr,nc,'wet',is_wet.sum(),flush=True)
L=levels()
A.KID_NOLANE=True   # students walk their bikes on busy streets with no bike lane
_B=json.load(open('out/basemap.json'))
_bar=[LineString(p) for c,n,p in _B['roads'] if c in (4,5) and len(p)>1]
_r=gpd.read_file('rail.geojson')
for col in ('bridge','tunnel'):
    if col in _r.columns: _r=_r[_r[col].isna()|_r[col].isin(['no'])]
_bar+=[g for g in _r.geometry if g.geom_type=='LineString']
for g in w.geometry.boundary:
    _bar+=list(getattr(g,'geoms',[g]))
print('barrier lines: freeway',sum(1 for c,n,p in _B['roads'] if c in (4,5)),'rail',len(_r),'total',len(_bar),flush=True)
FWY=shapely.STRtree(_bar)
def snap(tree,ny,nx_,plat,plon,k=12):
    # nearest node whose straight connector doesn't cross a freeway, ramp, rail line or shoreline
    d,i=tree.query(A.m_xy(plat,plon),k=k); d=d*6371000
    segs=shapely.linestrings(np.stack([np.stack([np.repeat(plon[:,None],k,1),np.repeat(plat[:,None],k,1)],-1),
                                      np.stack([nx_[i],ny[i]],-1)],2).reshape(-1,2,2))
    hit=np.zeros(len(segs),bool); q=FWY.query(segs,predicate='intersects'); hit[np.unique(q[0])]=True
    hit=hit.reshape(-1,k); ok=~hit; first=np.where(ok.any(1),ok.argmax(1),0)
    r=np.arange(len(plat)); return d[r,first],i[r,first],int((first>0).sum())
def snapk(tree,ny,nx_,plat,plon,k=12,keep=4,maxd=160):
    # up to `keep` nearest street points within maxd whose straight connector crosses no barrier;
    # each square later takes the fastest of these, so one badly connected road does not decide its time
    d,i=tree.query(A.m_xy(plat,plon),k=k); d=d*6371000
    segs=shapely.linestrings(np.stack([np.stack([np.repeat(plon[:,None],k,1),np.repeat(plat[:,None],k,1)],-1),
                                      np.stack([nx_[i],ny[i]],-1)],2).reshape(-1,2,2))
    hit=np.zeros(len(segs),bool); q=FWY.query(segs,predicate='intersects'); hit[np.unique(q[0])]=True
    ok=(~hit.reshape(-1,k))&(d<=maxd)
    rank=np.cumsum(ok,1); ok&=rank<=keep
    return d,i,ok
meta={"grid":dict(lat0=lat0,lon0=lon0,dlat=dlat,dlon=dlon,nr=nr,nc=nc),"levels":{}}
for lv in L: meta["levels"][lv]={"schools":L[lv],"k":sum(K[lv])}
full={}
for mode in ("walk","bike"):
    G=build(mode); R=G.reverse(copy=False)
    ids=list(G.nodes); ny=np.array([G.nodes[n]['y'] for n in ids]); nx_=np.array([G.nodes[n]['x'] for n in ids])
    tree=BallTree(A.m_xy(ny,nx_),metric='haversine')
    cd,ci,moved=snap(tree,ny,nx_,clat,clon); print(mode,'cells re-snapped across barriers',moved,flush=True)
    access=cd/(A.WALK_KMH/3.6); bad=(cd>160)|is_wet
    kd,ki,kok=snapk(tree,ny,nx_,clat,clon); kok[is_wet]=False; kacc=kd/(A.WALK_KMH/3.6)
    pos={n:i for i,n in enumerate(ids)}
    cache={}
    for lv,S in L.items():
        T=np.full((len(S),N),np.inf,dtype=np.float32)
        for j,s in enumerate(S):
            key=(round(s['lat'],5),round(s['lon'],5))
            if key not in cache:
                _,si,mv=snap(tree,ny,nx_,np.array([s['lat']]),np.array([s['lon']])); sn=ids[si[0]]
                if mv: print(mode,s['id'],'school re-snapped to same side of barrier',flush=True)
                tt=nx.single_source_dijkstra_path_length(R,sn,cutoff=CUT[mode],weight='tt')
                nt=np.full(len(ids),np.inf,dtype=np.float32)
                for n,t in tt.items(): nt[pos[n]]=t
                cache[key]=nt
            sec=np.where(kok,cache[key][ki]+kacc,np.inf).min(1); T[j]=sec
        full[(lv,mode)]=T
        on=np.array([s['on'] for s in S],bool); kon,koff=K[lv]
        real=np.array([not(lv=='middle' and s['id'] in NOT_68) for s in S],bool)
        def top(mask,k):
            sub=np.where(mask[:,None],T,np.inf); o=np.argsort(sub,axis=0)[:k]; t=np.take_along_axis(sub,o,0)
            return o,t
        o1,t1=top(on&real,kon); o2,t2=top(~on&real,koff)
        o=np.vstack([o1,o2]).T; t=np.vstack([t1,t2]).T
        half=np.where(np.isfinite(t),np.minimum(np.round(t/30),254),255).astype(np.uint8)
        o=np.where(half==255,255,o).astype(np.uint8)
        with open(f'{OUT}/{lv}_{mode}.bin','wb') as f: f.write(o.tobytes()); f.write(half.tobytes())
        print(mode,lv,'cells reachable',int((half[:,0]<255).sum()),flush=True)
json.dump(meta,open(f'{OUT}/meta_raw.json','w'),ensure_ascii=False,separators=(',',':'))
np.savez_compressed('full_times.npz',**{f'{a}_{b}':v for (a,b),v in full.items()})
