"""Independent exact checker for the planted-null two-statistic bound
(rank-one quadratic losses f_t(x) = (1/8)(<a_t,x> - Y_t)^2, block designs).

Written from the definitions only; it shares no code with the submitted verifiers.
Exact rational arithmetic (fractions.Fraction); square roots are handled by
rigorous rational enclosures built with math.isqrt.

Usage:  python3 -I -B check_independent_tracking_barrier.py [--mutate N]
        N = 1..5 deliberately breaks one formula; every N must give exit code 1.
"""
import sys
import math
import itertools
from fractions import Fraction as F

MUT = 0


# ---------------------------------------------------------------- linear algebra
def mat_inv(A):
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = c
        while M[p][c] == 0:
            p += 1
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][j] - f * M[c][j] for j in range(2 * n)]
    return [row[n:] for row in M]


def quad(x, A, y):
    return sum(x[i] * A[i][j] * y[j] for i in range(len(x)) for j in range(len(y)))


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]


def mscale(c, A):
    return [[c * A[i][j] for j in range(len(A))] for i in range(len(A))]


def vadd(a, b):
    return [a[i] + b[i] for i in range(len(a))]


class LCG:
    def __init__(self, s):
        self.s = s

    def nxt(self, lo, hi):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return lo + (self.s >> 33) % (hi - lo + 1)


def sqrt_lo_hi(n, scale=10 ** 24):
    r = math.isqrt(n * scale * scale)
    return F(r, scale), F(r + 1, scale)


# ---------------------------------------------------------------- instance builder
def build_instance(seed, d, K, nb):
    """Return H (common reference), H_b, g_b, c1 with c1*H <= H_b for all b."""
    g = LCG(seed)
    H = [[F(0)] * d for _ in range(d)]
    for i in range(d):
        H[i][i] = F(g.nxt(2, 4))
    H[0][1] = H[1][0] = F(1)
    Hb, gb, cs = [], [], []
    for b in range(K):
        cb = F(g.nxt(2, 5), 2)
        R = [[F(g.nxt(-2, 2)) for _ in range(d)] for _ in range(2)]
        RRt = [[sum(R[t][i] * R[t][j] for t in range(2)) for j in range(d)] for i in range(d)]
        Hb.append(madd(mscale(cb, H), RRt))
        cs.append(cb)
        gb.append([F(g.nxt(-nb, nb)) for _ in range(d)])
    return H, Hb, gb, min(cs)


def statistics(Hinv, gb):
    K = len(gb)
    D = max(quad(gb[b], Hinv, gb[b]) for b in range(K))
    C = max(quad(gb[b], Hinv, gb[c]) for b in range(K) for c in range(K) if b != c)
    return D, max(F(0), C)


def best_advantage8(Hb, gb, assign):
    """max over comparator values of 8*Delta for a fixed block->class assignment (0 = origin)."""
    tot = F(0)
    for j in set(assign):
        if j == 0:
            continue
        idx = [b for b in range(len(assign)) if assign[b] == j]
        HA = Hb[idx[0]]
        gA = gb[idx[0]]
        for b in idx[1:]:
            HA = madd(HA, Hb[b])
            gA = vadd(gA, gb[b])
        tot += quad(gA, mat_inv(HA), gA)
    return tot


def switches(assign):
    return sum(1 for i in range(1, len(assign)) if assign[i] != assign[i - 1])


# ---------------------------------------------------------------- checks
def check_part_a(rec):
    """Part A: 8*Delta <= (r/c1) Dmax + ((k_act - r)/c1) Cmax+ for every assignment,
    general (non-scalar) kappa-balanced block Hessians, exhaustive comparators."""
    cases = [(11, 2, 5, 3, 3, 0), (23, 3, 5, 3, 3, 0), (37, 2, 6, 4, 2, 0), (41, 3, 6, 2, 3, 0),
             (53, 2, 5, 1, 2, 1)]
    for seed, d, K, nb, m, planted in cases:
        H, Hb, gb, c1 = build_instance(seed, d, K, nb)
        if planted:
            # coherent planted signal: identical g on blocks 0..3, H_b = H (kappa = 1)
            Hb = [H for _ in range(K)]
            c1 = F(1)
            for b in range(4):
                gb[b] = [F(4)] + [F(-4)] * (d - 1)
        Hinv = mat_inv(H)
        D, C = statistics(Hinv, gb)
        ok, worst = True, F(0)
        for assign in itertools.product(range(m), repeat=K):
            kact = sum(1 for a in assign if a != 0)
            if kact == 0:
                continue
            r = len(set(a for a in assign if a != 0))
            lhs = best_advantage8(Hb, gb, list(assign))
            coefC = F(kact - r)
            if MUT == 1:
                coefC = F(0)
            rhs = (r * D + coefC * C) / c1
            if lhs > rhs:
                ok = False
            # per-class completion-of-square step: g^T H_A^{-1} g <= g^T H^{-1} g / (k_j c1)
            for j in set(assign):
                if j == 0:
                    continue
                idx = [b for b in range(K) if assign[b] == j]
                HA = Hb[idx[0]]
                gA = gb[idx[0]]
                for b in idx[1:]:
                    HA = madd(HA, Hb[b])
                    gA = vadd(gA, gb[b])
                if quad(gA, mat_inv(HA), gA) > quad(gA, Hinv, gA) / (len(idx) * c1):
                    ok = False
            if rhs > 0 and lhs / rhs > worst:
                worst = lhs / rhs
        rec("partA seed=%d d=%d K=%d m=%d worst_ratio=%s" % (seed, d, K, m, str(worst)), ok)


