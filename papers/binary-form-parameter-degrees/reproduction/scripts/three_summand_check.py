"""Independent check of the three-summand claim (package Theorem 1) against
Lemma 2.3 of Han, arXiv:2612.40990v1.

(A) Combinatorial core, exhaustive: every U in [0,m] with 0 in U and missing
    weighted mass sum_{j in [1,m] minus U} c_j < 1 (shifted weights
    c = 1, 2/3, 1/3, 3/10, 1/5, 1/6, ...) has every j in U, j >= 2, equal to a
    sum of three elements of U below j. Checked for all m <= MMAX.
(B) Same enumeration with Han's weights 1/j: find the smallest U that is not
    3-summable (shows the new weights are doing real work), and confirm
    4-summability (Han's Lemma 2.3) on the same range.
(C) Budget: sum_{j=1}^m j c_j < m + 1 exactly, m <= 10000.
(D) Geometry: random integer line configurations (and symmetric ones with many
    vanishing coefficients). Compute q_j(a,b) exactly, check that q_j vanishes
    for at most j choices of b (Han's averaging fact), and that some ordered
    pair has inclusion-maximal support with 0,1 in U and all j 3-summable.
Exact integer / Fraction arithmetic only.
"""
import sys
import random
from fractions import Fraction as Fr

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 22


def c_shift(j):
    return {1: Fr(1), 2: Fr(2, 3), 3: Fr(1, 3), 4: Fr(3, 10)}.get(j, Fr(1, j))


def c_harm(j):
    return Fr(1, j)


def ksum_ok(U, k):
    """every j in U, j>=2, is a sum of k elements of U cap [0, j-1] (0 allowed)."""
    Us = sorted(U)
    for j in Us:
        if j < 2:
            continue
        below = [u for u in Us if u < j]
        reach = {0}
        for _ in range(k):
            reach = {x + u for x in reach for u in below if x + u <= j}
        if j not in reach:
            return False, j
    return True, None


def enumerate_sets(m, wfun):
    """all U subset [0,m], 0 in U, missing mass on [1,m] < 1 (DFS with pruning)."""
    w = [None] + [wfun(j) for j in range(1, m + 1)]
    out = []

    def rec(j, U, mass):
        if mass >= 1:
            return
        if j > m:
            out.append(tuple(U))
            return
        U.append(j)
        rec(j + 1, U, mass)
        U.pop()
        rec(j + 1, U, mass + w[j])

    rec(1, [0], Fr(0))
    return out


def part_A_B():
    tot = 0
    first_fail_h3 = None
    fail4 = 0
    for m in range(1, MMAX + 1):
        sets = enumerate_sets(m, c_shift)
        for U in sets:
            ok, j = ksum_ok(U, 3)
            if not ok:
                print("A_FAIL m=%d U=%s j=%d" % (m, U, j))
                return False
        tot += len(sets)
    print("A shifted weights: %d sets U (m=1..%d) with mass<1, all 3-summable: PASS" % (tot, MMAX))
    totH = 0
    for m in range(1, min(MMAX, 20) + 1):
        for U in enumerate_sets(m, c_harm):
            totH += 1
            ok3, j3 = ksum_ok(U, 3)
            if not ok3 and first_fail_h3 is None:
                first_fail_h3 = (m, U, j3)
            if not ksum_ok(U, 4)[0]:
                fail4 += 1
    print("B Han weights 1/j: %d sets (m<=%d); 4-summable failures=%d" % (totH, min(MMAX, 20), fail4))
    if first_fail_h3:
        m, U, j = first_fail_h3
        miss = sum((Fr(1, i) for i in range(1, m + 1) if i not in U), Fr(0))
        print("B first set with harmonic mass<1 that is NOT 3-summable: m=%d U=%s j=%d mass=%s" % (m, U, j, miss))
    else:
        print("B no 3-summability failure under 1/j weights in this range")
    return fail4 == 0


def part_C():
    s = Fr(0)
    for m in range(1, 10001):
        s += m * c_shift(m)
        if not s < m + 1:
            print("C_FAIL m=%d" % m)
            return False
    print("C budget sum j*c_j < m+1 for m=1..10000: PASS (at m=10000 sum=%s)" % s)
    return True


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def poly_mul(P, Q):
    R = [0] * (len(P) + len(Q) - 1)
    for i, x in enumerate(P):
        if x:
            for j, y in enumerate(Q):
                R[i + j] += x * y
    return R


def coeffs(D, a, b):
    """q_j of prod_{v != a,b} ([a,v] X + [b,v] Y), j = power of Y."""
    P = [1]
    for k, v in enumerate(D):
        if k in (a, b):
            continue
        P = poly_mul(P, [det(D[a], v), det(D[b], v)])
    return P


def configs(rng):
    yield [(1, 0), (0, 1), (1, 1), (1, -1)]
    yield [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1)]
    yield [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (1, -2), (2, 1), (2, -1), (1, 3), (1, -3)]
    yield [(1, k) for k in range(-4, 5)] + [(0, 1)]
    for _ in range(600):
        r = rng.randint(3, 10)
        seen = set()
        D = []
        while len(D) < r:
            v = (rng.randint(-4, 4), rng.randint(-4, 4))
            if v == (0, 0):
                continue
            from math import gcd
            g = gcd(abs(v[0]), abs(v[1]))
            key = (v[0] // g, v[1] // g)
            if key[0] < 0 or (key[0] == 0 and key[1] < 0):
                key = (-key[0], -key[1])
            if key in seen:
                continue
            seen.add(key)
            D.append(v)
        yield D


def part_D():
    rng = random.Random(173)
    ncfg = 0
    zero_coeff_cfgs = 0
    for D in configs(rng):
        r = len(D)
        m = r - 2
        sup = {}
        for a in range(r):
            for b in range(r):
                if a != b:
                    q = coeffs(D, a, b)
                    sup[(a, b)] = frozenset(j for j in range(m + 1) if q[j] != 0)
        if any(len(s) < m + 1 for s in sup.values()):
            zero_coeff_cfgs += 1
        for a in range(r):
            for j in range(1, m + 1):
                lost = sum(1 for b in range(r) if b != a and j not in sup[(a, b)])
                if lost > j:
                    print("D_FAIL averaging fact D=%s a=%d j=%d lost=%d" % (D, a, j, lost))
                    return False
        sets = set(sup.values())
        maximal = [s for s in sets if not any(s < t for t in sets)]
        good = [s for s in maximal if 0 in s and 1 in s and ksum_ok(s, 3)[0]
                and sum((c_shift(j) for j in range(1, m + 1) if j not in s), Fr(0)) < 1]
        if not good:
            print("D_FAIL no good maximal pair for D=%s" % (D,))
            return False
        ncfg += 1
    print("D geometry: %d configurations (r=3..10; %d with vanishing coefficients): "
          "averaging fact holds and a maximal 3-summable pair exists: PASS" % (ncfg, zero_coeff_cfgs))
    return True


if __name__ == "__main__":
    ok = part_A_B() and part_C() and part_D()
    print("STATUS=%s" % ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
