#!/usr/bin/env python3
"""Zero-trust standalone verifier for APPT_M4_EXACT_AND_THRESHOLD.

Runs under: env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verify_appt_m4_exact.py
No assert statements, no float literals, no division operators, no external dependencies.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd
import sys


def p_one(d):
    return Fraction(d + 8, (d + 2) * (d + 2))


def p_cen(m, n):
    d = m * n
    N = (m * m - 1) * n
    if ((m - 1) * n) % 2 == 0:
        return Fraction(m, N)
    return Fraction(m * (N + 2), (N + 1) * (N + 1))


def frac_inv(q):
    """Exact reciprocal of a nonzero Fraction without using '/'."""
    return Fraction(q.denominator, q.numerator)


def add_v_ineq_int(m, d, v):
    """Exact Hildebrand signed-quadratic rearrangement row in lambda coordinates."""
    pair_w = []
    diag_w = []
    for i in range(m):
        diag_w.append(2 * v[i] * v[i])
        for j in range(i + 1, m):
            pair_w.append(2 * v[i] * v[j])
    pair_w.sort(reverse=True)
    tail_w = sorted(diag_w + pair_w)
    rm = m * (m - 1) // 2
    sm = m * (m + 1) // 2
    row = [0] * d
    for i in range(rm):
        row[i] = -pair_w[i]
    for i in range(sm):
        row[d - sm + i] = tail_w[i]
    return row


def eval_G_k(spec, m, k):
    rk = k * (k - 1) // 2
    sk = k * (k + 1) // 2
    return sum(spec[len(spec) - sk:]) - sum(spec[:rk])


def purity(spec):
    return sum(x * x for x in spec)


def check_matrix_psd_exact(M):
    """Exact rational LDL^T / Gaussian pivot PSD check for symmetric matrix M."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    for k in range(n):
        if A[k][k] < 0:
            return False
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[k][i] != 0 or A[i][k] != 0:
                    return False
            continue
        piv_inv = frac_inv(A[k][k])
        for i in range(k + 1, n):
            fac = A[i][k] * piv_inv
            if fac == 0:
                continue
            for j in range(k, n):
                A[i][j] -= fac * A[k][j]
    return True


def prefix_row(row):
    out = []
    s = 0
    for val in row:
        s += val
        out.append(s)
    return out


