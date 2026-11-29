"""Soundness control: at every rigorously verified witness (w4/W_*.json, Referee-checked), the exclusion
test must NOT exclude any box containing the witness configuration (point boxes and small boxes around it).
A True here would be a soundness bug."""
import json, glob, numpy as np
from fractions import Fraction as Fr
from mvprove import Ctx, excluded, mediant, parents_of
bad=0; n=0
for fn in sorted(glob.glob('/tmp/wk/diagonal/w4/W_D*.json')):
    W=json.load(open(fn)); ctx=Ctx(Fr(W['lam'])); B={Fr(k):v for k,v in W['betas'].items()}
    order=sorted(B,key=lambda m:m.denominator)   # parents before children
    for eps in (0.0,1e-9,1e-6):
        for idx,c in enumerate(order):
            L,R=parents_of(c)
            # assign all ancestors of c (nodes with smaller denominators that are on c's path) at witness values
            anc=[m for m in order[:idx] if m in path_nodes] if False else None
            assign=[]
            l,r=Fr(-1),Fr(0)
            while True:
                m=mediant(l,r)
                assign.append((m,B[m]-eps,B[m]+eps))
                if m==c: break
                if c<m: r=m
                else: l=m
            ex=excluded(ctx,assign,[(L,c),(c,R)]); n+=1
            if bool(np.any(ex)): bad+=1; print('SOUNDNESS BUG?',fn,c,eps)
print(f'checked {n} witness boxes, excluded (should be 0): {bad}')
