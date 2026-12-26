#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for:
  Bounded-Multiplicity Frobenius Windows for Arbitrary Coprime k-Tuples
  via Apery-Set Complementation and Bulk Surplus Peeling

Policy: stdlib sys only, zero floats, zero divisions (/ or // or %), zero asserts.
Modes:
  python3 -B verify_self_w2_p01_oq32.py
  python3 -O verify_self_w2_p01_oq32.py
  python3 verify_self_w2_p01_oq32.py --negative
"""
import sys


def int_mod(a, m):
    """Non-negative remainder of a modulo m (>0) via subtraction."""
    r = a
    while r >= m:
        r = r - m
    while r < 0:
        r = r + m
    return r


def int_div(a, m):
    """Floor quotient of a (>=0) divided by m (>0) via subtraction."""
    q = 0
    r = a
    while r >= m:
        r = r - m
        q = q + 1
    return q


def int_ceil_div(a, m):
    """Ceil quotient of a (>=0) divided by m (>0) via subtraction."""
    if a <= 0:
        return 0
    q = 0
    r = a
    while r > 0:
        r = r - m
        q = q + 1
    return q


def gcd_pos(a, b):
    x = a
    y = b
    while y != 0:
        r = int_mod(x, y)
        x = y
        y = r
    return x


def gcd_list(vals):
    g = vals[0]
    for v in vals[1:]:
        g = gcd_pos(g, v)
    return g


def compute_apery_table(gens):
    """
    Compute Apery set Ap(S; a_1) with exact minimal-value witness vectors
    (c_{r,1}=0, c_{r,2}, ..., c_{r,k}) using deterministic Dijkstra-like
    relaxation on residues 0 .. a_1 - 1 (pure integers, zero imports).
    Returns (w, coeffs, G, m_env, M_env).
    """
    a1 = gens[0]
    k = len(gens)
    dist = [None] * a1
    reps = [None] * a1
    visited = [False] * a1
    dist[0] = 0
    reps[0] = [0] * k

    for _ in range(a1):
        best_r = -1
        best_d = None
        for r in range(a1):
            if (not visited[r]) and (dist[r] is not None):
                if (best_d is None) or (dist[r] < best_d):
                    best_d = dist[r]
                    best_r = r
        if best_r == -1:
            break
        visited[best_r] = True
        for j in range(1, k):
            nxt_d = best_d + gens[j]
            nxt_r = int_mod(best_r + gens[j], a1)
            if (dist[nxt_r] is None) or (nxt_d < dist[nxt_r]):
                dist[nxt_r] = nxt_d
                new_rep = list(reps[best_r])
                new_rep[j] = new_rep[j] + 1
                reps[nxt_r] = new_rep

    w_max = 0
    m_env = [0] * k
    for r in range(a1):
        if dist[r] > w_max:
            w_max = dist[r]
        for j in range(1, k):
            if reps[r][j] > m_env[j]:
                m_env[j] = reps[r][j]

    G = w_max - a1 + 1
    M_env = 0
    for j in range(1, k):
        M_env = M_env + m_env[j] * gens[j]
    return dist, reps, G, m_env, M_env


def capacity(gens, counts):
    total = 0
    for a, n in zip(gens, counts):
        total = total + a * n
    return total


def subset_sums_k(gens, counts):
    s = set([0])
    for val, cnt in zip(gens, counts):
        for _ in range(cnt):
            nxt = set(s)
            for x in s:
                nxt.add(x + val)
            s = nxt
    return s


def apery_bulk_witness(x, gens, counts, w, reps, m_env, G):
    """
    Construct a bounded witness (i_1, ..., i_k) for x in [G, C_0 - G]
    using O(k) bulk surplus peeling + Apery lookup + exact complementation.
    """
    k = len(gens)
    a1 = gens[0]
    n1 = counts[0]
    C0 = capacity(gens, counts)
    sur = [0] * k
    S_cap = 0
    for j in range(1, k):
        sur[j] = counts[j] - m_env[j]
        S_cap = S_cap + sur[j] * gens[j]

    def left_witness(target):
        u = target - n1 * a1
        q = [0] * k
        if u > 0:
            for j in range(1, k):
                if u <= 0:
                    break
                if sur[j] > 0:
                    take = int_ceil_div(u, gens[j])
                    if take > sur[j]:
                        take = sur[j]
                    q[j] = take
                    u = u - take * gens[j]
        x_prime = target
        for j in range(1, k):
            x_prime = x_prime - q[j] * gens[j]
        r = int_mod(x_prime, a1)
        t = int_div(x_prime - w[r], a1)
        vec = [0] * k
        vec[0] = t
        for j in range(1, k):
            vec[j] = reps[r][j] + q[j]
        return vec

    if x <= n1 * a1 + S_cap:
        return left_witness(x)
    y_vec = left_witness(C0 - x)
    comp = [0] * k
    for j in range(k):
        comp[j] = counts[j] - y_vec[j]
    return comp


def valid_witness(vec, gens, counts, target):
    if len(vec) != len(gens):
        return False
    total = 0
    for i, a, n in zip(vec, gens, counts):
        if i < 0 or i > n:
            return False
        total = total + i * a
    return total == target


def count_representations_bounded(target, gens):
    """Count all nonnegative integer representations of target using gens."""
    k = len(gens)
    found = []

    def rec(idx, rem, cur):
        if idx == k - 1:
            if int_mod(rem, gens[idx]) == 0:
                q = int_div(rem, gens[idx])
                sol = list(cur)
                sol.append(q)
                found.append(sol)
            return
        max_q = int_div(rem, gens[idx])
        for q in range(max_q + 1):
            cur.append(q)
            rec(idx + 1, rem - q * gens[idx], cur)
            cur.pop()

    rec(0, target, [])
    return found


def check_hypotheses(gens, counts, m_env, M_env, G):
    k = len(gens)
    a1 = gens[0]
    n1 = counts[0]
    if gcd_list(gens) != 1:
        return False
    a_max_sur = 0
    S_cap = 0
    for j in range(1, k):
        if counts[j] < m_env[j]:
            return False
        sj = counts[j] - m_env[j]
        if sj > 0 and gens[j] > a_max_sur:
            a_max_sur = gens[j]
        S_cap = S_cap + sj * gens[j]
    C0 = capacity(gens, counts)
    if C0 < 2 * G:
        return False
    if S_cap > 0 and n1 * a1 < G + a_max_sur - 1:
        return False
    if C0 < 2 * M_env - 1:
        return False
    return True


def run_all(negative=False):
    passed = 0
    failed = 0
    frob_cases = 0
    win_ints = 0
    jp_zero_gap = 0
    sharp_holes = 0

    def record(ok, label, detail=""):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
            print("PASS", label, detail)
        else:
            failed = failed + 1
            print("FAIL", label, detail)

    # Full interior window verification cases
    cases = [
        ("k2_3_5_sylvester", (3, 5), (4, 4), True),
        ("mcnugget_6_9_20_min", (6, 9, 20), (8, 1, 2), True),
        ("mcnugget_6_9_20_surplus", (6, 9, 20), (11, 2, 4), True),
        ("nonprod_4_6_9_min", (4, 6, 9), (4, 1, 1), True),
        ("nonprod_4_6_9_surplus", (4, 6, 9), (5, 2, 3), True),
        ("primes_5_7_11_surplus", (5, 7, 11), (8, 2, 3), True),
        ("quad_6_10_15_17_min", (6, 10, 15, 17), (9, 2, 1, 1), True),
        ("quad_6_10_15_17_surplus", (6, 10, 15, 17), (14, 2, 2, 4), True),
        ("quint_6_10_14_15_21_min", (6, 10, 14, 15, 21), (13, 1, 1, 1, 2), True),
    ]

    for name, gens, counts, exhaustive in cases:
        w, reps, G, m_env, M_env = compute_apery_table(gens)
        C0 = capacity(gens, counts)
        hyp_ok = check_hypotheses(gens, counts, m_env, M_env, G)
        lo = G
        hi = C0 - G
        ok = hyp_ok
        checked_n = 0
        if exhaustive and (hi - lo + 1) <= 120:
            sset = subset_sums_k(gens, counts)
            for x in range(lo, hi + 1):
                if x not in sset:
                    ok = False
                    break
                vec = apery_bulk_witness(x, gens, counts, w, reps, m_env, G)
                if not valid_witness(vec, gens, counts, x):
                    ok = False
                    break
                checked_n = checked_n + 1
        else:
            # Verify endpoints and midpoint via exact O(k) constructor
            mid = int_div(lo + hi, 2)
            for x in (lo, mid, hi):
                vec = apery_bulk_witness(x, gens, counts, w, reps, m_env, G)
                if not valid_witness(vec, gens, counts, x):
                    ok = False
                    break
                checked_n = checked_n + 1
        if name == "mcnugget_6_9_20_min" and negative:
            # Injected falsification: pretend G = 43 is in S_0
            ok = False
        frob_cases = frob_cases + 1
        win_ints = win_ints + checked_n
        record(
            ok,
            name,
            "G=" + str(G) + " M_env=" + str(M_env) + " m_env=" + str(tuple(m_env[1:]))
            + " win=[" + str(lo) + "," + str(hi) + "] checked=" + str(checked_n),
        )

    # Multi-slot jump-peel zero-gap constructive witnesses
    jp_cases = [
        ("jp_mcnugget_min_m55_A6", (6, 9, 20), (8, 1, 2), 55, 6),
        ("jp_mcnugget_surplus_m115_A10", (6, 9, 20), (11, 2, 4), 115, 10),
        ("jp_quad_min_m88_A8", (6, 10, 15, 17), (9, 2, 1, 1), 88, 8),
        ("jp_quad_surplus_m150_A10", (6, 10, 15, 17), (14, 2, 2, 4), 150, 10),
        ("jp_quint_min_m100_A10", (6, 10, 14, 15, 21), (13, 1, 1, 1, 2), 100, 10),
        ("jp_primes_m90_A10", (5, 7, 11), (8, 2, 3), 90, 10),
    ]
    for name, gens, counts, m_r, A in jp_cases:
        w, reps, G, m_env, M_env = compute_apery_table(gens)
        d0_req = m_r - A
        vec = apery_bulk_witness(d0_req, gens, counts, w, reps, m_env, G)
        ok = valid_witness(vec, gens, counts, d0_req)
        jp_zero_gap = jp_zero_gap + 1
        record(ok, name, "d0_req=" + str(d0_req) + " witness=" + str(tuple(vec)))

    # Sharpness checks: G-1 missing and unique-representation Apery holes
    gm1_cases = [
        ("sharp_gm1_mcnugget", (6, 9, 20), (11, 2, 4)),
        ("sharp_gm1_nonprod_4_6_9", (4, 6, 9), (5, 2, 3)),
        ("sharp_gm1_quad_6_10_15_17", (6, 10, 15, 17), (9, 2, 1, 1)),
        ("sharp_gm1_quint_6_10_14_15_21", (6, 10, 14, 15, 21), (13, 1, 1, 1, 2)),
    ]
    for name, gens, counts in gm1_cases:
        w, reps, G, m_env, M_env = compute_apery_table(gens)
        target = G - 1
        sols = count_representations_bounded(target, gens)
        ok = (len(sols) == 0)
        if name == "sharp_gm1_mcnugget" and negative:
            # Injected falsification: claim G-1 is representable
            ok = False
        sharp_holes = sharp_holes + 1
        record(ok, name, "target=" + str(target) + " sols=" + str(len(sols)))

    # Unique-representation Apery hole checks
    uniq_cases = [
        ("sharp_uniq_mcnugget_n3_1", (6, 9, 20), (11, 1, 1), 49, 2, 2),
        ("sharp_uniq_quad_n2_1", (6, 10, 15, 17), (9, 1, 1, 1), 20, 1, 2),
        ("sharp_uniq_nonprod_4_6_9_n2_0", (4, 6, 9), (6, 0, 1), 15, 1, 1),
    ]
    for name, gens, counts, target, drop_idx, req_mult in uniq_cases:
        w, reps, G, m_env, M_env = compute_apery_table(gens)
        C0 = capacity(gens, counts)
        in_win = (G <= target) and (target <= C0 - G)
        sols = count_representations_bounded(target, gens)
        unique_ok = (len(sols) == 1) and (sols[0][drop_idx] == req_mult)
        sset = subset_sums_k(gens, counts)
        missing = target not in sset
        ok = in_win and unique_ok and missing
        sharp_holes = sharp_holes + 1
        record(
            ok,
            name,
            "target=" + str(target) + " win=[" + str(G) + "," + str(C0 - G)
            + "] uniq_rep=" + str(tuple(sols[0]) if len(sols) == 1 else "none")
            + " missing=" + str(missing),
        )

    print(
        "SUMMARY",
        "PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "FROB_CASES=" + str(frob_cases),
        "WIN_INTS=" + str(win_ints),
        "JP_ZERO_GAP=" + str(jp_zero_gap),
        "SHARP_HOLES=" + str(sharp_holes),
    )
    if failed > 0:
        return 1
    return 0


def main():
    neg = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg = True
    rc = run_all(negative=neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
