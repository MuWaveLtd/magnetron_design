import numpy as np, sys
sys.path.insert(0,'../../.scratch')
from imgx import get
from scipy import ndimage as ndi
img,_=get(614,0); a=np.array(img.convert("L"))<110
H,W=a.shape
# remove gridlines/frames
rows=[13,285,557,830.5]; cols=[112,361,609.5,858.5,1111.5]
b=a.copy()
for g in rows: b[int(g)-4:int(g)+5,:]=False
for g in cols: b[:,int(g)-4:int(g)+5]=False
b[:60,:]=False; b[:, :120]=False
def runlen_h(m):
    out=np.zeros(m.shape,int)
    for y in range(m.shape[0]):
        row=m[y]; x=0
        while x<len(row):
            if row[x]:
                s=x
                while x<len(row) and row[x]: x+=1
                out[y,s:x]=x-s
            else: x+=1
    return out
rh=runlen_h(b); rv=runlen_h(b.T).T
score=np.minimum(rh,rv)
cand=score>=10
lab,n=ndi.label(cand)
for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    cx,cy=xs.mean(),ys.mean()
    print(i,round(cx,1),round(cy,1),len(xs), 'x=',round((cx-112)/(1111.5-112)*4,3),'y=',round((830.5-cy)/(830.5-13)*15,3))
