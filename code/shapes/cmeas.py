# Corner-cascade measurement on certified identities from lsand (.w = potential, e = L w, u = -w).
# For each convex corner and each of its two edges: local coords x along edge, y inward (lattice units,
# sink line at 0). P_m = component of (u_xx,u_yy,u_xy)=(1,2,-m); fit u - (x^2/2 - m x y + y^2) = g1 x + g2 y + c;
# d_m = -g1 (edge touch point); touch defect c - g1^2/2 (0 for exact edge touch).
import numpy as np, sys
from scipy import ndimage
def load(pre,N):
    return -np.fromfile(pre+'.w',np.int32).reshape(N,N).astype(np.int64)
def local(u,i0,j0,si,sj,W):
    r=np.arange(W); return u[(i0+si*r)[:,None],(j0+sj*r)[None,:]]   # G[r][c]
def chain(G,mmax=10,minsize=6):
    W=G.shape[0]; P=np.zeros((W+1,W+1),np.int64); P[1:,1:]=G   # sink row/col at 0
    U=P; uxx=U[1:-1,2:]-2*U[1:-1,1:-1]+U[1:-1,:-2]; uyy=U[2:,1:-1]-2*U[1:-1,1:-1]+U[:-2,1:-1]
    uxy=U[2:,2:]-U[2:,1:-1]-U[1:-1,2:]+U[1:-1,1:-1]
    # arrays indexed [y][x] for cells y,x = 0..W-2 (coordinate X=x+1,Y=y+1)
    Y,X=np.mgrid[0:W-1,0:W-1]+1.0
    out=[]; R=0.9*W
    for m in range(1,mmax+1):
        mk=(uxx==1)&(uyy==2)&(uxy==-m)&(Y<X)
        e=ndimage.binary_erosion(mk,structure=np.ones((3,3))); lab,k=ndimage.label(e)
        if k==0: break
        idx=np.arange(1,k+1); sz=ndimage.sum(e,lab,idx); cy=ndimage.mean(Y,lab,idx); cx=ndimage.mean(X,lab,idx)
        rr=np.hypot(cx,cy); ok=(rr<R)&(sz>=minsize)
        if not ok.any(): break
        L=idx[ok][np.argmax(sz[ok])]; c=lab==L
        x=X[c];y=Y[c]; z=G[:W-1,:W-1][c]-(0.5*x*x-m*x*y+y*y)
        A=np.stack([x,y,np.ones_like(x)],1); cc,*_=np.linalg.lstsq(A,z,rcond=None)
        res=np.abs(z-A@cc).max()
        out.append((m,int(c.sum()),-cc[0],cc[1],cc[2]-cc[0]**2/2,res,np.hypot(cx[L-1],cy[L-1])))
        R=0.8*np.hypot(cx[L-1],cy[L-1])
    return out
def corners(N,shape):
    h=N//2
    if shape=='sq': return {'TL':(0,0,1,1,h)}
    return {'TL(0,0)':(0,0,1,1,h),'Ttop(0,N/2)':(0,h-1,1,-1,h//1),'Rmid(N/2,N)':(h,N-1,1,-1,h),
            'BR(N,N)':(N-1,N-1,-1,-1,h),'BL(N,0)':(N-1,0,-1,1,h)}
if __name__=='__main__':
    pre=sys.argv[1]; N=int(sys.argv[2]); shape=sys.argv[3] if len(sys.argv)>3 else 'L'
    u=load(pre,N)
    for name,(i0,j0,si,sj,W) in corners(N,shape).items():
        G=local(u,i0,j0,si,sj,W)
        for lab,GG in (('rowedge',G),('coledge',G.T)):
            ch=chain(GG); d=[t[2] for t in ch]
            print(f'{pre} {name} {lab}: ' + ' '.join(f'm{t[0]}:d={t[2]:.2f}(n={t[1]},tdef={t[4]:.2f},res={t[5]:.2f})' for t in ch))
            print('   ratios', ' '.join(f'{d[i+1]/d[i]:.4f}' for i in range(len(d)-1)))
