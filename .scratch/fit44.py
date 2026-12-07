import numpy as np
from scipy.optimize import brentq
# dimensionless: r_a=1, e/m=1, omega_s=1 -> V0 = 1/2 (15.22), omega=n
def solve(a,n,b):
    V0=0.5; B0=2/(1-a*a); B=b*B0; wc=B; w=n
    VH=B*B*(1-a*a)**2/8
    def hub(Va):
        f=lambda rb: B*B*rb*rb/4*(1-a**4/rb**4)*np.log(1/rb)+B*B*rb*rb/8*(1-a*a/rb**2)**2-Va
        rb=brentq(f,a,1-1e-12); Vb=B*B*rb*rb/8*(1-a*a/rb**2)**2
        return rb,Vb
    def g(Va):
        rb,Vb=hub(Va); wb=np.sqrt(2*Vb)/rb
        return w-n*wb-wc/2+wc/2*np.sqrt(1+2*(1+a**4/rb**4)/(1+1/np.tanh(n*(1/rb-1))))
    VT=V0*(2*b-1)
    # scan between VT-?? and VH
    Vs=np.linspace(0.3*V0,VH*0.999,4000)
    vals=[]
    for V in Vs:
        try: vals.append(g(V))
        except Exception: vals.append(np.nan)
    vals=np.array(vals)
    roots=[]
    for i in range(len(Vs)-1):
        if np.isfinite(vals[i]) and np.isfinite(vals[i+1]) and vals[i]*vals[i+1]<0:
            roots.append(brentq(g,Vs[i],Vs[i+1])/V0)
    return roots
if __name__=="__main__":
    for n in (4,6,8,9,10,12):
        for a in (0.55,0.6,0.65):
            print(n,a,[ [round(r,3) for r in solve(a,n,b)] for b in (1.5,2,2.5,3,3.5)])
