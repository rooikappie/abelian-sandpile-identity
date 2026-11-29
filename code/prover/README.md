# w5 — rigorous depth-3 exclusion (for Claude Code on Dirk's PC)

## What it proves
`PROVED` means: under the diagonal Ford-patch model (DT waves 1–4; Referee-audited), the **depth-d Farey system
of the level-0 diagonal gap has no solution at the given exact λ**. That is, for every choice of diagonal
contacts β of the Ford patches with denominators reached by depth d (on the physical branch), at least one
interval between consecutive contacts violates the monotone-b moment conditions.

Model assumptions (they are NOT proved here):
- point contacts on the diagonal;
- monotone b with f'' = 2 + 2b;
- Ford Hessians [[1,τ],[τ,1+1/q²]];
- C¹ contact of each child with both Farey parents;
- the physical branch t > 0 (the contact with the inner parent lies below the contact with the outer parent).
  This one is optional. With `noroot` (runner) / `--noroot` (mvprove), the proof instead excludes BOTH solution
  branches of the contact equations: the polynomial branch for t of either sign, and the degenerate branch
  g1 = g1p (`model.child_deg`). Then no root rule is assumed. Combine such runs with `ROOTRULE=0 python3 combine.py ...`.

`not proven` / `proved: false` means **nothing**: the method did not decide, for example because of a time
budget, minw or a cap. It never means feasible or infeasible.

## Files
| file | role |
|---|---|
| ivec.py | vectorised outward-rounded interval arithmetic (numpy float64, one ulp outward per op) |
| adi.py | interval forward-mode AD; used for mean-value enclosures |
| model.py | exact P0, P1 at rational λ; the child in **polynomial form** (no square roots); the four division-free moment constraints |
| ident.py | sympy proof of the identity N(g1_pole) = 0 that makes the child polynomial |
| mvprove.py | branch and bound over the Farey tree (one 1-D problem per node; leaves vectorised) |
| prove.py | older version without mean-value forms (slower; kept for cross-checks) |
| mkboxes.py, runner.py, combine.py | parallel pipeline |
| selftest.sh | fast test mode |

## Fast test (here: ~5 min on 2 cores)
`bash selftest.sh`. Expected output:
- the identity check prints "N(pole) = 0";
- depth 1: PROVED at 0.5189 and 0.5212, not proven at 0.52;
- depth 2: PROVED at 0.5196 and 0.5202, not proven at 0.52;
- depth 3: PROVED at 0.5201, not proven at 0.51995 (a control at a λ where a rigorously checked witness exists);
- the pipeline ends with `*** PROVED: the depth-2 system is infeasible at lam=0.5196 ***`.

If any control at a feasible λ ever prints PROVED, there is a bug: stop and report.

## Status here (2 cores)
Depth 3 at 13/25 is **already PROVED here**, twice, with code hash 8fde3dab56505fa1 (CERT_13_25.txt):
- out1325/: with the root rule, 386 s;
- out1325nr/: without it (both branches excluded), 691 s.

Reproduce on the PC with one command each:
- `seq 0 7 | xargs -P 8 -I{} python3 runner.py b1325.json {} 1e-13 outPC 3000`, then `python3 combine.py 13/25 3 outPC`;
- the same with the extra argument `noroot` and `ROOTRULE=0 python3 combine.py ...`.

The PC's real job is depth 4 (below).

## The PC run: depth 3 at λ = 13/25 (exact)
```
cd w5
python3 mkboxes.py 13/25 3 400 b0.json              # 400 top-level boxes (beta of the tau=-1/2 patch)
mkdir -p out1325
# ~10 workers; each box is independent.  BUDGET (seconds) per box: start with 1800.
seq 0 399 | xargs -P 10 -I{} python3 runner.py b0.json {} 1e-13 out1325 1800 > log0.txt
python3 combine.py 13/25 3 out1325 b1.json          # PROVED if no gaps; else writes b1.json covering the gaps
# next round on the gaps only (same OUTDIR!), larger budget:
N=$(python3 -c "import json;print(len(json.load(open('b1.json'))['boxes']))")
seq 0 $((N-1)) | xargs -P 10 -I{} python3 runner.py b1.json {} 1e-14 out1325 7200 > log1.txt
python3 combine.py 13/25 3 out1325 b2.json          # repeat until PROVED or the gaps stop shrinking
```

**The only output that means "proved"** is combine.py printing
`*** PROVED: the depth-3 system is infeasible at lam=13/25 (under the model assumptions) ***`.
combine.py only prints this when three things hold:
1. the proved boxes tile the whole top-level range, checked exactly on the float.hex endpoints;
2. all results carry one code hash, so do not edit any .py between rounds;
3. lam and depth match.

Keep out1325/ and the code together: they are the certificate.

**Validation run first.** Before the 13/25 run, do the same pipeline at λ = 0.5199 (depth 3; proved here in ~90 s on one core) and at 0.51995. 0.5199 must end PROVED. 0.51995 must never PROVE; it has a witness, so it is a control.

**Most important next question for the PC: is the model consistent at depth 4?** At depth 4 my searches found no
feasible point at any λ, and I don't know whether that is the optimizer failing or the window being empty. Run
`python3 mkboxes.py LAM 4 400 b4.json` for LAM = 0.51994, 0.51997 and 0.519996, then the same xargs/combine loop
with depth 4 (budget 3600+). Outcomes:
- If depth 4 is PROVED infeasible at every λ of the depth-3 window, the model is inconsistent (some assumption is wrong) and the 13/25 exclusion says nothing about the sandpile.
- If some depth-4 box stays unproved with a large budget, look for a depth-4 witness there (w4/polish.py with D=4).

**Optional: the decisive comparison.** Run 0.51994 the same way (it has a witness, so it must NOT prove). Also try λ slightly above 13/25 (e.g. 0.52001), which should prove more easily than 13/25.

## Soundness-critical points (for the Referee)
1. **Outward rounding.** Every IV op moves lo and hi outward by one ulp, after a round-to-nearest op (ivec.py). Division by an interval containing 0 gives nan, and every exclusion test is `x < 0` / `x <= 0`. That is False for nan, so the box is not excluded.
2. **Child formula** (model.child). It follows from the two contact equations plus the identity N(g1p) = 0 (ident.py, sympy, for parents in mutual contact). The identity holds pointwise for every true parent pair, so evaluating the polynomial formula on boxes gives valid enclosures. Check: chk_float.py reproduces the w4 witness quadratics to 1e−14.
3. **Mean-value form** (mvprove._ub): f(X) ⊆ f(m) + Σ_j f_j(X)(X_j − m_j).
   - f(m) is computed in interval arithmetic at the point m.
   - f_j(X) comes from interval AD over the whole box.
   - X_j − m_j is enclosed outward.
   - The result is intersected with the natural extension using np.fmin, which takes the non-nan bound when only one is nan.
4. **Exclusion** (mvprove.excluded). A box is excluded if:
   - t.hi ≤ 0 for some node on the path (root rule); or
   - D.hi ≤ 0 (ordering); or
   - one of the four constraints has hi < 0 on one of the two intervals adjacent to the new node.
   Coarse-interval exclusions are valid at every depth: fine feasibility implies coarse feasibility.
5. **Recursion** (mvprove.excl): for every box of the new node, the left subtree OR the right subtree must be proved infeasible. This is the negation of max-min ≥ 0.
6. **Heuristics.** `float_feasible`, the caps, minw and DEADLINE can only make a call return False (not proven), never True.
