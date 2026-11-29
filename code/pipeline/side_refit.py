# Refit of the side models on all certified sizes n >= 1000 (sides_all.txt + results.txt), same models as predictions_v2.
import numpy as np, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = {}
for fn in ('sides_all.txt', 'results.txt'):
    for l in open(fn):
        p = l.split()
        if len(p) >= 2 and p[0].isdigit(): d[int(p[0])] = int(p[1])
N = np.array(sorted(k for k in d if k >= 1000), float); S = np.array([d[int(k)] for k in N], float)
def fit(A, y): c, *_ = np.linalg.lstsq(A, y, rcond=None); r = y - A @ c; return c, np.sqrt((r**2).mean()), r
one = np.ones_like(N)
mods = {'A free linear': (np.stack([N, one], 1), 0*N),
        'B 5/12+c*sqrt': (np.stack([one, np.sqrt(N)], 1), 5*N/12),
        'log 5/12+c*ln': (np.stack([one, np.log(N)], 1), 5*N/12),
        'const 5/12+b': (np.stack([one], 1), 5*N/12)}
print(len(N), 'sizes n =', int(N.min()), '..', int(N.max()))
big = N >= 16384
for k, (A, off) in mods.items():
    c, rms, r = fit(A, S - off)
    print(f'{k:16s} params {np.round(c, 6)}  rms {rms:.3f}   residuals at n>=16384: ' + ' '.join(f'{int(n)}:{x:+.2f}' for n, x in zip(N[big], r[big])))
