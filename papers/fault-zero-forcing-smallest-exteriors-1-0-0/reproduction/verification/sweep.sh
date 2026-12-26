#!/bin/bash
# pendant-path family on the 6-vertex core (u=0,v=1): lengths a@3, b@5, c@4. usage: sweep.sh t maxtotal r1 r2 r3
t=$1; M=$2; r1=$3; r2=$4; r3=$5
for a in $(seq 0 $M); do for b in $(seq 0 $M); do for c in $(seq 0 $M); do
  [ $((a+b+c)) -le $M ] || continue
  E="0-3 0-5 0-4 1-2 1-4 2-3 2-5"; n=6
  for pair in "3 $a" "5 $b" "4 $c"; do set -- $pair; p=$1; for ((i=0;i<$2;i++)); do E="$E $p-$n"; p=$n; n=$((n+1)); done; done
  z1=$(./zk $t $r1 $n $E | sed 's/.*Z=\([0-9]*\).*/\1/'); z2=$(./zk $t $r2 $n $E | sed 's/.*Z=\([0-9]*\).*/\1/'); z3=$(./zk $t $r3 $n $E | sed 's/.*Z=\([0-9]*\).*/\1/')
  tag=""; [ "$z1" != 99 ] && [ "$z1" != "$z2" ] && [ "$z2" = "$z3" ] && tag="SHARP"
  echo "t=$t ($a,$b,$c) ext=$n Z(r=$r1,$r2,$r3)=$z1,$z2,$z3 $tag"
done; done; done
