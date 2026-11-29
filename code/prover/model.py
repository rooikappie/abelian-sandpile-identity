"""Ford-patch diagonal model (Diagonal theorist waves 1-4), interval version.  Coordinates: corner at origin,
x along the edge, y inward, unit n+1.  A patch quadratic is q(x)=1/2 x^T H x + g.x + c with Ford Hessian
H=[[1,tau],[tau,1+rho]], tau=-p/q, rho=1/q^2.  The level-0 gap lies between P1 (tau=-1) and P0 (tau=0).

CHILD PARAMETRISATION (no square roots; this replaces the explicit root formula of w3/w4):
A child F (Farey mediant of parents A=left, B=right) must touch A and B (C^1 contact).  With
d_X = tau-tau_X, e_X = rho-rho_X, the contact with X reads
    c = c_X - e_X (g1-x1)^2/(2 d_X^2) + (g1-x1)(g2-x2)/d_X .                          (1)
Subtracting the A and B versions gives   g2 * T(g1) = N(g1),   with
    T(g1) = (g1-a1)/d_A - (g1-b1)/d_B          (= y_B - y_A, the vertical separation of the two contacts:
                                                y_X = -(g1-x1)/d_X is the contact point's y-coordinate)
    N(g1) = c_B-c_A + e_A(g1-a1)^2/(2d_A^2) - e_B(g1-b1)^2/(2d_B^2) + (g1-a1)a2/d_A - (g1-b1)b2/d_B .
IDENTITY (sympy, w5/ident.py): if A and B are themselves in contact, N(g1p)=0 at the zero g1p of T.
Hence with t := T(g1) = w (g1-g1p), w = 1/d_A - 1/d_B > 0:
    g1 = g1p + t/w ,   g2 = N'(g1p)/w + (1/2) N'' t / w^2 ,   N'' = e_A/d_A^2 - e_B/d_B^2,
and c from (1) with X=A.  The diagonal contact beta=(g1-g2)/rho is AFFINE in t:  beta = beta0 + kappa t.
PHYSICAL BRANCH (model assumption, "root rule"): t > 0, i.e. the contact with the inner parent A lies below
the contact with the outer parent B (checked on data for R_0; all witnesses satisfy it; the other branch
t=0 is the degenerate line g1=g1p).  Points with t <= 0 are excluded.
We use beta as the child's free variable (beta boxes keep the diagonal ordering differences tight) and
solve t = (beta-beta0)/kappa.
"""
from fractions import Fraction as Fr
from ivec import IV
import numpy as np
class Quad:
    """A patch: exact tau,rho (Fractions) and interval g1,g2,c,beta (IV, possibly arrays)."""
    __slots__=('tau','rho','g1','g2','c','beta')
    def __init__(s,tau,rho,g1,g2,c,beta): s.tau,s.rho,s.g1,s.g2,s.c,s.beta=Fr(tau),Fr(rho),g1,g2,c,beta
    def sub(s,i): return Quad(s.tau,s.rho,s.g1[i],s.g2[i],s.c[i],s.beta[i])
def ends(lam):
    """P0, P1 at exact rational lam (wave-1 formulas, Referee-checked):
       P_m: H=[[1,-m],[-m,2]], g = lam^m (-1/2, -(1+k)/2), c = lam^(2m)/8, k=(3lam-1)/(2(1-lam));
       diagonal contact of P_m with its mirror at beta_m = k lam^m / 2."""
    lam=Fr(lam); k=(3*lam-1)/(2*(1-lam)); E=IV.exact
    P0=Quad(0,1,E(Fr(-1,2)),E(-(1+k)/2),E(Fr(1,8)),E(k/2))
    P1=Quad(-1,1,E(-lam/2),E(-lam*(1+k)/2),E(lam*lam/8),E(lam*k/2))
    return P0,P1
