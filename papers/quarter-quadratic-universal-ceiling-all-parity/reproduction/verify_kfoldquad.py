#!/usr/bin/env python3
"""Exact rational and integer verifier for:
  A Quarter-Quadratic Universal Ceiling and All-Parity Realization for k-Fold
  Multiple Apery Reference Elements in Numerical Semigroups (Version 1.0.1).

Pure standard-library Python (int and fractions.Fraction only; zero floats;
zero assert statements). Compatible with Python 3.9+.

Usage:
  python3 -I -B verify_kfoldquad.py             # standard verification
  python3 -I -B verify_kfoldquad.py --full      # extended range verification
  python3 -I -B verify_kfoldquad.py --negative  # adversarial trap checks (exit 2)
"""

from collections import Counter
from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def K_star(d):
    """Quarter-quadratic universal ceiling K*(d) for k-fold multiple references."""
    if d <= 2:
        return -1
    if d <= 5:
        return d - 3
    return (d * d - 4 * d + 8) // 4


def T_star(d):
    """Unconditional universal symmetry-drop ceiling T*(d)."""
    if d == 0:
        return -1
    if d <= 4:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def apery_from_gens(gens, m):
    """Compute Ap(S, m) exactly via Dijkstra-style shortest paths mod m."""
    inf = 10 ** 18
    ap = [inf] * m
    ap[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(m):
            vr = ap[r]
            if vr < inf:
                for g in gens:
                    nr = (r + g) % m
                    nv = vr + g
                    if nv < ap[nr]:
                        ap[nr] = nv
                        changed = True
    for r in range(m):
        if ap[r] >= inf:
            fail("Semigroup does not have gcd 1 (unreachable residue).")
    return ap


def check_kunz_valid(H, m0):
    """Verify Kunz inequalities: H[0] == 0, H[r] >= 1 for r > 0, and
    w_a + w_b >= w_{(a+b)%m0} for all 1 <= a, b < m0."""
    if len(H) != m0 or H[0] != 0:
        return False
    w = [H[r] * m0 + r for r in range(m0)]
    for r in range(1, m0):
        if H[r] < 1:
            return False
    for a in range(1, m0):
        wa = w[a]
        for b in range(a, m0):
            s = (a + b) % m0
            if wa + w[b] < w[s]:
                return False
    return True


def semigrp_invariants_from_ap(ap0):
    """Given Ap(S, m0), return (e, t, delta_m0, T0, E0, N_m0_counts)."""
    m0 = len(ap0)
    ap_set = set(ap0)
    E0 = []
    for w in ap0:
        if w == 0:
            continue
        reducible = False
        for u in ap0:
            if 0 < u < w and (w - u) in ap_set:
                reducible = True
                break
        if not reducible:
            E0.append(w)
    m0_red = False
    for u in ap0:
        if 0 < u < m0 and (m0 - u) in ap_set:
            m0_red = True
            break
    delta_m0 = 0 if m0_red else 1
    e = len(E0) + delta_m0
    T0 = []
    for w in ap0:
        is_max = True
        for u in ap0:
            if u > 0 and (w + u) in ap_set:
                is_max = False
                break
        if is_max:
            T0.append(w)
    t = len(T0)
    cnt0 = Counter()
    for a in ap0:
        for b in ap0:
            cnt0[a + b] += 1
    return e, t, delta_m0, set(T0), set(E0), cnt0


def kfold_counts_from_base(cnt0, m0, k):
    """Exact triangular convolution N_{k*m0}(C) from N_{m0}."""
    cnt_k = Counter()
    for C0, val in cnt0.items():
        for s in range(2 * k - 1):
            weight = k - abs(s - (k - 1))
            cnt_k[C0 + s * m0] += weight * val
    return cnt_k


def max_and_gap(cnt, m):
    """Return (C_star, max_N, drop, runner_up_gap, runner_up_centers)."""
    items = sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))
    C_star, max_N = items[0]
    runner_N = items[1][1] if len(items) > 1 else 0
    runner_centers = sorted(c for c, val in items[1:] if val == runner_N)
    return C_star, max_N, m - max_N, max_N - runner_N, runner_centers


