# The odd/even cross relation for the sandpile identity — what is proved

Prover, sandpile team, 2026-11-24/25. Status labels: **[PROVED]** = complete argument below,
**[NUMERICAL]** = only checked on data, **[OPEN]** = neither.

## 0. Setting and notation

* Λ_n = {0,…,n−1}², nearest-neighbour edges, every boundary edge goes to the sink.
  Functions on Λ_n are extended by 0 on the sink.
* Toppling Laplacian (Δf)(x) = 4f(x) − Σ_{y~x, y∈Λ_n} f(y). Δ is invertible; Δ⁻¹ has nonnegative entries.
* Stable: 0 ≤ η ≤ 3. Recurrent (Dhar): stable and has no *forbidden subconfiguration* (FSC), i.e. no nonempty
  F ⊆ Λ with η(x) < deg_F(x) for all x ∈ F (deg_F(x) = number of neighbours of x inside F).
  Standard facts used: each class of Z^Λ / ΔZ^Λ has exactly one recurrent configuration; the identity e_n is the
  recurrent one in the class of 0.
* Odometer of the identity: w_n := Δ⁻¹ e_n. It is an integer vector (e = Δ(u₁ − u₂) from e = stab(6 − stab(6))).
* e_n and w_n are invariant under the 8 symmetries of the square (a symmetry maps the identity to a recurrent
  configuration in the class of 0, i.e. to itself).
* Union of FSCs is an FSC (deg_{F∪G}(x) ≥ deg_F(x)), so if an FSC exists there is a largest one, and it is
  invariant under every symmetry of η.

Even grid n = 2p (rows/cols 0..2p−1, mirror i ↦ 2p−1−i); odd grid N = 2p+1 (centre row/col p, mirror i ↦ 2p−i).
e := e_{2p}, w := w_{2p}, E := e_{2p+1}, W := w_{2p+1}.

