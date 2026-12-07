import numpy as np, sys
sys.path.insert(0,'../../.scratch')
from imgx import get
img,_=get(616,0)
a=np.array(img.convert("L"))<110
H,W=a.shape
xcal=lambda px: 1+ (px-119)/((1111-119)/4)
ycal=lambda py: 1-(py-11.5)/((776.5-11.5)/1.0)
grid_rows=[11.5,165.5,319.5,470.5,626.5,776.5]
grid_cols=[119,365.5,613,860.5,1111]
pts=[]
for x in range(125,1105):
    if any(abs(x-g)<=4 for g in grid_cols): continue
    col=a[:,x].copy()
    for g in grid_rows:
        col[int(g)-4:int(g)+5]=False
    col[:8]=False; col[780:]=False
    ys=np.where(col)[0]
    if len(ys)==0: continue
    pts.append((x,ys.mean(),len(ys)))
pts=np.array(pts)
print(len(pts), pts[:5], pts[-5:], np.percentile(pts[:,2],[0,50,100]))
np.save('../../.scratch/dig12.npy',pts)
x=xcal(pts[:,0]); y=ycal(pts[:,1])
eta=(2*x-3)/(2*x-1)
print(np.abs(y-eta).max(), np.sqrt(np.mean((y-eta)**2)))
for xi in (1.5,2,3,4,5):
    i=np.argmin(abs(x-xi)); print(xi,y[i],(2*xi-3)/(2*xi-1))