def child(A,B,beta):
    """Child of Farey neighbours A (left, smaller tau) and B (right) at diagonal contact beta (IV).
       Returns (Quad, t) where t is the interval of the contact separation; t.hi<=0 means non-physical."""
    tau=Fr(A.tau.numerator+B.tau.numerator, A.tau.denominator+B.tau.denominator)
    rho=Fr(1,tau.denominator**2)
    dA=tau-A.tau; dB=tau-B.tau; eA=rho-A.rho; eB=rho-B.rho          # exact rationals; dA>0>dB
    w=1/dA-1/dB                                                      # exact, >0
    E=IV.exact
    g1p=(A.g1*E(1/dA)-B.g1*E(1/dB))/E(w)                             # zero of T
    Np=(g1p-A.g1)*E(eA/dA**2)-(g1p-B.g1)*E(eB/dB**2)+A.g2*E(1/dA)-B.g2*E(1/dB)   # N'(g1p)
    Npp=E(eA/dA**2-eB/dB**2)                                         # N''
    # beta = (g1-g2)/rho = beta0 + kappa*t
    beta0=(g1p-Np/E(w))*E(1/rho)
    kappa=(E(1/w)-Npp*E(Fr(1,2)/w**2))*E(1/rho)
    t=(beta-beta0)/kappa                                             # INVALID (nan) if kappa straddles 0
    g1=g1p+t*E(1/w)
    g2=Np*E(1/w)+Npp*t*E(Fr(1,2)/w**2)
    # c from contact with A, eq. (1).  NOTE: (g1-a1) = (g1p-a1) + t/w ; we use that form to reduce dependency.
    u=(g1p-A.g1)+t*E(1/w)
    c=A.c-u.sq()*E(eA/(2*dA**2))+u*(g2-A.g2)*E(1/dA)
    return Quad(tau,rho,g1,g2,c,beta),t
def child_deg(A,B,beta):
    """The DEGENERATE solution branch of the two contact equations: g1 = g1p (T=0, so g2*T=N holds for any g2
       because N(g1p)=0); then beta fixes g2 = g1p - rho*beta and c follows from (1) with X=A (contact with B
       then holds automatically).  Both contacts lie at the same height (y_A=y_B).  Returned t is exactly 0."""
    tau=Fr(A.tau.numerator+B.tau.numerator, A.tau.denominator+B.tau.denominator)
    rho=Fr(1,tau.denominator**2)
    dA=tau-A.tau; dB=tau-B.tau; eA=rho-A.rho; w=1/dA-1/dB; E=IV.exact
    g1p=(A.g1*E(1/dA)-B.g1*E(1/dB))/E(w)
    g1=g1p+beta*E(0)              # same type as beta (IV or ADI), value g1p
    g2=g1p-beta*E(rho)
    u=g1p-A.g1
    c=A.c-u.sq()*E(eA/(2*dA**2))+u*(g2-A.g2)*E(1/dA)
    return Quad(tau,rho,g1,g2,c,beta),None
def fdata(Q):
    """f(beta)=q(beta,beta), f'(beta)=(1,1).grad q(beta,beta)."""
    s=IV.exact(2+2*Q.tau+Q.rho); b=Q.beta
    return s*b.sq()*IV.exact(Fr(1,2))+(Q.g1+Q.g2)*b+Q.c, s*b+Q.g1+Q.g2
def cons(L,R):
    """[D, t-free constraints...]: the ordering gap D and the four division-free moment constraints
       (feasible iff D>0 and all four >= 0).  Works for IV or ADI inputs."""
    D=R.beta-L.beta
    fl,fpl=fdata(L); fr,fpr=fdata(R)
    I0=fpr-fpl; I1=fr-fl-fpl*D
    s=IV.exact(R.tau-L.tau); tl=L.tau
    N0=I0-IV.exact(2+2*tl)*D; N1=I1-IV.exact(1+tl)*D.sq()
    return [D, N0, IV.exact(2)*s*D-N0, IV.exact(4)*s*N1-N0.sq(), N0*D-IV.exact(2)*N1]
def infeasible(L,R):
    """PROVEN infeasible interval between consecutive diagonal contacts L<R (boolean array).
       Feasible (model) requires D=beta_R-beta_L>0 and a monotone b in [tau_L,tau_R] with the two moments
       I0 = f'_R-f'_L = int(2+2b),  I1 = f_R-f_L-f'_L D = int (beta_R-t)(2+2b) dt.
       With s=tau_R-tau_L, N0 = I0-(2+2tau_L)D, N1 = I1-(1+tau_L)D^2 this is equivalent (for D>0) to
          N0>=0,  2sD-N0>=0,  4s N1-N0^2>=0,  N0 D-2N1>=0      (Referee-checked equivalence, wave 4 item 3).
       Proven infeasible if D.hi<=0 (ordering) or some constraint has upper bound <0.  nan -> False (safe)."""
    D=R.beta-L.beta
    fl,fpl=fdata(L); fr,fpr=fdata(R)
    I0=fpr-fpl; I1=fr-fl-fpl*D
    s=IV.exact(R.tau-L.tau); tl=L.tau
    N0=I0-IV.exact(2+2*tl)*D; N1=I1-IV.exact(1+tl)*D.sq()
    out=(D.hi<=0)
    for x in (N0, IV.exact(2)*s*D-N0, IV.exact(4)*s*N1-N0.sq(), N0*D-IV.exact(2)*N1):
        out=out|(x.hi<0)          # nan compares False -> not proven (safe)
    return out
