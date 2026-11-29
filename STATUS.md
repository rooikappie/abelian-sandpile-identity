# Status (29 November 2026)

## Established
| result | type | evidence |
|---|---|---|
| side − 5n/12 ∈ [−5/6, +2] for every even n ≤ 1104 | certified data | 553 sizes |
| side drifts above 5n/12 at large n; best fit slope 0.416842 | certified data + fit | 135 sizes n ≥ 1000, up to 32768; pre-registered decisive test at 32768 |
| corner cascade geometric, λ = 0.5200 ± 0.0001 | measured | squares to 10240, levels 1–8 |
| λ is local to convex 90° corners | measured | L- and plus-shaped grids to N = 4096 |
| s = 1 − k, k = (3λ−1)/(2(1−λ)); U(½,½) = −(s²−2s+2)/8; x* = (2−s²)/(2(2−2s+s²)); x*² + X² = ½; μ = (7−13λ)/(5−7λ) | exact (patch algebra), checked on data | two independent derivations |
| half-strip x* = 0.68142 ± 0.0001 | certified data | 551 rectangles, a ≤ 8192 |
| filling number → (s²−2s+2)/8, not 1/6 | exact + data | L ≤ 64 exact, to L = 2048 |
| cross relation ⇐ Lemma L; certified for even n ≤ 1104 and 2048 | proof + certificate | `code/analysis/proof.md`, `checkL.py` |
| Ford-patch Hessians [[1,τ],[τ,1+1/q²]] for q ≤ 5 | exact match on data | n up to 32768 |
| depth-3 model infeasible at λ = 13/25 | proof within model | `code/prover/CERT_13_25.txt`, audited |
| depth-3 model feasible on [0.51993, 0.519996]; depth-4 feasible at 0.51996 | verified witnesses | `code/witnesses/`, independently re-checked |

## Refuted
side = 5n/12 when 24 | n (n = 984) · filling number ≈ L²/6 · Jordan cascade law κ = 1/48 · geometric ratio 25/48 · half-strip x* = 11/16, (1+√3)/4, √119/16 · midline count 3a/16 − 1 · 5/12 + log n (pre-registered) · residue-class persistence (28672, 32768).

## Open
1. **λ exactly** (windows appear to close near 0.51996): derive it, or prove the windows for λ-intervals.
2. **Model assumptions on data:** contact positions for q ≥ 3; Ford forms for q ≥ 6; point contacts at large n.
3. **5/12 + fast-growing correction** is not excluded by the side data alone (±1-cell jitter).
4. **Lemma L for all n.**
5. **270° corner** exponent (≈ 1.29; 4/3?) and corners of general polygons.
6. **Lattice correction:** why the side's excess jumps non-periodically between residue classes.
