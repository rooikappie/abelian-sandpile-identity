# coarse Hessian along the interior bisector of the 270-degree corner of the L (and, for comparison,
# along the bisector of the convex BL corner). Box means of discrete second differences via integral images.
import numpy as np, sys
def run(N):
    w=np.fromfile(f'L{N}.w',np.int32).reshape(N,N).astype(np.int64); u=-w
    P=np.zeros((N+2,N+2),np.int64); P[1:-1,1:-1]=u
    uxx=P[1:-1,2:]-2*P[1:-1,1:-1]+P[1:-1,:-2]   # along columns j (x)
    uyy=P[2:,1:-1]-2*P[1:-1,1:-1]+P[:-2,1:-1]   # along rows i (y, downwards)
    uxy=(P[2:,2:]-P[2:,:-2]-P[:-2,2:]+P[:-2,:-2])/4.0
    def ii(a):
        S=np.zeros((N+1,N+1)); S[1:,1:]=a.cumsum(0).cumsum(1); return S
    Sx,Sy,Sxy=ii(uxx),ii(uyy),ii(uxy)
    def box(S,i,j,s): return (S[i+s+1,j+s+1]-S[i-s,j+s+1]-S[i+s+1,j-s]+S[i-s,j-s])/(2*s+1)**2
    h=N//2; out=[]
    for t in np.unique(np.round(np.geomspace(6,0.3*N,28)).astype(int)):
        s=max(1,t//3); i=h+t; j=h-1-t      # down-left from the inner corner
        a,b,c=box(Sx,i,j,s),box(Sy,i,j,s),box(Sxy,i,j,s)
        out.append((t,t/N,a+b,np.hypot((a-b)/2,c),a,b,c))
    return out
for N in map(int,sys.argv[1:]):
    for r in run(N): print(N,*('%.4g'%x for x in r))
