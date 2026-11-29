# Overnight pool scheduler (launched by run_all.sh; runs independently of the chat session).
# - qs solver jobs, longest first, warm-started from sq8192.q, each logging to logs/qs_<n>.log
# - for each finished size: check the qs CERTIFIED line, run burnfull, measure side (side.py),
#   append "n side side-5n/12" to results.txt (only if both certificates pass), delete .q/.e
#   (keep the largest finished square's .q as seed_largest.q)
# - concurrency: <= SLOTS processes, and memory: keep >= 25% of MemTotal available, counting
#   each running job's not-yet-touched peak memory as reserved
# - (v5) start a job only if its estimated finish is before 06:45; hard stop at HARD
#   (07:00): kill everything still running (plus the independent watchdog hardstop.sh).
import os, sys, time, subprocess, signal, datetime, re, math
# v3 (22:50): new jobs use ./qsf (same solver, faster burning loop, same certificate; MAXR=100000);
# seed = nearest finished certified square (or sq8192.q), upscaling at most RUP x (large upscale
# ratios need thousands of burning rounds); order = largest size that has such a seed; sizes in
# skip.txt are not (re)started. Finished .q files are kept in seeds/ until the end of the run.

D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
SLOTS = int(os.environ.get('SLOTS', 10))
SEED = 'sq8192.q'
os.makedirs('logs', exist_ok=True); os.makedirs('work', exist_ok=True); os.makedirs('seeds', exist_ok=True)
RUP = float(os.environ.get('RUP', 1.6))
# v5 (Dirk, 23:xx): no fixed 05:30 stop-new; a job starts only if its estimated finish (measured
# run times, see est_*) is before DEADLINE = 06:45; hard stop 07:00 kills every process.

def tstamp(): return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
def log(*a): print(tstamp(), *a, flush=True)

now = datetime.datetime.now()
def next_at(h, m):
    t = now.replace(hour=h, minute=m, second=0, microsecond=0)
    if t <= now: t += datetime.timedelta(days=1)
    return t.timestamp()
STOP_NEW = float(os.environ.get('STOP_NEW', next_at(5, 30)))
HARD = float(os.environ.get('HARD', next_at(7, 0)))
DEADLINE = HARD - 900   # 06:45
def load_rates():
    r = {'qsf': [], 'bf': []}
    if os.path.exists('rates.txt'):
        for l in open('rates.txt'):
            k, n, sec = l.split()[:3]; r.setdefault(k, []).append((int(n), float(sec)))
    return r
def est_qs(n):   # conservative: slowest measured qsf rate (s / n^3) x 1.25; default 3e-9 s/n^3
    # v9: only runs seeded from sq8192.q (all new jobs are) - seed-18080 runs are much slower
    sd = {}
    for l in open('seeds.txt'): sd[int(l.split()[0])] = l.split()[1]
    r = [(m, sec) for m, sec in load_rates()['qsf'] if sd.get(m) == 'seed=' + SEED]
    c = max(sec / m ** 3 for m, sec in r[-int(os.environ.get('RATE_LASTK', 3)):]) if r else 3e-9   # v11/v12: slowest of the K most recent (load-matched) runs
    # v7: running qsf jobs give a lower bound on their own rate (elapsed / n^3)
    now_ = time.time()
    for j in running.values():
        if j['kind'] == 'qs' and j.get('solver') == 'qsf' and sd.get(j['n']) == 'seed=' + SEED: c = max(c, (now_ - j['t0']) / j['n'] ** 3)
    return 1.25 * c * n ** 3
def est_bf(n):   # burnfull + side: slowest measured (s / n^2) x 1.5; default 900 s
    r = load_rates()['bf']; return 1.5 * max(sec / m ** 2 for m, sec in r) * n * n + 300 if r else 900
log('start-deadline', datetime.datetime.fromtimestamp(HARD - 900), 'HARD', datetime.datetime.fromtimestamp(HARD), 'SLOTS', SLOTS)

# targets from predictions.txt (read-only)
targets = [int(l.split()[0]) for l in open('predictions.txt') if l.strip() and not l.startswith('#')]
main = sorted([n for n in targets if n != 32768], reverse=True)   # 24576 first, then 19840 ... 12000
OPTIONAL = 32768 if 32768 in targets else None
done = set()
if os.path.exists('results.txt'):
    done = {int(l.split()[0]) for l in open('results.txt') if l.strip() and not l.startswith('#')}