def check_corollary(rec):
    """Corollary: interval statistics, comparators with <= k switches and multi-block runs.
    8*Delta <= (m-1) Dt + (k+1) Ct+ with Dt = max_I ||W_I||^2/|I| and
    Ct = max over disjoint intervals of <W_I,W_I'>/sqrt(|I||I'|) (kappa = 1, H_b = H)."""
    for seed, d, K, m, kmax, pat in [(5, 2, 6, 2, 2, 0), (7, 3, 6, 3, 3, 0), (13, 2, 7, 3, 2, 0),
                                     (17, 2, 6, 2, 4, 1)]:
        g = LCG(seed)
        H = [[F(0)] * d for _ in range(d)]
        for i in range(d):
            H[i][i] = F(g.nxt(2, 3))
        Hinv = mat_inv(H)
        if pat == 0:
            gb = [[F(g.nxt(-3, 3)) for _ in range(d)] for _ in range(K)]
            # correlated planted pattern on blocks 1..3
            for b in (1, 2, 3):
                gb[b] = [F(3), F(-3)] + [F(2)] * (d - 2)
        else:
            # separated coherent blocks 1 and 3, anti-correlated block 2 between them
            gb = [[F(g.nxt(-1, 1)) for _ in range(d)] for _ in range(K)]
            gb[1] = [F(5), F(-5)]
            gb[3] = [F(5), F(-5)]
            gb[2] = [F(-5), F(5)]
        Hb = [H for _ in range(K)]
        ivs = [(a, b) for a in range(K) for b in range(a, K)]
        gI = {}
        for (a, b) in ivs:
            v = [F(0)] * d
            for t in range(a, b + 1):
                v = vadd(v, gb[t])
            gI[(a, b)] = v
        Dt = max(quad(gI[I], Hinv, gI[I]) / (I[1] - I[0] + 1) for I in ivs)
        Ct_lo = F(0)
        for I in ivs:
            for J in ivs:
                if I != J and (I[1] < J[0] or J[1] < I[0]):
                    x = quad(gI[I], Hinv, gI[J])
                    if x > 0:
                        lo, hi = sqrt_lo_hi((I[1] - I[0] + 1) * (J[1] - J[0] + 1))
                        if x / hi > Ct_lo:
                            Ct_lo = x / hi
        ok = True
        cnt = 0
        for assign in itertools.product(range(m), repeat=K):
            if switches(assign) > kmax or all(a == 0 for a in assign):
                continue
            cnt += 1
            lhs = best_advantage8(Hb, gb, list(assign))
            coef = kmax + 1
            if MUT == 2:
                coef = 0
            if lhs > (m - 1) * Dt + coef * Ct_lo:
                ok = False
        rec("corollary seed=%d d=%d K=%d m=%d k=%d comparators=%d" % (seed, d, K, m, kmax, cnt), ok)


def check_witness(rec):
    """Correlated witness: d = M = r^2, coordinate design (M repetitions per coordinate),
    every coordinate sum equal to r*s_l. Direct loss sums."""
    for r in (2, 3, 4):
        d = r * r
        M = r * r + (1 if MUT == 3 else 0)
        k = 3
        s = [1 if (l % 3 != 1) else -1 for l in range(d)]
        npos = (M + r) // 2
        blocks = []
        for b in range(k):
            Y = []
            for l in range(d):
                col = [1] * npos + [-1] * (M - npos)
                if s[l] < 0:
                    col = [-y for y in col]
                Y.append(col)
            blocks.append(Y)
        u = [F(s[l], r) for l in range(d)]
        adv8 = F(0)
        for Y in blocks:
            for l in range(d):
                for y in Y[l]:
                    adv8 += 8 * (F(1, 8) - F(1, 8) * (u[l] - y) ** 2)
        g = [[F(sum(Y[l])) for l in range(d)] for Y in blocks]
        z2 = [sum(x * x for x in gv) / M for gv in g]
        off = sum(g[0][l] * g[1][l] for l in range(d)) / M
        unorm = sum(x * x for x in u)
        partA = z2[0] + (k - 1) * off
        ok = all(z == d for z in z2) and off == d and unorm == 1 and adv8 == k * d and adv8 == partA
        rec("witness r=%d d=M=%d k=%d 8Delta=%s ||Z_b||^2=%s <Z_b,Z_b'>=%s" % (r, d, k, adv8, z2[0], off), ok)


