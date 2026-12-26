#!/usr/bin/env python3
"""
Pure-Integer Verification Suite.
Target: Bo-Syun Pan, Zhihan Zhang, Senrui Chen, and John Preskill,
        "Heterodyne Is All You Need: Optimal and Robust Single-Copy Non-Adaptive Gaussian State Learning",
        arXiv:2612.18669v1, Section 4 (Open problems: few-mode near-pure Gaussian tomography 2 <= n < 5).

Constraints:
- Pure Python 3.9+ stdlib: imports ONLY `sys`.
- Zero assert, zero try/except, zero float, zero eval/exec, zero bit_count.
- Exact integer/rational arithmetic throughout (including full 2n x 2n rational Gaussian elimination).
- Cross-language bit-identical stdout with ISO C99 companion (CROSS_LANG_XDIFF=0).
- Supports --negative 1, --negative 2, --negative 3 (each MUST exit with code 1).
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 0xFF)) * FNV_PRIME) & MASK64
        v >>= 8
    return h


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def qnorm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qdiv(a, b):
    return qnorm(a[0] * b[1], a[1] * b[0])


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def fail_now(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def solve_linear_rat(mat, rhs, dim):
    """Exact rational Gaussian elimination solving mat * x = rhs."""
    A = [[mat[r][c] for c in range(dim)] + [rhs[r]] for r in range(dim)]
    col = 0
    while col < dim:
        piv = col
        while piv < dim and A[piv][col][0] == 0:
            piv += 1
        if piv == dim:
            fail_now("singular rational system")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        c = col
        while c <= dim:
            A[col][c] = qdiv(A[col][c], pv)
            c += 1
        r = 0
        while r < dim:
            if r != col and A[r][col][0] != 0:
                fac = A[r][col]
                c = col
                while c <= dim:
                    A[r][c] = qsub(A[r][c], qmul(fac, A[col][c]))
                    c += 1
            r += 1
        col += 1
    return [A[r][dim] for r in range(dim)]


def s_disk_rat(wx, wy, a):
    """Exact rational complex-disk formula s(W, a) for W = wx + i*wy, squeezing a."""
    one = (1, 1)
    two = (2, 1)
    w2 = qadd(qmul(wx, wx), qmul(wy, wy))
    one_m_w2 = qsub(one, w2)
    om_wx = qsub(one, wx)
    op_wx = qadd(one, wx)
    abs_1mW_sq = qadd(qmul(om_wx, om_wx), qmul(wy, wy))
    abs_1pW_sq = qadd(qmul(op_wx, op_wx), qmul(wy, wy))
    num = qmul(two, qadd(qmul(two, op_wx), qmul(qsub(a, one), one_m_w2)))
    den = qadd(qadd(qmul(a, abs_1mW_sq), qdiv(abs_1pW_sq, a)), qmul(two, one_m_w2))
    return qdiv(num, den)


def run_all(neg_mode):
    h = FNV_OFFSET
    total_checks = 0

    # ------------------------------------------------------------------
    # SUITE 1: Exact 2n x 2n Matrix Inversion vs Complex-Disk Identity (Theorem 1)
    # ------------------------------------------------------------------
    # Exact rational unit vectors F = (u, v) in S^{2n-1} for n = 1, 2, 3, 4
    # (integer vectors whose squared norm is a perfect square, divided by its root).
    #      (1, 2, 2, 4)/5? 1+4+4+16 = 25! (all 4 nonzero!)
    s1_checks = 0
    vec_specs = [
        (1, 5, [3], [4], [1]),
        (1, 5, [3], [4], [3]),
        (2, 5, [1, 2], [2, 4], [1, 1]),
        (2, 5, [1, 2], [2, 4], [2, 5]),
        (2, 5, [4, 2], [2, 1], [3, 7]),
        (3, 6, [1, 1, 4], [1, 1, 4], [1, 2, 4]),
        (3, 6, [4, 1, 1], [1, 4, 1], [2, 3, 5]),
        (4, 4, [1, 1, 1, 3], [1, 1, 1, 1], [1, 2, 3, 4]),
        (4, 4, [3, 1, 1, 1], [1, 1, 1, 1], [2, 1, 5, 3]),
    ]
    for n, denom, u_int, v_int, d_int in vec_specs:
        # Verify exact unit norm
        norm_sq = 0
        j = 0
        while j < n:
            norm_sq += u_int[j] * u_int[j] + v_int[j] * v_int[j]
            j += 1
        if norm_sq != denom * denom:
            fail_now("S1 test vector not unit norm")
        dim = 2 * n
        F = [qnorm(u_int[j], denom) for j in range(n)] + [qnorm(v_int[j], denom) for j in range(n)]
        OmF = [qnorm(v_int[j], denom) for j in range(n)] + [qnorm(-u_int[j], denom) for j in range(n)]
        for a_int in (2, 5):
            a = (a_int, 1)
            inv_a = (1, a_int)
            # Build 2n x 2n exact rational C_F = Sigma_F^pure + M
            # Sigma_F^pure = (1/2) * (I + (1/a - 1) F F^T + (a - 1) OmF OmF^T)
            # M = (1/2) * diag(1/d_1,...,1/d_n, d_1,...,d_n)
            c1 = qsub(inv_a, (1, 1))
            c2 = qsub(a, (1, 1))
            half = (1, 2)
            CF = [[(0, 1) for _ in range(dim)] for _ in range(dim)]
            r_i = 0
            while r_i < dim:
                c_i = 0
                while c_i < dim:
                    val = qadd(qmul(c1, qmul(F[r_i], F[c_i])), qmul(c2, qmul(OmF[r_i], OmF[c_i])))
                    if r_i == c_i:
                        m_diag = (1, d_int[r_i]) if r_i < n else (d_int[r_i - n], 1)
                        val = qadd(val, qadd((1, 1), m_diag))
                    CF[r_i][c_i] = qmul(half, val)
                    c_i += 1
                r_i += 1
            sol = solve_linear_rat(CF, F, dim)
            s_mat = (0, 1)
            i = 0
            while i < dim:
                s_mat = qadd(s_mat, qmul(F[i], sol[i]))
                i += 1
            # Compute W = sum r_j (u_j + i v_j)^2 where r_j = (d_j - 1)/(d_j + 1)
            wx = (0, 1)
            wy = (0, 1)
            j = 0
            while j < n:
                rj = qnorm(d_int[j] - 1, d_int[j] + 1)
                uj = F[j]
                vj = F[n + j]
                re_z2 = qsub(qmul(uj, uj), qmul(vj, vj))
                im_z2 = qmul((2, 1), qmul(uj, vj))
                wx = qadd(wx, qmul(rj, re_z2))
                wy = qadd(wy, qmul(rj, im_z2))
                j += 1
            s_exact = s_disk_rat(wx, wy, a)
            if neg_mode == 1 and n == 2 and a_int == 2 and d_int[0] == 2:
                s_exact = qadd(s_exact, (1, 1000))
            if s_mat != s_exact:
                fail_now("S1 matrix inversion != complex-disk identity")
            s1_checks += 1
            h = fnv_mix(h, (s_mat[0] % 999983) * 1009 + (s_mat[1] % 999983))

    total_checks += s1_checks
    sys.stdout.write("SUITE1_PASS checks=" + str(s1_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 2: Universal Envelope s(W, a) <= min(2a, 12/|1-W|) on Extreme Disk Grid
    # ------------------------------------------------------------------
    # Includes extreme near-boundary probes right near W = 1 (|1-W| = 1/1000, 1/100, 1/10, 1/6, 1/2, 1, 2)
    disk_pts = [
        (1, 1, 0, 1),          # W = 1 (exact peak, s = 2a!)
        (999, 1000, 0, 1),     # 1 - W = 1/1000
        (999, 1000, 1, 1000),  # |1-W|^2 = 2/10^6
        (99, 100, 0, 1),       # 1 - W = 1/100
        (99, 100, 1, 100),
        (9, 10, 0, 1),         # 1 - W = 1/10
        (9, 10, 1, 5),
        (5, 6, 0, 1),          # 1 - W = 1/6 (exact layer-cake cutoff!)
        (5, 6, 1, 6),
        (1, 2, 1, 2),
        (0, 1, 0, 1),          # W = 0 (heterodyne!)
        (0, 1, 1, 1),          # W = i
        (-1, 1, 0, 1),         # W = -1 (|1-W| = 2)
    ]
    s2_checks = 0
    for wxn, wxd, wyn, wyd in disk_pts:
        wx = qnorm(wxn, wxd)
        wy = qnorm(wyn, wyd)
        w2 = qadd(qmul(wx, wx), qmul(wy, wy))
        if not qle(w2, (1, 1)):
            fail_now("S2 point outside unit disk")
        om_wx = qsub((1, 1), wx)
        delta2 = qadd(qmul(om_wx, om_wx), qmul(wy, wy))
        for a_int in (1, 2, 6, 36, 100, 1000, 10000):
            a = (a_int, 1)
            s = s_disk_rat(wx, wy, a)
            if not qle(s, (2 * a_int, 1)):
                fail_now("S2 s > 2a violated")
            # At W = 1, s must equal EXACTLY 2a!
            if wxn == 1 and wxd == 1 and wyn == 0:
                if s != (2 * a_int, 1):
                    fail_now("S2 peak at W=1 != 2a")
            # Whenever delta >= 1/a (i.e. a^2 * delta2 >= 1), s <= 12/|1-W| <==> s^2 * delta2 <= 144
            if qle((1, a_int * a_int), delta2):
                lhs = qmul(qmul(s, s), delta2)
                if neg_mode == 2 and a_int == 10000 and wxn == 999 and wxd == 1000 and wyn == 0:
                    lhs = (145, 1)
                if not qle(lhs, (144, 1)):
                    fail_now("S2 s <= 12/|1-W| violated")
            s2_checks += 1
            h = fnv_mix(h, (s[0] % 999983) * 31 + (s[1] % 999983) + a_int)

    total_checks += s2_checks
    sys.stdout.write("SUITE2_PASS checks=" + str(s2_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 3: Uniform ||r \odot u||^2 >= 1 - 3*tau >= 1/2 Over All r in [0,1]^n
    # ------------------------------------------------------------------
    s3_checks = 0
    # Test n = 2, 3, 4 with exact rational unit vectors satisfying 1 - Re(W) <= tau <= 1/6
    # Use small v components so ||v||^2 is tiny and test mixed r in {0, 1/2, 99/100, 1}
    r_profiles = [
        (2, [(1, 1), (1, 1)]),
        (2, [(99, 100), (99, 100)]),
        (2, [(1, 1), (0, 1)]),
        (2, [(1, 1), (1, 2)]),
        (3, [(1, 1), (1, 1), (1, 1)]),
        (3, [(1, 1), (99, 100), (0, 1)]),
        (4, [(1, 1), (1, 1), (1, 1), (1, 1)]),
        (4, [(1, 1), (99, 100), (1, 2), (0, 1)]),
    ]
    taus = [(1, 1000), (1, 100), (1, 12), (1, 6)]
    for n, r_vec in r_profiles:
        # Construct u^2 and v^2 summing to 1 (rational weights u2_j, v2_j >= 0 with sum = 1):
        # Put almost all mass on mode 0 (where r_0 >= 99/100) so 1 - Re(W) <= tau can hold!
        for tau in taus:
            # Set v2_0 = tau/4, u2_1 = tau/8 (if n>=2), rest on u2_0 so sum = 1
            v2 = [(0, 1)] * n
            u2 = [(0, 1)] * n
            v2[0] = qmul(tau, (1, 4))
            rem = qsub((1, 1), v2[0])
            if n >= 2:
                u2[1] = qmul(tau, (1, 8))
                rem = qsub(rem, u2[1])
            u2[0] = rem
            # Compute 1 - Re(W) two ways and verify exact equality
            reW = (0, 1)
            om_reW_direct = (0, 1)
            ru_sq = (0, 1)
            j = 0
            while j < n:
                reW = qadd(reW, qmul(r_vec[j], qsub(u2[j], v2[j])))
                t1 = qmul(qsub((1, 1), r_vec[j]), u2[j])
                t2 = qmul(qadd((1, 1), r_vec[j]), v2[j])
                om_reW_direct = qadd(om_reW_direct, qadd(t1, t2))
                ru_sq = qadd(ru_sq, qmul(qmul(r_vec[j], r_vec[j]), u2[j]))
                j += 1
            om_reW = qsub((1, 1), reW)
            if om_reW != om_reW_direct:
                fail_now("S3 1 - Re(W) identity mismatch")
            if qle(om_reW, tau):
                floor_bound = qsub((1, 1), qmul((3, 1), tau))
                if not qle(floor_bound, ru_sq):
                    fail_now("S3 ||r*u||^2 < 1 - 3*tau")
                if not qle((1, 2), ru_sq):
                    fail_now("S3 ||r*u||^2 < 1/2")
            s3_checks += 1
            h = fnv_mix(h, n * 10007 + (ru_sq[0] % 999983) * 17 + (ru_sq[1] % 999983))

    total_checks += s3_checks
    sys.stdout.write("SUITE3_PASS checks=" + str(s3_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 4: Homodyne Lower Bound s_hom >= 1/(10*g) on Good Region (Theorem 3)
    # ------------------------------------------------------------------
    s4_checks = 0
    for a_int in (2, 10, 100, 1000, 10000):
        a = (a_int, 1)
        g_list = [(1, a_int), (2, a_int), (1, 10), (1, 4)]
        for g in g_list:
            if not (qle((1, a_int), g) and qle(g, (1, 4))):
                continue
            for y_fac in ((0, 1), (1, 2), (1, 1)):
                y = qmul(g, y_fac)
                wx = qsub((1, 1), qmul((2, 1), g))
                wy = qmul((2, 1), y)
                s_hom = s_disk_rat(wx, wy, a)
                lhs = qmul(qmul((10, 1), g), s_hom)
                if neg_mode == 3 and a_int == 10000 and g == (1, 4) and y_fac == (1, 1):
                    lhs = (9, 10)
                if not qle((1, 1), lhs):
                    fail_now("S4 10*g*s_hom < 1 on good region")
                s4_checks += 1
                h = fnv_mix(h, a_int * 997 + (lhs[0] % 999983))

    total_checks += s4_checks
    sys.stdout.write("SUITE4_PASS checks=" + str(s4_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 5: Exact Rational Constants & Archimedes Pi Bounds (Theorem 2)
    # ------------------------------------------------------------------
    s5_checks = 0
    # n=4: 5184 + 2304/sqrt(6) < 6125
    if not (2304 * 2304 < 6 * (6125 - 5184) * (6125 - 5184)):
        fail_now("S5 n=4 constant cert failed")
    s5_checks += 1
    # n=2: 576/sqrt(3) < 333
    if not (576 * 576 < 3 * 333 * 333):
        fail_now("S5 n=2 constant cert failed")
    s5_checks += 1
    # Archimedes pi > 223/71 > 3 => 4*sqrt(2)/pi < 2, 8*sqrt(2)/pi < 4, 4/pi < 4/3
    if not (16 * 2 * 71 * 71 < 4 * 223 * 223):
        fail_now("S5 n=3 pi tail cert failed")
    if not (64 * 2 * 71 * 71 < 16 * 223 * 223):
        fail_now("S5 n=4 pi tail cert failed")
    if not (4 * 3 * 71 < 4 * 223):
        fail_now("S5 4/pi < 4/3 cert failed")
    s5_checks += 3
    h = fnv_mix(h, 6125 * 333 + 223 * 71)

    total_checks += s5_checks
    sys.stdout.write("SUITE5_PASS checks=" + str(s5_checks) + "\n")

    # ------------------------------------------------------------------
    # SUITE 6: Le Cam Sample-Complexity & Near-Pure Impurity Bounds (Theorem 4)
    # ------------------------------------------------------------------
    s6_checks = 0
    # Mixed-state (t = 25*eps, eps <= 3/25) and nearest-pure (t = 30*eps, eps <= 1/30)
    task_specs = [
        (25, [(1, 1000), (1, 100), (3, 25)]),
        (30, [(1, 1000), (1, 100), (1, 30)]),
    ]
    for mult, eps_list in task_specs:
        for eps in eps_list:
            t = qmul((mult, 1), eps)
            # 1. Impurity bound: (1 + t)*(1 - t/2)^2 <= 1  <==>  1 - (1+t)^(-1/2) <= t/2
            om_half_t = qsub((1, 1), qmul(t, (1, 2)))
            imp_lhs = qmul(qadd((1, 1), t), qmul(om_half_t, om_half_t))
            if not qle(imp_lhs, (1, 1)):
                fail_now("S6 near-pure impurity bound failed")
            # 2. Trace distance separation:
            #    For 0 <= x <= 3: 1 - (1 + x)^(-1/2) >= x/6, i.e. (1+x)^(-1/2) <= 1 - x/6 <==> 1 <= (1+x)*(1 - x/6)^2.
            #    (1+x)*(1 - x/6)^2 = 1 + (2/3)x - (11/36)x^2 + x^3/36 >= 1 for x in [0, 3].
            if mult == 25:
                x = qmul(t, (1, 2))
            else:
                x = qdiv(qmul(t, t), (36, 1))
            om_sixth = qsub((1, 1), qmul(x, (1, 6)))
            sep_rhs = qmul(qadd((1, 1), x), qmul(om_sixth, om_sixth))
            if not qle((1, 1), sep_rhs):
                fail_now("S6 trace distance separation bound failed")
            # 3. Energy constraint at a = 2*E: norm(Sigma) = (1/2)*max(a, (1+t)/a, 1) <= E for t <= 3, E >= 1.
            for E_int in (1, 10, 100, 1000):
                a_int = 2 * E_int
                op_term = qdiv(qadd((1, 1), t), (2 * a_int, 1))
                if not qle(op_term, (E_int, 1)):
                    fail_now("S6 operator norm exceeded E")
            s6_checks += 1
            h = fnv_mix(h, mult * 10007 + (t[0] % 999983) * 19 + (t[1] % 999983))

    total_checks += s6_checks
    sys.stdout.write("SUITE6_PASS checks=" + str(s6_checks) + "\n")
    sys.stdout.write("TOTAL=" + str(total_checks) + " FNV1A_64=" + format(h, "016x") + "\n")


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            fail_now("unknown negative mode")
    run_all(neg_mode)


if __name__ == "__main__":
    main()