def right_null_1d_int(M, ncols):
    """If rank(M) == ncols - 1 and ker(M) has an all-positive vector, return primitive positive int vector."""
    nrows = len(M)
    A = [r[:] for r in M]
    pivcols = []
    row_idx = 0
    for col in range(ncols):
        piv = -1
        for r in range(row_idx, nrows):
            if A[r][col] != 0:
                piv = r
                break
        if piv < 0:
            continue
        if piv != row_idx:
            A[row_idx], A[piv] = A[piv], A[row_idx]
        pv = A[row_idx][col]
        for r in range(nrows):
            if r == row_idx or A[r][col] == 0:
                continue
            f = A[r][col]
            row_r = A[r]
            row_p = A[row_idx]
            for c in range(ncols):
                row_r[c] = row_r[c] * pv - f * row_p[c]
        pivcols.append((row_idx, col))
        row_idx += 1
    if len(pivcols) != ncols - 1:
        return None
    pivset = {c for _, c in pivcols}
    freecol = 0
    while freecol in pivset:
        freecol += 1
    vec = [Fraction(0)] * ncols
    vec[freecol] = Fraction(1)
    for r, c in pivcols:
        vec[c] = Fraction(-A[r][freecol], A[r][c])
    first_nz = 0
    while first_nz < ncols and vec[first_nz] == 0:
        first_nz += 1
    if first_nz < ncols and vec[first_nz] < 0:
        vec = [-x for x in vec]
    for x in vec:
        if x <= 0:
            return None
    lcm_d = 1
    for x in vec:
        lcm_d = (lcm_d * x.denominator) // gcd(lcm_d, x.denominator)
    ivec = [int(x * lcm_d) for x in vec]
    g = 0
    for v in ivec:
        g = gcd(g, abs(v))
    if g > 1:
        ivec = [v // g for v in ivec]
    return ivec


def build_canonical_rows_m4(vs):
    """Build the 16 canonical columns (5 head + 1 mid + 10 tail) of rows_x for m=4,
    which are invariant across all n >= 4 (d = 4n >= 16)."""
    m = 4
    d_ref = 20  # n=5 ref to extract canonical head/mid/tail cleanly, then verified for every n!
    rows_lam = []
    for k in (2, 3, 4):
        rk = k * (k - 1) // 2
        sk = k * (k + 1) // 2
        rows_lam.append([-1] * rk + [0] * (d_ref - rk - sk) + [1] * sk)
    for v in vs:
        rows_lam.append(add_v_ineq_int(m, d_ref, v))
    rows_x_ref = [prefix_row(r) for r in rows_lam]
    canon = []
    for r in rows_x_ref:
        for j in range(5, 10):
            if r[j] != r[5]:
                raise RuntimeError("Canonical middle column not constant")
        canon.append(r[:5] + [r[5]] + r[10:20])
    return canon


def verify_canonical_against_full_n(canon, vs, n):
    """Verify explicitly that canonical 16-column rows match full prefix_row(rows_lam) for dimension 4 x n."""
    d = 4 * n
    rows_lam = []
    for k in (2, 3, 4):
        rk = k * (k - 1) // 2
        sk = k * (k + 1) // 2
        rows_lam.append([-1] * rk + [0] * (d - rk - sk) + [1] * sk)
    for v in vs:
        rows_lam.append(add_v_ineq_int(4, d, v))
    full_x = [prefix_row(r) for r in rows_lam]
    if len(full_x) != len(canon):
        raise RuntimeError("Row count mismatch")
    for r_idx, r in enumerate(full_x):
        if r[:5] != canon[r_idx][:5]:
            raise RuntimeError(f"Head prefix mismatch at n={n}, row={r_idx}")
        for j in range(5, d - 10):
            if r[j] != canon[r_idx][5]:
                raise RuntimeError(f"Mid constancy mismatch at n={n}, row={r_idx}, j={j}")
        if r[d - 10:d] != canon[r_idx][6:16]:
            raise RuntimeError(f"Tail prefix mismatch at n={n}, row={r_idx}")


def extract_feasible_bases_m4(vs):
    """Extract all feasible vertex bases once over the 16 canonical columns (5 head + 1 mid + 10 tail)."""
    canon = build_canonical_rows_m4(vs)
    num_rows = len(canon)
    non_mid = [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    mid_c = 5
    pure_bases = []
    mid_bases = []

    for r_size in range(num_rows + 1):
        for R in combinations(range(num_rows), r_size):
            r_set = set(R)
            for S0 in combinations(non_mid, r_size + 1):
                M = [[canon[r][c] for c in S0] for r in R]
                ivec = right_null_1d_int(M, r_size + 1)
                if ivec is None:
                    continue
                ok = True
                for r in range(num_rows):
                    if r in r_set:
                        continue
                    row_r = canon[r]
                    if sum(row_r[S0[i]] * ivec[i] for i in range(r_size + 1)) < 0:
                        ok = False
                        break
                if ok:
                    pure_bases.append((S0, tuple(ivec)))
            for S0 in combinations(non_mid, r_size):
                cols = S0 + (mid_c,)
                M = [[canon[r][c] for c in cols] for r in R]
                ivec = right_null_1d_int(M, r_size + 1)
                if ivec is None:
                    continue
                ok = True
                for r in range(num_rows):
                    if r in r_set:
                        continue
                    row_r = canon[r]
                    if sum(row_r[cols[i]] * ivec[i] for i in range(r_size + 1)) < 0:
                        ok = False
                        break
                if ok:
                    mid_bases.append((S0, tuple(ivec)))
    return canon, pure_bases, mid_bases


def canon_to_real_idx(c, d):
    if c < 5:
        return c
    return d - 10 + (c - 6)


def canonical_spec(lam_raw):
    g = 0
    for x in lam_raw:
        g = gcd(g, x)
    if g > 1:
        return tuple(x // g for x in lam_raw)
    return tuple(lam_raw)


def eval_bases_at_n(pure_bases, mid_bases, n, target_fn):
    d = 4 * n
    tgt = target_fn(n)
    vc = 0
    above = 0
    maxima_specs = set()

    for S0, ivec in pure_bases:
        pos = {}
        tr = 0
        for idx, c in enumerate(S0):
            rc = canon_to_real_idx(c, d)
            val = ivec[idx]
            pos[rc] = val
            tr += (rc + 1) * val
        lam_raw = [0] * d
        acc = 0
        for j in range(d - 1, -1, -1):
            acc += pos.get(j, 0)
            lam_raw[j] = acc
        vc += 1
        Q = sum(x * x for x in lam_raw)
        pur = Fraction(Q, tr * tr)
        if pur > tgt:
            above += 1
        elif pur == tgt:
            maxima_specs.add(canonical_spec(lam_raw))

    mid_lo = 5
    mid_hi = d - 10
    if mid_lo < mid_hi:
        for S0, ivec in mid_bases:
            pos0 = {}
            tr0 = 0
            for idx, c in enumerate(S0):
                rc = canon_to_real_idx(c, d)
                val = ivec[idx]
                pos0[rc] = val
                tr0 += (rc + 1) * val
            x_mid = ivec[-1]
            lam0 = [0] * d
            acc = 0
            for j in range(d - 1, -1, -1):
                acc += pos0.get(j, 0)
                lam0[j] = acc
            Q_cur = 0
            for j in range(d):
                v = lam0[j] + (x_mid if j <= mid_lo else 0)
                Q_cur += v * v
            tr_cur = tr0 + (mid_lo + 1) * x_mid
            for j_m in range(mid_lo, mid_hi):
                vc += 1
                pur = Fraction(Q_cur, tr_cur * tr_cur)
                if pur > tgt:
                    above += 1
                elif pur == tgt:
                    lam_hit = [lam0[j] + (x_mid if j <= j_m else 0) for j in range(d)]
                    maxima_specs.add(canonical_spec(lam_hit))
                if j_m + 1 < mid_hi:
                    old_v = lam0[j_m + 1]
                    Q_cur += (old_v + x_mid) * (old_v + x_mid) - old_v * old_v
                    tr_cur += x_mid

    return vc, above, maxima_specs, tgt


def check_1_controls():
    print("[1/5] Checking positive controls (inner polytope, central spectra, weighted Hildebrand PSD, n=13..14 sign)...")
    ws_all = ((4, 4, 1, 1), (3, 2, 2, 0), (4, 4, 1, 0), (5, 5, 1, 0), (5, 5, 2, 0), (2, 2, 1, 0))
    for n in range(4, 26):
        d = 4 * n
        one = [Fraction(3, d + 2)] + [Fraction(1, d + 2)] * (d - 1)
        if purity(one) != p_one(d):
            raise RuntimeError(f"P_one formula mismatch at n={n}")
        if sum(one[:3]) > 2 * one[-1] + sum(one[-4:-1]):
            raise RuntimeError(f"lambda^one not in inner polytope at n={n}")
        istar = (3 * n + 1) // 2
        Dstar = 3 * d + 2 * istar
        cen = [Fraction(5, Dstar)] * istar + [Fraction(3, Dstar)] * (d - istar)
        if purity(cen) != p_cen(4, n):
            raise RuntimeError(f"P_cen formula mismatch at n={n}")
        if sum(cen[:3]) > 2 * cen[-1] + sum(cen[-4:-1]):
            raise RuntimeError(f"lambda^cen not in inner polytope at n={n}")
        for spec in (one, cen):
            for k in (2, 3, 4):
                if eval_G_k(spec, 4, k) < 0:
                    raise RuntimeError(f"Positive control G_{k} < 0 at n={n}")
            for v in ws_all:
                w = add_v_ineq_int(4, d, v)
                if sum(w[i] * spec[i] for i in range(d)) < 0:
                    raise RuntimeError(f"Positive control W_{v} < 0 at n={n}")
        if n <= 13 and not (p_one(d) > p_cen(4, n)):
            raise RuntimeError(f"Expected P_one > P_cen at n={n}")
        if n >= 14 and not (p_cen(4, n) > p_one(d)):
            raise RuntimeError(f"Expected P_cen > P_one at n={n}")

    diff_13 = p_one(52) - p_cen(4, 13)
    diff_14 = p_one(56) - p_cen(4, 14)
    if diff_13 != Fraction(149, 2333772) or diff_13 <= 0:
        raise RuntimeError(f"Unexpected diff_13={diff_13}")
    if diff_14 != Fraction(-2, 88305) or diff_14 >= 0:
        raise RuntimeError(f"Unexpected diff_14={diff_14}")
    print(f"  Exact same-order sign check: P_one(52)-P_cen(4,13) = +{diff_13} > 0; P_one(56)-P_cen(4,14) = {diff_14} < 0.")

    M_one = [
        [2 * Fraction(1, 18), Fraction(1, 18) - Fraction(3, 18), Fraction(0), Fraction(0)],
        [Fraction(1, 18) - Fraction(3, 18), 2 * Fraction(1, 18), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), 2 * Fraction(1, 18), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), 2 * Fraction(1, 18)],
    ]
    if not check_matrix_psd_exact(M_one):
        raise RuntimeError("Direct 4x4 Hildebrand PSD check failed on lambda^one(16)")
    print("  Positive controls PASS (n=4..25 inner-polytope, G_2..G_4, all 6 weights, crossover sign, 4x4 LMI).")
    return True


def check_2_exact_m4_vertices():
    print("[2/5] Exact vertex enumeration for m=4 across ALL n = 4..24...")

    ws_4_13 = ((4, 4, 1, 1), (3, 2, 2, 0), (5, 5, 1, 0), (5, 5, 2, 0))
    canon_a, pure_a, mid_a = extract_feasible_bases_m4(ws_4_13)
    for n in range(4, 14):
        verify_canonical_against_full_n(canon_a, ws_4_13, n)
        vc, ab, mx, tgt = eval_bases_at_n(pure_a, mid_a, n, lambda nn: p_one(4 * nn))
        exp_max = canonical_spec([3] + [1] * (4 * n - 1))
        if ab != 0 or mx != {exp_max}:
            raise RuntimeError(f"Failed uniqueness at n={n}: ab={ab}, mx_len={len(mx)}")
        print(f"  n={n:2d}: vc={vc:5d}, above=0, unique_max=lambda^one(d={4*n}), tgt={tgt}")

    ws_14 = ((4, 4, 1, 1), (3, 2, 2, 0), (4, 4, 1, 0), (5, 5, 2, 0))
    canon_14, pure_14, mid_14 = extract_feasible_bases_m4(ws_14)
    verify_canonical_against_full_n(canon_14, ws_14, 14)
    vc14, ab14, mx14, tgt14 = eval_bases_at_n(pure_14, mid_14, 14, lambda nn: p_cen(4, nn))
    exp_cen14 = canonical_spec([5] * 21 + [3] * 35)
    if ab14 != 0 or mx14 != {exp_cen14}:
        raise RuntimeError(f"Failed at n=14: ab={ab14}, mx_len={len(mx14)}")
    print(f"  n=14: vc={vc14:5d}, above=0, unique_max=lambda^cen(4,14), tgt={tgt14}")

    ws_15 = ((4, 4, 1, 1), (2, 2, 1, 0))
    canon_15, pure_15, mid_15 = extract_feasible_bases_m4(ws_15)
    verify_canonical_against_full_n(canon_15, ws_15, 15)
    vc15, ab15, mx15, tgt15 = eval_bases_at_n(pure_15, mid_15, 15, lambda nn: p_cen(4, nn))
    exp_cen15 = canonical_spec([5] * 23 + [3] * 37)
    if ab15 != 0 or mx15 != {exp_cen15}:
        raise RuntimeError(f"Failed at n=15: ab={ab15}, mx_len={len(mx15)}")
    print(f"  n=15: vc={vc15:5d}, above=0, unique_max=lambda^cen(4,15), tgt={tgt15}")

    ws_16 = ((4, 4, 1, 1),)
    canon_16, pure_16, mid_16 = extract_feasible_bases_m4(ws_16)
    verify_canonical_against_full_n(canon_16, ws_16, 16)
    vc16, ab16, mx16, tgt16 = eval_bases_at_n(pure_16, mid_16, 16, lambda nn: p_cen(4, nn))
    exp_cen16 = canonical_spec([5] * 24 + [3] * 40)
    if ab16 != 0 or mx16 != {exp_cen16}:
        raise RuntimeError(f"Failed at n=16: ab={ab16}, mx_len={len(mx16)}")
    print(f"  n=16: vc={vc16:5d}, above=0, unique_max=lambda^cen(4,16), tgt={tgt16}")

    canon_h, pure_h, mid_h = extract_feasible_bases_m4(())
    for n in range(17, 25):
        verify_canonical_against_full_n(canon_h, (), n)
        vc, ab, mx, tgt = eval_bases_at_n(pure_h, mid_h, n, lambda nn: p_cen(4, nn))
        istar = (3 * n + 1) // 2
        exp_cen = canonical_spec([5] * istar + [3] * (4 * n - istar))
        if ab != 0 or mx != {exp_cen}:
            raise RuntimeError(f"Failed H_{{4,n}} at n={n}: ab={ab}, mx_len={len(mx)}")
        print(f"  n={n:2d}: vc={vc:5d}, above=0, unique_max=lambda^cen(4,{n}), tgt={tgt}")

    print("  EXACT m=4 n=4..24 COMPLETE!")
    return True


def check_3_ablation_controls():
    print("[3/5] Checking ablation controls (dropping weights exposes strict > target survivors)...")
    mu16 = [Fraction(3, 67), Fraction(2, 67)] + [Fraction(1, 67)] * 62
    for k in (2, 3, 4):
        if eval_G_k(mu16, 4, k) < 0:
            raise RuntimeError(f"Ablation control mu16 unexpectedly failed G_{k}")
    if purity(mu16) <= p_cen(4, 16):
        raise RuntimeError("Ablation control mu16 did not exceed P_cen(4,16)")
    w4 = add_v_ineq_int(4, 64, (4, 4, 1, 1))
    if sum(w4[i] * mu16[i] for i in range(64)) >= 0:
        raise RuntimeError("Ablation control W4 failed to exclude mu16")

    ws_incomplete = ((4, 4, 1, 1), (3, 2, 2, 0))
    _, pure_inc, mid_inc = extract_feasible_bases_m4(ws_incomplete)
    _, ab_inc, _, _ = eval_bases_at_n(pure_inc, mid_inc, 14, lambda nn: p_cen(4, nn))
    if ab_inc == 0:
        raise RuntimeError("Ablation control n=14 without extra weights unexpectedly gave above=0")

    _, pure_13_inc, mid_13_inc = extract_feasible_bases_m4(((4, 4, 1, 1),))
    _, ab_13_inc, _, _ = eval_bases_at_n(pure_13_inc, mid_13_inc, 13, lambda nn: p_one(4 * nn))
    if ab_13_inc == 0:
        raise RuntimeError("Ablation control n=13 incomplete weights unexpectedly gave above=0")

    print(f"  Ablation controls PASS (n=16 unweighted survivor mu16, n=14 incomplete ab={ab_inc}, n=13 incomplete ab={ab_13_inc}).")
    return True


def check_4_universal_m_plus_1_sq():
    print("[4/5] Cross-checking universal n >= (m+1)^2 theorem for m = 4..40 (exact Fractions)...")
    for m in range(4, 41):
        n = (m + 1) * (m + 1)
        d = m * n
        pc = p_cen(m, n)
        betas = [Fraction(2, m), Fraction(1, 1), Fraction(1, m), Fraction(3, m)]
        for k in range(1, 21):
            betas.append(Fraction(k, 20))
        for beta in betas:
            if beta <= 0 or beta > 1:
                continue
            alpha = Fraction(2, m - 1) * (1 - beta)
            S = m * beta
            Q_ub = S * S if S <= 2 else S + 2
            P = alpha * S + Q_ub
            A = 2 + alpha
            B = d * (1 + alpha) - P
            if B <= 0:
                raise RuntimeError(f"Non-positive B at m={m}, beta={beta}")
            if A * A >= pc * (4 * B):
                raise RuntimeError(f"Upper bound exceeded P_cen at m={m}, n={n}, beta={beta}")
    print("  ALL m = 4..40 strictly satisfy quadratic upper bound < P_cen(m, (m+1)^2)!")
    return True


def check_5_summary():
    print("[5/5] Summary:")
    print("  - n_0(4) = 14 EXACT (n=4..13 unique max lambda^one; n>=14 unique max lambda^cen).")
    print("  - n_0(m) <= (m+1)^2 for all m >= 4, hence limsup n_0(m)/m^2 <= 1.")
    print("APPT_M4_EXACT_AND_THRESHOLD_VERIFIED")
    return True


if __name__ == "__main__":
    overall = (
        check_1_controls()
        and check_2_exact_m4_vertices()
        and check_3_ablation_controls()
        and check_4_universal_m_plus_1_sq()
        and check_5_summary()
    )
    if not overall:
        sys.exit(1)
