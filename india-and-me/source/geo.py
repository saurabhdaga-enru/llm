import shapefile, json, math
G='/tmp/claude-0/-home-user-llm/abd384df-0f76-5896-80cf-31aca4984198/scratchpad/geo/Admin2'
CAP={"Andhra Pradesh":(80.52,16.51),"Arunachal Pradesh":(93.61,27.08),"Assam":(91.79,26.14),"Bihar":(85.14,25.59),
"Chhattisgarh":(81.63,21.25),"Goa":(73.83,15.49),"Gujarat":(72.65,23.22),"Haryana":(76.78,30.73),"Himachal Pradesh":(77.17,31.10),
"Jharkhand":(85.31,23.34),"Karnataka":(77.59,12.97),"Kerala":(76.94,8.52),"Madhya Pradesh":(77.41,23.26),"Maharashtra":(72.88,19.08),
"Manipur":(93.94,24.82),"Meghalaya":(91.89,25.58),"Mizoram":(92.72,23.73),"Nagaland":(94.11,25.67),"Odisha":(85.82,20.30),
"Punjab":(76.78,30.73),"Rajasthan":(75.79,26.91),"Sikkim":(88.61,27.33),"Tamil Nadu":(80.27,13.08),"Telangana":(78.49,17.39),
"Tripura":(91.29,23.83),"Uttar Pradesh":(80.95,26.85),"Uttarakhand":(78.03,30.32),"West Bengal":(88.36,22.57)}
def area(pts): return 0.5*sum(pts[i][0]*pts[i-1][1]-pts[i-1][0]*pts[i][1] for i in range(len(pts)))
def dp(pts,eps):
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1e-12
    dmax,idx=0,0
    for i in range(1,len(pts)-1):
        d=abs(dy*pts[i][0]-dx*pts[i][1]+b[0]*a[1]-b[1]*a[0])/L if L>1e-12 else math.hypot(pts[i][0]-a[0],pts[i][1]-a[1])
        if d>dmax: dmax,idx=d,i
    if dmax>eps: return dp(pts[:idx+1],eps)[:-1]+dp(pts[idx:],eps)
    return [a,b]
def pip(x,y,poly):
    c=False
    for i in range(len(poly)):
        x1,y1=poly[i];x2,y2=poly[i-1]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
out={}
r=shapefile.Reader(G)
for sr in r.iterShapeRecords():
    n=sr.record[0]
    if n not in CAP: continue
    sh=sr.shape; pts=sh.points; parts=list(sh.parts)+[len(pts)]
    lat0=(sh.bbox[1]+sh.bbox[3])/2; k=math.cos(math.radians(lat0))
    P=lambda lon,lat:(lon*k,-lat)
    rings=[[P(*q) for q in pts[parts[i]:parts[i+1]]] for i in range(len(parts)-1)]
    big=max(abs(area(rg)) for rg in rings)
    rings=[rg for rg in rings if abs(area(rg))>=0.004*big]
    xs=[p[0] for rg in rings for p in rg]; ys=[p[1] for rg in rings for p in rg]
    x0,y0,w,h=min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys)
    s=180/max(w,h); ox=(200-w*s)/2; oy=(200-h*s)/2
    T=lambda p:((p[0]-x0)*s+ox,(p[1]-y0)*s+oy)
    d=''
    for rg in rings:
        q=dp([T(p) for p in rg],0.45)
        if len(q)<4: continue
        d+='M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in q)+'Z'
    cx,cy=T(P(*CAP[n]))
    inside=any(pip(*P(*CAP[n]),rg) for rg in rings)
    out[n]={'d':d,'cx':round(cx,1),'cy':round(cy,1)}
    print(f'{n:20s} rings={len(rings)} len={len(d)} capital_inside={inside}')
json.dump(out,open('states_svg.json','w'))
print(len(out))

# ---- whole-India map (all states + UTs) ----
allr=[]
for sr in shapefile.Reader(G).iterShapeRecords():
    sh=sr.shape; pts=sh.points; parts=list(sh.parts)+[len(pts)]
    allr.append((sr.record[0],[pts[parts[i]:parts[i+1]] for i in range(len(parts)-1)]))
k=math.cos(math.radians(22))
xs=[p[0]*k for _,rs in allr for rg in rs for p in rg]; ys=[-p[1] for _,rs in allr for rg in rs for p in rg]
x0,y0=min(xs),min(ys); s=500/max(max(xs)-x0,max(ys)-y0)
paths=[]
for n,rs in allr:
    d=''
    big=max(abs(area(rg)) for rg in rs)
    for rg in rs:
        q=[((p[0]*k-x0)*s,(-p[1]-y0)*s) for p in rg]
        a=abs(area(q))
        if a<0.6 and n not in ('Lakshadweep','Andaman & Nicobar'): continue
        if a<0.05: continue
        q=dp(q,0.5)
        if len(q)<3: continue
        d+='M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in q)+'Z'
    paths.append({'n':n,'d':d})
W=(max(xs)-x0)*s; H=(max(ys)-y0)*s
json.dump({'w':round(W,1),'h':round(H,1),'paths':paths},open('india_svg.json','w'))
print('india',round(W),round(H),sum(len(p['d']) for p in paths))
