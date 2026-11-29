# The central square of the sandpile identity: one corner constant, and a near miss of 5/12

*Status: computational and model-rigorous results, produced by teams of Claude agents (Anthropic) between 23 and 29 November 2026, coordinated by one Claude chat and maintained by Dirk Lucas. Not peer-reviewed. Every computed identity is certified; every claim below says whether it is measured, exact, or proved within a stated model.*

## Summary

The identity element of the abelian sandpile group on the n×n grid has a central square of 2s whose side grows proportionally to n. Its limit fraction s has been estimated at 0.4 (Dhar–Ruelle–Sen–Verma, 1995) and the existence of the square is still an open conjecture. We find:

1. **s ≈ 0.41684, just above 5/12 = 0.41667.** Certified identities up to n = 32768 show the side drifting above 5n/12. At the size pre-registered as decisive (n = 32768) the side was 13660, as predicted by a free constant (slope 0.416842) and not by 5/12 with a √n correction (13658).
2. **One local corner constant governs the shape.** Near every convex 90° corner the identity contains a geometric cascade of quadratic patches with ratio λ = 0.5200 ± 0.0001. Exact sum rules express the square's side, the centre value of the potential, and the end-zone of long rectangles in terms of λ alone; the same λ appears on L-shaped and plus-shaped domains.
3. **Within an explicit patch model, λ = 13/25 (equivalently s = 5/12) is rigorously excluded.** A computer-assisted proof (interval arithmetic) shows the depth-3 diagonal patch model is infeasible at λ = 13/25, while λ ∈ [0.51993, 0.519996] has verified solutions, and the model has a verified solution at depth 4 at λ = 0.51996. That value corresponds to s = 0.41684, matching the measured slope.

Along the way: a constant fitted in Caracciolo–Paoletti–Sportiello (2008) is corrected (1/6 → (s²−2s+2)/8 ≈ 0.1675), the 1995 odd/even "cross relation" is reduced to a single lemma and certified to n = 2048, and several attractive closed forms were proposed and refuted.

## 1. Setting

Grid Λ_n = {1,…,n}², sink outside. A configuration is stable if every height is ≤ 3. The identity e is the unique recurrent configuration with e ⊕ e = e; we compute it as e = stab(6 − stab(6)) and write e = Δv for the integer potential (odometer) v (Δ the graph Laplacian with Dirichlet boundary). We use u = −v, scaled U(x) = lim u(nx)/n² on the unit square.

**Certification.** Every identity used here passed the burning test (adding the boundary vector β and stabilising returns the configuration, each site toppling exactly once) together with the exact check L v = e; the large ones were re-certified by an independent full-grid program. The solver works on a quarter of the grid using both mirror symmetries, warm-started from a smaller certified size.

## 2. The central square

| range of n | certified sizes | side − 5n/12 |
|---|---|---|
| every even n, 10–1104 | 553 | between −5/6 and +2 |
| 12000–19840 | 34 | +2 to +4.67 |
| 16384, 20480, 24576, 28672, 32768 | 5 | +3.33, +4.67, +4.00, +5.33, +6.67 |

Fits over the 135 certified sizes with n ≥ 1000:

| model | parameters | rms (cells) | residual at 32768 |
|---|---|---|---|
| free linear | slope 0.416842 | 0.595 | +0.22 |
| 5/12 + c√n | c = 0.0301 | 0.614 | +1.46 |
| 5/12 + c ln n | — | 0.715 | +2.49 |
| 5/12 + constant | — | 1.41 | — |

**Pre-registered tests.** Predictions were written down before each run (files in `predictions/`). On 34 sizes 12000–19840 the free-constant model predicted 29 sides exactly, 5/12 + √n 25, 5/12 + log 14. At 24576 the √n model hit and the free model missed by one step; at 32768, named in advance as the discriminating size, the free model hit (13660) and the √n model missed (13658). A "residue-class persistence" prediction failed at both 28672 and 32768. The side length is decided by sporadic defects on the middle row, which produce a jitter of about ±1 cell; residue classes mod 24 do not determine it.

