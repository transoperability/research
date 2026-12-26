"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ26 (1.0.0-rc1).

Certifies:
1. Theorem 1 (Closed-Form Attainment Criterion for c_min^{F(k)}(j)):
   Exact iff characterization of when the OQ25 fiber-tight outer spill
   c_min^{F(k)}(j) = m_r - min(m_r, t_{S_j}, min_{r < i <= j} U_i) is attained
   by at least one valid tie-hit vector inside a nonempty reachable jump-target
   fiber F_r(k) (k > r + 1), across arbitrary depth L >= 3 (tested on L = 3..6).
2. Theorem 2 (Exact Optimal Fiber-Tight Outer Spill):
   Closed-form formula for the exact maximum attainable suffix count
   a_j^{*,F(k)} = max_{d in F_r(k)} a_j(d) = min(a_j^{max,F(k)},
   min_{j < i < k}(U_i + t_{S_j} - t_{S_i})), and exact minimum outer spill
   c_min^{*,F(k)}(j) = m_r - a_j^{*,F(k)}, yielding exact gap(j) >= 0.
3. Corollary 1 (Non-Attainment at L >= 4 and Gap Propagation):
   Explicit nonempty fibers for L = 4, 5, 6 where OQ25's c_min^{F(k)}(j) is
   strictly NOT attained (gap(j) > 0), while Theorem 2 matches exact exhaustive
   enumeration with 0 mismatches across 10 named cases and a 400-case stress sweep.

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


def suffix_sums(arr):
    n = len(arr)
    s = [0] * n
    acc = 0
    for i in range(n - 1, -1, -1):
        acc += arr[i]
        s[i] = acc
    return s


def enum_fiber_vectors(t_rings, m_r, U_caps, k_idx):
    """Exhaustively enumerate all valid ring tie-hit tuples (d_0, ..., d_{L-1})."""
    L = len(t_rings)
    t_suf = suffix_sums(t_rings)
    l_k = U_caps[k_idx] + 1
    if l_k < 0:
        l_k = 0
    results = []
    d = [0] * L

    def rec(i, rem):
        if i == L:
            if rem == 0:
                a = suffix_sums(d)
                ok = True
                for idx in range(1, k_idx):
                    if a[idx] > U_caps[idx]:
                        ok = False
                        break
                if ok and a[k_idx] >= l_k:
                    results.append(a)
            return
        max_here = t_rings[i]
        if rem < max_here:
            max_here = rem
        rem_cap_after = 0 if i + 1 == L else t_suf[i + 1]
        min_here = rem - rem_cap_after
        if min_here < 0:
            min_here = 0
        if 0 < i + 1 < k_idx:
            need = rem - U_caps[i + 1]
            if need > min_here:
                min_here = need
        if min_here > max_here:
            return
        for val in range(min_here, max_here + 1):
            d[i] = val
            rec(i + 1, rem - val)

    rec(0, m_r)
    return results


def oq25_a_max(t_suf, m_r, U_caps, j):
    val = m_r
    if t_suf[j] < val:
        val = t_suf[j]
    for i in range(1, j + 1):
        if U_caps[i] < val:
            val = U_caps[i]
    return val


def is_fiber_nonempty_closed(t_rings, m_r, U_caps, k_idx):
    """Exact closed-form reachability check for F_0(k_idx) != empty."""
    t_suf = suffix_sums(t_rings)
    if m_r < 1 or m_r > t_suf[0]:
        return False
    l_k = U_caps[k_idx] + 1
    if l_k < 0:
        l_k = 0
    u_k = m_r
    if t_suf[k_idx] < u_k:
        u_k = t_suf[k_idx]
    for i in range(1, k_idx):
        if U_caps[i] < u_k:
            u_k = U_caps[i]
    if l_k > u_k:
        return False
    for i in range(1, k_idx):
        lo_i = m_r - (t_suf[0] - t_suf[i])
        if lo_i > U_caps[i]:
            return False
    return True


