#!/bin/bash
# Whole overnight pipeline; launch with: nohup setsid ./run_all.sh > run_all.log 2>&1 &
# sched.py: pool of qs jobs (longest first, memory-aware, <=10 procs), burnfull certification,
# side measurement, results.txt, cleanup, stop-new at 05:30 and hard stop at 07:00.
cd "$(dirname "$0")"
export TZ=Africa/Johannesburg
[ -f sq8192.q ] || xz -dk sq8192.q.xz
[ -x qs ] || gcc -O3 -march=native -o qs qs.c -lm
[ -x burnfull ] || gcc -O3 -march=native -o burnfull burnfull.c -lm
[ -x qsf ] || gcc -O3 -march=native -o qsf qsf.c -lm
pgrep -f "hardstop.sh" >/dev/null || (setsid ./hardstop.sh >> hardstop.log 2>&1 < /dev/null &)
exec python3 -u sched.py
