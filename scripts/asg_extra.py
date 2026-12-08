# For "only show the trip to the assigned school": times to the assigned school for squares where that
# school is not among the nearest schools stored in the main .bin files. Same scanline fill as the page.
import json, re, sys, numpy as np, math
SITE=sys.argv[1]; OUT=sys.argv[2]
m=json.load(open(f'{SITE}/meta.json')); b=json.load(open(f'{SITE}/boundaries.json')); g=m['grid']
nr,nc=g['nr'],g['nc']; N=nr*nc
full=np.load('full_times.npz')
bn=lambda s:re.sub(r'\s+K-8$','',re.sub(r'\s*\(.*\)$','',s))
def raster(key,ss):
    A=np.full(N,-1,np.int32)
    for n,rings,_ in b[key]:
        si=next((i for i,s in enumerate(ss) if n==bn(s['name']) or n.split('/')[0]==bn(s['name'])),-1)
        if si<0: continue
        y0=min(y for rr in rings for x,y in rr); y1=max(y for rr in rings for x,y in rr)
        r0=max(0,math.floor((y0-g['lat0'])/g['dlat'])); r1=min(nr-1,math.ceil((y1-g['lat0'])/g['dlat']))
        for r in range(r0,r1+1):
            y=g['lat0']+(r+.5)*g['dlat']; xs=[]
            for rr in rings:
                j=len(rr)-1
                for i in range(len(rr)):
                    xi,yi=rr[i]; xj,yj=rr[j]
                    if (yi>y)!=(yj>y): xs.append(xi+(y-yi)*(xj-xi)/(yj-yi))
                    j=i
            xs.sort()
            for k in range(0,len(xs)-1,2):
                q0=max(0,math.ceil((xs[k]-g['lon0'])/g['dlon']-.5)); q1=min(nc-1,math.floor((xs[k+1]-g['lon0'])/g['dlon']-.5))
                if q1>=q0: A[r*nc+q0:r*nc+q1+1]=si
    return A
out={}
for lv in ('elem','middle'):
    ss=m['levels'][lv]['schools']; K=m['levels'][lv]['k']
    for bk in ('current','proposed'):
        A=raster(f'{lv}_{bk}',ss)
        for md in ('walk','bike'):
            raw=np.fromfile(f'{OUT}/{lv}_{md}.bin',np.uint8); o=raw[:N*K].reshape(N,K)
            T=full[f'{lv}_{md}']
            idx=np.where(A>=0)[0]; a=A[idx]
            stored=(o[idx]==a[:,None]).any(1)
            idx=idx[~stored]; a=a[~stored]
            t=T[a,idx]; ok=np.isfinite(t); idx=idx[ok]; t=t[ok]
            half=np.minimum(np.round(t/30),254).astype(int)
            out[f'{lv}_{md}_{bk}']=[int(v) for pair in zip(idx,half) for v in pair]
            print(lv,md,bk,'extra squares',len(idx),flush=True)
json.dump(out,open(f'{SITE}/assigned_extra.json','w'),separators=(',',':'))