def walsh_projection(n, rows):
    W = [[1 if bin(i & j).count("1") % 2 == 0 else -1 for j in range(n)] for i in range(n)]
    A = [W[i] for i in rows]
    return [[F(sum(A[t][s] * A[t][u] for t in range(len(rows))), n) for u in range(n)] for s in range(n)], A


def check_null_moments(rec):
    """Exact H0 moments for a non-coordinate projection P = A^T A / n."""
    for n, rows in [(8, [0, 3]), (8, [1, 2, 5]), (8, [0, 1, 2, 6])]:
        P, A = walsh_projection(n, rows)
        tr = sum(P[i][i] for i in range(n))
        fro_off = sum(P[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        S1 = F(0)
        S2 = F(0)
        for y in itertools.product((-1, 1), repeat=n):
            q = quad(y, P, y)
            S1 += q
            S2 += q * q
        N = 2 ** n
        mean = S1 / N
        var = S2 / N - mean * mean
        c = 2 if MUT != 4 else 1
        ok = mean == tr and var == c * fro_off and var <= 2 * tr
        rec("null-quadratic n=%d rank=%d mean=%s var=%s" % (n, len(rows), mean, var), ok)
    # decoupled bilinear form between two independent blocks
    P, A = walsh_projection(4, [0, 1])
    B = P
    S1 = F(0)
    S2 = F(0)
    for y in itertools.product((-1, 1), repeat=4):
        for z in itertools.product((-1, 1), repeat=4):
            q = quad(y, B, z)
            S1 += q
            S2 += q * q
    fro = sum(B[i][j] ** 2 for i in range(4) for j in range(4))
    rec("null-bilinear mean=%s second=%s fro2=%s" % (S1 / 256, S2 / 256, fro), S1 == 0 and S2 / 256 == fro)


def check_independent_label_mean(rec):
    """E1 ||Z||^2 = Tr P + mu^T P mu - sum_s P_ss mu_s^2 for independent biased labels."""
    for n, rows, mus in [(4, [0, 1], [F(1, 2), F(-1, 3), F(1, 4), F(0)]),
                         (8, [0, 5, 6], [F(1, 3)] * 4 + [F(-1, 2)] * 4)]:
        P, A = walsh_projection(n, rows)
        E = F(0)
        for y in itertools.product((-1, 1), repeat=n):
            w = F(1)
            for t in range(n):
                w *= (1 + y[t] * mus[t]) / 2
            E += w * quad(y, P, y)
        tr = sum(P[i][i] for i in range(n))
        corr = sum(P[i][i] * mus[i] ** 2 for i in range(n))
        if MUT == 5:
            corr = F(0)
        rec("indep-label n=%d E1=%s" % (n, E), E == tr + quad(mus, P, mus) - corr)


def check_paper_scaling(rec):
    """Paper instances (2610.20416 Lemma 5.4 / Lemma A.1) against the bound Delta <~ d + k sqrt(d):
    exponents in q with N = q^(1/beta): 5.4 gives q^(7 - 2/beta), d = k = q^2;
    A.1 gives q^(p+3s+2h - (s+h)/beta), k = q^p, d = q^(2s). Bound exponent max(2s, p+s)."""
    ok = True
    for bnum, bden in [(7, 20), (2, 5), (9, 20), (49, 100)]:
        beta = F(bnum, bden)
        if F(7) - 2 / beta > max(F(2), F(3)):
            ok = False
        for p in range(1, 7):
            for s in range(1, 5):
                h = (s + 1) // 2 + 1
                adv = F(p + 3 * s + 2 * h) - F(s + h) / beta
                if adv > max(F(2 * s), F(p + s)):
                    ok = False
    # at the limit beta -> 1/2 the advantage exponent equals p+s exactly
    lim = all(p + 3 * s + 2 * h - 2 * (s + h) == p + s for p in range(1, 7) for s in range(1, 5)
              for h in [(s + 1) // 2 + 1])
    rec("paper-scaling consistent with bound for beta<1/2; limit exponent p+s", ok and lim)


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in {"1", "2", "3", "4", "5"}:
        MUT = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: check_independent_tracking_barrier.py [--mutate 1|2|3|4|5]", file=sys.stderr)
        sys.exit(2)
    res = []

    def rec(name, ok):
        res.append(ok)
        print(("PASS " if ok else "FAIL ") + name)

    check_part_a(rec)
    check_corollary(rec)
    check_witness(rec)
    check_null_moments(rec)
    check_independent_label_mean(rec)
    check_paper_scaling(rec)
    good = sum(1 for x in res if x)
    print("CHECKS %d/%d" % (good, len(res)))
    print("RESULT " + ("OK" if good == len(res) else "FAILED"))
    sys.exit(0 if good == len(res) else 1)


main()
