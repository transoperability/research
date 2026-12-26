"""Exact pure-stdlib enumeration of all 1,023 nonempty subclasses of Warmuth's
5-coordinate class W = {0,1,11,12,15,18,21,23,26,28}.
Run: python3 -I -B verification/verify_warmuth_subclasses.py (and repeat with -O).
"""
import sys
from collections import Counter

W = (0, 1, 11, 12, 15, 18, 21, 23, 26, 28)
MASKS = sorted(range(32), key=lambda m: (bin(m).count("1"), m))

def ts_min(sub):
    if len(sub) == 1:
        return 0
    for mask in MASKS:
        if mask == 0:
            continue
        counts = Counter(x & mask for x in sub)
        if 1 in counts.values():
            return bin(mask).count("1")
    sys.exit("VERIFICATION_FAILED: no teaching set found")

def main():
    hist = Counter()
    for bits in range(1, 1 << len(W)):
        sub = tuple(W[i] for i in range(len(W)) if (bits >> i) & 1)
        t = ts_min(sub)
        hist[t] += 1
        if len(sub) == 1 and t != 0:
            sys.exit("VERIFICATION_FAILED: singleton must have TS_min=0")
    if dict(sorted(hist.items())) != {0: 10, 1: 590, 2: 422, 3: 1}:
        sys.exit(f"VERIFICATION_FAILED: unexpected histogram {dict(hist)}")
    if ts_min(W[:-1]) != 2:
        sys.exit("VERIFICATION_FAILED: W without 28 must have TS_min=2")
    if ts_min(W) != 3:
        sys.exit("VERIFICATION_FAILED: W must have TS_min=3")
    print("WARMUTH_SUBCLASSES=PASS total=1023 hist=0:10,1:590,2:422,3:1 rtd=3 control_drop28=2")

if __name__ == "__main__":
    main()
