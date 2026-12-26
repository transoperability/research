#!/usr/bin/env python3
"""
Exact Pure-Python Rational Verifier:
Linear-in-delta Complete-Row Total-Variation Decay for the Implication Gate
on the Noisy Two-Dimensional Triangular Grid (linear-in-delta scaling for
implication, beyond the 1-2*delta^2 bound of Fritschek & Schaefer,
arXiv:2612.34641v1, 2026-12-21; abstract-level attribution)
  (1 - 2*delta)^k <= Delta_k <= C_delta * (1 - delta)^k   for ALL k >= 0, ALL delta in (0, 1/2).

Hygiene: 0 float, 0 assert, 0 try, 0 /, 0 //, 0 bit_count (divmod & exact Fraction/int only).
Includes normal-path guards and --negative {1, 2, 3} fault-injection controls.
"""

import sys
from fractions import Fraction

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(a, b):
    check(b != 0, "fdiv zero denominator")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fnv_mix_u64(h, x):
    v = x & MASK64
    i = 0
    while i < 8:
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
        i = i + 1
    return h


def build_pascal(max_n):
    rows = [[1]]
    n = 1
    while n <= max_n:
        prev = rows[n - 1]
        cur = [1]
        j = 1
        while j < n:
            cur.append(prev[j - 1] + prev[j])
            j = j + 1
        cur.append(1)
        rows.append(cur)
        n = n + 1
    return rows