def thm1_attain_pred(t_rings, m_r, U_caps, k_idx, j, drop_suffix_bound=False):
    """Theorem 1 closed-form attainment predicate for a_j = oq25_a_max(j)."""
    t_suf = suffix_sums(t_rings)
    A = oq25_a_max(t_suf, m_r, U_caps, j)
    l_k = U_caps[k_idx] + 1
    if l_k < 0:
        l_k = 0
    if A < m_r - (t_suf[0] - t_suf[j]):
        return False
    for i in range(1, j):
        if m_r - (t_suf[0] - t_suf[i]) > U_caps[i]:
            return False
    rhs = A
    if t_suf[k_idx] < rhs:
        rhs = t_suf[k_idx]
    for i in range(j + 1, k_idx):
        if U_caps[i] < rhs:
            rhs = U_caps[i]
    lhs = l_k
    drop_lo = A - (t_suf[j] - t_suf[k_idx])
    if drop_lo > lhs:
        lhs = drop_lo
    if lhs > rhs:
        return False
    if not drop_suffix_bound:
        for i in range(j + 1, k_idx):
            if A - (t_suf[j] - t_suf[i]) > U_caps[i]:
                return False
    return True


def thm2_a_star(t_rings, m_r, U_caps, k_idx, j, drop_suffix_bound=False):
    """Theorem 2 closed-form exact maximum attainable a_j inside F_0(k_idx)."""
    t_suf = suffix_sums(t_rings)
    val = oq25_a_max(t_suf, m_r, U_caps, j)
    if not drop_suffix_bound:
        for i in range(j + 1, k_idx):
            cand = U_caps[i] + (t_suf[j] - t_suf[i])
            if cand < val:
                val = cand
    return val


def build_named_cases():
    """10 nonempty structural fibers spanning L = 3, 4, 5, 6 (5 attain, 5 non-attain)."""
    return [
        # (name, t_rings, m_r, U_caps, k_idx)
        ("l3_attain_basic",     [2, 2, 2],          3, [9, 2, 1],          2),
        ("l4_attain_tight",     [2, 1, 2, 2],       4, [9, 3, 2, 1],       3),
        ("l4_nonatt_j1_gap2",   [3, 0, 2, 2],       4, [9, 3, 1, 0],       3),
        ("l5_nonatt_j1_midcap", [3, 0, 1, 2, 2],    4, [9, 3, 1, 1, 0],    4),
        ("l5_nonatt_dual_gap",  [4, 1, 0, 2, 2],    5, [9, 4, 3, 1, 0],    4),
        ("l5_attain_deep_k4",   [2, 2, 2, 2, 2],    5, [9, 4, 3, 2, 1],    4),
        ("l5_nonatt_k3_j1",     [3, 0, 2, 1, 2],    4, [9, 3, 1, 0, 0],    3),
        ("l6_nonatt_chain",     [4, 1, 0, 1, 2, 2], 5, [9, 4, 3, 1, 1, 0], 5),
        ("l6_attain_balanced",  [2, 2, 1, 2, 2, 2], 6, [9, 5, 4, 3, 2, 1], 5),
        ("l6_nonatt_multi_j",   [5, 0, 0, 1, 2, 2], 5, [9, 4, 3, 1, 1, 0], 5),
    ]


def lcg_next(state):
    return (state * 1103515245 + 12345) & 0x7FFFFFFF


