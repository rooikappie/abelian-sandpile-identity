import numpy as np, sys
for pre in sys.argv[1:]:
    with open(pre+'.q','rb') as f: a,b=np.fromfile(f,np.int32,2)
    n=int(a); R=n//2; e=np.fromfile(pre+'.e',np.uint8).reshape(R,R)
    # central square in full grid = corner square of the quarter at (R-1,R-1); largest k with e[R-k:,R-k:]==2
    k=0
    while k<R and (e[R-k-1:,R-k-1:]==2).all(): k+=1
    print(n,'side',2*k,'side-5n/12=%+.3f'%(2*k-5*n/12))
