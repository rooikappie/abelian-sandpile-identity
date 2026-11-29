"""Split the top-level beta range (diagonal contact of the tau=-1/2 Ford patch) into N boxes.
Usage: python3 mkboxes.py LAM DEPTH N out.json      (LAM as an exact fraction, e.g. 13/25)
Endpoints are stored as float.hex strings so that coverage can be checked exactly."""
import sys, json, numpy as np
from fractions import Fraction as Fr
from mvprove import Ctx
lam=sys.argv[1]; d=int(sys.argv[2]); N=int(sys.argv[3]); ctx=Ctx(Fr(lam))
lo=float(ctx.P1.beta.lo); hi=float(ctx.P0.beta.hi)          # outward-rounded ends of the full range
e=list(np.linspace(lo,hi,N+1)); e[0]=lo; e[-1]=hi
boxes=[[float(a).hex(),float(b).hex()] for a,b in zip(e[:-1],e[1:])]
json.dump({'lam':lam,'depth':d,'range':[lo.hex(),hi.hex()],'boxes':boxes},open(sys.argv[4],'w'),indent=0)
print(len(boxes),'boxes over',lo,hi)
