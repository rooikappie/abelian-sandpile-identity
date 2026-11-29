"""Combine runner outputs (any number of rounds in ONE output directory).
Usage: python3 combine.py LAM DEPTH OUTDIR [REFINED_BOXES.json]
PROVED for the whole system iff the PROVED boxes (all results in OUTDIR with this lam/depth and one code
hash) tile the full top-level range [range_lo, range_hi] with no gap.  Coverage is checked exactly on the
float.hex endpoints by a sweep.  Unproved boxes are split in two and written to REFINED_BOXES.json for the
next round (run them with the SAME OUTDIR; a smaller MINW may be needed)."""
import sys, json, os
from fractions import Fraction as Fr
from mvprove import Ctx
lam,d,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
ctx=Ctx(Fr(lam)); R0,R1=float(ctx.P1.beta.lo),float(ctx.P0.beta.hi)
res=[json.load(open(os.path.join(out,f))) for f in os.listdir(out) if f.endswith('.json')]
MODE=os.environ.get('ROOTRULE','1')=='1'   # set ROOTRULE=0 to combine a no-root-rule (both-branch) run
res=[r for r in res if Fr(r['lam'])==Fr(lam) and r['depth']==d and r.get('rootrule',True)==MODE]
codes={r['code'] for r in res}
proved=sorted((float.fromhex(r['box'][0]),float.fromhex(r['box'][1])) for r in res if r['proved'])
unproved=[r['box'] for r in res if not r['proved']]
x=R0; gaps=[]
for a,b in proved:
    if a>x: gaps.append((x,a))
    x=max(x,b)
if x<R1: gaps.append((x,R1))
print(f'lam={lam} depth={d} results={len(res)} proved_boxes={len(proved)} unproved_boxes={len(unproved)} gaps={len(gaps)} code_hashes={codes}')
if not gaps and len(codes)==1:
    print(f'*** PROVED: the depth-{d} system is infeasible at lam={lam} (under the model assumptions; root rule {"ASSUMED" if MODE else "NOT assumed: both branches excluded"}) ***')
else:
    print('NOT PROVEN (yet). Gaps:',[(a,b) for a,b in gaps][:10],'...' if len(gaps)>10 else '')
    if len(codes)>1: print('WARNING: results from different code versions; rerun everything with one version.')
    if len(sys.argv)>4:
        nb=[]
        for a,b in gaps:
            m=0.5*(a+b); nb+=[[a.hex(),m.hex()],[m.hex(),b.hex()]]
        json.dump({'lam':lam,'depth':d,'range':[R0.hex(),R1.hex()],'boxes':nb},open(sys.argv[4],'w'),indent=0)
        print('wrote',len(nb),'boxes covering the gaps to',sys.argv[4])
