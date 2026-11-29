// Verifier (final): sandpile identity on an a x b rectangle (a,b even), computed on the
// QUARTER domain [0,a/2) x [0,b/2) with sink on the low sides and reflecting (mirror) sides
// at the two symmetry lines (for even sizes the mirror neighbour of a boundary cell is itself).
// The full identity is invariant under both reflections, and toppling is abelian, so a
// symmetric computation on the quarter is exactly the full computation.
//
// Formulation: e = L v for an integer potential v (L = Dirichlet graph Laplacian of the full
// grid, applied to the symmetric extension). Any integer v gives a config in the class of 0.
// Steps: (1) z = L v0 from a warm-start guess v0 (or cold start: stab(6), then stab(6 - s));
// (2) bidirectional relaxation to a stable z (still class 0);
// (3) burning loop: z += beta (beta = # sink neighbours, beta = L 1, class 0), stabilize forward;
//     stop when every site toppled exactly once and z returned to itself = burning test passed
//     => z is stable, recurrent and in the class of 0 => z IS the identity (certified).
// qsf = qs with a faster burning loop (Claude Code, overnight run): a round only touches toppled sites;
// a round with exactly N topplings (each site at most once, Dhar) is then confirmed by one ORIGINAL
// full round (memcpy/compare v, as in qs) -> identical certificate.
// usage: qs a b outprefix [ref.q]   ref.q = int32 a_old,b_old then quarter v (R_old*C_old int32)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
typedef int32_t I;
static int R, C; static int64_t N;
static I *q; static uint8_t *inq;

