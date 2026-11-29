#!/usr/bin/env python3
"""Certify the DRSV/Dartois-Magnien cross relation for 2p -> 2p+1 from the EVEN identity alone.
Usage: checkL.py FILE [n]   FILE = .npy (n x n ints) or raw int32 .bin (give n).
Computes w = Delta^{-1} e exactly (DST Poisson solve + rounding, verified by Delta w == e),
then the lifted arm config c_j = 2u_j - u_{j-1} - u_{j+1} on the middle row u = w[p-1, :p].
By prover/proof.md Theorem 9: if all c_j >= 1 the odd identity is the lift (strong form) -- certified.
Also reports monotonicity and d_j = w(p-1,j) - w(p-2,j)."""
import sys, numpy as np
from scipy.fft import dstn, idstn
def load(f, n=None):
    if f.endswith('.npy'): return np.load(f).astype(np.int64)
    if f.endswith('.u8'):
        a = np.fromfile(f, dtype=np.uint8); m = int(round(len(a)**0.5)); return a.reshape(m, m).astype(np.int64)
    return np.fromfile(f, dtype=np.int32).reshape(n, n).astype(np.int64)
def lap(w):
    p = np.pad(w, 1); return 4*w - p[:-2,1:-1] - p[2:,1:-1] - p[1:-1,:-2] - p[1:-1,2:]
def odometer(e):
    n = e.shape[0]
    k = np.arange(1, n+1); lam = 2 - 2*np.cos(np.pi*k/(n+1))
    E = dstn(e.astype(float), type=1)
    W = idstn(E/(lam[:,None]+lam[None,:]), type=1)
    w = np.rint(W).astype(np.int64)
    assert np.abs(W - w).max() < 0.1, 'rounding not clean'
    assert (lap(w) == e).all(), 'Delta w != e'
    return w
if __name__ == '__main__':
    e = load(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
    n = e.shape[0]; assert n % 2 == 0, 'need even n'
    p = n//2; w = odometer(e)
    u = w[p-1, :p]; uu = np.concatenate([[0], u, [u[-1]]]); c = 2*uu[1:-1] - uu[:-2] - uu[2:]
    d = w[p-1, :p] - w[p-2, :p]
    ok = c.min() >= 1 and c.max() <= 3
    print(f'n={n} arm values {sorted(set(c.tolist()))}  d values {sorted(set(d.tolist()))}  '
          f'L holds: {ok}  => cross relation {n}->{n+1} {"CERTIFIED" if ok else "NOT certified"}')
