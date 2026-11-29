#!/usr/bin/env python3
# Weekend seeding chains (Claude Code, 27 Nov 2026).
#   chain A: 14240 -> 20480
#   chain B: 14240 -> 16384 -> 24576
# Each size: qsf seeded by the previous certified .q  ->  burnfull (independent full-grid check)
#            -> side.py -> results.txt / certs.txt -> .e to keep/, .q kept in weekend/run/ -> k1 measurement.
# Memory-heavy steps (burnfull, k1 at large n) take weekend/heavy.lock (fcntl), so only one runs at a time,
# also across processes (the k1 batch on keep/ uses the same lock).
# Checkpoint = files. Restart-safe: a size whose keep/ .e and certs line exist is skipped; a size whose qsf
# finished (CERTIFIED line in its log, .q/.e present) goes straight to burnfull; otherwise qsf is rerun.
# Stop at any time with weekend/stop.sh; resume with weekend/start.sh.
import os, sys, time, subprocess, threading, fcntl, signal
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # overnight-compute/
os.chdir(D)
os.environ['TZ'] = 'Africa/Johannesburg'; time.tzset()
TEST = os.environ.get('WK_TEST') == '1'   # small-size dry run writing only into weekend/test
RUN = 'weekend/test' if TEST else 'weekend/run'; LOGS = RUN + '/logs'
KEEP = RUN + '/keep' if TEST else 'keep'
RES = RUN + '/results.txt' if TEST else 'results.txt'
CERTS = RUN + '/certs.txt' if TEST else 'certs.txt'
RATES = RUN + '/rates.txt' if TEST else 'rates.txt'
os.makedirs(LOGS, exist_ok=True); os.makedirs(KEEP, exist_ok=True)
for fn in (RES, CERTS, RATES): open(fn, 'a').close()
CHAINS = {'A': [(20480, 'seed_largest.q')],
          'B': [(16384, 'seed_largest.q'), (24576, f'{RUN}/sq16384.q')],
          'C': [(28672, f'{RUN}/sq24576.q')],     # added 28 Nov 07:15 (upscale 1.17)
          'D': [(32768, f'{RUN}/sq24576.q')]}     # added 28 Nov 07:15 (upscale 1.33)
if TEST:
    CHAINS = {'A': [(2048, 'ktest/s1024.q')], 'B': [(1536, 'ktest/s1024.q'), (2304, f'{RUN}/sq1536.q')]}
lk = threading.Lock(); procs = set(); stopping = False

def ts(): return time.strftime('%Y-%m-%d %H:%M:%S')
def log(*a):
    with lk:
        with open(f'{RUN}/chains.log', 'a') as f: f.write(ts() + ' ' + ' '.join(map(str, a)) + '\n')

class Heavy:   # cross-process lock for memory-heavy steps
    def __enter__(self):
        self.f = open('weekend/heavy.lock', 'a'); fcntl.flock(self.f, fcntl.LOCK_EX); return self
    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN); self.f.close()

def run(cmd, logf, env=None):
    with open(logf, 'a') as out:
        p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, env=env)
        with lk: procs.add(p)
        rc = p.wait()
        with lk: procs.discard(p)
    if stopping: raise SystemExit
    return rc

def certified_done(n):
    if not os.path.exists(f'{KEEP}/sq{n}.e'): return False
    return any(l.split()[0] == str(n) and 'qs=ok burnfull=ok' in l for l in open(CERTS))
def qs_ok(n):
    lf = f'{LOGS}/qs_{n}.log'
    if not os.path.exists(lf): return False
    L = [l for l in open(lf) if l.startswith('a=')]
    return bool(L) and 'CERTIFIED Lv=e:ok' in L[-1] and 'NOT-CERTIFIED' not in L[-1]