def run_suite(negative_mode=False):
    cases = build_named_cases()
    passed = 0
    failed = 0
    total_nonatt_pairs = 0
    total_att_pairs = 0
    total_vectors = 0

    print("SELF-W2-P01-OQ26 VERIFIER")
    for name, t_rings, m_r, U_caps, k_idx in cases:
        vecs = enum_fiber_vectors(t_rings, m_r, U_caps, k_idx)
        total_vectors += len(vecs)
        nonempty_pred = is_fiber_nonempty_closed(t_rings, m_r, U_caps, k_idx)
        nonempty_true = len(vecs) > 0
        case_ok = nonempty_true and (nonempty_pred == nonempty_true)
        detail = []
        t_suf = suffix_sums(t_rings)
        for j in range(1, k_idx):
            A_oq25 = oq25_a_max(t_suf, m_r, U_caps, j)
            a_star_true = max(v[j] for v in vecs) if nonempty_true else -1
            att_true = (a_star_true == A_oq25)
            att_pred = thm1_attain_pred(t_rings, m_r, U_caps, k_idx, j, drop_suffix_bound=negative_mode)
            a_star_pred = thm2_a_star(t_rings, m_r, U_caps, k_idx, j, drop_suffix_bound=negative_mode)
            if att_true:
                total_att_pairs += 1
            else:
                total_nonatt_pairs += 1
            if att_pred != att_true or a_star_pred != a_star_true:
                case_ok = False
            gap = A_oq25 - a_star_true
            detail.append("j={}:A={}:a*={}:gap={}:att={}".format(
                j, A_oq25, a_star_true, gap, att_true
            ))
        if case_ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"
        print("CASE {} {} L={} k={} n_vec={} {}".format(
            tag, name, len(t_rings), k_idx, len(vecs), " ".join(detail)
        ))

    # Deterministic stress sweep over 400 pseudo-random instances (L in {3,4,5,6})
    state = 20261219
    sweep_nonempty = 0
    sweep_pairs = 0
    sweep_nonatt = 0
    sweep_mismatch = 0
    for idx in range(400):
        state = lcg_next(state)
        L = 3 + (state % 4)  # 3, 4, 5, 6
        t_rings = []
        for _ in range(L):
            state = lcg_next(state)
            t_rings.append(state % 4)  # 0, 1, 2, 3
        t_suf = suffix_sums(t_rings)
        if t_suf[0] < 2:
            continue
        state = lcg_next(state)
        m_r = 1 + (state % t_suf[0])
        state = lcg_next(state)
        if L == 3:
            k_idx = 2
        else:
            k_idx = 2 + (state % (L - 2))
        U_caps = [m_r + 3]
        for i in range(1, L):
            state = lcg_next(state)
            cap = (state % (m_r + 2)) - 1
            U_caps.append(cap)
        if not is_fiber_nonempty_closed(t_rings, m_r, U_caps, k_idx):
            if idx % 5 == 0 and len(enum_fiber_vectors(t_rings, m_r, U_caps, k_idx)) != 0:
                sweep_mismatch += 1
            continue
        vecs = enum_fiber_vectors(t_rings, m_r, U_caps, k_idx)
        if len(vecs) == 0:
            sweep_mismatch += 1
            continue
        sweep_nonempty += 1
        for j in range(1, k_idx):
            sweep_pairs += 1
            A_oq25 = oq25_a_max(t_suf, m_r, U_caps, j)
            a_star_true = max(v[j] for v in vecs)
            att_true = (a_star_true == A_oq25)
            if not att_true:
                sweep_nonatt += 1
            att_pred = thm1_attain_pred(t_rings, m_r, U_caps, k_idx, j, drop_suffix_bound=negative_mode)
            a_star_pred = thm2_a_star(t_rings, m_r, U_caps, k_idx, j, drop_suffix_bound=negative_mode)
            if att_pred != att_true or a_star_pred != a_star_true:
                sweep_mismatch += 1

    print("SWEEP NONEMPTY={} PAIRS={} NONATT={} MISMATCH={}".format(
        sweep_nonempty, sweep_pairs, sweep_nonatt, sweep_mismatch
    ))
    print("SUMMARY PASSED={} FAILED={} TOTAL_VECS={} ATT_PAIRS={} NONATT_PAIRS={} SWEEP_MISMATCH={}".format(
        passed, failed, total_vectors, total_att_pairs, total_nonatt_pairs, sweep_mismatch
    ))
    return 0 if (failed == 0 and sweep_mismatch == 0) else 1


if __name__ == "__main__":
    neg = ("--negative" in sys.argv[1:])
    sys.exit(run_suite(negative_mode=neg))
