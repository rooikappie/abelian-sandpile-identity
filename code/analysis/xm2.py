import numpy as np, sys
from scipy import ndimage
from scipy.fft import dstn, idstn
def odo(n):
    e=np.fromfile(f'/tmp/armA/verifier/data/id_{n}.u8',np.uint8).reshape(n,n).astype(float)
    k=np.arange(1,n+1); l=-4*np.sin(np.pi*k/(2*(n+1)))**2
    E=dstn(e,type=1); U=E/(l[:,None]+l[None,:]); u=idstn(U,type=1)
    ur=np.rint(u).astype(np.int64); assert np.abs(u-ur).max()<1e-3
    return ur
def meas(n,u):
    up=np.pad(u,1)
    uxx=up[1:-1,2:]-2*up[1:-1,1:-1]+up[1:-1,:-2]; uyy=up[2:,1:-1]-2*up[1:-1,1:-1]+up[:-2,1:-1]
    uxy=-(up[2:,2:]-up[2:,1:-1]-up[1:-1,2:]+up[1:-1,1:-1])
    I,J=np.mgrid[0:n,0:n]; X=(J+0.5-n/2)/n; Y=(n/2-I-0.5)/n
    out=[]
    for m in range(1,6):
        mk=(uxx==1)&(uyy==2)&(uxy==-m)
        e=ndimage.binary_erosion(mk,structure=np.ones((3,3))); lab,k=ndimage.label(e)
        if k==0: break
        sizes=ndimage.sum(e,lab,range(1,k+1)); got=False
        for L in np.argsort(-sizes)[:10]+1:
            c=lab==L
            if c.sum()<20: break
            x=X[c];y=Y[c]
            if not (x.mean()>=0 and y.mean()>x.mean()): continue
            z=u[c]/n**2; q=0.5*(x*x+2*y*y)-m*x*y
            A=np.stack([x,y,np.ones_like(x)],1); cc,*_=np.linalg.lstsq(A,z-q,rcond=None)
            out.append((n,m,int(c.sum()),0.5+(-m*0.5+cc[0]),cc[0]-cc[1])); got=True; break
        if not got: break
    return out
for n in map(int,sys.argv[1:]):
    for r in meas(n,odo(n)): print(*r,flush=True)
