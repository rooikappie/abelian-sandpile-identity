import numpy as np, re, glob, math
W={}; N2={}
for line in open('sweep3/sweep.log'):
    if line.startswith('ANA'):
        p=line.split(); a=int(p[2]); W[a]=int(p[5]); N2[a]=int(p[7])
for f in glob.glob('runs/r*.log')+['runs/rbig.txt']:
    try:
        for line in open(f):
            m=re.search(r'a=(\d+) b=(\d+) w=(\d+).*CERTIFIED',line)
            if m and 'NOT' not in line: W[int(m.group(1))]=int(m.group(3))
    except FileNotFoundError: pass
extra={1024:699,2048:1396,4096:2792}
for k,v in extra.items(): assert W.get(k,v)==v, (k,W.get(k)); W[k]=v
a=np.array(sorted(W)); w=np.array([W[x] for x in a],float)
H={'H_A (1+sqrt3)/4':(1+math.sqrt(3))/4,'H_B sqrt119/16':math.sqrt(119)/16,'H_0 11/16':11/16}
print('N sizes',len(a),'a range',a.min(),a.max())
for lo in [64,256,512,1024]:
    k=a>=lo; A=np.stack([a[k],np.ones(k.sum())],1); co,*_=np.linalg.lstsq(A,w[k],rcond=None); r=w[k]-A@co
    s2=r.var()*len(r)/(len(r)-2); se=np.sqrt(np.linalg.inv(A.T@A)[0,0]*s2)
    print(f'free fit a>={lo}: slope={co[0]:.6f} +- {se:.6f} (iid SE; residuals are a sawtooth, so treat as optimistic) intercept={co[1]:.3f} rms={r.std():.3f} N={k.sum()}  ',
          '  '.join(f'{nm.split()[0]}: {(co[0]-x)/se:+.1f}sd' for nm,x in H.items()))
print('Offsets w - x*a by a-range (min/mean/max):')
bins=[(64,256),(256,512),(512,1024),(1024,2048),(2048,4096),(4096,8192),(8192,8192)]
for nm,x in H.items():
    o=w-x*a; s=[]
    for lo,hi in bins:
        k=(a>=lo)&(a<hi) if lo!=hi else (a==lo)
        if k.sum(): s.append(f'[{lo},{hi}{")" if lo!=hi else "]"}: {o[k].min():+.2f}/{o[k].mean():+.2f}/{o[k].max():+.2f}')
    A=np.stack([a,np.ones(len(a))],1); co,*_=np.linalg.lstsq(A,o,rcond=None)
    print(f'  {nm}: '+'  '.join(s)+f'   drift of offset per 1000 a: {co[0]*1000:+.3f}')
# bracketing: x* must satisfy  w(a) - 1 - C <= x* a <= w(a) + C for a bounded offset; find x-interval consistent with all a>=512 for offset band width 2
for band in [1.0,1.5,2.0]:
    best=None
    xs=np.linspace(0.680,0.6845,9001)
    ok=[x for x in xs if (lambda o:o.max()-o.min()<=band)(w[a>=256]-x*a[a>=256])]
    print(f'x* values for which offsets (a>=256) fit in a band of width {band}: ', (f'[{min(ok):.5f}, {max(ok):.5f}]' if ok else 'none'))
if 8192 in W: print('w(8192)=',W[8192])
print('n2 (first run of u_xx=2 incl. single-1 defects?) sample:',[(x,N2[x]) for x in a if x in N2 and x%128==0])
