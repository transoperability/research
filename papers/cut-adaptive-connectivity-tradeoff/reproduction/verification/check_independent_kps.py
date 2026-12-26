"""Independent exact checks for the repaired note on
Khanna-Putterman-Sudan, arXiv:2611.06626v1 (version 1.0.1).

Checked here (exact integer / rational arithmetic only):
  A  square-completion step of the cut-adaptive induction (x2 normalization):
     b - 8 sqrt(nb) <= a + 8 sqrt(na)  =>  b - a <= 16 sqrt(na) + 64n,
     all n<=12, a<=150, b<=a+bound+3, plus tightness of 64n (63n fails);
  B  f-cut induction inequality and threshold k = 16 sqrt(nf) + 64n:
     for a <= f, |a - 2c| <= 8 sqrt(na) and |b - 2c| <= 8 sqrt(nb) imply
     b - a <= k, and the fixed-family mask probability bound (m >= 25);
  C  constants of the subsampling lemma (Hoeffding/union-bound/counting);
  D  exhaustive check, n=4 (f<=6) and n=5 (f<=3), that the cut invariant
     P(G,H;f) gives equal components of G-F and H-F for every F in G cap H,
     |F|<=f;
  E  exponent frontier vs. min(f^(2/5) n, n^(7/4)) (Parter-Tzalik,
     arXiv:2611.06857): strict gain exactly on 5/3 < log_n f < 2, largest
     gain 1/32 at log_n f = 15/8;
  F  excluded streaming arithmetic (for Remark 1 only): binary-counter merge
     counts, telescoped error, exponent 9/5 + 2e/5 at T = n^(2+e), threshold
     k <= n^2 iff e <= 1/2.
Not checked here: the black-box sketch lemma (Lemma 4.2 of KPS26), the
probabilistic existence proofs themselves, and decoder working space.
Exit code 0 iff every check passes.
"""
import sys
import itertools
from fractions import Fraction as Q

FAIL = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)


