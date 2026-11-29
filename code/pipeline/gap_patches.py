#!/usr/bin/env python3
# Diagonal-gap patch test (Claude Code, 28 Nov 2026) - windowed exact-match test of the Referee's q3b.py, done in
# exact integer arithmetic instead of float uniform_filter + tolerance.
# Conventions copied from q3b.py: u = -v (Delta u = e), full grid with the top-left corner at the origin,
#   uxx = second difference along axis 0, uyy along axis 1, uxy = (u[i+1,j+1]-u[i+1,j-1]-u[i-1,j+1]+u[i-1,j-1])/4.
# A w x w window "matches" target (h11, h22, tau) iff its window means equal the target exactly:
#   sum uxx = h11 w^2, sum uyy = h22 w^2, sum 4uxy = 4 tau w^2   (integers when q | w).
# "T" = mirror orientation (uxx and uyy swapped).
# Crop: rows/cols < 0.4 n of the quarter potential (.q = top-left quadrant of v, zero Dirichlet outside).
# usage: gap_patches.py PREFIX [PREFIX ...]       (reads PREFIX.q)
import numpy as np, sys
from fractions import Fraction as F
from scipy import ndimage

def load(pre):
    with open(pre + '.q', 'rb') as f:
        a, b = np.fromfile(f, np.int32, 2); R = a // 2
        L = int(0.4 * a)
        v = np.fromfile(f, np.int32, count=R * R).reshape(R, R)[:L + 1, :L + 1]
    u = np.zeros((L + 2, L + 2), np.int64); u[1:, 1:] = -v.astype(np.int64)   # row/col 0 = sink boundary (u = 0)
    return int(a), u

def window_sum(A, w):   # sums over all w x w windows (top-left anchored), exact int64
    S = np.zeros((A.shape[0] + 1, A.shape[1] + 1), np.int64)
    np.cumsum(A, 0, out=S[1:, 1:]); np.cumsum(S[1:, 1:], 1, out=S[1:, 1:])
    return S[w:, w:] - S[:-w, w:] - S[w:, :-w] + S[:-w, :-w]

def targets():
    T = []
    T.append(('q=3 tau=-1/3 [calib]', 3, F(1), F(10, 9), F(-1, 3)))
    T.append(('q=3 tau=-2/3 [calib]', 3, F(1), F(10, 9), F(-2, 3)))
    for q in (4, 5):
        for p in range(1, q):
            if np.gcd(p, q) == 1: T.append((f'q={q} tau=-{p}/{q}', q, F(1), 1 + F(1, q * q), F(-p, q)))
    # controls: right tau, wrong curvature 1/4 (1/4 = 1/q^2 only for q = 2, whose tau = -1/2 is not used here)
    for q, p in ((3, 2), (4, 1), (4, 3), (5, 2)):
        T.append((f'CONTROL q={q} tau=-{p}/{q} rho=1/4', q, F(1), F(5, 4), F(-p, q)))
    # second control: q=4 curvature with a q=3 tau
    T.append(('CONTROL rho=1/16 tau=-1/3', 12, F(1), F(17, 16), F(-1, 3)))
    return T

def run(pre):
    n, u = load(pre)
    c = u[1:-1, 1:-1]
    uxx = (u[2:, 1:-1] - 2 * c + u[:-2, 1:-1]).astype(np.int32)
    uyy = (u[1:-1, 2:] - 2 * c + u[1:-1, :-2]).astype(np.int32)
    d4 = (u[2:, 2:] - u[2:, :-2] - u[:-2, 2:] + u[:-2, :-2]).astype(np.int32)   # = 4 uxy
    del u, c
    # cells of the second-difference arrays: index i <-> grid row i (0-based from the corner), centre (i+0.5)/n
    L = uxx.shape[0] - 1; uxx, uyy, d4 = uxx[:L, :L], uyy[:L, :L], d4[:L, :L]   # drop the last row/col (mirror-free crop edge)
    out = []
    for name, q, h11, h22, tau in targets():
        for orient in ('', 'T'):
            A, B = (uxx, uyy) if orient == '' else (uyy, uxx)
            res = []
            for w in (q, 2 * q, 3 * q, 4 * q):
                w2 = w * w
                t1, t2, t3 = h11 * w2, h22 * w2, 4 * tau * w2
                if t1.denominator != 1 or t2.denominator != 1 or t3.denominator != 1:
                    res.append((w, None)); continue
                m = window_sum(A, w) == int(t1)
                m &= window_sum(B, w) == int(t2)
                m &= window_sum(d4, w) == int(t3)
                k = int(m.sum())
                if k == 0: res.append((w, 0, None)); continue
                # footprint = union of matching windows; components of the footprint
                H, Wd = A.shape   # footprint = union of the matching windows (exact, via window sums)
                P = np.zeros((H + w - 1, Wd + w - 1), np.int64); P[w - 1:w - 1 + m.shape[0], w - 1:w - 1 + m.shape[1]] = m
                fp = window_sum(P, w) > 0; del P
                lab, nc = ndimage.label(fp)
                sizes = ndimage.sum(fp, lab, range(1, nc + 1))
                comps = []
                for Lb in np.argsort(-sizes)[:4] + 1:
                    ii, jj = np.nonzero(lab == Lb)
                    comps.append((int(sizes[Lb - 1]), (ii.mean() + 0.5) / n, (jj.mean() + 0.5) / n,
                                  (ii.min() + 0.5) / n, (ii.max() + 0.5) / n, (jj.min() + 0.5) / n, (jj.max() + 0.5) / n))
                res.append((w, k, (nc, comps)))
                del lab, fp, m
            out.append((name + (' (T)' if orient else ''), res))
    return n, out

if __name__ == '__main__':
    for pre in sys.argv[1:]:
        n, out = run(pre)
        print(f'### n = {n}  ({pre}.q, crop 0.4n)', flush=True)
        for name, res in out:
            hit = any(r[1] for r in res if r[1] is not None)
            print(f'{name:38s} {"MATCH" if hit else "no match"}', flush=True)
            for r in res:
                if r[1] is None: print(f'    w={r[0]:3d}: target not integral'); continue
                if r[1] == 0: print(f'    w={r[0]:3d}: 0 windows'); continue
                nc, comps = r[2]
                s = '; '.join(f'{c[0]} cells @ (x={c[1]:.4f}, y={c[2]:.4f}) x∈[{c[3]:.4f},{c[4]:.4f}] y∈[{c[5]:.4f},{c[6]:.4f}]' for c in comps)
                print(f'    w={r[0]:3d}: {r[1]} windows, {nc} patch(es); largest: {s}', flush=True)
