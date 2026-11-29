"""Rigorous exclusion with MEAN-VALUE enclosures along the whole Farey path (w5).

Same claim and same recursion as prove.py (see its docstring; Referee-audited logic of w4/excl.py), but the
state of a subproblem is the list of BOXES of the ancestors' diagonal contacts beta (not interval
quadratics).  Every constraint is re-evaluated from the exact P0,P1 through the chain of children, and its
upper bound is   min( natural interval extension on the box ,  mean-value form on the box ).
The mean-value form removes the first-order wrapping of the parent boxes (the cost driver of prove.py).

A box is EXCLUDED (soundly) if, for one of the two intervals adjacent to the new node, the upper bound of D
is <= 0 (ordering violated everywhere) or the upper bound of one of the four moment constraints is < 0; or if
the physical-branch variable t of ANY node on the path has upper bound <= 0 (root rule, model assumption).
Coarse-interval tests are valid at every depth (nesting, Referee wave-3 item 5).
Every "cannot decide" path returns False = NOT PROVEN.
"""
import numpy as np, time, sys, json
from fractions import Fraction as Fr
from ivec import IV
from adi import ADI
from model import ends, child, child_deg, cons
STATS={'leafboxes':0,'nodeboxes':0}
DEADLINE=[float('inf')]
# wall-clock budget DEADLINE (above): past it every call returns False (NOT PROVEN) -- safe.
# ROOTRULE: if True, only the physical branch t>0 is admitted (model assumption).  If False (--noroot), the
# proof must exclude every box on BOTH solution branches of the contact equations: the polynomial branch
# for all t (either sign) AND the degenerate branch g1=g1p (model.child_deg).  Then no root rule is assumed.
ROOTRULE=[True]
def mediant(a,b): return Fr(a.numerator+b.numerator,a.denominator+b.denominator)
def parents_of(node):
    """Farey parents (left,right) of node in (-1,0) (Stern-Brocot descent from (-1,0))."""
    l,r=Fr(-1),Fr(0)
    while True:
        m=mediant(l,r)
        if m==node: return l,r
        if node<m: r=m
        else: l=m
class Ctx:
    def __init__(s,lam): s.lam=Fr(lam); s.P0,s.P1=ends(lam)
def _quads(ctx,assign,mode,n):
    """assign: list of (node, lo, hi) in an order where parents come first.  mode: 'nat' (IV on boxes),
       'mid' (IV at midpoints), 'ad' (ADI on boxes, variable j = position in assign).  Returns dict node->Quad
       and list of t's (physical-branch variables) for the assigned nodes."""
    from model import Quad
    def lift(Q):
        if mode!='ad': return Q
        c=lambda x: ADI.const(x,n)
        return Quad(Q.tau,Q.rho,c(Q.g1),c(Q.g2),c(Q.c),c(Q.beta))
    Q={Fr(0):lift(ctx.P0),Fr(-1):lift(ctx.P1)}; ts=[]
    for j,ent in enumerate(assign):
        node,lo,hi=ent[:3]; br=ent[3] if len(ent)>3 else 0
        a,b=parents_of(node)
        if mode=='nat': be=IV(lo,hi)
        elif mode=='mid': m=0.5*(np.asarray(lo)+np.asarray(hi)); be=IV(m,m)
        else: be=ADI.var(lo,hi,j,n)
        if br==0: F,t=child(Q[a],Q[b],be); ts.append(t)
        else: F,_=child_deg(Q[a],Q[b],be)          # degenerate branch: no t (it is identically 0)
        Q[node]=F
    return Q,ts
def _ub(ctx,assign,exprs):
    """Upper bounds of the expressions exprs(Q,ts)->list, over the product box `assign`,
       as min(natural, mean-value).  Returns list of numpy arrays (nan = unknown)."""
    n=len(assign)
    Qn,tn=_quads(ctx,assign,'nat',n); En=exprs(Qn,tn)
    Qm,tm=_quads(ctx,assign,'mid',n); Em=exprs(Qm,tm)
    Qa,ta=_quads(ctx,assign,'ad',n);  Ea=exprs(Qa,ta)
    out=[]
    for en,em,ea in zip(En,Em,Ea):
        mv=em.hi
        for j,ent in enumerate(assign):
            node,lo,hi=ent[:3]
            m=0.5*(np.asarray(lo)+np.asarray(hi))
            dx=IV(np.nextafter(np.asarray(lo)-m,-np.inf),np.nextafter(np.asarray(hi)-m,np.inf))  # encloses X_j - m_j
            term=ea.d[j]*dx
            mv=np.nextafter(mv+term.hi,np.inf)
        out.append(np.fmin(en.hi,mv) if True else None)   # fmin: if one is nan take the other
        # NOTE: np.fmin returns the non-nan one; if BOTH nan -> nan -> comparisons False (safe).
    return out
def excluded(ctx,assign,pairs):
    """Boolean array: proven excluded over the box (see module docstring).  pairs: list of (Lnode,Rnode)."""
    def exprs(Q,ts):
        e=list(ts)
        for (l,r) in pairs: e+=cons(Q[l],Q[r])
        return e
    ub=_ub(ctx,assign,exprs); nt=sum(1 for a in assign if (a[3] if len(a)>3 else 0)==0)
    ex=np.zeros(np.broadcast(*[np.asarray(a[1]) for a in assign]).shape,dtype=bool)
    if ROOTRULE[0]:
        for k in range(nt): ex|=(ub[k]<=0)                  # t <= 0 everywhere: non-physical
    for p in range(len(pairs)):
        D,*cs=ub[nt+5*p:nt+5*p+5]
        ex|=(D<=0)                                            # ordering violated everywhere
        for c in cs: ex|=(c<0)                                # a moment constraint violated everywhere
    return ex