static inline void topple(I *z, int64_t k, I t, int bid, int64_t *head, int64_t *cnt) {
  int i = (int)(k / C), j = (int)(k % C);
  int sg = (i == R - 1) + (j == C - 1);
  z[k] -= (4 - sg) * t;
  int64_t nb[4]; int m = 0;
  if (i > 0) nb[m++] = k - C;
  if (i < R - 1) nb[m++] = k + C;
  if (j > 0) nb[m++] = k - 1;
  if (j < C - 1) nb[m++] = k + 1;
  for (int r = 0; r < m; r++) {
    int64_t v = nb[r]; z[v] += t;
    if (!inq[v] && (z[v] >= 4 || (bid && z[v] < 0))) { int64_t p = *head + *cnt; if (p >= N) p -= N; q[p] = (I)v; (*cnt)++; inq[v] = 1; }
  }
  if (!inq[k] && (z[k] >= 4 || (bid && z[k] < 0))) { int64_t p = *head + *cnt; if (p >= N) p -= N; q[p] = (I)k; (*cnt)++; inq[k] = 1; }
}
static int64_t relax(I *z, I *v, int bid) {
  int64_t head = 0, cnt = 0, tot = 0;
  for (int64_t k = 0; k < N; k++) if (z[k] >= 4 || (bid && z[k] < 0)) { q[cnt++] = (I)k; inq[k] = 1; }
  while (cnt) {
    int64_t k = q[head]; head++; if (head == N) head = 0; cnt--; inq[k] = 0;
    I t = z[k] >> 2;            // floor(z/4)
    if (t == 0 || (!bid && t < 0)) continue;
    if (t < 0 && z[k] - 4 * t > 3) {} // fine
    topple(z, k, t, bid, &head, &cnt);
    v[k] -= t; tot += (t > 0 ? t : -t);   // invariant z = L v: toppling t at k lowers v[k] by t
  }
  return tot;
}
static int64_t relax_b(I *z, I *v) { // like relax(z,v,0) but initial queue = boundary sites only (others unchanged & stable)
  int64_t head = 0, cnt = 0, tot = 0;
  for (int j = 0; j < C; j++) { int64_t k = j; if (z[k] >= 4 && !inq[k]) { q[cnt++] = (I)k; inq[k] = 1; } }
  for (int i = 1; i < R; i++) { int64_t k = (int64_t)i * C; if (z[k] >= 4 && !inq[k]) { q[cnt++] = (I)k; inq[k] = 1; } }
  while (cnt) {
    int64_t k = q[head]; head++; if (head == N) head = 0; cnt--; inq[k] = 0;
    I t = z[k] >> 2; if (t <= 0) continue;
    topple(z, k, t, 0, &head, &cnt); v[k] -= t; tot += t;
  }
  return tot;
}
static void lap(const I *v, I *z) { // z = L v on quarter with mirror sides
  for (int i = 0; i < R; i++) for (int j = 0; j < C; j++) {
    int64_t k = (int64_t)i * C + j; int64_t s = 4LL * v[k];
    s -= (i > 0 ? v[k - C] : 0); s -= (i < R - 1 ? v[k + C] : v[k]);
    s -= (j > 0 ? v[k - 1] : 0); s -= (j < C - 1 ? v[k + 1] : v[k]);
    z[k] = (I)s; }
}
int main(int argc, char **argv) {
  int a = atoi(argv[1]), b = atoi(argv[2]); const char *pre = argv[3];
  if (a % 2 || b % 2) { fprintf(stderr, "a,b must be even\n"); return 1; }
  R = a / 2; C = b / 2; N = (int64_t)R * C;
  q = malloc(sizeof(I) * N); inq = calloc(N, 1);
  I *z = malloc(sizeof(I) * N), *v = calloc(N, sizeof(I)), *vp = malloc(sizeof(I) * N);
  struct timespec t0, t1; clock_gettime(CLOCK_MONOTONIC, &t0);
  int64_t tot = 0;
  if (argc > 4) {
    FILE *f = fopen(argv[4], "rb"); int ao, bo; if (fread(&ao, 4, 1, f) != 1 || fread(&bo, 4, 1, f) != 1) return 1;
    int Ro = ao / 2, Co = bo / 2; I *vo = malloc(sizeof(I) * (int64_t)Ro * Co);
    if (fread(vo, sizeof(I), (size_t)Ro * Co, f) != (size_t)Ro * Co) return 1; fclose(f);
    double s = (double)(a + 1) * (a + 1) / ((double)(ao + 1) * (ao + 1));
    for (int i = 0; i < R; i++) for (int j = 0; j < C; j++) {
      double x = (i + 1.0) * (ao + 1) / (a + 1) - 1.0, y = (j + 1.0) * (ao + 1) / (a + 1) - 1.0; // columns scaled by a too: end zone scales with a, stripe middle is translation invariant
      int x0 = (int)floor(x), y0 = (int)floor(y); double fx = x - x0, fy = y - y0, val = 0;
      for (int p = 0; p < 2; p++) for (int r = 0; r < 2; r++) {
        int xi = x0 + p, yi = y0 + r; double w = (p ? fx : 1 - fx) * (r ? fy : 1 - fy);
        if (xi < 0 || yi < 0) continue;              // sink: v = 0
        if (xi >= Ro) xi = 2 * Ro - 1 - xi;          // mirror
        if (yi >= Co) yi = Co - 1;                   // beyond old midline: clamp (stripe / mirror)
        if (xi < 0) xi = 0; if (yi < 0) yi = 0;
        val += w * vo[(int64_t)xi * Co + yi];
      }
      v[(int64_t)i * C + j] = (I)llround(val * s);
    }
    free(vo);
    lap(v, z);
    tot += relax(z, v, 1);
  } else { // cold: s = stab(6) with odometer v1; then stab(6 - s) with v2; e = L(v1 - v2)
    I *v2 = calloc(N, sizeof(I));
    for (int64_t k = 0; k < N; k++) z[k] = 6;
    tot += relax(z, v, 0);
    for (int64_t k = 0; k < N; k++) z[k] = 6 - z[k];
    tot += relax(z, v2, 0);
    for (int64_t k = 0; k < N; k++) v[k] = v2[k] - v[k];  // p = v1 - v2 with arrays holding -v1, -v2
    free(v2);
  }
  clock_gettime(CLOCK_MONOTONIC, &t1);
  double secs1 = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
  fprintf(stderr, "a=%d b=%d relax done: topplings %lld, %.1fs\n", a, b, (long long)tot, secs1);
  // optional bulk step: K burning rounds at once (abelian: stab(z + K beta) = K successive rounds)
  if (getenv("K")) { int K = atoi(getenv("K"));
    for (int i = 0; i < R; i++) for (int j = 0; j < C; j++) { z[(int64_t)i * C + j] += K * ((i == 0) + (j == 0)); v[(int64_t)i * C + j] += K; }
    int64_t t = relax(z, v, 0); tot += t;
    clock_gettime(CLOCK_MONOTONIC, &t1);
    fprintf(stderr, "  bulk K=%d: topplings %lld, %.1fs\n", K, (long long)t, (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec)); }
  // burning loop
  int cert = 0, rounds = 0; int maxr = getenv("MAXR") ? atoi(getenv("MAXR")) : 20000;
  int64_t pend = 0; // v offset not yet added (v_true = v + pend)
  for (rounds = 1; rounds <= maxr && !cert; rounds++) {
    for (int j = 0; j < C; j++) z[j] += 1; for (int i = 0; i < R; i++) z[(int64_t)i * C] += 1; pend++;
    int64_t tf = relax_b(z, v); tot += tf;
    if (rounds % 100 == 0 || tf == N) fprintf(stderr, "  fast round %d: topplings %lld (N=%lld)\n", rounds, (long long)tf, (long long)N);
    if (tf != N) continue;
    for (int64_t k = 0; k < N; k++) v[k] += (I)pend; pend = 0;
    // confirm with an original full round (unchanged code below)
    memcpy(vp, v, sizeof(I) * N);
    for (int i = 0; i < R; i++) for (int j = 0; j < C; j++) { z[(int64_t)i * C + j] += (i == 0) + (j == 0); v[(int64_t)i * C + j] += 1; } // beta = L 1
    int64_t t = relax(z, v, 0); tot += t;
    cert = 1; for (int64_t k = 0; k < N; k++) if (v[k] != vp[k]) { cert = 0; break; }  // every site toppled exactly once
    if (!cert) fprintf(stderr, "  WARNING: fast round had N topplings but full round did not pass\n");
    if (rounds <= 3 || rounds % 20 == 0 || cert) fprintf(stderr, "  burn round %d: topplings %lld (N=%lld) %s\n", rounds, (long long)t, (long long)N, cert ? "PASS" : "");
  }
  for (int64_t k = 0; k < N; k++) v[k] += (I)pend;
  // consistency: z == L v - ... check stable & z == L v exactly
  I *chk = malloc(sizeof(I) * N); lap(v, chk); int64_t bad = 0;
  for (int64_t k = 0; k < N; k++) if (chk[k] != z[k] || z[k] < 0 || z[k] > 3) bad++;
  clock_gettime(CLOCK_MONOTONIC, &t1);
  double secs = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
  // first all-2 column (full rectangle, by symmetry: quarter column all-2 over all R rows)
  int w = -1; for (int j = 0; j < C && w < 0; j++) { int ok = 1; for (int i = 0; i < R; i++) if (z[(int64_t)i * C + j] != 2) { ok = 0; break; } if (ok) w = j; }
  printf("a=%d b=%d w=%d w/a=%.5f HA=%.2f HB=%.2f H0=%.2f topplings=%lld burnrounds=%d secs=%.1f %s Lv=e:%s\n", a, b, w, (double)w / a,
         (1 + sqrt(3.0)) / 4 * a, sqrt(119.0) / 16 * a, 11.0 * a / 16, (long long)tot, rounds - 1, secs, cert ? "CERTIFIED" : "NOT-CERTIFIED", bad ? "BAD" : "ok");
  fflush(stdout);
  char fn[512]; snprintf(fn, sizeof fn, "%s.q", pre); FILE *f = fopen(fn, "wb");
  fwrite(&a, 4, 1, f); fwrite(&b, 4, 1, f); fwrite(v, sizeof(I), N, f); fclose(f);
  snprintf(fn, sizeof fn, "%s.e", pre); f = fopen(fn, "wb"); uint8_t *bb = malloc(N);
  for (int64_t k = 0; k < N; k++) bb[k] = (uint8_t)z[k]; fwrite(bb, 1, N, f); fclose(f);
  return cert && !bad ? 0 : 2;
}
