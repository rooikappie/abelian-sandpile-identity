# Check identity N(g1_pole)=0 symbolically: parents A,B (Ford Hessians) in mutual contact; child Ford Hessian.
import sympy as sp
tA,tB,rA,rB,t,r=sp.symbols('tauA tauB rhoA rhoB tau rho')
a1,a2,cA,b1=sp.symbols('a1 a2 cA b1')
# B in contact with A: B's (b2,cB) constrained. Contact A-B: Hessian diff H_B-H_A=[[0,dAB],[dAB,eAB]]
dAB=tB-tA; eAB=rB-rA
b2=sp.symbols('b2')
# contact condition: cB = cA + 1/2 dg^T M dg, M=inv([[0,d],[d,e]]) = [[-e/d^2,1/d],[1/d,0]], dg=gB-gA
def cfrom(c0,x1,x2,y1,y2,d,e): # quadratic Y in contact with X: c_Y = c_X -e(y1-x1)^2/(2d^2)+(y1-x1)(y2-x2)/d  (d,e = H_Y-H_X)
    return c0 - e*(y1-x1)**2/(2*d**2) + (y1-x1)*(y2-x2)/d
cB=cfrom(cA,a1,a2,b1,b2,dAB,eAB)
dA=t-tA; eA=r-rA; dB=t-tB; eB=r-rB
g1,g2=sp.symbols('g1 g2')
eq=sp.expand((cfrom(cA,a1,a2,g1,g2,dA,eA)-cfrom(cB,b1,b2,g1,g2,dB,eB)))
coef_g2=sp.simplify(sp.diff(eq,g2)); N=sp.simplify(-(eq-coef_g2*g2))
pole=sp.solve(coef_g2,g1)[0]
print('coef of g2:',sp.factor(coef_g2)); print('N(pole) =',sp.factor(sp.simplify(N.subs(g1,pole))))
