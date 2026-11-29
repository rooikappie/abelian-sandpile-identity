import json, sys
from fractions import Fraction as Fr
exec(open('/tmp/wk/referee/mywit.py').read().split('for f in sorted')[0])
mp.mp.dps=60
f='/tmp/wk/diagonal/w6/W_D4_0.5199600.json'; w=json.load(open(f))
wb={'lam':w['lam'],'depth':w['depth'],'betas':w['betas']}   # only lam, depth, betas used
for rule in ('near','larger'):
    r=run(wb,rule); print('rule',rule,'min slack',mp.nstr(r[0],12) if r[0] is not None else r[1])
# per-interval slack + t sign, nearest rule, recompute explicitly
l=mp.mpf(w['lam']); k=(3*l-1)/(2*(1-l))
Q={Fr(0):P(0,l),Fr(-1):P(1,l)}; B={Fr(0):k/2,Fr(-1):l*k/2}
fr=[(Fr(-1),Fr(0))]; nodes=[]
for d in range(4):
    nf=[]
    for a,b in fr:
        m=Fr(a.numerator+b.numerator,a.denominator+b.denominator); nodes.append((m,a,b)); nf+=[(a,m),(m,b)]
    fr=nf
print('nodes',len(nodes),'json betas',len(w['betas']),'same set',set(str(m) for m,a,b in nodes)==set(w['betas']))
tmin=1; nondeg=1e9
for m,a,b in nodes:
    be=mp.mpf(w['betas'][str(m)]); s=solve(Q[a],Q[b],mp.mpf(m.numerator)/m.denominator,mp.mpf(1)/m.denominator**2,be)
    X=mp.matrix([be,be]); G=min(s,key=lambda z: mp.norm(z[1]-X)+mp.norm(z[2]-X)); Q[m]=G[0]; B[m]=be
    t=G[2][1]-G[1][1]; tmin=min(tmin,t); nondeg=min(nondeg,abs(s[0][0][1][0]-s[1][0][1][0]))
    o=[z for z in s if z is not G][0]; ty=o[2][1]-o[1][1]
print('min t (y_B-y_A) on chosen root',mp.nstr(tmin,6),'| min root separation',mp.nstr(nondeg,6),'| other root has y_A=y_B (deg):',mp.nstr(ty,3))
# Hessians stored in json vs model
bad=[]
for key,q in w['quadratics'].items():
    tau=Fr(key); H=q['H']
    if tau in (0,-1): exp=[[1,float(tau)],[float(tau),2]]
    else: exp=[[1,float(tau)],[float(tau),1+1/tau.denominator**2]]
    if max(abs(H[i][j]-exp[i][j]) for i in range(2) for j in range(2))>1e-15: bad.append((key,H))
print('stored Hessians matching model:',len(w['quadratics'])-len(bad),'of',len(w['quadratics']),'bad:',bad)
