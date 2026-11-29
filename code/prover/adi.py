"""Interval forward-mode automatic differentiation (value + gradient, all intervals; vectorised).
Used for MEAN-VALUE enclosures:  for f differentiable on a box X (convex) and m in X,
      f(X) is contained in f(m) + sum_j f_j(X) (X_j - m_j),
where f_j(X) encloses the partial derivatives over X (computed here by interval AD on X).  SOUNDNESS rests
on (i) ivec outward rounding, (ii) the AD rules below being the exact derivative rules, evaluated in
interval arithmetic over the whole box.  Division by an interval containing 0 gives nan -> not proven."""
import numpy as np
from ivec import IV
class ADI:
    __slots__=('v','d')
    def __init__(s,v,d): s.v=v; s.d=d
    @staticmethod
    def const(x,n):
        x=x if isinstance(x,IV) else IV.exact(x); z=IV(np.zeros_like(x.lo))
        return ADI(x,[z]*n)
    @staticmethod
    def var(lo,hi,j,n):
        v=IV(lo,hi); z=IV(np.zeros_like(v.lo)); o=IV(np.ones_like(v.lo))
        return ADI(v,[o if i==j else z for i in range(n)])
    def _c(s,o):
        if isinstance(o,ADI): return o
        return ADI.const(o,len(s.d))
    def __add__(s,o): o=s._c(o); return ADI(s.v+o.v,[a+b for a,b in zip(s.d,o.d)])
    __radd__=__add__
    def __neg__(s): return ADI(-s.v,[-a for a in s.d])
    def __sub__(s,o): o=s._c(o); return ADI(s.v-o.v,[a-b for a,b in zip(s.d,o.d)])
    def __rsub__(s,o): return s._c(o)-s
    def __mul__(s,o):
        o=s._c(o); return ADI(s.v*o.v,[a*o.v+s.v*b for a,b in zip(s.d,o.d)])      # product rule
    __rmul__=__mul__
    def recip(s):
        r=s.v.recip(); r2=r.sq(); return ADI(r,[-(a*r2) for a in s.d])           # (1/u)' = -u'/u^2
    def __truediv__(s,o): return s*s._c(o).recip()
    def __rtruediv__(s,o): return s._c(o)*s.recip()
    def sq(s): return ADI(s.v.sq(),[IV.exact(2)*s.v*a for a in s.d])             # (u^2)' = 2 u u'