**The lift.** φ(i) = i (i<p), φ(p) = p−1, φ(i) = i−1 (i>p). w'(i,j) := w(φ(i), φ(j)) on Λ_{2p+1}
(= insert a copy of row p−1 / column p−1 of w as the new middle row / column; agent4's construction).
c := Δ_{2p+1} w'. The **cross** is {row p} ∪ {column p} of Λ_{2p+1}; ψ := deletion of the cross, Λ_{2p+1}∖cross → Λ_{2p}.

Middle row of w: u_j := w(p−1, j), 0 ≤ j ≤ p−1, with u_{−1} := 0 and u_p := w(p−1,p) = u_{p−1} (mirror).
Vertical gradient at the middle line: d_j := w(p−1,j) − w(p−2,j).

## 1. Max principle  [PROVED]

**Lemma 1.** Let r be recurrent on Λ and h an integer function on Λ (0 on the sink) with r + Δh ≤ 3 everywhere.
Then h ≤ 0.

*Proof.* Suppose M := max h > 0; S := {h = M} ≠ ∅. For x ∈ S, every neighbour z ∉ S (including sink neighbours,
where h = 0 < M) has h(z) ≤ M − 1 by integrality, so Δh(x) = Σ_{z~x}(M − h(z)) ≥ 4 − deg_S(x).
Then r(x) ≤ 3 − Δh(x) ≤ deg_S(x) − 1 < deg_S(x) for all x ∈ S: S is an FSC of r. Contradiction. ∎

**Corollary 2.** w_n = max{ f ∈ Z^{Λ_n} : Δf ≤ 3 everywhere } (pointwise; the max is attained by w_n itself).
In particular w_n ≥ 0 (take f = 0).

*Proof.* Δw_n = e_n ≤ 3. If Δf ≤ 3, apply Lemma 1 to r = e_n, h = f − w_n: e_n + Δh = Δf ≤ 3, so f ≤ w_n. ∎

Remarks. (i) So lower bounds on w are easy (exhibit f with Δf ≤ 3); upper bounds on w are exactly as hard as
proving that some configuration is recurrent. This asymmetry is where everything below gets stuck.
(ii) Domain monotonicity follows at once: if Λ ⊆ Λ' then w_Λ ≤ w_Λ' (extend w_Λ by 0; outside Λ its Laplacian is ≤ 0).

## 2. Monotonicity toward the centre  [PROVED, any n]

**Lemma 3.** For every n, every 1 ≤ k ≤ n/2, every i ≤ k−1 and every j: w_n(i,j) ≤ w_n(2k−1−i, j).
In particular w_n(k−1,j) ≤ w_n(k,j) for k ≤ n/2: w_n is nondecreasing toward the middle along every column
(and by symmetry along every row, from each side).

*Proof.* σ(i,j) := (2k−1−i, j); A := rows 0..k−1, B := σ(A) = rows k..2k−1 ⊆ Λ (as 2k−1 ≤ n−1).
Define f := w off B and f(x) := max(w(x), w(σx)) for x ∈ B. Then f ≥ w. Claim Δf ≤ 3 everywhere.
* If f(x) = w(x): Δf(x) = 4w(x) − Σ f(z) ≤ 4w(x) − Σ w(z) = e(x) ≤ 3.
* If x ∈ B and f(x) = w(y) > w(x), y := σx ∈ A. σ is a bijection from the 4 neighbour slots of x (sinks included)
  onto those of y. For each neighbour z of x, f(z) ≥ w(σz):
  z ∈ B: by definition of f. z ∈ A: then x is in row k and z = y, σz = x, and f(z) = w(y) > w(x).
  z in row 2k (a site or the bottom sink): σz is in row −1 (top sink), w(σz) = 0 ≤ w(z) = f(z) (Cor. 2).
  z a side sink: σz is a side sink, both 0.
  Hence Δf(x) = 4w(y) − Σ_z f(z) ≤ 4w(y) − Σ_{z'~y} w(z') = e(y) ≤ 3.
By Cor. 2, f ≤ w, i.e. w(σy) ≥ w(y) for y ∈ A. ∎

(Checked on data: n = 10..256 and 512, 1024, 2048 — always true, as it must be.)

## 3. The lift: Laplacian off and on the cross  [PROVED]

**Lemma 4.** (a) For x = (i,j) off the cross: c(x) = e(ψx).
(b) Centre: c(p,p) = 0.
(c) Left arm (p, j), 0 ≤ j ≤ p−1 (other arms by symmetry):
  c(p,j) = 2u_j − u_{j−1} − u_{j+1} = e(p−1,j) − d_j.

*Proof.* (a) Neighbours of x off the cross map under ψ to the neighbours of ψx, except that when i = p−1 the
neighbour (p,j) has w'(p,j) = w(p−1,ψj) = w(p,ψj) (mirror symmetry of w), which is the value at the corresponding
neighbour (p,ψj) of ψx in Λ_{2p}; same for i = p+1 and for columns. So c(x) = (Δ_{2p} w)(ψx).
(b) All five values w'(p,p), w'(p±1,p), w'(p,p±1) equal w(p−1,p−1) (mirror symmetries).
(c) w'(p,j) = w'(p±1,j) = u_j, w'(p,j±1) = u_{j±1} (with u_{−1}=0, u_p = u_{p−1}), so c = 4u_j − 2u_j − u_{j−1} − u_{j+1}.
Also e(p−1,j) = 4u_j − w(p−2,j) − w(p,j) − u_{j−1} − u_{j+1} with w(p,j) = u_j, giving e(p−1,j) = c(p,j) + d_j. ∎

**Corollary 5.** c ≤ 3 everywhere. (Off cross c = e ≤ 3; on arms d_j ≥ 0 by Lemma 3 with k = p−1, or by w ≥ 0 if p = 1,
so c ≤ e(p−1,j) ≤ 3.)

**Corollary 6.** w' ≤ W, i.e. the lifted even odometer is a lower bound for the odd odometer (Cor. 2 on Λ_{2p+1}).

(Also true and proved the same way: duplicating the middle row and column of W_{2p+1} gives a function on Λ_{2p+2}
with Laplacian E(p,j) − (W(p,j) − W(p−1,j)) ≤ 3 on the new middle rows (Lemma 3), hence ≤ w_{2p+2}. So
"duplicate the middle" is monotone: D w_n ≤ w_{n+1} for both parities.)

## 4. Recurrence reduction  [PROVED]

**Lemma 7.** Suppose c ≥ 0 on the arms (so c is stable, by Cor. 5 and Lemma 4). Then every FSC of c lies inside
the cross.

*Proof.* Let F be the largest FSC; it is symmetric under the 8 symmetries (c is). Put F' := ψ(F ∖ cross) ⊆ Λ_{2p}.
For x ∈ F off the cross, the neighbours of x in F that are off the cross map injectively to neighbours of ψx in F'.
If x has a cross neighbour, say (p,j) with x = (p−1,j), then the corresponding neighbour slot of ψx = (p−1,ψj) in Λ_{2p}
is (p,ψj) = ψ(p+1,j), and (p+1,j) is the mirror image of x, so it is in F. Hence deg_{F'}(ψx) ≥ deg_F(x) > c(x) = e(ψx).
If F' ≠ ∅ it is an FSC of e — impossible. So F ⊆ cross. ∎

**Lemma 8.** If c ≥ 1 on every arm site, the cross contains no FSC of c.

*Proof.* Let F ⊆ cross be an FSC. If F contains an arm site, take one farthest from the centre on its arm; its only
possible neighbour in F is the next site toward the centre, so deg_F ≤ 1 ≤ c: contradiction. So F = {centre},
deg_F = 0 = c(centre): not forbidden. ∎

**Theorem 9.** Assume **L(2p)**: 2u_j − u_{j−1} − u_{j+1} ≥ 1 for 0 ≤ j ≤ p−1 (the middle row of w_{2p} is strictly
concave, with u_{−1} = 0 and u_p = u_{p−1}). Then c = E and W = w'. In particular deleting the middle row and column
of e_{2p+1} gives e_{2p} (DRSV 1995 / Dartois–Magnien 2003 observation), the odd toppling array is the even one with
the middle row/column duplicated, and the odd identity on the arm is the 1D Laplacian of the even odometer's middle row.

*Proof.* By Lemma 4 and Cor. 5, 0 ≤ c ≤ 3 (c ≥ 1 on arms, = e off cross, = 0 at centre). By Lemmas 7, 8, c is
recurrent. c = Δw' with w' integer, so c is in the class of 0; hence c = E, and W = Δ⁻¹E = w'. ∎

Precise weakest form: the conclusion holds iff c ≥ 0 on the arms and the cross contains no FSC of c, i.e. no
segment of an arm (possibly starting at the centre) whose end sites have c = 0 and whose interior has c ≤ 1.

### Equivalent forms of the missing lemma L(2p)
* c_j = δ_j − δ_{j+1} with δ_j := u_j − u_{j−1} ≥ 0 (Lemma 3): L ⟺ the horizontal gradient along the middle row
  strictly decreases from the boundary to the centre (δ_p = 0).
* L ⟺ d_j ≤ e(p−1,j) − 1 for all j: an upper bound on the vertical gradient of w at the middle line.
* L(2p) ⟺ [strong cross relation W = w' holds AND the odd identity's centre row has no 0 except at the centre].
  (⇐: if W = w' then the arm values of E are exactly c_j.) So L is the strong conjecture plus a mild extra.
* By Lemma 1 / Cor. 2, upper bounds on w are equivalent to recurrence statements, so L is genuinely a statement
  about the global structure of e_{2p}, not something the max principle alone can give.

## 5. Status of L  [NUMERICAL]

* Data: every even n = 10..256 (round3-agent5/all) — arm values c_j ∈ {1,2}; also cross-checked that Δw' equals the
  computed odd identity for every n = 2p+1 ≤ 255; n = 2,4,6,8 computed directly (arms [1], [2,1], [2,1,1], [2,2,1,1]).
* n = 512, 1024, 2048 (round2-agent3 odometers, Δw = e verified exactly): arm values ∈ {1,2}.
* Observed finer structure: d_j ∈ {0,1} always; (e(p−1,j), d_j) ∈ {(1,0),(2,0),(2,1),(3,1)}; c = 1 exactly on the
  central-square part of the arm plus isolated sites, c = 2 elsewhere.
* **Consequence (rigorous):** by Theorem 9 the cross relation is now *proved* for every 2p in the checked list
  (incl. 2048 → 2049), using only the even identity: checking L is a certificate.

## 6. Byproducts
* w(p−1, 0) = Σ_{j=0}^{p−1} c_j (telescoping), so under L the boundary-midpoint odometer of the even grid equals the
  sum of the odd identity's centre row over one arm. (n=2048: 1620; 428 ones on the arm.)

## 7. Small exact facts  [PROVED]
* **Odd centre is 0.** By the 8 symmetries, the four neighbours of the centre have equal W, so
  E(p,p) = 4(W(p,p) − W(p−1,p)) ≡ 0 (mod 4); with 0 ≤ E ≤ 3 this forces E(p,p) = 0 and W(p,p) = W(p−1,p).
  (DRSV's "z_mid is always 0".)
* **Odd arm sites next to the centre are ≥ 1**: otherwise {centre, its 4 neighbours} is an FSC (centre: 0 < 4; others: 0 < 1).
* **Even centre 2×2 block is 2**: e(p−1,p−1) = 4w − 2w(p−1,p−1) − w(p−2,p−1) − w(p−1,p−2) = 2(w(p−1,p−1) − w(p−2,p−1)) ∈ {0,2};
  0 would make the 2×2 block an FSC (each site has 2 neighbours in it). Hence in the lift, the arm value next to the
  centre is c_{p−1} = u_{p−1} − u_{p−2} = (e(p−1,p−1))/2 = 1 always.
* **Even middle double row has no 0**: if e(p−1,j) = 0 then also e(p,j) = 0 (mirror), and {(p−1,j),(p,j)} is an FSC.
  Similarly no two horizontally adjacent columns can both have e ≤ 1 in the middle double row (2×2 FSC).
  Consequently, where d_j = 0 we already get c_j = e(p−1,j) ≥ 1; L is only in doubt where d_j ≥ 1, and
  **L ⟸ [d_j ≤ 1 for all j] and [d_j = 1 ⇒ e(p−1,j) ≥ 2]**, both of which hold on all data.
* Telescoping: w(p−1,0) = Σ_{j<p} c_j = n − #{j < p : c_j = 1} (as c_j ∈ {1,2} on data).

## 8. Rectangles: inserting one middle row  [PROVED reduction, NUMERICAL threshold]
Everything in §§1–4 works verbatim for an a×b rectangle with a = 2p even, inserting a copy of row p−1 as a new middle
row (only the reflection across the horizontal midline is used; Lemma 3 holds on rectangles with the same proof).
With u := row p−1 of w_{a×b} (Dirichlet at both ends) and c := −Δ₁u on the new row:
**Theorem 9'.** W_{(a+1)×b} = (w_{a×b} with middle row duplicated)  ⟺  c ≥ 0 and c has no 1D forbidden subconfiguration,
i.e. no two 0s of c separated only by 1s. (⇒: then c = E restricted to the row, which is stable and recurrent;
⇐: Lemmas 7 and 8, the latter now for a path: a run of F has end sites with deg ≤ 1, so they need c = 0, interior ≤ 1.)
The square cross relation is the composition 2p×2p → (2p+1)×2p → (2p+1)×(2p+1).

Numerics (prover/rectL2.py, rectmap.py, rectmax.py; identities by rect.c = stab(6 − stab(6))):
* all even a ≤ 30, 1 ≤ b ≤ 40: the 1D criterion, the strong relation and the weak relation (delete middle row of
  E_{(a+1)×b} = e_{a×b}) agree in all 600 cases. **weak ⇒ strong is [OPEN] as a proof** (weak means h := W − w' ≥ 0
  is harmonic off the new row; I could not rule out a nonzero integer such h).
* For fixed even a the relation holds exactly for b ≤ b_max(a): a = 2..80 gives
  2:3 4:7 6:9 8:11 10:15 12:17 14:19 16:23 18:25 20:27 22:31 24:33 26:37 28:39 30:41 32:45 34:47 36:49 38:53 40:55
  42:57 44:61 46:63 48:67 50:69 52:71 54:75 56:77 58:79 60:83 62:85 64:89 66:91 68:93 70:97 72:99 74:101 76:105 78:107 80:109
  (b_max always odd; checked up to b_max + 7, no recovery). b_max/a ≈ 1.36–1.39. Failure = a pair of 0s in c (at 40×56: isolated 0s at columns 13 and 42; these
  rectangles have no central 2-square; a full-height central 2-stripe only appears later, 40×58).

## 9. Why L resists the max principle (record of failed attempts)
* Shift comparison: f = max(w, w(·+ê₁) − φ) gives w(i+1,j) − w(i,j) ≤ φ(i,j) whenever φ is integer, φ ≥ 0 on the side
  sinks and on row p−1, φ(−1,j) ≥ w(0,j), and Δφ ≥ e(i+1,j) − 3 on rows 0..p−2. To get d ≤ 1 one needs φ(p−2,·) ≤ 1.
  With φ independent of e (Δφ ≥ 0, concave) integrality forces slope ≤ 1 per row, so φ(−1) ≤ p, but w(0,j) ≈ 0.79n ≈ 1.58p.
  The true gradient profile along the middle column has slope −2 per row in the all-3 arm and −1 in the square: a
  convex kink exactly at the square's edge, allowed only because e ≤ 2 there. So any such proof needs the location of
  the 2-square, i.e. the global structure. Same obstruction for reflection-type comparisons.
* Discrete concavity of w along rows is false in general (rows near the top/bottom boundary have −Δ₁ = −1 somewhere,
  checked n ≤ 256), so no "concavity of maximal subsolutions" principle can give L.

## 10. Tool
`prover/checkL.py FILE [n]` (FILE = .npy, raw int32 .bin, or verifier .u8): computes w = Δ⁻¹e exactly by a DST
Poisson solve + rounding (verified Δw = e), prints the arm values and d values, and reports whether L holds, i.e.
whether the cross relation n → n+1 is certified by Theorem 9. n = 2048 takes < 1 s. Certified so far: every even
n ≤ 256, 384, 512, 768, 1000, 1024, 2048 (and the Verifier's sweep logs L=ok for every n it computes).

## Summary of status
* PROVED: max principle / variational characterization; monotonicity toward the centre; c ≤ 3; w' ≤ W; the FSC
  reduction; Theorem 9 (L ⇒ strong cross relation) and its exact converse (strong relation ⟺ arms ≥ 0 with no
  FSC in the cross); same for one-row insertion into a×b rectangles; centre facts (odd centre 0, even centre 2,
  arm next to centre = 1, middle double row has no 0).
* NUMERICAL ONLY: L for squares (all checked n); weak ⇒ strong; the rectangle threshold b_max(a).
* OPEN: L in general (needs the global structure along the middle row); anything about the central square beyond
  the observations in NOTES.