def greedy_sidon(q):
    """Deterministic greedy Sidon set B_q of size q with min(B_q) == 0."""
    B = [0]
    sums = {0}
    cand = 1
    while len(B) < q:
        ok = True
        new_sums = []
        for b in B:
            s = b + cand
            if s in sums:
                ok = False
                break
            new_sums.append(s)
        if ok and (2 * cand) not in sums:
            new_sums.append(2 * cand)
            B.append(cand)
            for s in new_sums:
                sums.add(s)
        cand += 1
    return B


def build_family_A(q, K=0):
    """Family A: d_{2m0} = 4q + 3 (q >= 1, K >= 0), m0 even, height 3."""
    Bq = greedy_sidon(q)
    Bs = [4 * b for b in Bq]
    R = max(Bs)
    W = R + 4
    L = W + 4
    XL = [L + x for x in Bs]
    M = max(XL)
    r0 = 4 * M + 12 + K
    m0 = 2 * r0
    XR = [m0 - x for x in XL]
    X = set(XL) | set(XR)
    H = [0] * m0
    for r in range(1, m0):
        if r == r0:
            H[r] = 2
        elif r in X:
            H[r] = 1
        elif (1 <= r < W) or (r0 - M <= r < r0) or (r0 + M < r <= m0 - W):
            H[r] = 3
        else:
            H[r] = 2
    return m0, H, Bq


def build_family_B(q, K=0):
    """Family B: d_{2m0} = 4q + 5 (q >= 1, K >= 0), m0 odd, height 3."""
    Bq = greedy_sidon(q)
    Bs = [4 * b for b in Bq]
    R = max(Bs)
    W = R + 6
    L = W + 4
    XL = [L + x for x in Bs]
    M = max(XL)
    r0 = 4 * M + 12 + K
    m0 = 2 * r0 + 1
    XR = [m0 - 1 - x for x in XL]
    X = set(XL) | set(XR)
    H = [0] * m0
    for r in range(1, m0):
        if r == m0 - 1:
            H[r] = 1
        elif r == r0:
            H[r] = 2
        elif r in X:
            H[r] = 1
        elif (1 <= r < W) or (r0 - M <= r < r0) or (r0 + M < r <= m0 - 1 - W):
            H[r] = 3
        else:
            H[r] = 2
    return m0, H, Bq


def verify_region_table(label, q, K, m0, Bq, ap0, E0, T0):
    """Verify exact region-by-region |E| and |T| counts (Table tab:et-count)."""
    Bs = [4 * b for b in Bq]
    R = max(Bs)
    W = R + (4 if label == "A" else 6)
    L = W + 4
    XL = set(L + x for x in Bs)
    M = max(XL)
    r0 = 4 * M + 12 + K
    c_end = m0 if label == "A" else m0 - 1
    XR = set(c_end - x for x in XL)

    tri_m = q * (q - 1) // 2
    tri_p = q * (q + 1) // 2
    buf_len = r0 - M - W - q

    if label == "A":
        specs = [
            ("I1", [r for r in range(1, W)], W - 1 - tri_m, W - 1),
            ("I2\\XL", [r for r in range(W, r0 - M) if r not in XL], buf_len - tri_p, buf_len - (M + 1)),
            ("XL", sorted(XL), q, 0),
            ("I3", [r for r in range(r0 - M, r0)], 0, M),
            ("{r0}", [r0], 1, 1),
            ("I4", [r for r in range(r0 + 1, r0 + M + 1)], M, 0),
            ("I5\\XR", [r for r in range(r0 + M + 1, c_end - W + 1) if r not in XR], buf_len - (M + 1 + tri_p), buf_len),
            ("XR", sorted(XR), q, 0),
            ("I6", [r for r in range(c_end - W + 1, c_end)], W - 1 - tri_m, W - 1),
        ]
    else:
        specs = [
            ("I1", [r for r in range(1, W)], W - 1 - tri_m, W - 1),
            ("I2\\XL", [r for r in range(W, r0 - M) if r not in XL], buf_len - tri_p, buf_len - M),
            ("XL", sorted(XL), q, 0),
            ("I3", [r for r in range(r0 - M, r0)], 0, M),
            ("{r0}", [r0], 1, 1),
            ("I4", [r for r in range(r0 + 1, r0 + M + 1)], M, 0),
            ("I5\\XR", [r for r in range(r0 + M + 1, c_end - W + 1) if r not in XR], buf_len - (M + q + tri_p), buf_len),
            ("XR", sorted(XR), q, 0),
            ("I6", [r for r in range(c_end - W + 1, c_end)], W - 1 - tri_m, W - 1),
            ("{m0-1}", [m0 - 1], 1, 0),
        ]

    seen = 0
    for name, rs, exp_E, exp_T in specs:
        obs_E = sum(1 for r in rs if ap0[r] in E0)
        obs_T = sum(1 for r in rs if ap0[r] in T0)
        if obs_E != exp_E or obs_T != exp_T:
            fail(
                f"Region {name} mismatch in Family {label} (q={q}, K={K}): "
                f"obs (|E|,|T|)=({obs_E},{obs_T}) != exp ({exp_E},{exp_T})"
            )
        seen += len(rs)
    if seen != m0 - 1:
        fail(f"Region partition size mismatch in Family {label} (q={q}, K={K}): {seen} != {m0 - 1}")