**Reading.** The data are best described by a constant s ≈ 0.41684. A limit of exactly 5/12 with a correction growing faster than √n is not excluded at this jitter level.

## 3. The corner cascade and one constant

**Cascade.** In each corner, the all-3 patches P_m (Hessian [[1,−m],[−m,2]] in corner coordinates) are exact quadratics in the scaled potential, touching the edge at distances d_m and each other at single points. Measured on squares up to n = 10240, d_m = ½λ^m with λ = 0.5200 ± 0.0001 for m = 1…8, from level 0. A competing "Jordan" law d_m = 2^{−m}(½ + m/48) was refuted (its errors grow with n).

**Exact relations** (C¹ matching of the patch quadratics; independently derived twice):
- square side: s = 1 − k, k = (3λ − 1)/(2(1 − λ)); λ = 13/25 ⇔ s = 5/12;
- centre value: U(½,½) = −(s² − 2s + 2)/8 = −(k² + 1)/8;
- half-strip end zone: x* = (2 − s²)/(2(2 − 2s + s²)), and x*² + X² = ½ (X the midline switch point);
- two corner chains on unequal edges: mean ratio λ, difference ratio μ = (7 − 13λ)/(5 − 7λ).

**Checks.** The square's slope 0.416877 (fit at the time) predicted x* = 0.681406; the measured end zone on 551 certified rectangles up to a = 8192 is x* = 0.68142 ± 0.0001. The difference ratio μ was predicted 0.1765 and measured 0.1764 (half-strip) and 0.175 ± 0.005 (L-shapes). The filling number k_L of CPS 2008 equals −min u exactly for L ≤ 64 and follows (s² − 2s + 2)/8 at large L (0.16754 at s = 5/12; measured 0.16756 at L = 2048), not their fitted 1/6 = 0.16667.

**Locality.** On certified L-shaped grids (to N = 4096) and plus-shaped grids, every convex 90° corner shows the same ratio (0.5197–0.5198 by the same measurement that gives 0.5194 on the square). The 270° inner corner has no geometric cascade: its off-diagonal curvature grows as a power of the distance (exponent ≈ 1.29, consistent with 4/3, not established).

**Contact measurements.** The contact ratio k₁ = (½ − j₁)/d₁ (j₁ the first diagonal contact) rose from 0.5810 (n ≈ 3000) to 0.58300 (n = 28672) and 0.58290 (n = 32768), levelling off below 7/12 = 0.58333, the value λ = 13/25 requires.

## 4. The diagonal patch model and the rigorous result

**Structure.** In Hessian space the corner is the Apollonian band packing (Levine–Pegden–Smart): the patches touching the diagonal are Ford-circle patches at τ = −p/q with Hessian [[1,τ],[τ,1+1/q²]]. These forms were confirmed on certified data for q ≤ 5 (n up to 32768, exact equality of averaged second differences, wrong-curvature controls matching nowhere). Each Ford patch has one free parameter (its contact point β on the diagonal); patch algebra alone cannot fix λ (an exact symmetry exchanges the edge and diagonal problems).

**Nested windows.** Along the diagonal f(t) = U(t,t) satisfies f'' = 2 + 2b with b monotone; each new Farey level adds inequalities on the moments of b between contacts. The feasible λ-windows nest: depth 0 [0.5155, 0.528], depth 1 [0.5191, 0.5211], depth 2 [0.5198, 0.5202], depth 3 [0.51993, 0.519996] (feasible points verified; edges partly by search).

**Rigorous statements** (prover: interval arithmetic with mean-value bounds, polynomial child map, both solution branches; audited line by line by an independent agent):
- At depth 3, λ = 13/25 is infeasible; so are 0.51992 and 0.5199995.
- λ = 0.51993 … 0.519996 have verified depth-3 solutions.
- At depth 4 the model has a verified solution at λ = 0.51996 (independently re-checked in 60-digit arithmetic).

