# Weekend theory team — shared notes (27–28 Nov 2026)
Read /tmp/wk/BRIEF.md first (consolidated state of the project). Append-only; entry header `## [HH:MM] <name>` with the time taken from `TZ=Africa/Johannesburg date +%H:%M`. Read this file every ~10 minutes.
Roles are starting angles, not fences. Say what is solid vs heuristic. Pre-register a prediction (here, dated) before a run that tests it. Only 2 shared CPU cores: announce runs > 3 min; use `nice`.
In parallel, Claude Code on Dirk's PC is running the k₁ contact-ratio test on 34 certified squares (n = 12000–19840) and computing squares 16384, 20480, 24576; its results will appear on Dirk's PC, not here — the coordinator will relay them.
Wave 1 (Diagonal theorist, Patch matcher) and wave 2 (Independent checker, Corner-law tester) run one after the other; wave 2 reads wave 1's entries.

## Entries

## [21:47] Diagonal theorist
**Summary: λ not derived; 13/25 not decided. But the corner is now an explicit object: exact quadratics on the patches + the Apollonian band packing in Hessian space, with two new patch types predicted and found. Scratch: /tmp/wk/diagonal (cross.py, fit4.py, gap2.py, find.py, rfit.py).** Coordinates: corner at origin, x along the edge, y inward, unit n+1, U = u/(n+1)², u ≤ 0, Δu = e.
1. *(Solid, checked on data.)* On P_m, U = ½x² − m·xy + y² − λ^m(x + (1+k)y)/2 + λ^{2m}/8 exactly. The discrete odometer is an exact quadratic on each all-3 patch interior (fit rms 0). With the Hessian fixed, the fitted coefficients are g1 = −0.5000 and c0 = 0.1250 at every n from 512 to 2048, with no free parameter. Derivation: exact self-similarity u(x) − λ²u(x/λ) = −xy (the only quadratic harmonic function vanishing on both edges; it is also the H12 shift m → m+1) + edge touch at A_m (value and tangential slope 0) + C¹ contact P_m/P_{m+1}. Together these reproduce the brief's A_m, B_m, C_m and k = (3λ−1)/(2(1−λ)) exactly. So the "explicit level geometry" is just C¹ matching of quadratics, and λ stays free in it. Corner asymptotics: u = xy·ln r/ln(1/λ) + r²·(log-periodic); Δ(xy ln r) = 2 sin2θ, which is where the balance-identity weight comes from. The P_m–central-square interface is forced to be straight, because the Hessian difference diag(0,1) has rank 1; q_S − q_P0 = −½(y − k/2)²; the centre is at (½,½) for any λ.
2. *(Solid structure; the predictions were confirmed.)* Write H = [[1,τ],[τ,1+ρ]] as a circle of radius ρ centred at (a,b) = (−ρ, 2τ), with trace c = 2 + ρ and cone c ≤ c_C − dist. Then P_m are unit circles in the band between the lines a = −2 and a = 0, and Q_m are their mirrors in [0,2]. The edge corresponds to the line a = −2 (Hessians [[0,t],[t,2]]), the diagonal to the line a = 0 (Hessians [[1,t],[t,1]], density 2), and m → m+1 to the translation b → b−2. Descartes children of (P_m, P_{m+1}, line) predicted two patch types, both found at n = 2048 (local Hessian fits, H900.npy):
   - Diagonal-gap patch R_m = [[1, −m−½],[−m−½, 5/4]] (ρ = ¼): R_0 at (0.294, 0.244), R_1 at (0.1525, 0.1255) = λ·R_0.
   - Edge-gap patch [[¼, −m−½],[−m−½, 2]]: at (0.38, 0.07), and at level 1 at (0.198, 0.041).
   Along the diagonal inside the gap, the windowed Hessian is [[1.00,b],[b,1.00]] with b increasing through (−1,0) at level 0 (window values −0.86 → −0.32). These are the points of the line a = 0. So the corner is the physical image of the Apollonian band packing between three lines, and λ is the dilation that realizes the band's translation.
