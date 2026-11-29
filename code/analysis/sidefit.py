import numpy as np
S={}
for line in open('/tmp/armB/verifier/sides_even.txt'):
    if line.startswith('#'): continue
    p=line.split(); S[int(p[0])]=int(p[1])
S.update({2048:854,2050:856,2052:856})
import glob
for fn in ['sqs/side.txt','sqs/side_big.txt']:
    for line in open(fn): p=line.split(); S[int(p[0])]=int(p[2])
S.update({3072:1282,4096:1708,8192:3416,9220:3844,10240:4270})
n=np.array(sorted(S),float); s=np.array([S[int(x)] for x in n],float)
np.savetxt('sides_all.txt',np.stack([n,s],1),fmt='%d')
for lo in [400,1000]:
    k=n>=lo
    for nm,f in [('lin',None),('+log n',np.log),('+sqrt n',np.sqrt)]:
        A=np.stack([n[k],np.ones(k.sum())]+([f(n[k])] if f else []),1); co,*_=np.linalg.lstsq(A,s[k],rcond=None); r=s[k]-A@co
        se=np.sqrt(np.linalg.inv(A.T@A)[0,0]*r.var()*len(r)/(len(r)-A.shape[1]))
        A2=A[:,1:]; co2,*_=np.linalg.lstsq(A2,s[k]-5/12*n[k],rcond=None); r2=s[k]-5/12*n[k]-A2@co2
        print(f'n>={lo} {nm:8s}: slope {co[0]:.6f} +- {se:.6f} ({(co[0]-5/12)/se:+.1f} sd from 5/12) rms {r.std():.3f}; slope fixed 5/12: rms {r2.std():.3f}'+(f' coef {co2[-1]:+.3f}' if f else ''))