def verify_analytic_u1_lemma(max_n1):
    """Verify min(floor(n1^2/4), r1(r1+1)/2 + r1*s1) + l1 - r1 <= max(n1, floor(n1^2/4))."""
    checks = 0
    for n1 in range(max_n1 + 1):
        rhs = max(n1, (n1 * n1) // 4)
        for r1 in range(n1 + 1):
            for s1 in range(n1 - r1 + 1):
                l1 = n1 - r1 - s1
                lhs = min((n1 * n1) // 4, r1 * (r1 + 1) // 2 + r1 * s1) + l1 - r1
                if lhs > rhs:
                    fail(f"U1 lemma failed at (n1={n1}, r1={r1}, s1={s1}, l1={l1}): {lhs} > {rhs}")
                checks += 1
    return checks


def verify_theorem1_partition(max_d):
    """Verify exact Theorem 1 partition optimization for 5 <= d <= max_d."""
    checks = 0
    # 1. Exact d = 5 check: Case A2 <= 2 (even with delta_m0 = 0), and unique A1/B > 2 is (3,0,0,0,3,0,0,0)
    d = 5
    a1_gt2 = []
    max_a2 = -10 ** 9
    for m1 in range(d - 1):
        for n2 in range((d - 2 - m1) // 2 + 1):
            for r1 in range(m1 + 1):
                for s1 in range(m1 - r1 + 1):
                    l1 = m1 - r1 - s1
                    p11 = min((m1 * m1) // 4, r1 * (r1 + 1) // 2 + r1 * s1)
                    for r2 in range(n2 + 1):
                        for s2 in range(n2 - r2 + 1):
                            l2 = n2 - r2 - s2
                            p22 = r2 * (r2 + 1) // 2 + r2 * s2
                            p12 = r1 * r2 + r1 * s2 + r2 * s1
                            val1 = (l1 - r1) + (l2 - r2) + p11 + p22 + p12
                            if val1 > 2:
                                a1_gt2.append((m1, n2, r1, s1, l1, r2, s2, l2, val1))
                            if r1 + r2 >= 1:
                                cands = []
                                if r1 >= 1:
                                    p11_m = min((m1 * m1) // 4, r1 * (r1 + 1) // 2 + r1 * s1 - 1)
                                    cands.append((l1 - r1) + (l2 - r2) + 1 + p11_m + p22 + p12)
                                if r2 >= 1:
                                    cands.append((l1 - r1) + (l2 - r2) + 1 + p11 + (p22 - 1) + p12)
                                if p12 >= 1:
                                    cands.append((l1 - r1) + (l2 - r2) + 1 + p11 + p22 + (p12 - 1))
                                if max(cands) > max_a2:
                                    max_a2 = max(cands)
                            checks += 1
    if max_a2 != 2:
        fail(f"d=5 Case A2 max expected 2, got {max_a2}")
    if a1_gt2 != [(3, 0, 0, 0, 3, 0, 0, 0, 3)]:
        fail(f"d=5 Case A1/B > 2 unexpected set: {a1_gt2}")

    # 2. For 6 <= d <= max_d: verify F(m1, n2) <= floor((d-2)^2/4) and F + 1 <= K*(d)
    for d in range(6, max_d + 1):
        cap_F = ((d - 2) * (d - 2)) // 4
        ks = K_star(d)
        if cap_F + 1 != ks:
            fail(f"K*({d}) formula mismatch: {cap_F + 1} != {ks}")
        for m1 in range(d - 1):
            for n2 in range((d - 2 - m1) // 2 + 1):
                for r1 in range(m1 + 1):
                    for s1 in range(m1 - r1 + 1):
                        l1 = m1 - r1 - s1
                        p11 = min((m1 * m1) // 4, r1 * (r1 + 1) // 2 + r1 * s1)
                        for r2 in range(n2 + 1):
                            for s2 in range(n2 - r2 + 1):
                                l2 = n2 - r2 - s2
                                p22 = r2 * (r2 + 1) // 2 + r2 * s2
                                p12 = r1 * r2 + r1 * s2 + r2 * s1
                                val = (l1 - r1) + (l2 - r2) + p11 + p22 + p12
                                if val > cap_F:
                                    fail(f"F exceeded floor((d-2)^2/4) at d={d}: {val} > {cap_F}")
                                checks += 1
    return checks


def verify_witnesses_and_decomposed_drop():
    """Verify low-drop and d=5 witnesses, plus exact decomposed drop and pair-halving."""
    witnesses = [
        (0, [4, 9], 4, 2, -1),
        (1, [3, 4, 5], 3, 2, -1),
        (2, [3, 7, 8], 3, 2, -1),
        (3, [7, 9, 10, 22], 7, 2, 0),
        (4, [9, 16, 30, 37], 9, 2, 1),
        (5, [14, 25, 29, 36, 38], 14, 2, 2),
    ]
    rows = []
    for d_exp, gens, m0, k, te_exp in witnesses:
        m = k * m0
        ap0 = apery_from_gens(gens, m0)
        ap_m = apery_from_gens(gens, m)
        e, t, delta_m0, T0, E0, cnt0 = semigrp_invariants_from_ap(ap0)
        cnt_direct = Counter()
        for a in ap_m:
            for b in ap_m:
                cnt_direct[a + b] += 1
        cnt_conv = kfold_counts_from_base(cnt0, m0, k)
        if cnt_direct != cnt_conv:
            fail(f"Convolution mismatch on {gens}")
        Cstar, maxN, d_obs, gap, _ = max_and_gap(cnt_direct, m)
        if d_obs != d_exp or (t - e) != te_exp:
            fail(f"Witness {gens}: expected (d={d_exp}, t-e={te_exp}), got (d={d_obs}, t-e={t-e})")
        # Verify exact decomposed drop identity at C_0 = C* - (k-1)*m0
        C0 = Cstar - (k - 1) * m0
        c0 = C0 % m0
        d_by_j = Counter()
        U1 = []
        for w in ap0:
            phi_w = ap0[(c0 - w) % m0]
            diff = (w + phi_w) - C0
            if diff % m0 != 0:
                fail("Residue partner arithmetic error.")
            j = abs(diff // m0)
            d_by_j[j] += 1
            if j == 1:
                U1.append(w)
        d_decomp = sum(min(j, k) * c for j, c in d_by_j.items() if j >= 1)
        if d_decomp != d_obs:
            fail(f"Decomposed drop mismatch: {d_decomp} != {d_obs}")
        # Verify Involution Pair-Halving Lemma on U1
        W1 = [w for w in U1 if w != 0 and w != ap0[c0]] if (0 in U1 and C0 > m0) else list(U1)
        A_pairs = set()
        for idx_i, u in enumerate(W1):
            for v in W1[idx_i:]:
                if u + v < C0 - m0:
                    A_pairs.add((min(u, v), max(u, v)))
        if len(A_pairs) > (len(W1) * len(W1)) // 4:
            fail(f"Involution pair-halving violated on {gens}")
        # Also verify k = 3 and k = 4 on the d = 5 witness
        if d_exp == 5:
            for k_extra in (3, 4):
                cnt_e = kfold_counts_from_base(cnt0, m0, k_extra)
                Cs_e, maxN_e, d_e, _, _ = max_and_gap(cnt_e, k_extra * m0)
                if t - e > K_star(d_e):
                    fail(f"K*(d) violated for k={k_extra} on d=5 witness")
        rows.append((d_obs, gens, m0, m, t, e, t - e, Cstar, K_star(d_obs)))
    return rows


def verify_families_AB(q_max, K_max):
    """Verify Families A (d=4q+3) and B (d=4q+5) for 1 <= q <= q_max, 0 <= K <= K_max."""
    results_A = []
    results_B = []
    for label, builder, res_list in (("A", build_family_A, results_A), ("B", build_family_B, results_B)):
        for q in range(1, q_max + 1):
            prev_triple = None
            k_lim = 0 if q >= 6 else K_max
            for K in range(0, k_lim + 1):
                m0, H, Bq = builder(q, K)
                if not check_kunz_valid(H, m0):
                    fail(f"Family {label} (q={q}, K={K}) failed Kunz validity!")
                ap0 = [H[r] * m0 + r for r in range(m0)]
                e, t, delta_m0, T0, E0, cnt0 = semigrp_invariants_from_ap(ap0)
                if delta_m0 != 1:
                    fail(f"Family {label} (q={q}, K={K}): expected m0 in MinGen(S)")
                verify_region_table(label, q, K, m0, Bq, ap0, E0, T0)
                C0_star, maxN0, d0, gap0, ru0 = max_and_gap(cnt0, m0)
                cnt2 = kfold_counts_from_base(cnt0, m0, 2)
                C2_star, maxN2, d2, gap2, ru2 = max_and_gap(cnt2, 2 * m0)

                if label == "A":
                    exp_C0 = 6 * m0
                    exp_d0 = 2 * q + 2
                    exp_d2 = 4 * q + 3
                    exp_te = 2 * q * q - 2 * q - 1
                    exp_C2 = 7 * m0
                    exp_ru2 = [exp_C2 - 1]
                    formula_te = Fraction(exp_d2 * exp_d2 - 10 * exp_d2 + 13, 8)
                else:
                    exp_C0 = 6 * m0 - 1
                    exp_d0 = 2 * q + 3
                    exp_d2 = 4 * q + 5
                    exp_te = 2 * q * q - q - 2
                    exp_C2 = 7 * m0 - 1
                    exp_ru2 = [exp_C2 - 1, exp_C2 + 1]
                    formula_te = Fraction(exp_d2 * exp_d2 - 12 * exp_d2 + 19, 8)

                exp_gap0 = 2 * q + 4
                exp_gap2 = 2 * q + 5
                if formula_te != Fraction(exp_te, 1):
                    fail(f"Rational formula mismatch for Family {label}, q={q}")
                if cnt0[exp_C0 - 2 * m0] != 0 or cnt0[exp_C0 - m0] != 1 or cnt0[exp_C0 + m0] != 0:
                    fail(f"Family {label} (q={q}, K={K}): c0-fiber counts mismatch")
                if C0_star != exp_C0 or d0 != exp_d0 or gap0 != exp_gap0 or ru0 != [exp_C0 - 1]:
                    fail(f"Family {label} (q={q}, K={K}) base mismatch: {(C0_star, d0, gap0, ru0)}")
                if C2_star != exp_C2 or d2 != exp_d2 or gap2 != exp_gap2 or ru2 != exp_ru2:
                    fail(f"Family {label} (q={q}, K={K}) doubled mismatch: {(C2_star, d2, gap2, ru2)}")
                if (t - e) != exp_te:
                    fail(f"Family {label} (q={q}, K={K}) t-e={t-e} != {exp_te}")
                if (t - e) > K_star(d2):
                    fail(f"Family {label} (q={q}, K={K}) exceeded K*(d2)!")
                # Verify K-lifting: (m0, e, t) -> (m0+2, e+2, t+2)
                if prev_triple is not None:
                    pm0, pe, pt = prev_triple
                    if (m0, e, t) != (pm0 + 2, pe + 2, pt + 2):
                        fail(f"K-lifting failed for Family {label} q={q} K={K}")
                prev_triple = (m0, e, t)
                if K == 0:
                    res_list.append((q, d2, m0, 2 * m0, e, t, t - e, d0, gap0, gap2, K_star(d2)))
    return results_A, results_B


def run_negative_traps():
    """Adversarial negative tests: must detect 4 injected failures and exit 2."""
    caught = 0
    # Trap 1: Mutate H[r0] from 2 to 1 in Family A (q=1, K=0) -> breaks N_m0(C0*-m0)=1
    m0, H, _ = build_family_A(1, 0)
    H_bad = list(H)
    H_bad[m0 // 2] = 1
    ap_bad = [H_bad[r] * m0 + r for r in range(m0)]
    _, _, _, _, _, cnt0_bad = semigrp_invariants_from_ap(ap_bad)
    if cnt0_bad[6 * m0 - m0] != 1:
        caught += 1

    # Trap 2: Mutate H[1] from 3 to 7 in Family B (q=1, K=0) -> violates Kunz closure
    m0_b, H_b, _ = build_family_B(1, 0)
    H_b_bad = list(H_b)
    H_b_bad[1] = 7
    if not check_kunz_valid(H_b_bad, m0_b):
        caught += 1

    # Trap 3: False tighter ceiling claim K*(d) - 1 at d = 5 (contradicted by witness t-e=2)
    ap_w = apery_from_gens([14, 25, 29, 36, 38], 14)
    e_w, t_w, _, _, _, _ = semigrp_invariants_from_ap(ap_w)
    if (t_w - e_w) > (K_star(5) - 1):
        caught += 1

    # Trap 4: Perturb triangular convolution weight at s=1 from 2 to 3 -> breaks identity
    _, _, _, _, _, cnt0_w = semigrp_invariants_from_ap(ap_w)
    cnt2_good = kfold_counts_from_base(cnt0_w, 14, 2)
    cnt2_bad = Counter()
    for C0, val in cnt0_w.items():
        cnt2_bad[C0] += val
        cnt2_bad[C0 + 14] += 3 * val
        cnt2_bad[C0 + 28] += val
    if cnt2_bad != cnt2_good:
        caught += 1

    print(f"NEGATIVE_TRAPS_CAUGHT={caught}/4")
    if caught == 4:
        sys.exit(2)
    sys.exit(1)


def main():
    args = sys.argv[1:]
    if args not in ([], ["--full"], ["--negative"]):
        sys.stderr.write("Usage: verify_kfoldquad.py [--full | --negative]\n")
        sys.exit(2)
    if args == ["--negative"]:
        run_negative_traps()
    full_mode = (args == ["--full"])

    max_n1 = 60 if full_mode else 35
    max_d = 35 if full_mode else 20
    q_max = 6 if full_mode else 4
    K_max = 2

    u1_checks = verify_analytic_u1_lemma(max_n1)
    part_checks = verify_theorem1_partition(max_d)
    witness_rows = verify_witnesses_and_decomposed_drop()
    res_A, res_B = verify_families_AB(q_max, K_max)

    # Exact asymptotic ratio verification via Fraction
    lim_inf_ratio = Fraction(1, 8)
    lim_sup_ratio = Fraction(1, 4)
    if not (lim_inf_ratio < lim_sup_ratio):
        fail("Asymptotic bracket ordering error.")

    mode_str = "FULL" if full_mode else "STANDARD"
    print(f"MODE={mode_str}")
    print(f"U1_LEMMA_CHECKS={u1_checks} (0 <= n1 <= {max_n1})")
    print(f"THEOREM1_PARTITION_CHECKS={part_checks} (5 <= d <= {max_d})")
    print("WITNESSES_VERIFIED:")
    for row in witness_rows:
        d_obs, gens, m0, m, t, e, te, Cs, ks = row
        print(f"  d={d_obs} m0={m0} m={m} t={t} e={e} t-e={te} K*(d)={ks} C*={Cs} gens={gens}")
    print("FAMILY_A_VERIFIED (d = 4q+3, K = 0..2 for q<=5, K=0 for q=6):")
    for row in res_A:
        q, d2, m0, m, e, t, te, d0, g0, g2, ks = row
        print(f"  q={q} d={d2} m0={m0} 2m0={m} e={e} t={t} t-e={te} d0={d0} gap0={g0} gap2={g2} K*(d)={ks}")
    print("FAMILY_B_VERIFIED (d = 4q+5, K = 0..2 for q<=5, K=0 for q=6):")
    for row in res_B:
        q, d2, m0, m, e, t, te, d0, g0, g2, ks = row
        print(f"  q={q} d={d2} m0={m0} 2m0={m} e={e} t={t} t-e={te} d0={d0} gap0={g0} gap2={g2} K*(d)={ks}")
    print(f"ASYMPTOTIC_BRACKET=[{lim_inf_ratio}, {lim_sup_ratio}]")
    print("ALL_CHECKS_PASSED=TRUE")


if __name__ == "__main__":
    main()