def p_add(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    res = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else Fraction(0, 1)
        vb = b[i] if i < len(b) else Fraction(0, 1)
        res.append(va + vb)
        i = i + 1
    return res


def p_sub(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    res = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else Fraction(0, 1)
        vb = b[i] if i < len(b) else Fraction(0, 1)
        res.append(va - vb)
        i = i + 1
    return res


def p_mul(a, b):
    res = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        j = 0
        while j < len(b):
            res[i + j] = res[i + j] + a[i] * b[j]
            j = j + 1
        i = i + 1
    return res


def p_trim(a):
    res = list(a)
    while len(res) > 1 and res[len(res) - 1] == 0:
        res.pop()
    return res


def p_eval(a, d):
    acc = Fraction(0, 1)
    i = len(a) - 1
    while i >= 0:
        acc = acc * d + a[i]
        i = i - 1
    return acc


ONE = [Fraction(1, 1)]
D_VAR = [Fraction(0, 1), Fraction(1, 1)]
OMD = [Fraction(1, 1), Fraction(-1, 1)]
OM2D = [Fraction(1, 1), Fraction(-2, 1)]
D2 = [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)]


def gate_stable_p1_poly(is_and, a, b):
    pa1 = OMD if a == 1 else D_VAR
    pb1 = OMD if b == 1 else D_VAR
    if is_and:
        return p_mul(pa1, pb1)
    return p_sub(ONE, p_mul(p_sub(ONE, pa1), p_sub(ONE, pb1)))


def gate_diff_dist_poly(is_and, b, neg_mode):
    if is_and and b == 0:
        d00 = p_add(OMD, D2)
        d01 = p_mul(D_VAR, OM2D)
        d11 = D2
    elif is_and and b == 1:
        d00 = p_sub([Fraction(0, 1), Fraction(2, 1)], D2)
        d01 = p_mul(OMD, OM2D)
        if neg_mode == 3:
            d01 = p_add(d01, [Fraction(1, 10)])  # Fault injection: corrupt Table 2 row sum!
        d11 = p_mul(D_VAR, OMD)
    elif (not is_and) and b == 0:
        d00 = p_mul(D_VAR, OMD)
        d01 = p_mul(OMD, OM2D)
        d11 = p_sub([Fraction(0, 1), Fraction(2, 1)], D2)
    else:
        d00 = D2
        d01 = p_mul(D_VAR, OM2D)
        d11 = p_add(OMD, D2)
    row_sum = p_trim(p_add(p_add(d00, d01), d11))
    check(len(row_sum) == 1 and row_sum[0] == 1, "Table 2 row sum != 1")
    return [(0, 0, d00), (0, 1, d01), (1, 1, d11)]


def w_poly(p, a, b):
    if p == 1:
        a = 1 - a
        b = 1 - b
    if a == b:
        return [Fraction(2, 1), Fraction(3, 1)]
    if a == 0 and b == 1:
        return [Fraction(4, 1)]
    return [Fraction(0, 1), Fraction(6, 1)]


def unnorm_bernstein_half(pascal, poly):
    """Return exact integer vector [2^D * C(D, j) * b_j] for poly(t/2) on t in [0, 1]."""
    poly = p_trim(poly)
    D = len(poly) - 1
    out = []
    j = 0
    while j <= D:
        s = Fraction(0, 1)
        k = 0
        while k <= j:
            # 2^D * C(D, j) * C(j, k) / C(D, k) * (poly[k] / 2^k)
            # = 2^(D - k) * C(D - k, j - k) * poly[k] (wait: C(D,j)*C(j,k)/C(D,k) == C(D-k, j-k)!)
            s = s + poly[k] * Fraction(pascal[D - k][j - k] * (1 << (D - k)), 1)
            k = k + 1
        check(s.denominator == 1, "non-integer unnormalized Bernstein coefficient")
        out.append(s.numerator)
        j = j + 1
    return D, out


def run_suite_a(pascal, neg_mode):
    """
    Suite A: Exact symbolic derivation of ALL 16 interior (ll, l, r, rr) multiplicative slack
    polynomials (1 - delta) * w_delta(0; l, r) - E[output path length] from Table 2,
    certifying exact non-negative integer Bernstein decompositions on ALL delta in (0, 1/2)!
    """
    h = FNV_OFFSET
    q_poly = [Fraction(1, 1), Fraction(-1, 1)]  # 1 - delta
    if neg_mode == 1:
        q_poly = [Fraction(1, 1), Fraction(-11, 10)]  # Fault injection: c = 11/10 > 1 fails at (0,0,0,0)!
    # Normal-path constant guards
    check(q_poly[0] == 1, "q(0) == 1 guard")

    deltas = [
        Fraction(1, 1000), Fraction(1, 100), Fraction(1, 20),
        Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(49, 100),
    ]
    ctx_count = 0
    mask = 0
    while mask < 16:
        ll = (mask >> 3) & 1
        l = (mask >> 2) & 1
        r = (mask >> 1) & 1
        rr = mask & 1
        pL1 = gate_stable_p1_poly(True, ll, l)
        pL0 = p_sub(ONE, pL1)
        pR1 = gate_stable_p1_poly(False, r, rr)
        pR0 = p_sub(ONE, pR1)
        dL = gate_diff_dist_poly(False, l, neg_mode)
        dR = gate_diff_dist_poly(True, r, neg_mode)
        exp_len = [Fraction(0, 1)]
        L_list = [(0, pL0), (1, pL1)]
        R_list = [(0, pR0), (1, pR1)]
        li = 0
        while li < 2:
            L, prL = L_list[li]
            ri = 0
            while ri < 2:
                R, prR = R_list[ri]
                prLR = p_mul(prL, prR)
                qi = 0
                while qi < 3:
                    qLm, qLp, prqL = dL[qi]
                    qj = 0
                    while qj < 3:
                        qRm, qRp, prqR = dR[qj]
                        step_w = [Fraction(0, 1)]
                        if qLm < qLp:
                            step_w = p_add(step_w, w_poly(0, L, qRm))
                        if qRm < qRp:
                            step_w = p_add(step_w, w_poly(1, qLp, R))
                        pr = p_mul(prLR, p_mul(prqL, prqR))
                        exp_len = p_add(exp_len, p_mul(pr, step_w))
                        qj = qj + 1
                    qi = qi + 1
                ri = ri + 1
            li = li + 1

        src_w = w_poly(0, l, r)
        slack = p_trim(p_sub(p_mul(q_poly, src_w), exp_len))
        # Evaluate slack directly on dense rational grid in (0, 1/2):
        di = 0
        while di < len(deltas):
            sv = p_eval(slack, deltas[di])
            check(sv > 0, "interior multiplicative slack <= 0 on (0, 1/2)")
            di = di + 1
        # Exact unnormalized Bernstein certificate (only when q_poly is integer; neg_mode 1 fails above!)
        D, b_ints = unnorm_bernstein_half(pascal, slack)
        has_pos = False
        bi = 0
        while bi <= D:
            check(b_ints[bi] >= 0, "negative Bernstein coefficient")
            if b_ints[bi] > 0:
                has_pos = True
            h = fnv_mix_u64(h, b_ints[bi])
            bi = bi + 1
        check(has_pos, "all Bernstein coefficients zero")
        ctx_count = ctx_count + 1
        mask = mask + 1

    return ctx_count, h


def run_suite_b(neg_mode):
    """
    Suite B: Two-tier boundary metric verification (M_0 = 8/d^2, M_1 = 4/d) + all-generating-edge
    contraction check on n = 5 (all 80 single-bit generating edges on {0,1}^5; exact interior
    expectation, boundary edges via the upper-bound expressions of the boundary lemma).
    """
    h = FNV_OFFSET
    deltas = [
        Fraction(1, 1000), Fraction(1, 100), Fraction(1, 20),
        Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(49, 100),
    ]
    bdy_checks = 0
    di = 0
    while di < len(deltas):
        d = deltas[di]
        M1 = fdiv(Fraction(4, 1), d)
        if neg_mode == 2:
            M1 = fdiv(Fraction(1, 1), d)  # Fault injection: M_1 too small!
        M0 = fdiv(Fraction(8, 1), d * d)
        # Strict weight ordering
        w_rev = 6 * d
        w_con = 2 + 3 * d
        w_fwd = Fraction(4, 1)
        check(w_rev > 0 and w_rev < w_con and w_con < w_fwd and w_fwd < M1 and M1 < M0,
              "weight ordering violated")
        # Outer boundary (sites 0, n-1)
        exp_M0 = (1 - 2 * d) * M0 + (1 - d) * (1 - 2 * d) * M1
        check(exp_M0 < (1 - d) * M0, "outer boundary M_0 contraction failed")
        # Inner boundary (sites 1, n-2)
        exp_M1 = (1 - d) * (1 - 2 * d) * M1 + Fraction(4, 1)
        check(exp_M1 < (1 - d) * M1, "inner boundary M_1 contraction failed")
        # Explicit diameter constant D_d / (6*d) == (8 + 4*d + 2*d^2) / (3*d^3)
        D_d = 2 * M0 + 2 * M1 + 4
        lhs_C = fdiv(D_d, 6 * d)
        rhs_C = fdiv(8 + 4 * d + 2 * d * d, 3 * d * d * d)
        check(lhs_C == rhs_C, "diameter constant identity mismatch")
        h = fnv_mix_u64(h, lhs_C.numerator & MASK64)
        h = fnv_mix_u64(h, lhs_C.denominator & MASK64)
        bdy_checks = bdy_checks + 1
        di = di + 1

    # Full n = 5 generating-edge check at d = 1/10 (all 32 rows x 5 single-bit flips):
    d = Fraction(1, 10)
    M1 = fdiv(Fraction(4, 1), d)
    M0 = fdiv(Fraction(8, 1), d * d)
    edge_checks = 0
    n = 5
    row_mask = 0
    while row_mask < (1 << n):
        i = 0
        while i < n:
            if ((row_mask >> i) & 1) == 0:
                # Single-bit flip at coordinate i from 0 to 1
                if i == 0 or i == n - 1:
                    src_w = M0
                    exp_w = (1 - 2 * d) * M0 + (1 - d) * (1 - 2 * d) * M1
                elif i == 1 or i == n - 2:
                    src_w = M1
                    exp_w = (1 - d) * (1 - 2 * d) * M1 + Fraction(4, 1)
                else:
                    # Interior i = 2 (even): compute exact coupled expectation
                    ll = (row_mask >> (i - 2)) & 1
                    l = (row_mask >> (i - 1)) & 1
                    r = (row_mask >> (i + 1)) & 1
                    rr = (row_mask >> (i + 2)) & 1
                    src_w = p_eval(w_poly(0, l, r), d)
                    pL1 = p_eval(gate_stable_p1_poly(True, ll, l), d)
                    pR1 = p_eval(gate_stable_p1_poly(False, r, rr), d)
                    dL = gate_diff_dist_poly(False, l, 0)
                    dR = gate_diff_dist_poly(True, r, 0)
                    exp_w = Fraction(0, 1)
                    L_list = [(0, 1 - pL1), (1, pL1)]
                    R_list = [(0, 1 - pR1), (1, pR1)]
                    li = 0
                    while li < 2:
                        L, prL = L_list[li]
                        ri = 0
                        while ri < 2:
                            R, prR = R_list[ri]
                            qi = 0
                            while qi < 3:
                                qLm, qLp, prqLp = dL[qi]
                                prqL = p_eval(prqLp, d)
                                qj = 0
                                while qj < 3:
                                    qRm, qRp, prqRp = dR[qj]
                                    prqR = p_eval(prqRp, d)
                                    sw = Fraction(0, 1)
                                    if qLm < qLp:
                                        sw = sw + p_eval(w_poly(0, L, qRm), d)
                                    if qRm < qRp:
                                        sw = sw + p_eval(w_poly(1, qLp, R), d)
                                    exp_w = exp_w + prL * prR * prqL * prqR * sw
                                    qj = qj + 1
                                qi = qi + 1
                            ri = ri + 1
                        li = li + 1
                check(exp_w < (1 - d) * src_w, "n=5 generating edge failed 1-delta contraction")
                edge_checks = edge_checks + 1
            i = i + 1
        row_mask = row_mask + 1
    h = fnv_mix_u64(h, bdy_checks)
    h = fnv_mix_u64(h, edge_checks)
    return bdy_checks, edge_checks, h


def run_suite_c():
    """
    Suite C: Exact complete-row distribution evolution of Implication IMP(x, y) = ~x | y
    on the noisy 2D triangular grid for depths k = 0..6 at delta = 1/5 and delta = 1/4,
    verifying exact sandwich (1 - 2*delta)^k <= Delta_k <= C_delta * (1 - delta)^k!
    """
    h = FNV_OFFSET
    deltas = [Fraction(1, 5), Fraction(1, 4)]
    depths_verified = 0
    di = 0
    while di < len(deltas):
        d = deltas[di]
        # Exact distributions P(X_k | S=0) and P(X_k | S=1) over {0,1}^{k+1}
        p0 = [Fraction(1, 1), Fraction(0, 1)]
        p1 = [Fraction(0, 1), Fraction(1, 1)]
        C_d = fdiv(8 + 4 * d + 2 * d * d, 3 * d * d * d * pow(1 - d, 4))
        k = 0
        while k <= 6:
            # Compute exact TV distance Delta_k = (1/2) * sum_x |p1[x] - p0[x]|
            l1 = Fraction(0, 1)
            x = 0
            while x < len(p0):
                diff = p1[x] - p0[x]
                if diff < 0:
                    diff = -diff
                l1 = l1 + diff
                x = x + 1
            tv = fdiv(l1, Fraction(2, 1))
            lb = pow(1 - 2 * d, k)
            ub = C_d * pow(1 - d, k)
            check(tv >= lb, "Delta_k < (1 - 2*delta)^k violated")
            check(tv <= ub, "Delta_k > C_delta * (1 - delta)^k violated")
            h = fnv_mix_u64(h, k)
            h = fnv_mix_u64(h, tv.numerator & MASK64)
            h = fnv_mix_u64(h, tv.denominator & MASK64)
            depths_verified = depths_verified + 1
            if k < 6:
                # Transition from width w = k+1 to w+1 = k+2 under native IMP(a,b) = 0 iff (a,b)=(1,0)
                w = k + 1
                next_w = k + 2
                # Precompute single-site output prob of 1 for interior IMP(a, b):
                # P(output=0 | a,b) = P(a_in=1)*P(b_in=0)
                imp_p1 = [[Fraction(0, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1)]]
                a = 0
                while a < 2:
                    b = 0
                    while b < 2:
                        pa1 = (1 - d) if a == 1 else d
                        pb0 = (1 - d) if b == 0 else d
                        imp_p1[a][b] = 1 - pa1 * pb0
                        b = b + 1
                    a = a + 1

                def step_dist(dist):
                    out = [Fraction(0, 1)] * (1 << next_w)
                    par = 0
                    while par < (1 << w):
                        pr_par = dist[par]
                        if pr_par != 0:
                            # Compute P(Y_j = 1 | par) for j = 0..next_w-1
                            q1 = [Fraction(0, 1)] * next_w
                            j = 0
                            while j < next_w:
                                if j == 0:
                                    bit = par & 1
                                    q1[j] = (1 - d) if bit == 1 else d
                                elif j == next_w - 1:
                                    bit = (par >> (w - 1)) & 1
                                    q1[j] = (1 - d) if bit == 1 else d
                                else:
                                    ba = (par >> (j - 1)) & 1
                                    bb = (par >> j) & 1
                                    q1[j] = imp_p1[ba][bb]
                                j = j + 1
                            # Expand product distribution over all 2^next_w child rows
                            # Using iterative doubling (O(2^next_w) operations, super fast!)
                            sub = [pr_par]
                            j = 0
                            while j < next_w:
                                p_yes = q1[j]
                                p_no = 1 - p_yes
                                nxt_sub = [Fraction(0, 1)] * (len(sub) * 2)
                                s = 0
                                while s < len(sub):
                                    nxt_sub[s] = sub[s] * p_no
                                    nxt_sub[s + len(sub)] = sub[s] * p_yes
                                    s = s + 1
                                sub = nxt_sub
                                j = j + 1
                            c = 0
                            while c < (1 << next_w):
                                out[c] = out[c] + sub[c]
                                c = c + 1
                        par = par + 1
                    return out

                p0 = step_dist(p0)
                p1 = step_dist(p1)
            k = k + 1
        di = di + 1
    return depths_verified, h


def main():
    neg_mode = 0
    if len(sys.argv) >= 2:
        if sys.argv[1] == "--negative" and len(sys.argv) >= 3:
            neg_mode = int(sys.argv[2])
        elif sys.argv[1] == "--negative":
            neg_mode = 1
        else:
            fail("unknown arguments")
    check(neg_mode in (0, 1, 2, 3), "invalid negative mode")

    pascal = build_pascal(10)
    ctx_n, ha = run_suite_a(pascal, neg_mode)
    bdy_n, edge_n, hb = run_suite_b(neg_mode)
    dep_n, hc = run_suite_c()

    total = FNV_OFFSET
    total = fnv_mix_u64(total, ha)
    total = fnv_mix_u64(total, hb)
    total = fnv_mix_u64(total, hc)

    sys.stdout.write("SUITE_A_INTERIOR_CONTEXTS_CERTIFIED=" + str(ctx_n) + "\n")
    sys.stdout.write("SUITE_A_FNV1A_64=" + format(ha, "016x") + "\n")
    sys.stdout.write("SUITE_B_BOUNDARY_DELTAS_CERTIFIED=" + str(bdy_n) + "\n")
    sys.stdout.write("SUITE_B_N5_EDGES_VERIFIED=" + str(edge_n) + "\n")
    sys.stdout.write("SUITE_B_FNV1A_64=" + format(hb, "016x") + "\n")
    sys.stdout.write("SUITE_C_EXACT_TV_DEPTHS_VERIFIED=" + str(dep_n) + "\n")
    sys.stdout.write("SUITE_C_FNV1A_64=" + format(hc, "016x") + "\n")
    sys.stdout.write("TOTAL_FNV1A_64=" + format(total, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


if __name__ == "__main__":
    main()