def int_sqrt(x):
    if x == 0:
        return 0
    y = 1 << ((x.bit_length() + 1) // 2)
    while True:
        z = (y + x // y) // 2
        if z >= y:
            return y
        y = z


def le_sqrt(x, p):
    """x <= sqrt(p) exactly (p >= 0)."""
    if x <= 0:
        return True
    return x * x <= p


def le_sum_sqrt(x, p, q):
    """x <= sqrt(p) + sqrt(q) exactly (p, q >= 0)."""
    if x <= 0:
        return True
    t = x * x - p - q
    if t <= 0:
        return True
    return t * t <= 4 * p * q


SQ_C = 64  # constant in b - a <= 16 sqrt(na) + SQ_C n


def part_a():
    viol = 0
    tight = 0
    cases = 0
    for n in range(1, 13):
        for a in range(0, 151):
            hi = a + 16 * (int_sqrt(n * a) + 1) + 64 * n + 3
            for b in range(a, hi + 1):
                # hypothesis: b - 8 sqrt(nb) <= a + 8 sqrt(na)
                if not le_sum_sqrt(b - a, 64 * n * b, 64 * n * a):
                    continue
                cases += 1
                # conclusion: b - a - 64n <= 16 sqrt(na)
                if not le_sqrt(b - a - SQ_C * n, 256 * n * a):
                    viol += 1
                if not le_sqrt(b - a - (SQ_C - 1) * n, 256 * n * a):
                    tight += 1
    check("A1 square completion (x2 norm): %d admissible (n,a,b), 0 violations" % cases, viol == 0)
    check("A2 additive 64n is used (63n fails somewhere: %d cases)" % tight, tight > 0)


def part_b():
    # Direct check of the f-cut induction step:
    # Given a <= f, |a - 2c| <= 8 sqrt(na), |b - 2c| <= 8 sqrt(nb),
    # prove b - a <= k = 16 sqrt(nf) + 64n.
    viol = 0
    cases = 0
    for n in range(1, 10):
        for f in (1, 2, 4, 8, 16, 32):
            k_rhs_base = 64 * n
            for a in range(0, f + 1):
                # 2c in [a - 8 sqrt(na), a + 8 sqrt(na)]
                s_a = int_sqrt(64 * n * a)
                c2_lo = max(0, a - s_a)
                c2_hi = a + s_a
                for c2 in range(c2_lo, c2_hi + 1):
                    # Find largest admissible b satisfying b - 8 sqrt(nb) <= c2 via binary search
                    lo = a
                    hi = (4 * (int_sqrt(n) + 1) + int_sqrt(16 * n + c2) + 2) ** 2
                    while lo < hi:
                        mid = (lo + hi + 1) // 2
                        if le_sqrt(mid - c2, 64 * n * mid):
                            lo = mid
                        else:
                            hi = mid - 1
                    b = lo
                    if le_sqrt(b - c2, 64 * n * b):
                        cases += 1
                        if not le_sqrt(b - a - k_rhs_base, 256 * n * f):
                            viol += 1
    check("B1 f-cut step: %d extremal (n,f,a,2c,b) satisfy b-a <= 16 sqrt(nf)+64n" % cases, viol == 0 and cases > 0)
    # Check mask size probability threshold: exp(-m/18) <= 1/4 for m >= 25
    e = e_lower()
    # Exact check using integer powers: e^25 > 4^18
    ok_m = (e ** 25 > Q(4) ** 18)
    ok_m_prev = (e ** 24 > Q(4) ** 18)
    check("B2 mask tail exp(-m/18) < 1/4 holds at m=25 (fails at m=24)", ok_m and not ok_m_prev)


def e_lower():
    s = Q(0)
    f = 1
    for k in range(0, 12):
        if k > 0:
            f *= k
        s += Q(1, f)
    return s


def part_c():
    e = e_lower()  # e > e_lower
    ok = True
    for n in range(1, 200):
        # 2^(n+1) e^(-32n) < 1/4  <=  2^(n+1) * 4 < e_lower^(32n)
        if not (Q(2) ** (n + 1) * 4 < e ** (32 * n)):
            ok = False
    check("C1 union bound over 2^n cuts: 2^(n+1) e^(-32n) < 1/4, n<200", ok)
    ok = True
    for n in range(1, 200):
        # conditioned on |M|<=2m/3 (prob >= 3/4): (4/3) * 2^(n+1) * e^(-32n) < 1/2
        if not (Q(8, 3) * (Q(2) ** (n + 1)) < e ** (32 * n)):
            ok = False
    check("C2 conditioned mask failure probability < 1/2, n<200", ok)
    ok = True
    for n in range(2, 300):
        c = (n - 1).bit_length()  # ceil(log2 n)
        if not (1 + n * (n - 1) // 2 <= 4 ** c):
            ok = False
    check("C3 graph count (1+C(n,2))^M <= 2^(2M ceil log2 n), n<300", ok)
    # Hoeffding exponent: deviation 4 sqrt(nd) on d trials gives 2 t^2/d = 32n
    ok = all(2 * (16 * n * d) == 32 * n * d for n in range(1, 50) for d in range(1, 50))
    check("C4 cut-adaptive Hoeffding exponent 32n independent of d", ok)


def comps(n, edges, g):
    p = list(range(n))

    def fd(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x
    for i, (u, v) in enumerate(edges):
        if (g >> i) & 1:
            ru, rv = fd(u), fd(v)
            if ru != rv:
                p[ru] = rv
    return tuple(fd(x) == fd(y) for x in range(n) for y in range(x + 1, n))


def part_d(n, fmax, sym=True):
    edges = list(itertools.combinations(range(n), 2))
    m = len(edges)
    cuts = []
    for S in range(1, 1 << (n - 1)):
        cm = 0
        for i, (u, v) in enumerate(edges):
            if ((S >> u) & 1) != ((S >> v) & 1):
                cm |= 1 << i
        cuts.append(cm)
    pc = [bin(x).count("1") for x in range(1 << m)]
    cc = [comps(n, edges, g) for g in range(1 << m)]
    bad = 0
    used = 0
    for f in range(1, fmax + 1):
        for G in range(1 << m):
            for H in range(1 << m):
                inter = G & H
                good = True
                for cm in cuts:
                    gc = G & cm
                    hc = H & cm
                    if (gc & ~inter) == 0 and pc[gc] <= f and (hc & ~inter) != 0:
                        good = False
                        break
                    if sym and (hc & ~inter) == 0 and pc[hc] <= f and (gc & ~inter) != 0:
                        good = False
                        break
                if not good:
                    continue
                sub = inter
                while True:
                    if pc[sub] <= f:
                        used += 1
                        if cc[G & ~sub] != cc[H & ~sub]:
                            bad += 1
                    if sub == 0:
                        break
                    sub = (sub - 1) & inter
    return used, bad


def ours(phi):
    return max(Q(5, 4) + phi / 4, Q(3, 2))


PT_F = Q(2, 5)


def pt(phi):
    return min(1 + PT_F * phi, Q(7, 4))


def part_e():
    grid = [Q(k, 480) for k in range(0, 961)]
    win = [p for p in grid if ours(p) < pt(p)]
    check("E1 strict gain exactly on 5/3 < phi < 2 (grid 1/480)",
          len(win) > 0 and min(win) > Q(5, 3) and max(win) < 2
          and all(ours(p) < pt(p) for p in grid if Q(5, 3) < p < 2))
    gain = max(pt(p) - ours(p) for p in grid)
    arg = [p for p in grid if pt(p) - ours(p) == gain]
    check("E2 largest exponent gain 1/32 at phi = 15/8", gain == Q(1, 32) and arg == [Q(15, 8)])
    check("E3 no gain for phi <= 5/3 (incl. all f <= n)",
          all(ours(p) >= pt(p) for p in grid if p <= Q(5, 3)))
    check("E4 endpoints: phi=2 gives 7/4, phi=1 gives 3/2",
          ours(Q(2)) == Q(7, 4) and ours(Q(1)) == Q(3, 2))


def part_f():
    ok = True
    for (M, r) in ((1000, 7), (4096, 16), (9999, 13), (65536, 32), (100003, 5)):
        slots = []
        merges = {}
        for _ in range(M // r):
            h = 0
            while h < len(slots) and slots[h]:
                slots[h] = False
                merges[h] = merges.get(h, 0) + 1
                h += 1
            if h == len(slots):
                slots.append(True)
            else:
                slots[h] = True
        Hh = len(slots)
        for h in range(Hh + 2):
            if merges.get(h, 0) != M // ((2 ** (h + 1)) * r):
                ok = False
        err = sum(merges.get(h, 0) * 4 * 2 ** h for h in range(Hh + 1))
        if not (err * r <= 2 * Hh * M):
            ok = False
    check("F1 merge counts N_h = floor(M/(2^(h+1) r)) and telescoped error <= 2(H+1)M/r", ok)
    ok = True
    for k in range(0, 101):
        e = Q(k, 200)  # e in [0, 1/2]
        T = 2 + e
        r_exp = (Q(5, 4) + T / 2) * Q(4, 5)
        if r_exp != 1 + Q(2, 5) * T or r_exp != Q(9, 5) + Q(2, 5) * e:
            ok = False
        if not (r_exp < Q(15, 8) + Q(3, 8) * e):
            ok = False
        k_exp = T + Q(1, 2) - r_exp / 2
        if (k_exp <= 2) != (e <= Q(1, 2)):
            ok = False
    check("F2 streaming exponents (T=n^(2+e)): 9/5+2e/5 < 15/8+3e/8, k <= n^2 iff e <= 1/2", ok)
    check("F3 subquadratic iff e < 1/2", all((Q(9, 5) + Q(2, 5) * Q(k, 100) < 2) == (Q(k, 100) < Q(1, 2)) for k in range(0, 101)))


def main():
    part_a()
    part_b()
    part_c()
    u4, b4 = part_d(4, 6)
    check("D1 n=4, f<=6: %d (pair,F) instances, 0 component mismatches" % u4, b4 == 0 and u4 > 0)
    u5, b5 = part_d(5, 3)
    check("D2 n=5, f<=3: %d (pair,F) instances, 0 component mismatches" % u5, b5 == 0 and u5 > 0)
    part_e()
    part_f()
    print("RESULT %s %d failed" % ("PASS" if not FAIL else "FAIL", len(FAIL)))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