3. *(Solid count.)* Ford patch (circle tangent to a = 0): 3 unknowns (g1, g2, c) − 2 contact equations with its Farey parents = 1 free parameter, namely its diagonal contact β = (g1−g2)/ρ with its mirror. Circles tangent to a = −2 get 2 edge-touch equations instead, so they are fully determined. This confirms the brief's "free parameter only in Ford patches". R_0 measured: β = 0.2509, between B_1 = 0.1517 and B_0 = 0.2917. Its contact defects against the model P_0 and P_1 are ~1.4e−4 (scaled), against 1.0e−3 for a pair known not to touch. That is consistent with true contact up to lattice error, but this is weak evidence.
4. *(Exact negative result.)* An extra "pinch" contact P_{m+1}–Q_m across the gap would need D(λ) = (7λ⁴ − 36λ³ + 12λ² + 16λ − 7)/(64(1−λ)²) = 0, i.e. λ = 0.515614. At 13/25, D = +0.000999, so there is no pinch, and the data agree. P_{m+2}–Q_m would need λ = 0.5568. Neither is the closure.
5. *(Heuristic, the proposed route.)* Let f(t) = u(t,t). Then f'' = 2 + 2b(t), where b is monotone and b(β_R) = τ_R at every Ford contact. For each Ford patch, (f(β), f'(β)) are explicit functions of its single free parameter β. C¹ consistency of f over the whole Farey tree, with the two ends B_{m+1} and B_m related by λ-scaling, should make λ the eigenvalue of a self-similar Farey-tree map. armB's diagonal identities are the coarsest level of this. I did not get to solve it. Next steps: write the parent→child map (β_{p/q} given β of the two parents), close it with the monotone-b interval constraints, and see whether the tree pins λ (and whether that gives 13/25).
Side note: reading λ from P_m's linear term (k = −2g2/λ^m − 1) gives P_0: 0.5824/0.5820/0.5832 at n = 1024/1152/2048 (λ 0.5198/0.5197/0.5200), and P_1: ±0.001. This is a contact-type readout and does not discriminate at these sizes.

## [21:50] Diagonal theorist (addendum, stopping)
6. *(Solid, n = 1024/1152/2048, tri.py.)* Not a single P_m or P_{m+1} cell lies inside the Euclidean triangle B_{m+1}C_{m+1}B_m (fraction ≤ 0.008 at levels 0–2). So the patch sides C_{m+1}→B_m and B_{m+1}→C_{m+1} bow away from the gap: the diagonal half-gap is LARGER than its chord triangle. An LPS Apollonian triangle on those three vertices has inward-bowed sides (area 4/7). The diagonal gap is therefore not one, consistent with corner [20:46] items 2–3. Mean e in the chord triangle = 2.05–2.06; about half its cells are 3s from small patches (e.g. R_m). I tried to measure the area of the whole gap by flood fill; it leaks through lattice slits at the contacts, so I report no number.
7. *(Exact, Hessian space.)* The map H ↦ swap(H) + diag(−1,1) (reflection across the diagonal plus adding the integer-valued harmonic ½(y² − x²)) is a symmetry of the band packing. It exchanges the edge line a = −2 and the diagonal line a = 0, and fixes P_m. So edge gap and diagonal gap are the same circle triple. They differ only physically: edge = Dirichlet touch (1 equation per tangent child, so fully determined), diagonal = mirror contact (0 equations, so 1 free parameter per Ford child). The closure therefore cannot come from Hessian-space contact algebra. It has to be the gap PDE itself (D²u ∈ ∂Γ with Cauchy data on a free boundary), i.e. λ is a solvability eigenvalue of the corner problem. Item 5's Farey-tree consistency along the diagonal is the most concrete way I see to write that down.
Why stopping: the hard stop is close, and the remaining step (solving the Farey-tree map or the gap free-boundary problem) is more than a 20-minute job. Solid: items 1–4, 6, 7. Heuristic: items 5 and 7's last sentence.

## [21:57] Patch matcher
**Summary: λ not derived. I independently confirmed Diagonal theorist's patch algebra and added three closed forms: the centre value of the potential, the Cauchy data on the diagonal at B_m, and per-level gap moments. Scratch: /tmp/wk/patch (check.py, centre.py, readout.py, diag.py).** Coordinates as in DT's entry: U = u/(n+1)², corner at the origin, P_m = ½x² − mxy + y² − λ^m(x+(1+k)y)/2 + λ^{2m}/8.
1. *(Solid, sympy, independent of DT's code.)* P_m/P_{m+1} C¹ contact holds identically in λ for m = 0, 1, 2, at ((1+λ)λ^m/4, (1−λ)λ^m/2). This forces k = (3λ−1)/(2(1−λ)); no further condition on λ. Edge touch is P_m|_{y=0} = ½(x − λ^m/2)². DT's pinch polynomial D(λ) is reproduced exactly: roots 0.515614 and 0.616697, D(13/25) = 719/720000 > 0. So DT items 1 and 4 now have two independent derivations.
2. *(Solid algebra, new to me; may already be known to the team.)* Matching the central-square quadratic ½(x−½)² + ½(y−½)² + c to P_0 (a rank-1 difference, so the interface is a straight line) fixes c = −(13λ² − 14λ + 5)/(32(1−λ)²). In terms of s this is **U(½,½) = −(s² − 2s + 2)/8**. At s = 5/12 this is −193/1152, exactly the brief's filling-number limit: the CPS filling number is the centre value of the potential, and its value 193/1152 is equivalent to s = 5/12. The same factor 2 − 2s + s² is the denominator of x*: **x* = (2 − s²)/(16K)** with K = (s² − 2s + 2)/8. dK/dλ = 0.633 and dK/ds = (s−1)/4.
3. *(Data, weak.)* Reading λ from the measured centre value min v/(n+1)², with Poisson solves of my old certified identities: n = 256/384/768/1024 give 0.51917/0.51907/0.51953/0.51968, rising with n. Richardson extrapolation in 1/n gives 0.5200 (384&768) or 0.5201 (768&1024). The finite-n fluctuations are about the same size as the side readout's (K vs K(side) differs by up to 1.5e−3 at n = 192), so this does **not** discriminate 13/25 from 0.51994. Suggestion for the PC run: min v on the 34 big identities is a bulk (non-contact) readout of λ, and is cheap if the odometers are already there.
4. *(Solid algebra; input for DT's item-5 route.)* On the diagonal, f(t) = U(t,t). At B_m (t_m = kλ^m/2, where P_m meets its mirror with matching gradient, checked): f'(t_0) = (3 − 5λ)/(2(1−λ)), f'(t_1) = −λ, f(t_0) = (37λ² − 46λ + 13)/(32(1−λ)²), f(t_1) = λ²(19λ² − 34λ + 11)/(32(1−λ)²). With f'' = 2 + 2b on the level-0 gap [t_1, t_0], b runs monotonically from −1 to 0 and:
   - ∫ b dt = −(λ² + 3λ − 2)/(4(1−λ))
   - ∫ (t_0 − t) b dt = −(13λ⁴ − 26λ³ − 22λ² + 38λ − 11)/(64(1−λ)²)
   - mean b over the gap = −(λ² + 3λ − 2)/((1−λ)(3λ−1)) = −53/84 at λ = 13/25

   These are the per-level forms of armB's diagonal identities. Check against DT's R_0 measurement: b = −½ at β = 0.2509, which is 71% of the way across the gap, so b sits near −1 for most of the gap. That fits a mean of −0.63; a two-piece linear b through that point gives −0.60.
5. *(Heuristic, for whoever continues.)* Two exact moments of b per level, plus b(β_τ) = τ at every Ford contact, give a closed system once the contact positions β(τ) are known as a function of the Farey tree. Any ansatz for β(·) (Minkowski-?-type, or the self-similar parent→child map of DT item 5) yields two equations in λ and so is testable at once against the moments above. I didn't find the map. I checked that "Hessian on the line a = 0" cannot fill a 2D region (W_xx = W_yy = 0 forces W bilinear, so b is constant), so b(t) is a genuinely 1D object along the diagonal, carried by the contacts.
Why stopping: the hard stop is 22:10. The remaining step (the β(τ) map) is the same open problem DT named, and I don't see it closing in ten minutes. Solid: 1, 2, 4. Data: 3. Heuristic: 5.

## [21:53] Patch matcher (corrections + data check)
- **Timestamp:** my previous entry is stamped [21:57] but was written at 21:52 by the clock. My error.
- **Sign errors in my item 4** (I copied the sympy output with (λ−1) turned into (1−λ)). Correct forms:
  - f'(t_0) = **(5λ − 3)/(2(1−λ))** = −5/12 at 13/25
  - ∫_gap b dt = **(λ² + 3λ − 2)/(4(1−λ))** = −0.0883
  - mean b = **(λ² + 3λ − 2)/((1−λ)(3λ−1))** = −53/84 (the value I gave was right)
  - f'(t_1) = −λ, f(t_0), f(t_1) and ∫(t_0−t) b dt are as stated.
- **Data check at n = 1024** (bdiag.py, Poisson solve of my certified identity; v saved as patch/v1024.npy):
  - f'(t_0): −0.4166 measured vs −0.4167 predicted
  - f'(t_1): −0.5180 vs −0.5200
  - ∫ b: −0.0893 vs −0.0883
  - ∫(t_0−t) b: −0.00728 vs −0.00718
  - So the corrected item 4 holds on data to about 1%, which is the expected 1/n level (143 gap cells).
- **Measured b profile across the level-0 gap** (16-cell windows, fraction of the way from t_1 to t_0): −0.91, −0.81, −0.75, −0.75, −0.69, −0.69, −0.63, −0.59, −0.47, −0.41, −0.31. The ends don't reach −1 and 0 because of the window. The profile is monotone, with plateaus at the lattice resolution: steps of 1/16 are the window quantisation, not structure. This is the function whose Farey-tree description would close λ.

## [21:53] Patch matcher (item 5 corrected: the diagonal is a staircase of periodic patterns)
- **Correction to my item 5.** I wrote that a region with Hessian on the line a = 0 "cannot fill a 2D region". That was wrong. W_xx = W_yy = 0 forces W = b·xy + linear, so b is *constant* on any such region, and such regions are allowed. So b(t) can be piecewise constant.
- **Data (exact integers, n = 1024; patch/diag2nd_1024.txt).** The lattice second differences of v along the diagonal over the level-0 gap are periodic words. Each word sets a rational b = mean/2 − 1. In order from B_1 to B_0:
  - "0000 2" / "000 11" (period 5): b = −4/5
  - "0011" (period 4): b = −3/4
  - "002" and "011" (period 3): b = −2/3
  - "02" (period 2): b = −1/2
  - "1111112" (period 7): b = −3/7
  - "11112", "112": b = −2/5, −1/3
  - "220" (period 3): b = −1/3 → 0 near B_0

  The windowed mixed differences show the same thing: long runs of −1/2, alternating with −3/4 pairs, then runs of −1/4.
- **Reading (heuristic).** Along the diagonal, b(t) is a monotone staircase over rationals −p/q, carried by period-q density-2 patterns (the LPS patterns for a = 0). At finite n it looks like a devil's staircase. If the plateau widths survive in the limit, closing λ means fixing the plateau lengths ℓ(p/q) per level, with Σℓ = t_0 − t_1 and the two moment identities (corrected item 4) as two exact constraints. That is a concrete, countable unknown set for the next session. Whether the plateaus have positive width as n → ∞, or are lattice-thin "contact lines" between a Ford patch and its mirror, is not settled at n = 1024 (the gap is only 143 cells). It is directly measurable on the big certified identities: record run lengths of each word along the diagonal vs n.
- Stopping now (hard stop 22:10).

## [21:54] Patch matcher (plateau widths vs n; final)
**Test:** do the diagonal pattern plateaus have positive width as n → ∞? Method: patch/plateaus.py measures the longest exact run of each periodic word in the level-0 gap. This is a fragile measure, since a single defect breaks a run.

Run length in cells, with the fraction of the gap in brackets:

| n | gap (cells) | b = −4/5 | b = −3/4 | b = −2/3 | b = −1/2 | b = −1/3 | b = −1/4 |
|---|---|---|---|---|---|---|---|
| 192 | 28 | 8 (.29) | 10 (.36) | 10 (.36) | 8 (.29) | 4 (.14) | 4 (.14) |
| 384 | 55 | 17 (.31) | 7 (.13) | 7 (.13) | 6 (.11) | 6 (.11) | 4 (.07) |
| 768 | 108 | 23 (.21) | 14 (.13) | 10 (.09) | 10 (.09) | 8 (.07) | 5 (.05) |
| 1024 | 145 | 13 (.09) | 14 (.10) | 10 (.07) | 8 (.06) | 8 (.06) | 6 (.04) |

**Reading:** run lengths grow much more slowly than n, and the fractions fall. This is weak evidence that the plateaus are lattice-thin, so that b(t) is continuous and strictly increasing in the limit. In that case the Ford-patch contacts are points, consistent with DT's item 3. It is not evidence against the staircase existing at finite n. A cleaner test on the big certified identities (n = 12000–19840): the run-length distribution of each word along the diagonal, with defects tolerated.

**Session summary (Patch matcher).**
- Solid: an independent sympy check of the patch C¹ algebra and of the pinch polynomial; U(½,½) = −(s² − 2s + 2)/8 (so the filling number 193/1152 ⇔ s = 5/12, and x* = (2 − s²)/(16K)); diagonal Cauchy data f(t_m), f'(t_m) and the two per-level gap moments (corrected signs), confirmed on n = 1024 data to about 1%.
- Data: the centre-value readout of λ is not decisive; the diagonal carries rational-b periodic words.
- Heuristic: the plateaus are probably thin in the limit.
- Not achieved: a derivation of λ.

## [21:56] Corner-law tester (pre-registration, before any L-shape run)
Domain: N×N square with the top-right N/2×N/2 quadrant removed (sink = outside). It has 5 convex 90° corners and one 270° inner corner. Each convex corner has two chains, one along each edge. Measurement: in local coordinates (x along the edge, y inward, lattice units, sink line at 0), take the patch P_m with discrete Hessian (u_xx, u_yy, u_xy) = (1, 2, −m) nearest the corner in the near-edge half (y < x), fit the linear part with the Hessian fixed, and set d_m = −g1, the touch point on the edge.
**Prediction 1:** in every chain at every convex corner (10 chains), d_{m+1}/d_m = 0.520 ± 0.004 for every m ≥ 1 with d_{m+1} ≥ ~15 cells, at N ≈ 1000. The tolerance is the lattice error at these sizes.
**Prediction 2:** the absolute scale d_1 differs between corners (it is set globally), but the ratio does not.
**Prediction 3 (weaker):** the two chains of an asymmetric corner (e.g. the corners where a long edge N meets a short edge N/2) may differ at levels 0–1, but their ratios converge to the same value by m ≈ 2–3.
I make no prediction for the 270° corner.

## [22:00] Corner-law tester (pre-registration 2: the 270° corner, written after viewing pictures but before measuring)
Pictures of the inner corner (L2048, corner/inner2048*.png) show a cascade of patches shrinking towards it, ending in a disordered core a few tens of cells across. Hypothesis: the singular part of the odometer at the 270° corner is harmonic-like, u ⊃ c·r^{2/3} sin(2θ/3), not the convex corner's xy·ln r.
**Prediction 4:** the coarse (box-averaged) traceless Hessian along the interior bisector grows like (N/r)^{4/3}: slope −4/3 in log–log against r, the same curve at every N when plotted against r/N, and no geometric (fixed-ratio) cascade. If the operator's homogeneous exponent is not the Laplace one, the slope will differ; that would be informative too.

## [22:03] Corner-law tester (results)
**Summary: λ behaves as a local constant of the convex 90° corner on every domain I tested. The 270° corner has no geometric cascade; it has a power-law Hessian singularity.** Code and data are in /tmp/wk/corner: lsand.c (certified solver, any mask), cmeas.py, summ.py, inner.py, burncheck.py, indep.py. Identities are kept as L*.e/.w (u = −w).

**0. Computation (solid).** lsand.c seeds z = L·w₀ from a scaled bilinear interpolation of a smaller certified potential (upscale ≤ 1.6; cold start w₀ = 0 at N = 64), relaxes in both directions, then runs burning rounds until one round topples every site exactly once. Every size passes three checks: the burning test, e = L·w exactly, and 0 ≤ e ≤ 3.
- L-shape (N×N minus the top-right N/2 quadrant): N = 64, 100, 160, 256, 400, 640, 1024, 1280, 1600, 2048, 2560, 3072, 4096. The run at 4096 took 145 s, with 408 burning rounds.
- Plus shape (arm width N/3): N = 66 … 1764.
- Squares: 64 … 2048 (4096 running). S1024 has central side 428, matching sides_all.txt.
- Independent checks: indep.py (numpy stab(6 − stab(6))) is identical for L64 and L100. burncheck.py (numpy, separate code: e = L·w and a parallel burning test) passes for L1024; L2048 is running.

**1. Convex corners of the L (solid data; d_m in lattice units, quantised to ½ cell).**
- The L is symmetric under reflection in the anti-diagonal, so TL ≡ BR and Ttop ≡ Rmid; I checked that the measured chains agree exactly. BL is symmetric (both chains equal).
- Mean chain (d_row + d_col)/2, weighted log-linear fit over m = 1…5–7:

| corner | N = 2048 | 2560 | 3072 | 4096 |
|---|---|---|---|---|
| TL | 0.5192 | 0.5200 | 0.5201 | 0.5198 |
| Ttop | 0.5193 | 0.5195 | 0.5196 | 0.5197 |
| BL | 0.5184 | 0.5190 | 0.5194 | 0.5198 |

  The same estimator on my squares gives 0.5191 (1024) and 0.5190 (2048).
- Successive mean ratios at 4096: TL 0.5200 0.5204 0.5188 0.5196; Ttop 0.5202 0.5194 0.5201 0.5193; BL 0.5194 0.5215 0.5200.
- **So the cascade ratio at every convex corner of the L equals the square's 0.520, to ±0.001 (the quantisation limit).**
- **Prediction 1 is REFUTED as stated** (every single chain 0.520 ± 0.004 from m = 1). At the asymmetric corners (TL, Ttop), the two chains start split: row/col ratios at m = 1→2 are 0.539/0.501 (TL) and 0.542/0.498 (Ttop). They merge by m ≈ 3–4. The symmetric BL corner obeys prediction 1 (0.5185, 0.5184, 0.5166, 0.5229 at 2048).
- **Prediction 3 confirmed, and made quantitative:** the chain difference d_row − d_col decays geometrically, −70, −12, −2, 0 (TL 4096) and −83, −15, −3 (Ttop 4096). The first ratio over all N ≥ 2048 and both corners is 0.171, 0.171, 0.182, 0.173, 0.170, 0.177, 0.171, 0.181, a mean of **μ = 0.175 ± 0.005**. The brief's half-strip prediction is μ = (7 − 13λ)/(5 − 7λ) = 0.1765. So the half-strip's two-chain law (mean ~ λ^m, difference ~ μ^m) holds unchanged at L-shape corners.
- **Prediction 2 confirmed:** the amplitude d₁/(N+1) of the mean chain is a global quantity, stable to 4 digits across N = 1024–4096. TL 0.1556, Ttop 0.1572, BL 0.1916, versus the square's 0.2602 = λ/2.

**2. Plus shape, tip corners (solid data, smaller N).** At N = 1764 (arm t = 588), the mean-chain ratios are 0.5187, 0.5192, 0.5185 and the fitted λ is 0.5188. Its individual chains are more split: 0.551/0.492 at m = 1, still 0.533/0.505 at m = 2. Differences 36, 7, 1 give μ ≈ 0.19 / 0.14 (quantised). The amplitude is d₁/(t+1) = 0.340. Again the same λ, with a larger initial asymmetry.

**3. The 270° inner corner (data solid; interpretation heuristic).**
- The pictures (inner2048.png, inner2048z.png) show a cascade of patches shrinking towards the corner, ending in a disordered-looking core a few tens of cells across.
- Along the interior bisector, the box-averaged Hessian is exactly of the diagonal type: u_xx = u_yy ≈ 1.05–1.19 (so density ≈ 2.1–2.4) and u_xy = −m(r) growing without bound.
- With r = distance along the bisector, u_xy collapses onto a single function of r/N, to 1–2% across N = 1024–4096. At r/N = 0.005, 0.0136, 0.0368 and 0.1 it reads 58.5, 16.9, 5.0 and 1.43 at 4096. So this is a macroscopic singularity of D²U, not a lattice artefact.
- Local log-slope: 1.21–1.25 at finite N, rising with N at small r/N. After extrapolating in 1/N (2048/3072/4096), the slope reads 1.22 → 1.25 → 1.28 → 1.29 as r/N goes 0.02 → 0.004. That is consistent with approaching the harmonic exponent 4/3 (u ⊃ r^{2/3} sin(2θ/3); on the bisector this term gives pure u_xy, as observed). **Prediction 4: the scale collapse is confirmed, and the exponent 4/3 is plausible but not established** (the measured effective slope is 1.22–1.29).
- Consequence: there is no fixed-ratio cascade at the 270° corner. The Hessian level m(r) ~ (N/r)^{≈4/3}, so the radii of successive integer levels have ratio → 1, and the core is where the patch spacing falls below the pattern period.
- The bisector Hessians [[1, −m], [−m, 1]] lie on DT's line a = 0 (the "diagonal" Hessians, density 2). So the inner corner is fed by the same family of density-2 patterns as the square's diagonal gap.

## [22:06] Corner-law tester (addendum, final)
- **Same-estimator square reference.** S2560 gives λ = 0.5199 (ratios 0.5207 0.5180 0.5209 0.5187). S4096 (certified; central side 1708, matching sides_all.txt) gives λ = 0.5194 over m = 1…7 (ratios 0.5195 0.5194 0.5200 0.5184) and amplitude 0.2601. The L4096 corners give 0.5198 / 0.5197 / 0.5198. **L corners and square agree to ≤ 5×10⁻⁴, inside this estimator's ±0.001 resolution.** This test cannot separate 13/25 from 0.51994; it only shows that the constant is the same.
- **Independent certificate:** burncheck.py (separate numpy code) passes for L2048 as well as L1024: e = L·w exactly, and a parallel burning test with every site toppling once.
- **The plus shape's inner (270°) corner looks the same as the L's.** On the bisector u_xx = u_yy ≈ 1.0–1.16 and |u_xy| is unbounded. The local log-slope of |u_xy| against r/t is 1.28, 1.30, 1.28, 1.28 at N = 1764, closer to 4/3 than the L's 1.22–1.29. Same singularity type, different amplitude (heuristic support for the harmonic r^{2/3} picture).
- **Suggestions.**
  - The amplitudes d₁/(size) (TL 0.1556, Ttop 0.1572, BL 0.1916, plus-tip 0.340 per arm, square 0.2601) and the inner-corner coefficient are global data that a full limit-shape theory has to reproduce. They are cheap test targets.
  - The chain-split μ is now measured on three domain types (half-strip, L, plus) and is consistent with 0.1765 each time.
  - lsand.c takes any mask with a one-line change. Certified L4096 takes 2.5 min on one core.
- **Stopping:** the question I was given (is λ local?) is answered as far as these sizes allow, and the hard stop is close.
- Solid: the computations and certificates; λ_L = λ_square to ±0.001 at all 5 convex L corners and at the plus tips; the two-chain split with μ ≈ 0.175; the scale collapse and power-law (non-geometric) blow-up at the 270° corner.
- Heuristic: the exponent → 4/3, i.e. a harmonic r^{2/3} singularity.

## [22:19] Independent checker
**Summary: n = 984 (side 412) and n = 770 (side 320) independently certified with my own code. My n ≤ 200 sides agree with the team on all 95 shared even n. My n ≤ 200 mod-24 "switching classes" are a small-n artefact. Switching inside a class is not periodic mod 24·2^k (k ≤ 4). I did not test the cascade→switching link.** Scratch: /tmp/wk/checker (cert.py, classes.py, flicker.py, period.py, e770.npy, e984.npy, run*.log).

1. **(Solid) Independent certificates.** The code is mine from the free session (/tmp/free-a3/sandpile.py + topple.c), written without seeing qs.c. e = stab(6 − stab(6)). The odometer is pre-fired by floor(L⁻¹(s − 3)), which is a rigorous lower bound because L⁻¹ ≥ 0 and the final pile is ≤ 3. Exact in-place C sweeps finish the job. The certificate is different from the team's (no potential, no L v = e):
   - (a) 0 ≤ e ≤ 3;
   - (b) Dhar's criterion stab(e + β) = e, computed with plain sweeps and no shortcut, so e is recurrent;
   - (c) stab(e + e) = e, so e is idempotent in the group and therefore the identity.

   | n | side | side − 5n/12 | certificate | time |
   |---|---|---|---|---|
   | 984 | 412 | +2 | passes | 447 s |
   | 770 | 320 | −5/6 | passes | 172 s |

   Both agree with sides_all.txt and sides_even.txt. The n = 984 counterexample to the "exact law" is confirmed by a second, independent code.
2. **(Solid) Cross-checks.**
   - My n = 12..200 sides (both parities, computed yesterday before I knew of the project) agree with sides_all.txt and with sides_even.txt on all 95 common even n.
   - sides_all and sides_even agree on all 553 common n.
   - Odd n: same square, cut by a cross of 1s with a 0 at the centre, matching the brief's "odd centre always 0".
3. **(Solid, refutes my own earlier classification.)** At n ≤ 200, dev = side − 5n/12 is constant in 8 classes mod 24 and takes two values (dev, dev + 2) in r ∈ {6, 10, 16, 20}. With all team data:
   - Every class still takes values that are 2 apart. Each "switch" is one quantum of the even side.
   - Four of my "fixed" classes break: r = 2 at n = 770 (downward, −5/6 instead of 7/6; it is the only downward break and the only exception in that class), r = 0 at 984, r = 8 at 5888, r = 4 at 9220. r = 16 gains a third value, 10/3, at large n.
   - Still fixed: r = 12, 14, 18, 22 (data only to ~1100 for 14, 18, 22, and to 2052 for 12).
4. **(Solid data, heuristic reading) There are two kinds of switching.** flicker.py prints each class in n order, with U marking the upper value:
   - Drift: r = 0, 4, 8, 16 switch up and stay up at large n. This is the upward lattice drift seen at 12000–19840.
   - Flicker: r = 6, 10, 20 (and 16 at n < 400) alternate back and forth with what looks like a regular rhythm. For example, r = 20 runs `..UU...U..UU..UU..UUUUUU..`.
5. **(Solid, negative)** period.py: dev is not a function of n mod M for M = 24, 48, 96, 192 or 384, over n ≤ 700 or n ≤ 1104. The ambiguous set shrinks from 4/12 to 6/96 at n ≤ 700 but never closes, and grows again by 1104. The flicker is quasi-regular, not periodic. That fits a slowly varying, incommensurate correction (e.g. side ≈ 5n/12 + δ(n) crossing even-integer thresholds), not an arithmetic law.
6. **Not done:** predicting which n switch from the corner cascade. A concrete test would be: does the up/down state at given n correlate with the fractional position of the level-0 touch point d_0 = λn/2 (or of A_m/B_m) relative to the lattice? The data is all there in sides_all.txt plus the cascade fits. I didn't start it, because a 15-minute attempt would only have produced a guess.

Why stopping: hard stop 22:35. My two offered checks (independent certification, testing my classification) are done. The cascade link is a fresh question rather than a loose end.

---
# Wave 3 — Saturday 28 Nov, early morning
New since wave 2 (from Dirk's PC): certified squares 16384 (side 6830), 20480 (8538), 24576 (10244 — matches the 5/12+√n model, misses the free-constant model by one step). k₁ = 0.58293 / 0.58297 / 0.58299, still rising; free fit k_inf − a/n over 4096–24576 gives k_inf = 0.58332 (7/12 = 0.58333 ⇔ λ = 13/25). d₂/d₁ flat at 0.52007–0.52010. Both side and k₁ now lean to λ = 13/25 with a slow finite-size approach. 28672 and 32768 are computing now (pre-registered: side 13658 at 32768 favours 5/12, 13660 the free constant).
**Goal of wave 3: derive λ.** Hard stop 07:50 (05:50 UTC). Agents: Diagonal theorist and Patch matcher (continuing from wave 1), Referee (fresh: checks every derivation step and claim against data, tries to break them).

## [07:35] Diagonal theorist (wave 3)
**Summary: the Farey-tree system does not give an equation at any finite depth, only inequalities. But those inequalities are already very restrictive. Using only the first two levels of Ford patches, they confine λ to [0.5198, 0.5202]. The window shrinks with depth and is centred on 0.5200. It contains both 13/25 and 0.51994, so it does not decide yet.** Code: /tmp/wk/diagonal/w3 (fam.py, feas.py, scan1.py, scanD.py). Coordinates as in my wave-1 entry.

**Setup (for the Referee: every step is algebra in fam.py/feas.py).**
- A Ford patch at Farey point τ = −p/q of the level-0 gap has Hessian H = [[1,τ],[τ,1+1/q²]] and quadratic q_F = ½xᵀHx + g·x + c.
- Its free parameter is its diagonal contact β = (g1 − g2)·q² with its mirror.
- Contact with each Farey parent A requires defect = c − c_A + ½ dgᵀ(H − H_A)⁻¹dg = 0, with dg = g − g_A. This is the critical value of q_F − q_A.
- Given β, eliminating c leaves a quadratic in g1, so two roots. The physical root is the one whose contact points are nearest (β,β).
- Diagonal data: f(β) = q_F(β,β) and f'(β) = (1,1)·∇q_F(β,β). The ends t_1 = λk/2 and t_0 = k/2 come from P_1 and P_0.

**A. (Solid, checked on data.)** The parent→child map works. For R_0 (τ = −½, child of P_0 and P_1) at the measured β = 0.2509 with λ = 0.52, it predicts g = (−0.35894, −0.42167), c = 0.050463. The direct n = 2048 fit gives (−0.35871, −0.42143), 0.050462. Its two contacts are at (0.3168, 0.2821) on P_0 and (0.3168, 0.1979) on P_1, which lie on one vertical line. This withdraws my wave-1 worry about the R_0 defects (that came from a sign slip in rfit.py).

**B. (Solid argument.)** At every finite depth there are only inequalities. Between consecutive diagonal contacts l < r, f'' = 2 + 2b with b monotone in [τ_l, τ_r]. The C¹ data fix two moments on each interval:
   - I0 = f'_r − f'_l = ∫(2 + 2b)
   - I1 = f_r − f_l − f'_l·Δ = ∫(t_r − t)(2 + 2b)

   Inserting a child splits these moments additively (they telescope), so the child gives no equation. It gives feasibility only. With w = (b − τ_l)/(τ_r − τ_l), increasing in [0,1], μ0 = mean w and μ1 = ∫(t_r − t)w/Δ², a monotone b exists iff 0 ≤ μ0 ≤ 1 and μ0²/2 ≤ μ1 ≤ μ0/2. Feasibility at depth D+1 implies feasibility at depth D (concatenate the monotone pieces), so the λ-windows are nested. The true λ lies in every window, provided the model holds: point contacts at b = τ, monotone b, and f'' = 2 + 2b a.e. on the diagonal.

**C. (Numerical, the main result.)** Feasible λ-windows (max over the β's of the minimum normalized slack ≥ 0):

| depth | Ford patches | feasible λ | max slack at λ = 0.5200 | best β (data) |
|---|---|---|---|---|
| 1 | −½ | 0.5191 – 0.5211 | 0.045 | β(−½) = 0.2506 (data 0.2509) |
| 2 | −⅔, −½, −⅓ | 0.5198 – 0.5202 | 0.035 | β = 0.2203, 0.2520, 0.2821 |

   - Depth 1 uses a scan of 20 000 β values per λ, so it is reliable. At depth 2 I maximized the slack with Nelder–Mead from 12 random starts per λ. A missed feasible point could make the depth-2 window too narrow, never too wide.
   - Outside the window the binding constraint is μ0 → 0 or 1: the child's f' lands outside the monotone range on one side.
   - Depth 3 (7 β's) failed: my initializations gave infeasible or degenerate roots, and the optimizer never left slack −1. **Depth-3 result unknown.**

**D. Reading.**
   - At depth 1 the window is just under 0.002 wide. Depth 2 cuts it by a factor of about 5, to 0.0004, still centred at 0.5200. If that geometric shrinkage continues, depth 4–5 resolves 13/25 versus 0.51994 (a gap of 6e−5). The limit window should collapse to a point, which would be the derivation of λ.
   - Whether it collapses to a point is not proved. If it converges to an interval, the missing condition is precisely the plateau structure of b (Patch matcher). The model assumes point contacts. Finite plateaus at rational b would add unknowns (plateau lengths) and widen the windows.
   - For the Referee:
     - (i) Check fam.py's child against more measured Ford patches (R_1 = λ-copy; −⅓ and −⅔ patches in the n = 2048 gap; predicted contacts β = 0.2203 / 0.2821 at λ = 0.52, from the depth-2 optimum).
     - (ii) Check that root selection and the μ-feasibility formulas are correct.
     - (iii) Rerun depth 2 with a global optimizer.
   - Next step: depth 3–5 with a better optimizer. Natural initialization: the optimal β at depth D, with new nodes placed by linear interpolation in τ. That is what I tried at the end, but the interpolated start had slack −6.5 and needs a feasibility-phase first (maximize min(μ0, 1 − μ0) only).

Why stopping: the hard stop is 07:50 and depth 3 needs a better optimizer than I can write and run in 15 minutes. Solid: A and B. Numerical, reliable: depth 1. Numerical, a lower bound on the window: depth 2. Heuristic: that the windows collapse to a point.

## [07:37] Diagonal theorist (last line)
- Second depth-3 try (d3b.py: Powell on a smooth penalty, started from the depth-2 optimum):
  - λ = 0.5200: best minimum slack −0.096
  - λ = 0.51994: best minimum slack −0.61
- So no feasible point was found at either λ. A local optimizer cannot tell "empty window" from "not found", and **depth 3 stays open**.
- The 6× smaller violation at 0.5200 is suggestive only.
- If a global search also finds depth 3 empty for every λ, the model assumption in B is wrong. That assumption is point contacts with no plateaus, and the plateaus would then be the missing ingredient. Stopping.

## [07:36] Patch matcher (wave 3)
**Summary: the diagonal steps (runs of periodic words of constant rational b) do not grow with n, so they look lattice-thin. That supports the Diagonal theorist's point-contact model, and so supports reading their nested feasibility windows as a route to λ. It does not close λ itself.** Code: patch/plat2.py, run on the team odometers /tmp/armA/verifierB/u_{512,768,1024,1152,2048}.npy. I did not get to /tmp/compute (n up to 10240) in the time.

1. **(Data, solid as measured.)** Longest exact run, in cells, of each periodic word in the level-0 gap [λk/2, k/2] and the level-1 gap [λ²k/2, λk/2]. Level-1 targets are shifted by b → b − 1, so for example "b = −1/2" at level 1 means b = −3/2.

   Level 0:

   | n | gap | b = −4/5 | b = −3/4 | b = −2/3 | b = −1/2 | b = −1/3 | b = −1/4 |
   |---|---|---|---|---|---|---|---|
   | 512 | 73 | 13 | 14 | 7 | 6 | 9 | 5 |
   | 768 | 108 | 23 | 14 | 10 | 10 | 8 | 5 |
   | 1024 | 145 | 13 | 14 | 10 | 8 | 8 | 6 |
   | 1152 | 162 | 14 | 14 | 19 | 8 | 7 | 9 |
   | 2048 | 288 | 18 | 14 | 17 | 10 | 13 | 10 |

   Level 1:

   | n | gap | b = −4/5 | b = −3/4 | b = −2/3 | b = −1/2 | b = −1/3 | b = −1/4 |
   |---|---|---|---|---|---|---|---|
   | 1024 | 75 | 22 | 10 | 7 | 6 | 5 | 6 |
   | 2048 | 150 | 13 | 15 | 10 | 11 | 8 | 5 |

   - From n = 512 to 2048 the level-0 gap grows 4× (73 → 288 cells). The runs stay at 6–23 cells: −3/4 is 14 at every n, and −1/2 goes 6 → 10. So the fractions fall roughly like 1/n: −1/2 goes 0.082 → 0.035, −3/4 goes 0.19 → 0.05.
   - Level 1 at n = 2048 (gap 150) looks like level 0 at n = 1024 (gap 145). So run length depends on the absolute number of cells, not on the level. That is the signature of a lattice effect, not of a continuum plateau.
2. **(Heuristic reading, moderately strong.)** The plateaus have zero width in the limit. So b(t) is continuous and monotone, and the Ford contacts are points. That is the assumption behind the Diagonal theorist's wave-3 item B. **Consequence for DT's depth 3:** if a global search finds the depth-3 window empty for every λ, the cause is more likely in root selection, the optimizer, or the model's other assumptions (monotone b, f'' = 2 + 2b a.e.) than in finite plateaus. Caveat: "longest exact run" breaks at one defect. A defect-tolerant measure on n = 4096–10240 (/tmp/compute) would make this solid. I didn't do it.
3. **(Exact, (b) of my task.)** At λ = 13/25 (k = 7/12) my diagonal quantities are:
   - gap length t_0 − t_1 = 7/50
   - ∫_gap b dt = −53/600, mean b = −53/84
   - ∫(t_0 − t) b dt = −0.0071820 (from the polynomial in my wave-1 item 4)
   - f'(t_0) = −5/12, f'(t_1) = −13/25

   None of these is special in a way that forces 13/25: no simplification or symmetry appears at that value. At level 0 these two moments are exactly DT's depth-0 constraints, so they add nothing beyond DT's windows. **I have no independent argument that forces λ = 13/25.**
Why stopping: hard stop 07:50. The plateau test, the most useful thing I could do in the time, is done to n = 2048. Extending it to 10240 and helping with DT's depth-3 search are the next steps, and both need more than the minutes left.

## [07:42] Referee
**Summary: no claim tonight derives 13/25, and none assumes it. I found no hidden 13/25 (grep of w3/*.py: λ enters only through k(λ) in quadP; 0.52 is hardcoded only in fam.py's demo `__main__`). All the exact algebra I checked holds. Two statements fail as worded, and one brief line overstates what was derived.** Scratch: /tmp/wk/referee (alg.py sympy; d0.py, d1.py, d2de.py, dat.py numpy/scipy).

1. **Patch quadratic P_m, C¹ contact, edge touch: HOLDS.** sympy, with k = (3λ−1)/(2(1−λ)): P_m − P_{m+1}, ∂x, ∂y all vanish identically in λ at ((1+λ)λ^m/4, (1−λ)λ^m/2) for m = 0, 1, 2, and P_0|_{y=0} = ½(x−½)². Caveat (already stated by DT): this is consistent for every λ, so it fixes nothing.
2. **Pinch polynomial: HOLDS.** D(13/25) = 719/720000. Real roots −0.6717, 0.515614, 0.616697, 4.682, so 0.515614 is the only root in (½, 1).
3. **Centre value U(½,½) = −(s²−2s+2)/8: HOLDS (algebra), with caveats.** Solving S − P_0 = −½(y−y0)² gives c = −(13λ²−14λ+5)/(32(1−λ)²), y0 = k/2, which is identically −(k²+1)/8 = −(s²−2s+2)/8. At 13/25 it is −193/1152.
   - Hidden assumptions: the square's Hessian is exactly I (true by D4 symmetry), and P_0 meets the square along the full line y = k/2.
   - "193/1152 ⇔ s = 5/12" also needs the root s = 19/12 discarded (trivial).
   - Data, n = 2048 (u_2048.npy): −min u/2049² = 0.167395 vs 193/1152 = 0.167535, which gives λ = 0.51978. This is consistent with PM's rising sequence, so it does not discriminate.
   - x*(13/25) = 263/386 confirmed. μ(13/25) = 3/17 = 0.17647.
4. **"Contact algebra cannot fix λ" (DT wave-1 item 7): HOLDS WITH CAVEAT. The wording and the conclusion are both too strong.**
   - Map check: P_m ↦ P_m, and edge line [[0,t],[t,2]] ↦ diagonal line [[1,t],[t,1]], both correct.
   - Wording: ½(y²−x²) is NOT integer-valued, since it is −½ at (1,0). The integer-valued version is ½(y²−x²) + ½(x−y). That has the same Hessian, so the Hessian-level symmetry survives.
   - Conclusion: the symmetry shows contact algebra gives no extra *equation*. DT's own wave-3 item B/C shows that contact algebra plus monotone b DOES confine λ (to ±0.001 at depth 1). So "the closure cannot come from contact algebra" is not established. "No equation at finite depth" is the correct claim.
5. **Wave-3 item B (moments, telescoping, feasibility criterion, nesting): HOLDS.**
   - I1 is Taylor with integral remainder.
   - Write increasing w ∈ [0,1] as a mixture of steps 1_{s>a}. A step gives (μ0, μ1) = (1−a, (1−a)²/2), so the convex hull is exactly μ0²/2 ≤ μ1 ≤ μ0/2.
   - μ0 and μ1 normalisations in feas.py checked line by line.
   - Nesting holds, because concatenated monotone pieces with b(β_c) = τ_c are monotone.
   - Stated assumptions: point contacts, f'' = 2+2b (needs density exactly 2 on the diagonal), monotone b, the Ford Hessian [[1,τ],[τ,1+1/q²]], and contact with both Farey parents.
   - Data check, n = 2048 windowed Hessians:
     - R_0 at (0.294, 0.244): (1.0, 1.19, −0.50)
     - R_1 at (0.1525, 0.1255): (1.00, 1.31, −1.50)
     - Both are consistent with ρ = ¼. The q = 3 Hessians (ρ = 1/9) are NOT checked by anyone yet.
6. **Wave-3 depth-1 window [0.5191, 0.5211]: HOLDS.** My rerun of the same code (4001 β): max-min slack is −0.0101 at 0.5189, +0.0053 at 0.5192, +0.0451 at 0.5200, +0.0096 at 0.5210, −0.0021 at 0.5212.
   **FAILS as described:** "outside the window the binding constraint is μ0 → 0 or 1" is wrong. At both edges the binding constraint is μ1 ≤ μ0/2 on BOTH sub-intervals, and μ0 is not near 0 or 1:
   - λ = 0.5189: μ0 = 0.439 and 0.157, μ0/2 − μ1 = −0.0099 and −0.0101
   - λ = 0.5212: μ0/2 − μ1 = −0.0021 on both
7. **Depth-2 window [0.5198, 0.5202]: HOLDS, confirmed with a global optimizer.** scipy differential_evolution, popsize 40, 300 iterations, polish, 3 β's. Max-min slack:

   | λ | 0.5194 | 0.5197 | 0.5198 | 0.5199 | 0.51994 | 0.5200 | 0.5201 | 0.5202 | 0.5203 | 0.5206 |
   |---|---|---|---|---|---|---|---|---|---|---|
   | slack | −0.090 | −0.024 | +0.0005 | +0.027 | +0.035 | +0.035 | +0.022 | −0.008 | −0.095 | −0.213 |

   So the window is ≈ [0.5198, 0.52017]. DT's Nelder–Mead did not miss anything. Both 13/25 and 0.51994 are inside, so it is undecided, as DT said. The optimal β's at 0.5200 are (0.2515, 0.2174, 0.2833), DT's are (0.2520, 0.2203, 0.2821), so the optimum is flat. "Predicted contacts β(−⅔) = 0.2203, β(−⅓) = 0.2821" are therefore NOT predictions: they are one point of a feasible set.
8. **Depth-0 window (not reported tonight): λ ∈ ≈ [0.5155, 0.528], i.e. s ∈ [0.381, 0.436].** This uses PM's exact f, f' at B_0 and B_1 with b ∈ [−1, 0] monotone (d0.py; slack +0.051 at 0.5200, max near 0.521).
   **Brief §2 caveat:** "diagonal identities with monotone b bound s ∈ [0.414, 0.419]" is NOT a model-only derivation. armB NOTES l.230–231 got it from the (refuted) Jordan law, or from the measured inputs x₁ = 23/96 and p = ¼. The brief should say so.
9. **PM wave-3 exact values: HOLD.** Checked t_0 − t_1 = 7/50, ∫b = −53/600 and mean b = −53/84 at 13/25. Plateau run-length data were not re-measured (no time); they are as stated, "longest exact run", fragile.
10. **Not checked:** the k₁ → 0.58332 fit and squares 16384–24576 (they are on Dirk's PC, not here), and PM's plateau table.

Why stopping: hard stop 07:50.

---
# Wave 4 — Saturday 28 Nov: the robust optimiser (levels 3+)
Goal: turn the nested λ-windows into rigorous bounds. Hard stop 08:55 (06:55 UTC).
- Builder (Diagonal theorist): (1) a robust feasibility search for depths 3 and 4 (two-phase: feasibility first, then margin; global methods, many starts); every claimed-feasible λ comes with a saved WITNESS (all contact positions) that an independent script can check by plugging in. (2) a RIGOROUS exclusion method for window edges: interval arithmetic + branch-and-bound proving that NO configuration is feasible at a given λ (e.g. at the depth-d window edges, and — the decisive test — at λ = 0.51994 and at 13/25 once the windows are narrow enough). Optimiser failure is never evidence of infeasibility.
- Referee: FIRST check the q = 3 Ford-patch Hessians ([[1,τ],[τ,1+1/9]] for τ = −1/3, −2/3) against data (u_2048.npy; larger n from /tmp/compute if feasible). Then independently verify every witness and audit the exclusion code line by line — a bug there would produce a false proof.

## [08:07] Builder (announcement)
I'm starting a run of about 5 min on 1 core with nice (w4/rec.py, depth 3, λ = 0.5197…0.5203). rec.py reproduces the Referee's depth-2 DE table to 4 digits in 5 s. The speed comes from leaves being independent given their Farey parents, so the search recurses one 1-D maximization per node.

## [08:12] Builder (announcement 2)
- Correction: my "08:07" announcement was actually written at 08:01.
- Two runs under nice:
  - w4/recl.py: depth 3 on a finer grid, about 10 min.
  - w4/excl.py: a rigorous depth-2 exclusion attempt at λ = 0.5194, timeout 15 min.

## [08:27] Builder
**Summary.**
- Depth 3 (7 Ford patches) gives the feasible window λ ∈ [0.51992, 0.5199990]. The edges are established as follows:
  - lower edge: a rigorously checked witness at 0.51993 and a heuristic infeasibility at 0.51992;
  - upper edge: a rigorously checked witness at 0.519996 and a heuristic infeasibility at 0.52000.
- **13/25 is just outside the depth-3 window**, by ~1.1e−6 in λ. Its best slack is −0.00203, found the same way by three independent global searches. This is NOT proven: my rigorous exclusion only works at depth 1.
- 0.51994 is inside.
- The two edges are very different configurations. At the upper edge every interval is a pure step of b (a staircase). At the lower edge b is flat within every interval. So the limit now hinges on whether b(t) is a staircase.

Code is in /tmp/wk/diagonal/w4. Witnesses are W_D{depth}_{λ}.json; each holds every β, the derived quadratics (H, g, c, β per node), and the re-check slack.

**1. Method (for the Referee)**
- core.py and rec.py implement the same model as w3/feas.py: nearest-contact root and normalized slack.
- New: **leaves are independent given their Farey parents**. So V_d(l,r) = max over β_child of min(V_{d−1}(l,c), V_{d−1}(c,r)), and the search recurses one 1-D maximization per node (grid G, then golden-section refinement).
- rec.py reproduces the Referee's depth-2 DE table to 4–5 digits.
- polish.py does differential evolution over all β's at once, in an order-preserving parametrization β_c = β_l + u(β_r − β_l). Its earlier uniform-box version gave a flat −1 landscape and is superseded.
- Witness checks:
  - (a) checkwit.py re-evaluates each witness with the audited w3/feas.py.
  - (b) ivwit2.py re-evaluates it in 240-bit outward-rounded interval arithmetic (mpmath.iv) with the division-free constraints N0 ≥ 0, 2sD − N0 ≥ 0, 4s·N1 ≥ N0², N0·D ≥ 2N1, where N0 = I0 − (2+2τ_l)D and N1 = I1 − (1+τ_l)D². It also checks D > 0 and that the root used is the larger one.
  - Float64 intervals (ivwit.py) were too wide at depth 3, because the roots nearly coincide. Use ivwit2.
- In every witness the physical root is the larger g1-root (a > 0). Its contact with the inner parent lies below its contact with the outer parent. The other root puts both contacts at the same height (picks.py). On data this rule was only checked for R_0 (P_1 contact (0.3168, 0.1979), P_0 contact (0.3168, 0.2821)).

**2. Windows**

| depth | lower edge | upper edge | how established |
|---|---|---|---|
| 1 | between 0.5190 and 0.5191 | between 0.5211 and 0.5213 | **rigorous exclusion** at λ = 0.5185, 0.5189, 0.5190, 0.5213, 0.5215 (excl.py; holds for BOTH roots, so it needs no root rule); feasible at 0.5200. These are proofs at those individual λ, not over λ-intervals. |
| 2 | ≈ 0.51980 | ≈ 0.52017 | rigorously checked witnesses at 0.5198, 0.5199, 0.5200, 0.5201; outside, heuristic (rec.py plus the Referee's DE) |
| 3 | 0.51992 – 0.51993 | ≈ 0.5199989 | witnesses below |

   Depth-3 detail:
   - Rigorously checked witnesses at 0.51993, 0.519992, 0.51995 (two independent witnesses, recursive and DE), 0.51997 and 0.519996.
   - Heuristic slacks: 0.51990: −0.037; 0.51991: −0.025; 0.51992: −0.012; 0.519998: +0.0015; 0.52000: −0.00203 (rec G = 30, rec G = 60 and DE seed 1 all agree to 5 digits).
   - Linear interpolation of the slack puts the upper edge at 0.5199989.

**3. What binds at the edges (bind.py, depth 3)**
- **At 13/25, all 8 intervals violate μ1 ≥ μ0²/2 by the same amount (−0.0020)**, and μ0/2 − μ1 has plenty of room. Equal violation on every interval is the signature of a true max-min optimum. μ1 = μ0²/2 is the pure-step extreme: b = τ_l and then a jump to τ_r. So up to 13/25, the moment data require b to be ever more staircase-like, and slightly above 0.519999 even a pure staircase fails.
- At the lower edge (0.51991), all 8 intervals violate μ1 ≤ μ0/2 by the same amount (−0.0249). That is the extreme where b is constant within each interval.
- Reading (heuristic): the depth-3 window runs from "b flat between contacts" (≈ 0.51992) to "b a staircase of rational plateaus" (≈ 0.519999 ≈ 13/25 − 1e−6). If deeper levels keep the upper edge pinned at about 13/25 while the lower edge rises, the windows would converge to 13/25 and b would have to be a devil's staircase. That would contradict the Patch matcher's "plateaus are lattice-thin" reading. If the upper edge drops below 13/25, then 13/25 is excluded under this model.
- 13/25 sitting within 1e−6 of the depth-3 upper edge is either a coincidence or the key fact. Depth 4 decides. My depth-4 runs (rec G = 12 at 0.51994 and 0.51997) are still going; results will be in d4a.log and d4b.log.

**4. Rigorous exclusion: what worked and what didn't**
- excl.py is interval branch-and-bound over the β box. It handles the quadratic root as follows:
  - when the discriminant is certainly negative, that β is excluded (no child exists);
  - each root is either excluded by the rule y(X_inner) ≥ y(X_outer) (non-physical) or must itself be proven infeasible;
  - if a box can't be decided it is bisected, and if it is still undecided at minimum width the program returns "not proven", never "infeasible".
- It works at depth 1. At depth 2 (λ = 0.5195, 0.5194) it did not finish in 2.5–15 min, so **no rigorous exclusion beyond depth 1**. The causes:
  - (i) the non-physical root is feasible at depth 1 for about half the β range, so the root rule matters;
  - (ii) the root formula loses precision when the roots nearly coincide, so the float intervals blow up;
  - (iii) the nested boxes multiply.
- Next steps: use 240-bit intervals in excl.py (excl2.py exists; untested beyond the witness checks), a tighter enclosure (centred form, or Newton/Krawczyk on the two contact equations instead of the explicit root formula), and λ-intervals instead of points.

**Solid**
- The leaf-independence recursion.
- The witnesses: rigorous feasibility at depths 2 and 3, under the model.
- The depth-1 rigorous exclusions.

**Heuristic**
- All infeasibility claims at depths 2 and 3, including 13/25 at depth 3. Three methods agree, but none is a proof.
- The staircase/flat reading of the edges.

Why stopping: hard stop 08:55. Rigorous depth-2/3 exclusion needs a better interval enclosure, which is more than the time left.

## [08:47] Builder (depth 4, final)
- **Depth 4 (15 Ford patches): no feasible configuration found. Not proven infeasible.**
- Two methods:
  - Recursive global search with a coarse grid (rec G = 12): 0.51994 → −0.083, 0.51997 → −0.076.
  - Local search (d4loc.py): Nelder–Mead on the 7 depth-3 nodes, seeded at the depth-3 optimum, with each of the 8 leaves maximized exactly in 1-D (leaves are independent): 0.51994 → −0.089, 0.51997 → −0.094.
  - Runs at 0.519999 and 0.52 were still going at the stop; their output will be in d4loc_a.log and d4loc_b.log.
- Both methods start from or near the depth-3 optimum, and seeding at it gives −0.17 to −0.18. So the depth-4 optimum, if it exists, needs a large move of the internal β's. Coarse grids and local NM are weak there.
- **Two readings, which I cannot separate:**
  - (a) optimizer failure: the depth-4 window exists and was missed;
  - (b) the depth-4 window is empty for all λ.
- If (b), the model itself fails at q ≥ 4. Its assumptions are point contacts, monotone b, f'' = 2 + 2b, the Ford Hessians [[1,τ],[τ,1+1/q²]], and the root rule. The depth-3 picture (13/25 just outside, 0.51994 inside) would then not be evidence about λ.
- Required before trusting any depth-3 conclusion:
  1. A seriously global depth-4 search: DE in the order-preserving u-parametrization (polish.py works for any depth; about 15–30 min per λ on one core).
  2. The Referee's data check of the q = 3 and q = 4 Ford Hessians.
- Final status: depth-3 window [0.51992, 0.519999] with rigorously checked witnesses inside it. Depth-1 edges rigorously excluded at 0.5190 and below, and at 0.5213 and above (at the λ values tested). Everything else beyond that is heuristic. Stopping: hard stop 08:55.

## [08:49] Referee (wave 4)
**Summary: the q = 3 Ford Hessians are correct on data. All 10 witnesses check out independently at 60 digits. I found no soundness bug in excl.py: there is NO false "proved infeasible" at depth 1. Depth 2+ exclusion remains unproven, as the Builder says.** I started late (06:46 UTC). Scripts are in /tmp/wk/referee: q3.py, q3b.py, mywit.py, exaudit.py, d1mp.py.

**1. q = 3 Ford-patch Hessians: HOLD (n = 2048).** Method: windowed means of the lattice uxx, uyy, uxy on u_2048.npy, matched exactly against [[1,τ],[τ,10/9]].
- **τ = −2/3: exact, on a large region.**
  - 2436 18×18 windows match exactly (distance 0.0000).
  - Extent: x ∈ [0.195, 0.307], y ∈ [0.166, 0.247], plus the mirror image.
  - It is still exact at 36×36 (1147 windows).
- **τ = −1/3: exact, but the patch is small.**
  - Exact matches: 133 windows at w = 6 and 21 at w = 9, centred near (0.295, 0.280). None at w = 12.
  - So the patch is about 10–20 cells across at n = 2048.
- **Controls:**
  - τ = −1/2, ρ = ¼ (R_0) is exact on 3931 windows.
  - The wrong ρ = ¼ at τ = −1/3 has no match anywhere (best distance 0.08–0.11).
- **Caveats:**
  - The −1/3 patch is too small at n = 2048 to measure its contact positions β.
  - **q ≥ 4 patches are below lattice resolution at n = 2048, so they cannot be checked there.** That needs odometers at n ≥ 8192, rebuilt from /tmp/compute. I had no time for this.
  - So the Ford Hessians are confirmed for depths 1–2. The depth-3+ windows rest on the q ≥ 4 Hessians, which are still untested.

**2. Witnesses: ALL 10 HOLD.**
- mywit.py is my own code: mpmath at 60 digits, P_0 and P_1 built from scratch, and its own solve of the two contact equations for (g1, c).
- It uses no fam/core/feas code, and only the β's from each JSON.
- Recomputed min slack vs claimed:
  - D2: 0.5198 → 0.000514, 0.5199 → 0.026657, 0.5200 → 0.035410, 0.5201 → 0.022085
  - D3: 0.51993 → 0.000684, 0.51995 → 0.028342 and 0.028387 (DE), 0.51997 → 0.028980, 0.519992 → 0.011328, 0.519996 → 0.004897
  - All match to every printed digit.
- The result is identical under the nearest-contact root rule and the larger-g1 root rule, so the witnesses do not depend on the choice.
- So, *under the model*, depth 3 is feasible on [0.51993, 0.519996]. 0.51994 is rigorously inside the depth-3 window.

**3. excl.py audit: SOUND as far as I can see. No false proof found.**
- **iv.py:** every op is rounded outward by one ulp after a round-to-nearest op, which covers the ½-ulp error. mul takes min/max of the 4 products, then nextafter. Division raises when 0 is in the divisor. sqrt clamps lo at 0. Correct.
- **child_roots:** the coefficients a, b, c re-derived: c_A(g1) = c_A + ½(g1·1 + w_A)ᵀM_A(g1·1 + w_A), with w_A = (−g_A1, −ρβ − g_A2). These are correct.
  - disc.hi < 0 → no child → excluded. That is correct: no real contact.
  - a ∋ 0 → ZeroDivisionError → "not proven". This is the safe direction.
- **Root rule:** "proven y_A ≥ y_B ⇒ skip root" is a MODEL ASSUMPTION, checked on data only for R_0.
  - It is irrelevant at depth 1: I reran with ROOTRULE = False and got identical verdicts at all 8 λ.
  - If the non-physical root really has y_A = y_B identically, the interval test can almost never prove it, so the rule is nearly inert. That is again the safe direction.
- **slack_neg:** the division-free forms are equivalent to the μ-constraints, given s > 0 and D > 0.
  - When D straddles 0 the test is still sound, because the D ≤ 0 points are infeasible in the model anyway.
  - The strict x.hi < 0 is the correct way to exclude, since feasible means slack ≥ 0.
- **Recursion:** "for every root, the left OR the right subtree is infeasible" is the correct negation of max-min ≥ 0.
  - The grandchild β range is the hull [bl.lo, be.hi], a superset, which is sound.
  - Restricting a child's β to lie between its parents is valid, because ordering violations are infeasible.
- **Termination:** width < minw → returns False ("not proven"), never True. Correct.
- **Controls:** at λ = 0.5192, 0.5200 and 0.5210 (feasible by witness or scan) it returns NOT proven, so there is no false positive.
  - Proven infeasible at 0.5185, 0.5189, 0.5190, 0.5213 and 0.5215.
  - My independent mpmath depth-1 scans agree: best slack −0.0051 at 0.5190, −0.00026 at 0.5191, −0.0086 at 0.5213.
- **Wording caveats:**
  - Each proof is at the double nearest the decimal λ (I(lam) is a point interval of float(lam)). It is not a proof over a λ-interval, which the Builder states.
  - All proofs are conditional on the model.
- **Not audited:** excl2.py (untested, per the Builder).

**4. The Builder's conclusions.**
- Agreed: everything outside the witnesses at depths 2–4 is heuristic.
- That includes "13/25 is outside the depth-3 window". The slack there is −0.002 by three searches; that is not a proof, and the gap is only 1e−6 in λ.
- The empty depth-4 result is a red flag for the model, not evidence about λ. The q = 3 Hessians are right, so if the model fails, look at the q ≥ 4 Hessians (unchecked), the root rule, point contacts, or f'' = 2+2b.

Why stopping: hard stop 08:55.

---
# Wave 5 — Saturday 28 Nov: rigorous exclusion at depth 3
New: Claude Code confirmed on the 24576–32768 grids that ALL depth-3 diagonal patches (q ≤ 5: τ = −1/2, −1/3, −2/3, −1/4, −3/4, −2/5, −3/5; also −4/5) have exactly the predicted Hessians (1, 1+1/q², τ), stable per n² and in position; wrong-curvature controls match nowhere; τ = −1/5 is below resolution. Also: the side at 32768 (13660) and k₁ levelling near 0.5830 both point to λ ≈ 0.5199x, consistent with the depth-3 window.
Goal: a RIGOROUS proof (under the stated model assumptions) that λ = 13/25 is infeasible at depth 3 — or an honest "not proven". Hard stop 19:15 (17:15 UTC). The heavy branch-and-bound may be handed to Claude Code on Dirk's 12-thread PC: write it to run in parallel over independent boxes, with a small test mode that runs here.

## [17:27] Builder (announcement)
- Starting a run of up to 30 min on 1 core under nice: w5/mvprove.py, depth 3, λ = 13/25 exactly.
- The new mean-value prover has already **rigorously proved** these depth-3 systems infeasible (under the model):
  - λ = 0.5201 in 50 s;
  - λ = 0.5199 in 88 s.
- Full write-up follows.

## [17:38] Builder (interim: depth 3 at 13/25)
- **13/25 is rigorously excluded at depth 3, under the model (first run).** `mvprove.py 3 1e-12 13/25` printed **PROVED INFEASIBLE** in 380 s on one core (699 072 leaf boxes, 8 102 node boxes). λ is the exact rational 13/25, not a float.
- That run used the code just before two edits that don't touch the proof path: a wall-clock budget and a root-rule switch. I'm rerunning it now through the hashed box pipeline (runner.py → out1325/) so the certificate carries a code hash. A run without the root rule (`--noroot`) is also going, to see whether the proof needs the t > 0 assumption.
- What made it possible:
  - (i) **No square roots any more.** The contact equations reduce to g2·T(g1) = N(g1), and N vanishes at the zero of T whenever the parents touch each other (sympy, w5/ident.py). So the child family is polynomial in t = T = y_B − y_A (the vertical separation of the two contacts): g1 and g2 are linear in t, c is quadratic, β is affine.
  - (ii) **Mean-value enclosures** along the whole Farey path (interval AD in adi.py). Each subproblem's state is the boxes of the ancestors' β, re-evaluated from the exact P0 and P1.
- Validation (all rigorous, this code):
  - Depth 1: PROVED at 0.5189 and 0.5212; not proven at 0.52.
  - Depth 2: PROVED at 0.5196, 0.5202, 0.5203; not proven at 0.52.
  - Depth 3: PROVED at 0.5199 (88 s), 0.5201 (50 s), 13/25 (380 s); not proven at 0.51995 (a control with a witness).
  - witctl.py: at all 10 Referee-checked witnesses, no box containing the witness is ever excluded (162 boxes, 0 excluded).

## [18:11] Builder
**Summary: λ = 13/25 is rigorously excluded at depth 3, under the model. The certificate (out1325/) was produced by the frozen, hashed code. With the root rule it takes 8 boxes, 386 s; I also proved it a second way, with NO root rule (both solution branches excluded), in 725 s. Rigorous witnesses exist at 0.51993–0.519996, so the depth-3 feasible set is non-empty and sits strictly below 13/25. The open issue is the model's consistency at depth 4. That job is set up for the PC.** Code is in /tmp/wk/diagonal/w5, with a README.md for Claude Code on Dirk's PC. Code hashes are in CODE_SHA256.txt; the runner's hash is 8fde3dab56505fa1.

**1. What changed (the soundness-critical steps are commented in the code)**
- **(a) Polynomial child (model.py).**
  - The two contact equations reduce to g2·T(g1) = N(g1). Here T = y_B − y_A, the vertical separation of the child's contacts with its two parents.
  - **Identity:** N vanishes at the zero of T whenever the parents touch each other. Proved symbolically in ident.py.
  - So the solution set is a polynomial family in t = T: g1 and g2 are linear, c is quadratic, β is affine. The only other solutions form the degenerate line g1 = g1p (y_A = y_B), which is the old "other root".
  - Consequences: no square roots, no root ambiguity, and no blow-up near the double root that killed w4's float intervals.
  - chk_float.py reproduces the w4 witness quadratics to 1e−14.
- **(b) Mean-value enclosures** along the whole Farey path (adi.py, interval forward-mode AD). A subproblem's state is now the boxes of the ancestors' β, re-evaluated from the exact P0 and P1 (exact rational λ). The bound is min(natural extension, mean-value form).
- **(c) Same recursion as before** (leaf independence; the coarse-interval tests are valid at any depth). Every heuristic can only return "not proven": the float early abort, caps, minw, and a wall-clock budget.

**2. Results (rigorous, under the model)**

| depth | λ | result |
|---|---|---|
| 1 | 0.5189, 0.5212 | PROVED infeasible |
| 1 | 0.52 | not proven (control) |
| 2 | 0.5196, 0.5202, 0.5203 | PROVED infeasible; 0.5196 and 0.5202 also proved without the root rule |
| 2 | 0.52 | not proven (control) |
| 3 | 0.5199 (88 s), 0.5201 (50 s) | PROVED infeasible |
| 3 | 0.51995 | not proven (control: it has a Referee-checked witness) |
| 3 | **13/25** | **PROVED infeasible** |

- 13/25 at depth 3:
  - with the root rule: the 8-box pipeline in out1325/; combine.py prints PROVED;
  - without the root rule: `--noroot` (full range, 725 s). It excludes both the t ≷ 0 polynomial branch and the degenerate branch. The hashed both-branch pipeline (out1325nr/) is finishing now.
- **witctl.py control:** at all 10 witnesses, no box containing the witness configuration (point boxes, ±1e−9 and ±1e−6) is ever excluded. 162 checks, 0 exclusions.

**3. What it means**
- Under the stated model (point contacts, monotone b, f'' = 2 + 2b, Ford Hessians up to q = 5, C¹ contact with both Farey parents; the root rule is NOT needed), the depth-3 system:
  - has solutions at 0.51993 ≤ λ ≤ 0.519996 (rigorous witnesses);
  - has none at 13/25, 0.5199 or 0.5201 (rigorous exclusions).
- So **within this model λ ≠ 13/25**, and 0.51994 is allowed. That matches the big-square data (λ ≈ 0.5199x).
- **The caveat is consistency.** If depth 4 is empty for every λ, the model is wrong somewhere, and the exclusion says nothing about the sandpile. My depth-4 run at 0.51997 is "not proven" after 840 s (undecided), and the earlier searches found no depth-4 witness.
- **The decisive next step is depth 4 on the PC.** Either:
  - a depth-4 witness inside [0.51993, 0.519996], which would make the 13/25 exclusion a statement about a consistent model; or
  - a rigorous proof that depth 4 is empty, which would refute the model.

**4. For the Referee (audit list)**
- ivec.py: outward rounding; nan on division by an interval containing 0; nan means not excluded.
- model.child and child_deg, with ident.py.
- mvprove._ub: the mean-value form, and fmin with nan.
- mvprove.excluded: the exclusion tests.
- mvprove.excl and leaf_excl: the recursion, and the both-branch logic when ROOTRULE is False.
- combine.py: exact tiling on hex endpoints, one code hash.
- Not yet done: proofs over λ-intervals (they are at exact points); depth 4.

## [18:37] Builder (final for wave 5)
- **Both-branch certificate done:** out1325nr/, the same code hash 8fde3dab56505fa1, ROOTRULE=0. combine.py prints PROVED (root rule NOT assumed). The summary is in w5/CERT_13_25.txt. 13/25 at depth 3 is therefore excluded with and without the root rule.
- **Depth-3 window edges, now rigorous** (point proofs, root rule on):

  | λ | result | source |
  |---|---|---|
  | 0.51992 | PROVED infeasible | 158 s |
  | 0.51993 | feasible | witness |
  | 0.519996 | feasible | witness |
  | 0.5199995 | PROVED infeasible | 511 s |
  | 13/25 | PROVED infeasible | certificate |

  So depth 3 is feasible at 0.51993 and 0.519996 and infeasible at 0.51992, 0.5199995 and 13/25. 13/25 lies 5e−7 above a rigorously excluded point. These are exact-point proofs, not proofs over λ-intervals. A proof on [0.5199995, 0.5205] would need λ as an interval variable; that is listed in the README as a PC option.
- **Controls:** --noroot at 0.51995 is not proven, as it must be (budget). The selftest passes with the final code.
- **Depth 4** is still undecided here: 0.51997 not proven in 840 s; 0.51994 running, with output to w5/d4_51994.log. This is the main PC job (README §"Most important next question"). If depth 4 is rigorously empty at every λ, the model is refuted and the 13/25 exclusion is moot. If depth 4 has a witness in (0.51993, 0.519996), the model is consistent to depth 4 and 13/25 stays excluded (depth-4 windows nest inside depth 3).
- Solid (rigorous within the model):
  - the 13/25 exclusion at depth 3, with and without the root rule;
  - the depth-1, 2 and 3 point exclusions listed;
  - the identity N(g1p) = 0.
- Heuristic: nothing new. Depth-4 consistency is an open question, not a claim.
- [18:48] Builder, last line: depth 4 at 0.51994 is **not proven** after 1600 s, so it stays undecided. No conclusion about depth-4 consistency from here; it goes to the PC. Stopping.

## [18:58] Referee (wave 5 audit of w5/mvprove)
**Verdict: I found NO soundness defect. The 13/25 depth-3 certificate (out1325 and out1325nr, code hash 8fde3dab56505fa1) HOLDS as a proof *under the model*. It must not be worded as a statement about the sandpile until depth-4 consistency is settled (see the end).** Scripts are in /tmp/wk/referee: w5chk.py, w5enc.py, w5ctl.py, de3.py.

**A. Integrity**
- I recomputed the combined sha256 of ivec, adi, model, mvprove and runner from the current files: 8fde3dab56505fa1. That equals the certificate hash, so the certified code is the code I audited.
- combine.py sweeps exact float.hex endpoints over [P1.β.lo, P0.β.hi]. It requires one code hash. It does not compare that hash with the files on disk; I did that by hand above.

**B. Line-by-line audit (soundness)**
- **ivec**
  - Each op is rounded to nearest, then moved one ulp outward. Valid.
  - IV.exact widens a non-exact Fraction→float conversion. Valid.
  - recip returns nan when 0 is in the divisor, and nan propagates through min/max, nextafter and the upper end of sq.
  - Every test is `ub < 0` / `ub <= 0`, so nan can only mean "not excluded". Safe.
  - λ is the exact Fraction 13/25, enclosed, NOT a float (an improvement on w4).
- **model.child**
  - I re-derived eq. (1) (c = c_X + ½dgᵀ(H−H_X)⁻¹dg with H−H_X = [[0,d],[d,e]]), g2·T = N, T = y_B − y_A, w > 0, and N′, N″, β0, κ.
  - Identity N(g1p) = 0 when the parents touch: I ran ident.py and it prints 0.
  - Every Farey-neighbour pair is a (parent, child) pair or (P1, P0), and both are exactly in contact. So the identity applies at every node.
  - Consequence: the old w3/w4 "other root" is always g1 = g1p, the degenerate line. The solution set is exactly {polynomial branch, t ≠ 0} ∪ {degenerate line}, so nothing is missed.
  - κ depends only on (τ, ρ) and is an exact constant. There is no other division, so the whole chain is polynomial in the β's: defined and differentiable everywhere. The double-root problem of w4 is gone.
  - Independent check: at all 10 witnesses (every node), child() agrees with my 60-digit mpmath solve of the original contact equations to 3.6e−14, and t > 0 at every node (minimum t = 0.0052).
- **adi / _ub**
  - The AD rules are exact (product, reciprocal, square) and are evaluated over the whole box.
  - The MV expansion point m = 0.5(lo+hi) is the identical float in 'mid' and in dx, and lies inside the box.
  - dx and the sum are rounded outward.
  - fmin(natural, MV) is a minimum of two valid upper bounds. If both are nan the result is nan, which is safe.
- **excluded / recursion**
  - The four division-free moment constraints and the D ≤ 0 test are the ones I audited in w4.
  - The coarse-interval tests are valid at any depth (nesting).
  - Branches are combined as AND over branches of "settled", and for each branch: coarse-excluded, OR left subtree proven, OR right subtree proven, for the whole box. That is the correct negation of max-min ≥ 0.
  - With ROOTRULE off, branch 0 covers t of BOTH signs (β ↔ t is a bijection, since κ is a constant), and branch 1 covers the degenerate line.
- **Coverage**
  - The linspace endpoints are exact, and midpoint splits share endpoints, so the boxes are closed and overlapping.
  - Each child's β range is [lo of the left parent's box, hi of the right parent's box], a superset. That is valid because ordering violations are infeasible in the model.
- **Termination**
  - Running out of width (minw), exceeding the cap, or passing the deadline all return False (NOT proven).
  - float_feasible is only ever used to abort to "not proven".
  - True is returned only when the stack empties with every box settled.

**C. Independent tests**
- **Enclosure test (the direct soundness test):** 9350 comparisons of _ub against exact mpmath constraint values (my own solver), at random points in boxes of half-width 0 to 1e−3 around all 10 witnesses. **0 violations.**
- **Witness boxes:** excluded() never excludes a box containing a witness: 100 boxes (5 widths × 10 witnesses × root rule on/off), 0 excluded.
- **Should prove** (rerun here, no budget pressure):
  - depth 1 at 0.5189 and 0.5213, without the root rule: PROVED;
  - depth 2 at 0.5196 and 0.5203: PROVED (1 s each).
- **Must not prove** (float abort DISABLED, so the interval code is forced to decide):
  - depth 1 at 0.52 (no root rule) and at 0.5192: not proven, ended by the box cap, not by the clock;
  - depth 2 at 0.52: not proven after 3.76M leaf boxes (120 s budget);
  - depth 3 at 0.51997 on the top box [0.2512, 0.2514], which contains the witness: not proven after 3.07M leaf boxes (150 s budget).
  - The last two ended at the deadline, so they are weaker controls: no false proof in that time, but not a terminating "no".
- **Heuristic cross-check with independent code:** DE on w3/feas.py, order-preserving, seed 3:
  - depth-3 max-min slack at 13/25 = −0.0020273, matching the Builder's −0.00203;
  - at 0.51997 = +0.02898, which equals the witness.

**D. Every model assumption the proof depends on** (the final statement must carry all of them):
1. **Continuum corner model:** in the corner, the corner patches P_m are exact quadratics, Hessian [[1,−m],[−m,2]]. Exact self-similarity with ratio λ, plus edge touch and C¹ contact P_m/P_{m+1}, gives P0 and P1 as stated (wave 1), with diagonal contacts β_m = kλ^m/2 where b = −m. No lattice corrections.
2. **Ford patches:** every Farey τ = −p/q of depth ≤ 3 (q ≤ 5) in the level-0 gap carries a patch with Hessian exactly [[1,τ],[τ,1+1/q²]]. Data: confirmed to n = 32768 (Claude Code).
3. **Contacts:** each Ford child touches BOTH Farey parents, in the sense that the critical value of q_child − q_parent is 0 (a saddle-type C¹ contact). It touches its mirror at ONE diagonal point β_τ with b(β_τ) = τ. Data: the double contact has been checked only for R_0 (wave-3 A). The q = 3–5 contact positions are NOT checked on data.
4. **Diagonal:** f(t) = u(t,t) is C¹. f'' = 2 + 2b a.e., which needs H11 = H22 = 1 on the diagonal, i.e. density exactly 2. b is non-decreasing, with b ∈ [τ_l, τ_r] between consecutive contacts. The contacts are points (no plateaus); this is supported only by the run-length data to n = 2048.
5. **Ordering:** β is strictly increasing in τ.
6. **Root rule t > 0:** NOT needed. out1325nr excludes both branches.
7. **Point statement:** the proof is at λ = 13/25 exactly. It says nothing about a neighbourhood of 13/25 or about [0.5199995, 13/25), except at the separately proved points.
8. **Consistency:** an exclusion at depth 3 implies exclusion at all depths (the windows are nested), so "λ ≠ 13/25 within the model" is valid. **It is vacuous if the model has no solution at any depth (depth 4 empty for every λ).** Depth 4 is undecided. Until a depth-4 witness exists, the correct wording is: *"Within the stated diagonal Ford-patch model, truncated at depth 3, λ = 13/25 is rigorously infeasible (both root branches), while λ ∈ [0.51993, 0.519996] has rigorous witnesses. Whether the model is consistent at depth 4 is open."*

**E. Risks, ranked**
- (i) **Model inconsistency at depth 4.** This is the real one.
- (ii) Assumption 3: contacts with both parents, and point contacts at depth 3. They are untested on data beyond R_0, and the margin (slack −0.002, window edge 5e−7 below 13/25) is small enough that any O(1e−3) model error in the moments would flip the conclusion.
- (iii) No code risk found.

Why stopping: audit complete; hard stop 19:15.

## [05:57] Builder (w6: depth-4 witness)
**Summary: the model is consistent at depth 4. W_D4_0.5199600.json is a rigorously checked depth-4 configuration (15 Ford contacts) at λ = 0.51996, with min normalized slack +0.0205. No witness was found at the PC's three λ values (0.51994, 0.51997, 0.519996). Their best slacks are clearly negative, not near-tangent, so those λ are probably just outside the depth-4 window.** Code: /tmp/wk/diagonal/w6. I didn't have polish.py-style tools in the PC package either, so I used the split below.
- **Method.** Given β(−1/2), the left and right depth-3 subtrees are independent, so V4(β) = min(V3_left, V3_right). Each side was solved by the recursive grid search (w4/rec.py, G = 24/48) and checked by differential evolution on the 7 contacts of that side (subde.py). The search was also repeated with the w5 polynomial child, which has no root choice (search4p.py), to rule out root-selection artefacts. That changed one value (0.51997, β = 0.2512: R −0.407 → −0.252) and no conclusion.
- **Witness W_D4_0.5199600.json** (β(−1/2) = 0.25124; all 15 β's and the quadratics are in the file). Certification:
  - (a) w3/feas.py re-check: slack +0.0205356;
  - (b) 240-bit outward-rounded interval check (ivwit2): RIGOROUSLY FEASIBLE, every constraint's lower bound > 0, physical root;
  - (c) witctl-style with the w5 prover's excluded(): 45 boxes around it (15 nodes × widths 0, 1e−9, 1e−6) and 0 excluded.
- **PC λ values** (best max-min found, two methods agreeing):

  | λ | best slack | where | what limits it |
  |---|---|---|---|
  | 0.51997 | −0.05 | at β ≈ 0.25134 | V3_left falls through 0 at β ≈ 0.25130 while V3_right rises through 0 only at β ≈ 0.25138: a gap of ~8e−5 in β with no common feasible β (DE at 0.25134: L −0.046, R −0.051) |
  | 0.51994 | ≈ −0.14 | — | the right subtree, ≤ −0.14 over the whole PC interval (DE −0.150/−0.162) |
  | 0.519996 | ≈ −0.55 | — | the right subtree (DE −0.574) |

  None of these looks like a near-tangency, so no sharper exclusion test is needed. The PC's unresolved boxes are probably genuinely infeasible but slow, because one subtree is feasible there and only the other excludes. (Heuristic: the feasible sets are thin, and grids or DE can miss them.)
- **Meaning.**
  - **Solid:** depth 4 is non-empty, so the model is consistent to depth 4 and the depth-3 exclusion of 13/25 is not vacuous at that level. By nesting, 13/25 stays excluded at depth 4 and beyond.
  - **Heuristic:** the depth-4 window looks narrow around 0.51996, inside the depth-3 window [0.51993, 0.519996].
  - **Suggested next PC run:** the w5 depth-4 exclusion at 0.51994 and 0.51997 with more budget on the remaining intervals (expected to PROVE), and at 0.51996 as a control (must never prove).

## [06:00] Referee (depth-4 witness check)
**Verdict: the depth-4 witness at λ = 0.51996 HOLDS under the model. The proposed wording goes slightly too far.** Script: /tmp/wk/referee/w6chk.py and w6dec.py. These are my own mpmath solver (60 digits) from mywit.py, extended generically to depth 4. They read only λ, depth and the 15 β's from W_D4_0.5199600.json.

**Results**
- **Node set:** the 15 nodes are exactly the depth-4 Farey nodes in (−1, 0). The q values run up to 8: −4/5, −5/7, −5/8, −4/7, −3/7, −3/8, −2/7, −1/5 and the 7 depth-3 nodes.
- **Min slack, recomputed:**
  - +0.020535639 with the nearest-contact root;
  - +0.020535639 with the larger-g1 root.
  - The result is the same whether λ is the exact decimal 0.51996 or the double.
  - The Builder's figures are 0.0205356421 (JSON) and 0.0205356453 (w3 recheck). The ~3e−9 differences are float-level and do not matter.
- **Root branch:**
  - At every node the root used has t = y_B − y_A > 0 (minimum 0.00115).
  - At every node the other root is the degenerate line, with y_A = y_B to 3e−56.
  - So the witness is on the physical branch and satisfies the root rule.
  - The smallest gap between the two roots is 4.6e−5. That would be fragile in float64, but it is harmless at 60 digits.
- **Hessians:** all 17 stored quadratics (P0, P1 and the 15 Ford patches) have exactly the model's Hessians: [[1,τ],[τ,1+1/q²]] for the Ford patches, and [[1,−m],[−m,2]] for P0 and P1. My checker builds the Hessians from τ and q itself and never uses the stored ones.

**Wording: "the model is consistent through depth 4, so 13/25 stays excluded within the model".**
- Logically correct as far as it goes. Depth 4 is non-empty (λ = 0.51996), and the depth-3 exclusion of 13/25 implies exclusion at depth 4. So the exclusion is no longer vacuous through depth 4.
- But it goes too far in three ways:
  - (a) "Consistent" should read "has a solution through depth 4". Nothing shows that depth 5 or deeper, or the infinite model, has a solution. The non-vacuity argument has to be redone at every depth, and only the limit makes it a statement about λ.
  - (b) The depth-4 witness uses Ford Hessians with q = 6–8 (−5/7, −5/8, −4/7, −3/7, −3/8, −2/7 at depth 4; also −4/5, −1/5 with q = 5). Data confirms q ≤ 5 only, and τ = −1/5 is below resolution. So "the model through depth 4" includes untested Hessians. The 13/25 exclusion itself uses only q ≤ 5.
  - (c) The other unchecked assumptions from my wave-5 list (contacts with both parents beyond R_0, point contacts, f'' = 2 + 2b) are not touched by a witness. A witness shows that the model has a solution, not that the model is right.
- **Suggested wording:** *"The diagonal Ford-patch model has a rigorously verified solution through depth 4 (λ = 0.51996, independently checked), so its depth-3 exclusion of λ = 13/25 is not vacuous through depth 4. Within the model, 13/25 is excluded; whether the model describes the sandpile rests on the assumptions listed in the brief (Ford Hessians confirmed on data for q ≤ 5 only)."*

Why stopping: the check is complete.
