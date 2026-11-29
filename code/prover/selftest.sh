#!/bin/bash
# Fast test mode (a few minutes on 2 cores).  Expected lines are given in README.md.
cd "$(dirname "$0")"
python3 ident.py                                   # N(pole)=0 identity -> "N(pole) = 0"
python3 chk_float.py                               # interval child reproduces the w4 witness quadratics
python3 mvprove.py 1 1e-9 30 0.5189 0.5212 0.52     # PROVED, PROVED, not proven
python3 mvprove.py 2 1e-10 60 0.5196 0.5202 0.52    # PROVED, PROVED, not proven
python3 mvprove.py 3 1e-12 120 0.5201 0.51995       # PROVED (~1 min), not proven (control; budget)
rm -rf st_out; python3 mkboxes.py 0.5196 2 6 st_boxes.json
for i in 0 1 2 3 4 5; do python3 runner.py st_boxes.json $i 1e-10 st_out 60 > /dev/null & done; wait
python3 combine.py 0.5196 2 st_out                 # *** PROVED ... lam=0.5196 ***
