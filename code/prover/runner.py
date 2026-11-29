"""Prove one top-level box.  Usage:
   python3 runner.py BOXES.json INDEX MINW OUTDIR [BUDGET_SECONDS] [noroot]
Writes OUTDIR/box_INDEX.json with "proved": true only if mvprove.excl returned True for this box
(= for every top contact beta in the box and every deeper configuration, the depth-d system is infeasible)."""
import sys, json, time, hashlib, os
from fractions import Fraction as Fr
import mvprove
from mvprove import Ctx, excl, STATS
def code_hash():
    h=hashlib.sha256()
    for f in ('ivec.py','adi.py','model.py','mvprove.py','runner.py'):
        h.update(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f),'rb').read())
    return h.hexdigest()[:16]
if __name__=='__main__':
    B=json.load(open(sys.argv[1])); i=int(sys.argv[2]); minw=float(sys.argv[3]); out=sys.argv[4]
    if len(sys.argv)>5: mvprove.DEADLINE[0]=time.time()+float(sys.argv[5])   # optional budget (s): timeout -> proved=false
    if len(sys.argv)>6 and sys.argv[6]=='noroot': mvprove.ROOTRULE[0]=False      # exclude BOTH branches (no root rule)
    os.makedirs(out,exist_ok=True)
    a,b=(float.fromhex(x) for x in B['boxes'][i]); ctx=Ctx(Fr(B['lam'])); d=B['depth']
    STATS.update(leafboxes=0,nodeboxes=0); T=time.time()
    # top level: the tau=-1/2 node between P1 (-1) and P0 (0), restricted to [a,b]; no heuristic abort.
    r=excl(ctx,d,Fr(-1),Fr(0),[],minw,lo=a,hi=b,abort=False)
    res={'lam':B['lam'],'depth':d,'index':i,'box':B['boxes'][i],'proved':bool(r),'rootrule':mvprove.ROOTRULE[0],'minw':minw,
         'stats':dict(STATS),'seconds':round(time.time()-T,1),'code':code_hash()}
    json.dump(res,open(os.path.join(out,f'box_{i}.json'),'w'))
    print(json.dumps(res))