def _point_feasible(ctx,assign,pairs):
    """HEURISTIC only (early abort): all constraints >= 0 at the midpoint configuration (interval lo>=0)."""
    n=len(assign); Q,ts=_quads(ctx,assign,'mid',n); ok=np.ones(np.broadcast(*[np.asarray(a[1]) for a in assign]).shape,bool)
    if ROOTRULE[0]:
        for t in ts: ok&=(t.lo>0)
    for (l,r) in pairs:
        D,*cs=cons(Q[l],Q[r]); ok&=(D.lo>0)
        for c in cs: ok&=(c.lo>=0)
    return ok
def beta_range(ctx,assign,L,R):
    def bnd(node,side):
        if node==0: return float((ctx.P0.beta.lo,ctx.P0.beta.hi)[side])
        if node==-1: return float((ctx.P1.beta.lo,ctx.P1.beta.hi)[side])
        for e in assign:
            if e[0]==node: return float(e[1] if side==0 else e[2])
    return bnd(L,0),bnd(R,1)
def float_feasible(ctx,d,L,R,assign,G=64):
    """HEURISTIC early abort: grid search for a feasible depth-d configuration at the midpoints."""
    c=mediant(L,R); lo,hi=beta_range(ctx,assign,L,R)
    mids=[(e[0],0.5*(e[1]+e[2]),0.5*(e[1]+e[2]))+tuple(e[3:]) for e in assign]
    xs=np.linspace(lo,hi,G+2)[1:-1]
    for br in branches():
        ok=_point_feasible(ctx,mids+[(c,xs,xs,br)],[(L,c),(c,R)])
        if d==1:
            if np.any(ok): return True
            continue
        for i in np.nonzero(ok)[0]:
            A=mids+[(c,xs[i],xs[i],br)]
            if float_feasible(ctx,d-1,L,c,A,max(24,G//2)) and float_feasible(ctx,d-1,c,R,A,max(24,G//2)): return True
    return False
def branches(): return (0,) if ROOTRULE[0] else (0,1)
def leaf_excl(ctx,L,R,assign,minw,K=32,cap=4096):
    c=mediant(L,R); lo,hi=beta_range(ctx,assign,L,R)
    e=np.linspace(lo,hi,K+1); a,b=e[:-1].copy(),e[1:].copy()
    while a.size:
        if time.time()>DEADLINE[0]: return False
        STATS['leafboxes']+=a.size
        ex=np.ones(a.shape,bool)
        for br in branches(): ex&=excluded(ctx,assign+[(c,a,b,br)],[(L,c),(c,R)])   # excluded on every branch
        a,b=a[~ex],b[~ex]
        if a.size==0: return True
        if np.any(b-a<minw) or a.size>cap: return False          # NOT PROVEN
        m=0.5*(a+b); a,b=np.concatenate([a,m]),np.concatenate([m,b])
    return True
def excl(ctx,d,L,R,assign,minw,inner=0.25,K=16,cap=20000,lo=None,hi=None,abort=True):
    """Prove V_d(L,R)<0 for all ancestor values in the boxes `assign`.  True = PROVED for this box."""
    if abort and float_feasible(ctx,d,L,R,assign): return False
    if d==1 and lo is None: return leaf_excl(ctx,L,R,assign,minw)
    c=mediant(L,R); lo0,hi0=beta_range(ctx,assign,L,R)
    lo=lo0 if lo is None else lo; hi=hi0 if hi is None else hi
    e=np.linspace(lo,hi,K+1); stack=list(zip(e[:-1],e[1:]))
    while stack:
        if time.time()>DEADLINE[0]: return False
        a=np.array([s[0] for s in stack]); b=np.array([s[1] for s in stack]); stack=[]
        STATS['nodeboxes']+=a.size
        exb={br:excluded(ctx,assign+[(c,a,b,br)],[(L,c),(c,R)]) for br in branches()}   # coarse test, valid at any depth
        ex=np.logical_and.reduce([exb[br] for br in branches()])
        for i in np.nonzero(~ex)[0]:
            mi=max(minw,(b[i]-a[i])*inner)
            def done(br):   # this box is settled on branch br
                if exb[br][i]: return True
                A=assign+[(c,a[i],b[i],br)]
                return d>1 and (excl(ctx,d-1,L,c,A,mi) or excl(ctx,d-1,c,R,A,mi))
            if all(done(br) for br in branches()): continue
            if b[i]-a[i]<minw or len(stack)>cap: return False    # NOT PROVEN
            m=0.5*(a[i]+b[i]); stack+=[(a[i],m),(m,b[i])]
    return True
if __name__=='__main__':
    if sys.argv[1]=='--noroot': ROOTRULE[0]=False; sys.argv.pop(1)
    d=int(sys.argv[1]); minw=float(sys.argv[2]); budget=float(sys.argv[3])
    for s in sys.argv[4:]:
        DEADLINE[0]=time.time()+budget
        ctx=Ctx(Fr(s)); STATS.update(leafboxes=0,nodeboxes=0); T=time.time()
        r=excl(ctx,d,Fr(-1),Fr(0),[],minw)
        print(f'rootrule={ROOTRULE[0]} depth={d} lam={s} {"PROVED INFEASIBLE" if r else "not proven"} minw={minw} {STATS} {time.time()-T:.1f}s',flush=True)