def do_size(n, seed):
    pre = f'{RUN}/sq{n}'
    if certified_done(n): log('already certified', n); return True
    if not (qs_ok(n) and os.path.exists(pre + '.q') and os.path.exists(pre + '.e')):
        if not os.path.exists(seed): log('MISSING seed', seed, 'for', n); return False
        lf = f'{LOGS}/qs_{n}.log'
        if os.path.exists(lf): os.replace(lf, lf + f'.prev{int(time.time())}')
        log('START qsf', n, 'seed', seed); t0 = time.time()
        rc = run(['./qsf', str(n), str(n), pre, seed], lf, env=dict(os.environ, MAXR='100000'))
        dt = time.time() - t0
        with lk:
            with open(RATES, 'a') as f: f.write(f'qsf {n} {dt:.0f} seed={seed}\n')
        if rc != 0 or not qs_ok(n): log('QSF FAILED', n, 'rc', rc); return False
        log('qsf CERTIFIED', n, '%.0f s' % dt)
    else:
        log('qsf already done (checkpoint)', n)
    bl = f'{LOGS}/bf_{n}.log'
    def bf_ok():
        return os.path.exists(bl) and 'IDENTITY CERTIFIED' in (open(bl).read().splitlines() or [''])[-1]
    if bf_ok():
        log('burnfull already done (checkpoint)', n); bok = True
    else:
        if os.path.exists(bl): os.replace(bl, bl + f'.prev{int(time.time())}')
        with Heavy():
            log('START burnfull', n); t0 = time.time()
            rc = run(['./burnfull', pre], bl)
            bok = rc == 0 and bf_ok()
            with lk:
                with open(RATES, 'a') as f: f.write(f'bf {n} {time.time()-t0:.0f}\n')
    s = subprocess.run([sys.executable, '-I', 'side.py', pre], capture_output=True, text=True).stdout.strip()
    try: side = int(s.split()[2])
    except Exception: side = None
    def has(fn, tag=''): return any(l.split() and l.split()[0] == str(n) and tag in l for l in open(fn))
    with lk:
        if not has(CERTS, 'qs=ok burnfull=ok') or not bok:
            with open(CERTS, 'a') as f:
                f.write(f'{n} qs=ok burnfull={"ok" if bok else "FAIL"} side={side} {ts()} (weekend chain)\n')
    if not (bok and side is not None):
        log('NOT CERTIFIED by burnfull / no side; files kept', n, bok, side); return False
    with lk:
        if not has(RES):
            with open(RES, 'a') as f: f.write(f'{n} {side} {side - 5*n/12:+.3f}\n')
    log('RESULT', n, side, '%+.3f' % (side - 5*n/12))
    # k1 measurement straight from the true potential (.q), before the .e moves
    if os.path.exists('weekend/k1.py'):
        with Heavy():
            rc = run([sys.executable, 'weekend/k1.py', '--q', pre], f'{LOGS}/k1_{n}.log')
            log('k1 measured', n, 'rc', rc)
    else:
        log('k1.py not present; measure', n, 'later')
    os.replace(pre + '.e', f'{KEEP}/sq{n}.e')   # .q stays in weekend/run as the seed for the next size
    log('DONE', n, '(.e -> keep/, .q kept as seed)')
    return True

def chain(name):
    try:
        for n, seed in CHAINS[name]:
            if not do_size(n, seed): log('chain', name, 'stopped at', n); return
        log('chain', name, 'complete')
    except SystemExit:
        log('chain', name, 'interrupted')
    except Exception as e:
        log('chain', name, 'ERROR', repr(e))

def on_term(*a):
    global stopping
    stopping = True
    log('SIGTERM: killing children')
    with lk:
        for p in list(procs):
            try: p.kill()
            except Exception: pass

if __name__ == '__main__':
    pidf = f'{RUN}/chains.pid'
    if os.path.exists(pidf):
        try:
            old = int(open(pidf).read()); os.kill(old, 0)
            if b'chains.py' in open(f'/proc/{old}/cmdline', 'rb').read(): sys.exit('already running, pid %d' % old)
        except (ProcessLookupError, ValueError, FileNotFoundError): pass
    open(pidf, 'w').write(str(os.getpid()))
    signal.signal(signal.SIGTERM, on_term)
    log('chains.py start pid', os.getpid())
    th = [threading.Thread(target=chain, args=(c,)) for c in CHAINS]
    for t in th: t.start()
    for t in th: t.join()
    log('chains.py exit')
    os.remove(pidf)
