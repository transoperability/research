"""Exact rational verification of the quantum MacWilliams dual identity
and unconditional symmetric bound |k*mu_C*D| <= (n-8)*D + 8 for pure codes.
Run: python3 -I -B verification/verify_macwilliams_dual_bound.py (and repeat with -O).
"""
import sys
from fractions import Fraction
from math import comb

def check(cond, msg):
    if not cond:
        sys.exit("VERIFICATION_FAILED: " + msg)

def krawtchouk(j, i, n):
    total = 0
    lo = max(0, j - (n - i))
    hi = min(i, j)
    for s in range(lo, hi + 1):
        sign = -1 if (s % 2) else 1
        total += sign * (3 ** (j - s)) * comb(i, s) * comb(n - i, j - s)
    return total

def main():
    cases = [
        ("[[4,2,2]]", 4, 2, {0: 1, 4: 3}),
        ("[[5,1,3]]", 5, 1, {0: 1, 4: 15}),
        ("[[6,0,4]]", 6, 0, {0: 1, 4: 45, 6: 18}),
        ("[[7,1,3]]", 7, 1, {0: 1, 4: 21, 6: 42}),
    ]
    for name, n, k, A in cases:
        r = n - k
        B = {
            j: Fraction(sum(c * krawtchouk(j, i, n) for i, c in A.items()), 2 ** r)
            for j in range(n + 1)
        }
        check(B[0] == 1 and B[1] == 0, f"{name}: dual not pure")
        check(all(v >= 0 and v.denominator == 1 for v in B.values()), f"{name}: bad B_j")
        D = sum(Fraction(c, 3 ** w) for w, c in A.items())
        kmuD = n + sum(Fraction((n - 4 * w) * c, 3 ** w) for w, c in A.items() if w >= 2)
        dual = Fraction(1, 2 ** k) * sum(Fraction((4 * w - n) * c, 3 ** w) for w, c in B.items())
        ub = (n - 8) * D + 8
        lb = -(n - 8) * D - Fraction(8, 2 ** k)
        check(kmuD == dual, f"{name}: identity mismatch {kmuD} != {dual}")
        check(lb <= kmuD <= ub, f"{name}: bound mismatch")
    print("MACWILLIAMS_DUAL_BOUND=PASS cases=4/4")

if __name__ == "__main__":
    main()
