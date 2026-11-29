import json,sys,glob
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps=60
def P(m,l):
    k=(3*l-1)/(2*(1-l)); return (mp.matrix([[1,-m],[-m,2]]), [l**m*mp.mpf(-0.5), -l**m*(1+k)/2], l**(2*m)/8)
def cval(Hc,g,PA):
    D=Hc-PA[0]; dg=mp.matrix([g[0]-PA[1][0],g[1]-PA[1][1]]); x=mp.lu_solve(D,dg); return PA[2]+(dg.T*x)[0]/2, -x
def solve(PA,PB,tau,rho,be):
    Hc=mp.matrix([[1,tau],[tau,1+rho]])
    h=lambda g1: cval(Hc,[g1,g1-rho*be],PA)[0]-cval(Hc,[g1,g1-rho*be],PB)[0]
    y0,y1,y2=h(-1),h(0),h(1); a=(y0+y2)/2-y1; b=(y2-y0)/2; c=y1
    disc=b*b-4*a*c
    if disc<0: return []
    out=[]
    for r in [(-b+mp.sqrt(disc))/(2*a),(-b-mp.sqrt(disc))/(2*a)]:
        g=[r,r-rho*be]; cc,xa=cval(Hc,g,PA); cb,xb=cval(Hc,g,PB)
        out.append(((Hc,g,cc),xa,xb,abs(cc-cb)))
    return out
def fd(F,t):
    H,g,c=F; return (H[0,0]+2*H[0,1]+H[1,1])*t*t/2+(g[0]+g[1])*t+c, (H[0,0]+2*H[0,1]+H[1,1])*t+g[0]+g[1]
def run(w,rule):
    l=mp.mpf(w['lam']); k=(3*l-1)/(2*(1-l))
    Q={Fr(0):P(0,l),Fr(-1):P(1,l)}; B={Fr(0):k/2,Fr(-1):l*k/2}
    fr=[(Fr(-1),Fr(0))]; nodes=[]
    for d in range(w['depth']):
        nf=[]
        for a,b in fr:
            m=Fr(a.numerator+b.numerator,a.denominator+b.denominator); nodes.append((m,a,b)); nf+=[(a,m),(m,b)]
        fr=nf
    for m,a,b in nodes:
        be=mp.mpf(w['betas'][str(m)]); s=solve(Q[a],Q[b],mp.mpf(m.numerator)/m.denominator,mp.mpf(1)/m.denominator**2,be)
        if not s: return None,'no root'
        X=mp.matrix([be,be])
        if rule=='near': F=min(s,key=lambda z: mp.norm(z[1]-X)+mp.norm(z[2]-X))
        else: F=s[0] if s[0][0][1][0]>s[1][0][1][0] else s[1]
        Q[m]=F[0]; B[m]=be
    ts=sorted(B); sl=[]
    for tl,tr in zip(ts[:-1],ts[1:]):
        bl,br=B[tl],B[tr]; D=br-bl
        if D<=0: return None,'order'
        fl,fpl=fd(Q[tl],bl); frr,fpr=fd(Q[tr],br); I0=fpr-fpl; I1=frr-fl-fpl*D
        tL=mp.mpf(tl.numerator)/tl.denominator; s_=mp.mpf(tr.numerator)/tr.denominator-tL
        mu0=(I0/D-2-2*tL)/(2*s_); mu1=((I1-(2+2*tL)*D*D/2)/(2*s_))/D**2
        sl.append(min(mu0,1-mu0,mu1-mu0**2/2,mu0/2-mu1))
    return min(sl),'ok'
for f in sorted(glob.glob('/tmp/wk/diagonal/w4/W_D*.json')):
    w=json.load(open(f)); r1=run(w,'near'); r2=run(w,'larger')
    print(f.split('/')[-1], 'claimed',round(w['slack'],6),'| mine nearest-root',mp.nstr(r1[0],8) if r1[0] is not None else r1[1],'| larger-g1 root',mp.nstr(r2[0],8) if r2[0] is not None else r2[1])
