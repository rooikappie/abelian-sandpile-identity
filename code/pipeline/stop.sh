#!/bin/bash
# Stop the weekend chains safely at any time. Finished sizes are kept; an unfinished qsf is rerun on resume.
cd "$(dirname "$0")/.." || exit 1
D=$(pwd -P)
P=$(cat weekend/run/chains.pid 2>/dev/null)
[ -n "$P" ] && kill -TERM "$P" 2>/dev/null && sleep 3
for p in /proc/[0-9]*; do
  pid=${p#/proc/}; [ "$(readlink $p/cwd 2>/dev/null)" = "$D" ] || continue
  c=$(tr '\0' ' ' < $p/cmdline 2>/dev/null)
  case "$c" in ./qsf*|./qs\ *|./burnfull*|*weekend/chains.py*|*weekend/k1.py*) echo "kill $pid: $c"; kill -9 $pid ;; esac
done
rm -f weekend/run/chains.pid
echo stopped
