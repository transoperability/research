#!/bin/bash
# worker w of 2: slices w, w+2, ... of 64
w=$1; for p in $(seq $w 2 63); do nice -n 19 ./ext_sym 9 5 8 9 $p 64 > n9_part_$p.txt; echo "part $p rc=$?" >> n9_worker_$w.log; done
