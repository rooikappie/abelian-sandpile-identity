#!/bin/bash
# Start (or resume) the weekend chains in the background, detached from any terminal/chat.
cd "$(dirname "$0")/.." || exit 1
export TZ=Africa/Johannesburg
mkdir -p weekend/run
setsid nohup python3 -u weekend/chains.py >> weekend/run/chains.out 2>&1 < /dev/null &
echo "started pid $!"
