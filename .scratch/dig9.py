import numpy as np, sys
sys.path.insert(0,'../../.scratch')
from imgx import get
def runs(col, minlen=1):
    ys=np.where(col)[0]
    if len(ys)==0: return []
    out=[];s=ys[0];p=ys[0]
    for y in ys[1:]:
        if y!=p+1: out.append((s,p)); s=y
        p=y
    out.append((s,p)); return out
def digitise(page, xgrid, ygrid, xs, thr=110, ymask=None, exclude_rows=(), label=""):
    img,_=get(page,0); a=np.array(img.convert("L"))<thr
    res=[]
    for x in xs:
        px=xgrid(x)
        col=a[:,int(round(px))].copy()
        for g in exclude_rows: col[int(g)-3:int(g)+4]=False
        if ymask: col[:ymask[0]]=False; col[ymask[1]:]=False
        r=runs(col)
        res.append((x,[( (s+e)/2, e-s+1) for s,e in r]))
    return res
if __name__=="__main__":
    xg=lambda b: 99.5+(b)*(1112.5-99.5)/4.0
    yv=lambda py: (832-py)*5/273.5
    rows=[11.5,38,289,558.5,832]
    xs=np.arange(1.2,3.96,0.1)
    for x,r in digitise(612,xg,None,xs,exclude_rows=rows,ymask=(14,828)):
        print(round(x,2),[(round(yv(c),2),t) for c,t in r], 'pred hull',round(x*x,2),'n3',round(2*(4/3)*x-(4/3)**2,2),'n4',round(2*x-1,2),'n5',round(2*0.8*x-0.64,2))