skip = {int(x) for x in open('skip.txt').read().split()} if os.path.exists('skip.txt') else set()
queue = [n for n in main if n not in done and n not in skip]
def seeds_avail():
    d = {8192: SEED}
    for f in os.listdir('seeds'):
        m = re.fullmatch(r'sq(\d+)\.q', f)
        if m: d[int(m.group(1))] = 'seeds/' + f
    return d
def pick_seed(n):
    # v8 (03:30): measured: relaxing from a generic finished square (18080) costs 5-7e10 topplings
    # (2-3+ h) at n ~ 17000-19000, vs ~0.7-1e10 from sq8192; so use sq8192 whenever n/8192 <= 2.1
    if n / 8192 <= 2.1: return (8192, SEED)
    c = [(abs(math.log(n / m)), m, f) for m, f in seeds_avail().items() if m != n and (m > n or n / m <= RUP)]
    return min(c)[1:] if c else None
log('queue', queue)

GB = 1 << 30
def mem_qs(n): return 21 * (n // 2) ** 2 + 64 * 2**20        # q,inq,z,v,vp + chk at the end
def mem_bf(n): return 12 * n * n + 2 * (n // 2) ** 2 + 64 * 2**20  # burnfull full-grid arrays
def meminfo():
    m = {}
    for l in open('/proc/meminfo'):
        k, v = l.split(':'); m[k] = int(v.split()[0]) * 1024
    return m
TOTAL = meminfo()['MemTotal']; RESERVE = 0.25 * TOTAL
def rss(pid):
    try:
        for l in open(f'/proc/{pid}/status'):
            if l.startswith('VmRSS:'): return int(l.split()[1]) * 1024
    except Exception: pass
    return 0

running = {}   # pid -> dict(kind, n, peak, proc, t0)
certq = []     # sizes whose qs finished OK, waiting for burnfull
class Adopted:   # a qs/burnfull process started by an earlier scheduler instance (not our child)
    def __init__(self, pid, kind, n): self.pid, self.kind, self.n = pid, kind, n
    def poll(self):
        try:
            st = open(f'/proc/{self.pid}/stat').read().split(')')[-1].split()[0]
            if st != 'Z': return None
        except FileNotFoundError: pass
        if not os.path.exists(f'logs/{self.kind}_{self.n}.log'): return 2
        if self.kind == 'qs':
            l = [x for x in open(f'logs/qs_{self.n}.log') if x.startswith('a=')]
            return 0 if l and 'CERTIFIED Lv=e:ok' in l[-1] and 'NOT-CERTIFIED' not in l[-1] else 2
        return 0 if 'IDENTITY CERTIFIED' in open(f'logs/bf_{self.n}.log').read() else 2
    def kill(self):
        try: os.kill(self.pid, signal.SIGKILL)
        except ProcessLookupError: pass
    def wait(self, timeout=None):
        t = time.time()
        while self.poll() is None and time.time() - t < (timeout or 30): time.sleep(0.5)
class _NullOut:
    def close(self): pass
def pstart(d):   # process start time (epoch) from /proc/<pid>/stat field 22
    btime = int([l for l in open('/proc/stat') if l.startswith('btime')][0].split()[1])
    return btime + int(open(f'/proc/{d}/stat').read().rsplit(')', 1)[1].split()[19]) / os.sysconf('SC_CLK_TCK')
for d in os.listdir('/proc'):
    if not d.isdigit(): continue
    try: a = open(f'/proc/{d}/cmdline', 'rb').read().split(b'\0')
    except Exception: continue
    if len(a) >= 2 and a[0] in (b'./qs', b'./qsf', b'./burnfull') and os.path.realpath(f'/proc/{d}/cwd') == D:
        kind = 'bf' if a[0] == b'./burnfull' else 'qs'; pre = a[3 if kind == 'qs' else 1].decode(); n = int(pre.split('sq')[-1])
        pid = int(d); peak = mem_qs(n) if kind == 'qs' else mem_bf(n)
        running[pid] = dict(kind=kind, n=n, peak=peak, proc=Adopted(pid, kind, n), t0=pstart(d), out=_NullOut(), solver=a[0].decode()[2:])
        log('ADOPT', kind, n, 'pid', pid)
        if n in queue: queue.remove(n)
# sizes whose qs finished (certified) under an earlier instance but were never fully processed
for n in list(queue):
    lg = f'logs/qs_{n}.log'
    if os.path.exists(lg) and os.path.exists(f'work/sq{n}.e') and any(l.startswith('a=') and 'CERTIFIED Lv=e:ok' in l and 'NOT-' not in l for l in open(lg)):
        queue.remove(n); certq.append(n); log('RECOVER finished qs, queue for burnfull', n)
rate = []      # observed secs / n^3 of finished qs jobs

def can_start(peak):
    if len(running) >= SLOTS: return False
    # v6: reserve the not-yet-touched peak of the two largest pending jobs (end-of-run arrays are
    # touched only in a job's last minute, so all jobs never peak at once)
    pend = sorted((max(0, j['peak'] - rss(p)) for p, j in running.items()), reverse=True)
    pending = sum(pend[:2])
    return meminfo()['MemAvailable'] - pending - peak >= RESERVE

def start(kind, n):
    pre = f'work/sq{n}'
    if kind == 'qs':
        sm, seed = pick_seed(n) or (8192, SEED)
        cmd = ['./qsf', str(n), str(n), pre, seed]; peak = mem_qs(n)
        with open('seeds.txt', 'a') as f: f.write(f'{n} seed={seed} ({sm}) solver=qsf {tstamp()}\n')
        out = open(f'logs/qs_{n}.log', 'w')
    else:
        cmd = ['./burnfull', pre]; peak = mem_bf(n)
        out = open(f'logs/bf_{n}.log', 'w')
    p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, env=dict(os.environ, MAXR='100000'))
    running[p.pid] = dict(kind=kind, n=n, peak=peak, proc=p, t0=time.time(), out=out, solver=cmd[0][2:])
    log('START', kind, n, 'pid', p.pid, cmd[-1], 'peakGB %.2f' % (peak / GB), 'running', len(running))

kept_seed_n = int(open('seed_largest.txt').read()) if os.path.exists('seed_largest.txt') else 0
def after_bf(n, ok):
    global kept_seed_n
    pre = f'work/sq{n}'
    qline = [l for l in open(f'logs/qs_{n}.log') if l.startswith('a=')]
    qok = bool(qline) and 'CERTIFIED Lv=e:ok' in qline[-1] and 'NOT-CERTIFIED' not in qline[-1]
    try:
        s = subprocess.run([sys.executable, '-I', 'side.py', pre], capture_output=True, text=True, timeout=max(10, min(1800, HARD - time.time() - 120))).stdout.strip()
        side = int(s.split()[2])
    except Exception as e:
        log('SIDE FAIL', n, e); side = None
    with open('certs.txt', 'a') as f:
        f.write(f'{n} qs={"ok" if qok else "FAIL"} burnfull={"ok" if ok else "FAIL"} side={side} {tstamp()}\n')
    if qok and ok and side is not None:
        with open('results.txt', 'a') as f:
            f.write(f'{n} {side} {side - 5 * n / 12:+.3f}\n')
        log('RESULT', n, side, '%+.3f' % (side - 5 * n / 12))
        # keep the largest finished square's .q as seed, delete the rest
        os.replace(pre + '.q', f'seeds/sq{n}.q')
        if n > kept_seed_n:
            kept_seed_n = n
            with open('seed_largest.txt', 'w') as f: f.write(f'{n}\n')
    else:
        log('NOT CERTIFIED / no side, keeping files for inspection', n, qok, ok, side)
        return
    os.makedirs('keep', exist_ok=True)
    os.replace(pre + '.e', f'keep/sq{n}.e')   # v4 (Cloud request 20:55): keep every certified .e
    try: os.remove(pre + '.q')
    except FileNotFoundError: pass

def killall(reason):
    for p, j in list(running.items()):
        log('KILL', j['kind'], j['n'], 'pid', p, reason)
        try: j['proc'].kill()
        except Exception: pass
    for p, j in list(running.items()):
        try: j['proc'].wait(timeout=30)
        except Exception: pass

def sweep():   # kill any qs/qsf/burnfull/side.py whose cwd is this folder (e.g. orphans)
    for d in os.listdir('/proc'):
        if not d.isdigit() or int(d) == os.getpid(): continue
        try:
            a = open(f'/proc/{d}/cmdline', 'rb').read().split(b'\0')
            if os.path.realpath(f'/proc/{d}/cwd') == D and (a[0] in (b'./qs', b'./qsf', b'./burnfull') or b'side.py' in a):
                os.kill(int(d), signal.SIGKILL); log('SWEEP kill', d, a[0])
        except Exception: pass
def handler(sig, frm):
    killall(f'signal {sig}'); sys.exit(1)
signal.signal(signal.SIGTERM, handler)

def cleanup_seeds():
    ns = sorted(int(f[2:-2]) for f in os.listdir('seeds') if re.fullmatch(r'sq\d+\.q', f))
    if not ns: return
    os.replace(f'seeds/sq{ns[-1]}.q', 'seed_largest.q')
    for m in ns[:-1]: os.remove(f'seeds/sq{m}.q')
    log('cleanup: kept', ns[-1], 'as seed_largest.q, deleted', len(ns) - 1, 'other .q seeds')
optional_started = False
last_status = 0
def step():
    global queue, optional_started, last_status
    t = time.time()
    if t >= HARD:
        killall('HARD STOP 07:00'); sweep()
        with open('certs.txt', 'a') as f:
            f.write(f'# hard stop {tstamp()}: killed {[ (j["kind"], j["n"]) for j in running.values()]}, never started {queue}\n')
        log('HARD STOP. unstarted:', queue); cleanup_seeds(); return True
    # reap
    for p, j in list(running.items()):
        rc = j['proc'].poll()
        if rc is None: continue
        j['out'].close(); del running[p]
        el = t - j['t0']
        log('END', j['kind'], j['n'], 'rc', rc, 'secs %.0f' % el)
        if rc == 0 and j['solver'] in ('qsf', 'burnfull'):
            with open('rates.txt', 'a') as f: f.write(f"{'bf' if j['kind'] == 'bf' else 'qsf'} {j['n']} {el:.0f}\n")
        if j['kind'] == 'qs':
            if rc == 0:
                rate.append(el / j['n'] ** 3); certq.append(j['n'])
            else:
                with open('certs.txt', 'a') as f: f.write(f'{j["n"]} qs rc={rc} FAILED {tstamp()}\n')
        else:
            txt = open(f'logs/bf_{j["n"]}.log').read()
            after_bf(j['n'], rc == 0 and 'IDENTITY CERTIFIED' in txt)
    # certification first (allowed until HARD-20min for runs that already finished)
    blocked = False
    while certq:
        n = max(certq)
        if t + est_bf(n) >= DEADLINE: log('no time for burnfull', n); certq.remove(n); continue
        if can_start(mem_bf(n)): certq.remove(n); start('bf', n)
        else: blocked = True; break
    # new solver runs (longest first; backfill smaller ones if the biggest does not fit in memory)
    fits = lambda n: t + est_qs(n) + est_bf(n) < DEADLINE
    if not blocked:
        for n in sorted(queue):   # v8: smallest first (most sizes before 06:45)
            if len(running) >= SLOTS: break
            if pick_seed(n) is None or not fits(n): continue
            if can_start(mem_qs(n)): queue.remove(n); start('qs', n)
        # optional 32768: only if every main size is started and the observed rate says it
        # clearly finishes (x1.5 margin) before STOP_NEW
        if OPTIONAL and not queue and not optional_started and rate and len(running) < SLOTS:
            est = max(rate) * OPTIONAL ** 3 * 1.5
            if t + est + est_bf(OPTIONAL) < DEADLINE and can_start(mem_qs(OPTIONAL)):
                optional_started = True; start('qs', OPTIONAL)
    if queue and not any(fits(n) for n in queue):
        if t - globals().get('_last_nofit', 0) > 600: log('currently no queued size fits before 06:45:', queue); globals()['_last_nofit'] = t
    if not running and not certq and queue and not any(fits(n) for n in queue): queue = []
    if not running and not queue and not certq and (optional_started or not OPTIONAL or t >= DEADLINE or (not rate)):
        log('ALL DONE'); cleanup_seeds(); return True
    if not running and not queue and not certq and OPTIONAL and not optional_started:
        est = max(rate) * OPTIONAL ** 3 * 1.5 if rate else 1e9
        if t + est >= DEADLINE: log('ALL DONE (32768 skipped: est %.1f h does not fit)' % (est / 3600)); cleanup_seeds(); return True
    if t - last_status > 600:
        last_status = t
        with open('status.txt', 'w') as f:
            f.write(f'{tstamp()} running={[(j["kind"], j["n"], int(t - j["t0"])) for j in running.values()]} '
                    f'queue={queue} certq={certq} MemAvailGB={meminfo()["MemAvailable"]/GB:.1f}\n')
    return False
while True:
    try:
        if step(): break
    except Exception as e:
        import traceback; log('ERROR in scheduler step (continuing):', repr(e)); traceback.print_exc()
        if time.time() >= HARD: killall('HARD STOP after error'); sweep(); break
    time.sleep(10)
