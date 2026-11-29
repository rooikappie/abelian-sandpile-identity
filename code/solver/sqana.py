# Square cascade measurements (same method as /tmp/armA/verifierB/xm2.py meas(): largest eroded component of
# (u_xx,u_yy,u_xy)=(1,2,-m) in the NE upper triangle, exact quadratic fit, touch point on top edge, diagonal contact)
# Input: quarter files from qs (top-left quadrant, potential v with e = L v); u = -v (arm sign, Delta u = e).
import numpy as np, sys
from scipy import ndimage
def loadq(pre):
    with open(pre+'.q','rb') as f:
        a,b=np.fromfile(f,np.int32,2); v=np.fromfile(f,np.int32).reshape(a//2,b//2)
    return int(a),v
def ne_u(pre):
    n,v=loadq(pre); u=-v[:, ::-1].astype(np.int64)   # NE quadrant: rows I<n/2, cols J=n/2+k
    R=n//2
    up=np.zeros((R+2,R+2),np.int64); up[1:-1,1:-1]=u
    up[-1,1:-1]=u[-1]          # row R mirrors row R-1
    up[1:-1,0]=u[:,0]          # col J=R-1 mirrors J=R
    up[-1,0]=u[-1,0]
    return n,u,up
def meas(pre,mmax=9,minsize=8):
    n,u,up=ne_u(pre); R=n//2
    uxx=up[1:-1,2:]-2*up[1:-1,1:-1]+up[1:-1,:-2]; uyy=up[2:,1:-1]-2*up[1:-1,1:-1]+up[:-2,1:-1]
    uxy=-(up[2:,2:]-up[2:,1:-1]-up[1:-1,2:]+up[1:-1,1:-1])
    I,K=np.mgrid[0:R,0:R]; X=(K+0.5)/n; Y=(n/2-I-0.5)/n
    out=[]
    for m in range(1,mmax+1):
        mk=(uxx==1)&(uyy==2)&(uxy==-m)
        e=ndimage.binary_erosion(mk,structure=np.ones((3,3))); lab,k=ndimage.label(e)
        if k==0: break
        sizes=ndimage.sum(e,lab,range(1,k+1)); got=False
        for L in np.argsort(-sizes)[:10]+1:
            c=lab==L
            if c.sum()<minsize: break
            x=X[c];y=Y[c]
            if not (x.mean()>=0 and y.mean()>x.mean()): continue
            z=u[c]/n**2; q=0.5*(x*x+2*y*y)-m*x*y
            A=np.stack([x,y,np.ones_like(x)],1); cc,*_=np.linalg.lstsq(A,z-q,rcond=None)
            res=np.abs(z-q-A@cc).max()*n*n
            out.append((n,m,int(c.sum()),0.5+(-m*0.5+cc[0]),cc[0]-cc[1],res)); got=True; break
        if not got: break
    return out
if __name__=='__main__':
    for pre in sys.argv[1:]:
        for r in meas(pre): print(*r, flush=True)
