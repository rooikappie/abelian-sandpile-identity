"""Vectorized interval arithmetic on numpy float64 arrays, outward rounded.

SOUNDNESS: every elementary op is computed in IEEE round-to-nearest (error <= 1/2 ulp), then the
lower end is moved down by one ulp and the upper end up by one ulp (np.nextafter).  Hence the true
real result of the op on any reals inside the operand intervals lies inside the returned interval.
Division by an interval that contains 0 is marked INVALID (nan bounds) and callers must treat
INVALID as "nothing proven" (see model.py: any comparison with nan is False).
"""
import numpy as np
from fractions import Fraction
_dn=lambda x: np.nextafter(x,-np.inf)
_up=lambda x: np.nextafter(x, np.inf)
class IV:
    __slots__=('lo','hi')
    def __init__(s,lo,hi=None):
        s.lo=np.asarray(lo,dtype=np.float64); s.hi=np.asarray(lo if hi is None else hi,dtype=np.float64)
    @staticmethod
    def exact(q):
        """Tight enclosure of a rational (Fraction/int). float(q) is round-to-nearest; widen by 1 ulp
        unless the conversion is exact."""
        q=Fraction(q); f=float(q)
        if Fraction(f)==q: return IV(f,f)
        return IV(_dn(f),_up(f))
    def _c(o): return o if isinstance(o,IV) else IV.exact(o)
    # Mixed IV (op) ADI: defer to ADI's reflected operator (keeps derivatives).
    def _isad(o): return hasattr(o,'d') and not isinstance(o,IV)
    def __add__(s,o):
        if IV._isad(o): return NotImplemented
        o=IV._c(o); return IV(_dn(s.lo+o.lo),_up(s.hi+o.hi))
    __radd__=__add__
    def __neg__(s): return IV(-s.hi,-s.lo)
    def __sub__(s,o):
        if IV._isad(o): return NotImplemented
        o=IV._c(o); return IV(_dn(s.lo-o.hi),_up(s.hi-o.lo))
    def __rsub__(s,o): return IV._c(o)-s
    def __mul__(s,o):
        if IV._isad(o): return NotImplemented
        o=IV._c(o); p=(s.lo*o.lo,s.lo*o.hi,s.hi*o.lo,s.hi*o.hi)
        return IV(_dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),
                  _up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    __rmul__=__mul__
    def recip(s):
        bad=(s.lo<=0)&(s.hi>=0)             # 0 in divisor -> INVALID
        with np.errstate(divide='ignore',invalid='ignore'):
            lo=_dn(1.0/s.hi); hi=_up(1.0/s.lo)
        lo=np.where(bad,np.nan,lo); hi=np.where(bad,np.nan,hi)
        return IV(lo,hi)
    def __truediv__(s,o):
        if IV._isad(o): return NotImplemented
        return s*IV._c(o).recip()
    def __rtruediv__(s,o): return IV._c(o)*s.recip()
    def sq(s):
        lo=np.where(s.lo>=0,s.lo*s.lo,np.where(s.hi<=0,s.hi*s.hi,0.0))
        hi=np.maximum(s.lo*s.lo,s.hi*s.hi)
        return IV(np.maximum(_dn(lo),0.0),_up(hi))
    def __getitem__(s,i): return IV(s.lo[i],s.hi[i])
    def __repr__(s): return f'IV({s.lo},{s.hi})'