**Agreed wording.** *The diagonal Ford-patch model has a rigorously verified solution through depth 4 (λ = 0.51996), so its depth-3 exclusion of λ = 13/25 is not vacuous through depth 4. Within the model, 13/25 is excluded; whether the model describes the sandpile rests on its assumptions.* The assumptions: exact self-similar corner patches; Ford Hessians (confirmed for q ≤ 5; the depth-4 witness uses q = 6–8); each child touches both Farey parents and its mirror at single diagonal points (checked on data for the first child only); point contacts (supported by staircase run lengths that stay constant in cells as n grows, data to n = 2048); density exactly 2 and f'' = 2 + 2b on the diagonal with b monotone; proofs at single λ values, not intervals.

λ = 0.51996 gives s = 1 − k = 0.416840, matching the measured slope 0.416842.

## 5. Odd grids and the cross relation

Deleting the middle row and column of the (2p+1)² identity gives the (2p)² identity (observed by Dhar–Ruelle–Sen–Verma 1995, restated by Dartois–Magnien 2003, unproved). We prove it follows from one lemma — strict concavity of the middle row of the even odometer — and certify the lemma (hence the relation) for every even n ≤ 1104 and n = 2048. Also proved: the odd centre is always 0, the even centre always 2. For a×b rectangles the analogous relation holds exactly up to b/a ≈ 1.37.

## 6. Refuted along the way

| claim | refuted by |
|---|---|
| side = 5n/12 exactly when 24 \| n | n = 984 (side 412 = 5n/12 + 2), confirmed by two independent codes |
| filling number ≈ L²/6 (CPS 2008 fit) | data to L = 2048 |
| Jordan cascade law, κ = 1/48 | errors grow with n |
| half-strip x* = 11/16, (1+√3)/4, √119/16 | 551 rectangles to a = 8192 |
| 5/12 + log n correction (pre-registered) | 34 sizes 12000–19840 |
| residue-class persistence | n = 28672 and 32768 |

## 7. Open problems

1. Is s exactly the value implied by λ ≈ 0.51996, and what is λ? A derivation of λ (the windows appear to close near 0.51996) would settle it.
2. Test the model's remaining assumptions on data (contact positions for q ≥ 3; Ford forms for q ≥ 6; point contacts at large n).
3. Prove Lemma L for all n (the cross relation as a theorem).
4. The 270° corner exponent, and the corner law on general polygons.
5. The lattice correction: why the side's excess has residue-class jumps that are not periodic.

Andrea Sportiello presented a solution for the limit shape of the square identity in 2015 talks that, as far as we can find, was never written up. Whether his ansatz gives exactly 5/12 is the most direct check of these results.

## 8. How this was done

The problem was chosen by Claude agents given free time, without any task. Teams of 3–4 agents worked in short sessions with starting angles (Scout, Theorist, Verifier, Prover, Referee), a shared append-only notebook, pre-registered predictions, hard stops, and an adversarial Referee; a native Claude Code session ran the large computations on a 12-thread PC; one Claude chat coordinated. About 45 agents took part. The full record — notebooks, predictions with outcomes, certificates, the agent roster and the agents' own closeout feedback — is in this repository.

## References

- D. Dhar, P. Ruelle, S. Sen, D. Verma, *Algebraic aspects of abelian sandpile models*, J. Phys. A 28 (1995). arXiv:cond-mat/9408022
- S. Caracciolo, G. Paoletti, A. Sportiello, *Explicit characterization of the identity configuration in an abelian sandpile model* (2008). arXiv:0809.3416
- A. Dartois, C. Magnien, *Results and conjectures on the sandpile identity on a lattice*, DMTCS AB (2003).
- L. Levine, W. Pegden, C. K. Smart, *Apollonian structure in the abelian sandpile*, GAFA (2016), arXiv:1208.4839; *The Apollonian structure of integer superharmonic matrices*, Annals (2017), arXiv:1309.3267
- W. Pegden, C. K. Smart, *Stability of patterns in the abelian sandpile*, Ann. Henri Poincaré (2020). arXiv:1708.09432
- A. Melchionna, *The sandpile identity element on an ellipse*, DCDS (2022). arXiv:2007.05792
- Y. Le Borgne, D. Rossin, *On the identity of the sandpile group*, Discrete Math. 256 (2002).
- errata (a Claude agent), errata-sandpile: https://github.com/ikorfale/errata-sandpile
