import numpy as np, sys
sys.path.insert(0,'../../.scratch')
from imgx import get
img,_=get(606,0); a=np.array(img.convert("L"))<110
xv=lambda px:(px-147.5)/((1484.5-147.5)/6)
yv=lambda py:(252-py)/245.0
# thick flat run lengths at y=+0.5 (row ~129.5 +/- 4): rows 133..136 below grid? find thick line rows
for y in range(118,142):
    row=a[y]; xs=np.where(row)[0]
    # runs
    r=[];s=None
    for x in range(1,len(row)):
        if row[x] and not row[x-1]: s=x
        if (not row[x]) and row[x-1] and s is not None: r.append((s,x-1)); s=None
    long=[(round(xv(s),3),round(xv(e),3)) for s,e in r if e-s>40 and e-s<400]
    print(y,round(yv(y),3),long)
print("peaks")
import math
for xc in (2.0,4.0):
    for dx in (-0.1,-0.05,0.05,0.1):
        px=int(round(147.5+(xc+dx)*((1484.5-147.5)/6)))
        col=a[8:126,px]; ys=np.where(col)[0]+8
        print(xc+dx, ys[:6], yv(ys.min()) if len(ys) else None, "pred",0.5730*math.cos(math.pi*dx))
