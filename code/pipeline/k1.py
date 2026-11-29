#!/usr/bin/env python3
# k1 contact-ratio test (Claude Code, 27 Nov 2026).
# Measurement = sqana.py meas() (same masks, erosion, component choice, quadratic fit), with leaner memory use.
# Potential: either the true one from a .q (qs/qsf output), or rebuilt from a quarter identity .e by an exact
# Poisson solve on the quarter: full grid is mirror-symmetric in both axes, so only odd DST-I modes occur;
# each axis is done as  mirror quarter -> DST-I of length n -> keep odd modes  (and the inverse with zeros at
# even modes). L v = e with L = 4 - adjacency (Dirichlet outside), v >= 0; sqana's u = -v.
# usage:  k1.py --q PREFIX          (uses PREFIX.q)
#         k1.py --e N [N ...]       (rebuilds from keep/sqN.e)
#         k1.py --validate          (rebuild keep/sq14240.e, compare with seed_largest.q exactly)
# Appends per-level rows to weekend/k1_meas.txt and one summary line per size to weekend/k1_results.txt.
import numpy as np, sys, os, time
from scipy import ndimage
from scipy.fft import dst, idst
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
W = os.cpu_count() and 4

def loadq(fn):
    with open(fn, 'rb') as f:
        a, b = np.fromfile(f, np.int32, 2); v = np.fromfile(f, np.int32).reshape(a // 2, b // 2)
    return int(a), v

def rebuild(efile, n):
    R = n // 2
    e = np.fromfile(efile, np.uint8)
    assert e.size == R * R, (e.size, R)
    Q = e.reshape(R, R).astype(np.float64)
    k = np.arange(1, n + 1, 2)                              # odd modes
    lam = 4 * np.sin(np.pi * k / (2 * (n + 1))) ** 2        # eigenvalues of the 1D positive Laplacian
    def fwd(A, axis):   # A: R x R (quarter along axis) -> odd-mode coefficients, R x R
        F = np.concatenate([A, np.flip(A, axis)], axis=axis)
        Y = dst(F, type=1, axis=axis, workers=W, overwrite_x=True); del F
        return np.ascontiguousarray(Y[0::2] if axis == 0 else Y[:, 0::2])
    def inv(B, axis):
        shp = (n, R) if axis == 0 else (R, n)
        Z = np.zeros(shp)
        if axis == 0: Z[0::2] = B
        else: Z[:, 0::2] = B
        del B
        Y = idst(Z, type=1, axis=axis, workers=W, overwrite_x=True); del Z
        return np.ascontiguousarray(Y[:R] if axis == 0 else Y[:, :R])
    T = fwd(Q, 0); del Q
    T = fwd(T, 1)
    T /= (lam[:, None] + lam[None, :])
    T = inv(T, 1)
    v = inv(T, 0); del T
    vr = np.rint(v)
    res = float(np.abs(v - vr).max()); del v
    assert res < 1e-3, f'rebuild residual {res}'
    return vr.astype(np.int64), res

def meas(n, v, mmax=9, minsize=8):
    # identical logic to sqana.meas (NE quadrant, u = -v[:, ::-1]); coordinates only on the component
    R = n // 2
    u = -v[:, ::-1].astype(np.int64)
    up = np.zeros((R + 2, R + 2), np.int64); up[1:-1, 1:-1] = u
    up[-1, 1:-1] = u[-1]; up[1:-1, 0] = u[:, 0]; up[-1, 0] = u[-1, 0]
    uxx = (up[1:-1, 2:] - 2 * up[1:-1, 1:-1] + up[1:-1, :-2]).astype(np.int32)
    uyy = (up[2:, 1:-1] - 2 * up[1:-1, 1:-1] + up[:-2, 1:-1]).astype(np.int32)
    uxy = (-(up[2:, 2:] - up[2:, 1:-1] - up[1:-1, 2:] + up[1:-1, 1:-1])).astype(np.int32)
    del up
    base = (uxx == 1) & (uyy == 2); del uxx, uyy
    out = []
    for m in range(1, mmax + 1):
        mk = base & (uxy == -m)
        e = ndimage.binary_erosion(mk, structure=np.ones((3, 3))); del mk
        lab, k = ndimage.label(e)
        if k == 0: break
        sizes = ndimage.sum(e, lab, range(1, k + 1)); del e
        objs = ndimage.find_objects(lab); got = False
        for L in np.argsort(-sizes)[:10] + 1:
            if sizes[L - 1] < minsize: break
            sl = objs[L - 1]
            ii, kk = np.nonzero(lab[sl] == L); ii = ii + sl[0].start; kk = kk + sl[1].start
            x = (kk + 0.5) / n; y = (n / 2 - ii - 0.5) / n
            if not (x.mean() >= 0 and y.mean() > x.mean()): continue
            z = u[ii, kk] / n ** 2; q = 0.5 * (x * x + 2 * y * y) - m * x * y
            A = np.stack([x, y, np.ones_like(x)], 1); cc, *_ = np.linalg.lstsq(A, z - q, rcond=None)
            res = np.abs(z - q - A @ cc).max() * n * n
            out.append((n, m, int(ii.size), 0.5 + (-m * 0.5 + cc[0]), cc[0] - cc[1], res)); got = True; break
        del lab
        if not got: break
    return out

def record(n, rows, src):
    with open('weekend/k1_meas.txt', 'a') as f:
        for r in rows: f.write('%d %d %d %.7f %.7f %.3g %s\n' % (*r, src))
    d = {r[1]: r for r in rows}
    if 1 in d and 2 in d:
        d1, j1, d2 = d[1][3], d[1][4], d[2][3]
        line = '%d %.7f %.7f %.7f %.6f %.6f %s' % (n, d1, d2, j1, (0.5 - j1) / d1, d2 / d1, src)
        with open('weekend/k1_results.txt', 'a') as f: f.write(line + '\n')
        print(line, flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--validate':
        t = time.time(); vr, res = rebuild('keep/sq14240.e', 14240)
        n, vq = loadq('seed_largest.q'); assert n == 14240
        dif = int(np.abs(vr - vq).max()); dneg = int(np.abs(vr + vq).max())
        print(f'validate n=14240: rebuild residual {res:.2e}; max|rebuilt - q| = {dif}; max|rebuilt + q| = {dneg}; '
              f'{time.time()-t:.0f}s', flush=True)
        r1 = meas(n, vq); r2 = meas(n, vr)
        print('meas identical on .q and rebuilt:', r1 == r2, flush=True)
        for r in r1: print(*r)
    elif a[0] == '--q':
        for pre in a[1:]:
            n, v = loadq(pre + '.q'); record(n, meas(n, v), 'q')
    elif a[0] == '--e':
        for s in a[1:]:
            n = int(s); t = time.time(); v, res = rebuild(f'keep/sq{n}.e', n)
            rows = meas(n, v); del v
            record(n, rows, 'e-rebuilt(res=%.1e,%ds)' % (res, time.time() - t))
