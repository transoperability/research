#!/usr/bin/env python3
"""Independent stdlib-only (-O immune) verifier for mfhg-strong-popularity.

Verifies exact FHG vs MFHG strong-popularity separations, minimal symmetric/directed
witnesses, Gilboa (arXiv:2607.27277v2) Sec 6 gadget behavior (POSITIVE_CHECK/BOUNDARY_CHECK),
and negative tamper checks using exact rational (Fraction) arithmetic.
"""

import json
import os
import sys
from fractions import Fraction


def bell_partitions(n):
    """Return all partitions of {0, ..., n-1} as tuples of sorted tuples."""
    if n == 0:
        return [()]

    def helper(items):
        if not items:
            yield ()
            return
        first = items[0]
        for sub in helper(items[1:]):
            yield ((first,),) + sub
            for i in range(len(sub)):
                yield sub[:i] + (sub[i] + (first,),) + sub[i + 1 :]

    return list(helper(list(range(n))))


def coalition_utility(W, i, coal, mode):
    """Compute exact Fraction utility u_i(coal) under FHG (/|C|) or MFHG (/(|C|-1))."""
    k = len(coal)
    if k <= 1:
        return Fraction(0, 1)
    total = sum(Fraction(W[i][j]) for j in coal if j != i)
    denom = k if mode == "FHG" else (k - 1)
    return total / denom


def partition_utilities(W, part, mode):
    """Return exact utility vector u[0..n-1] for partition `part`."""
    n = len(W)
    u = [Fraction(0, 1)] * n
    for coal in part:
        for i in coal:
            u[i] = coalition_utility(W, i, coal, mode)
    return u


def popularity_margin(u_a, u_b):
    """Return phi(pi_a, pi_b) = #{u_a > u_b} - #{u_a < u_b}."""
    m = 0
    for xa, xb in zip(u_a, u_b):
        if xa > xb:
            m += 1
        elif xa < xb:
            m -= 1
    return m


def find_strongly_popular_exact(W, mode, parts_cache=None):
    """Return (partition, min_margin, utility_vector) if uniquely SP, else (None, best_mm, None)."""
    n = len(W)
    parts = parts_cache if parts_cache is not None else bell_partitions(n)
    all_u = [partition_utilities(W, p, mode) for p in parts]
    best_mm = -(n + 1)
    sp = []
    for idx_a, ua in enumerate(all_u):
        mm = n + 1
        for idx_b, ub in enumerate(all_u):
            if idx_a == idx_b:
                continue
            margin = popularity_margin(ua, ub)
            if margin < mm:
                mm = margin
        if mm > best_mm:
            best_mm = mm
        if mm > 0:
            sp.append((parts[idx_a], mm, ua))
    if len(sp) > 1:
        fail("Uniqueness violated: >1 strongly popular partitions!")
    if len(sp) == 1:
        return sp[0]
    return None, best_mm, None


def fail(msg):
    """Raise deterministic RuntimeError (never stripped under python3 -O)."""
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def verify_witness_record(rec, parts_cache):
    """Verify one separation or single-mode witness record using exact Fraction checks."""
    W = rec["W"]
    n = len(W)
    parts = parts_cache.setdefault(n, bell_partitions(n))
    for i in range(n):
        if len(W[i]) != n or W[i][i] != 0:
            fail(f"{rec['id']}: invalid matrix diagonal/shape")

    part_f, mm_f, uf = find_strongly_popular_exact(W, "FHG", parts)
    part_m, mm_m, um = find_strongly_popular_exact(W, "MFHG", parts)

    if (part_f is not None) != rec["expected_fhg_sp"]:
        fail(f"{rec['id']}: expected FHG_SP={rec['expected_fhg_sp']}, got {part_f is not None}")
    if (part_m is not None) != rec["expected_mfhg_sp"]:
        fail(f"{rec['id']}: expected MFHG_SP={rec['expected_mfhg_sp']}, got {part_m is not None}")

    if "expected_fhg_partition" in rec and part_f is not None:
        got_f = sorted(sorted(c) for c in part_f)
        exp_f = sorted(sorted(c) for c in rec["expected_fhg_partition"])
        if got_f != exp_f:
            fail(f"{rec['id']}: FHG partition mismatch {got_f} != {exp_f}")
        if mm_f != rec["expected_fhg_min_margin"]:
            fail(f"{rec['id']}: FHG min_margin {mm_f} != {rec['expected_fhg_min_margin']}")

    if "expected_mfhg_partition" in rec and part_m is not None:
        got_m = sorted(sorted(c) for c in part_m)
        exp_m = sorted(sorted(c) for c in rec["expected_mfhg_partition"])
        if got_m != exp_m:
            fail(f"{rec['id']}: MFHG partition mismatch {got_m} != {exp_m}")
        if mm_m != rec["expected_mfhg_min_margin"]:
            fail(f"{rec['id']}: MFHG min_margin {mm_m} != {rec['expected_mfhg_min_margin']}")


def verify_pairwise_ceiling_theorem_checks():
    """POSITIVE_CHECK/BOUNDARY_CHECK/Audit of Gilboa Sec 6 gadgets under FHG vs MFHG."""
    # POSITIVE_CHECK 1: Gilboa Def 6 one-way replicas (k = |S| = 4 => v_r = 5/4)
    k = 4
    v_rep = Fraction(k + 1, k)
    W_rep = [[Fraction(0)] * (k + 1) for _ in range(k + 1)]
    for i in range(1, k + 1):
        W_rep[i][0] = v_rep
        for j in range(1, k + 1):
            if i != j:
                W_rep[i][j] = v_rep
    for j in range(1, k + 1):
        W_rep[0][j] = Fraction(1)

    full = tuple(range(k + 1))
    u_fhg_full = coalition_utility(W_rep, 1, full, "FHG")
    u_fhg_no_p = coalition_utility(W_rep, 1, tuple(range(1, k + 1)), "FHG")
    u_fhg_pair = coalition_utility(W_rep, 1, (1, 2), "FHG")
    if not (u_fhg_full == Fraction(1) and u_fhg_no_p < Fraction(1) and u_fhg_pair < Fraction(1)):
        fail("POSITIVE_CHECK failed on Gilboa Def 6 FHG replica utility")

    # BOUNDARY_CHECK 1 (Exact failure under MFHG with unscaled & rescaled weights):
    u_mfhg_full = coalition_utility(W_rep, 1, full, "MFHG")
    if u_mfhg_full != v_rep or u_mfhg_full <= Fraction(1):
        fail("MFHG replica utility did not exceed 1 as predicted")
    W_rep_rescaled = [
        [Fraction(1) if (i != j and (i >= 1 or j >= 1)) else Fraction(0) for j in range(k + 1)]
        for i in range(k + 1)
    ]
    if coalition_utility(W_rep_rescaled, 1, full, "MFHG") != coalition_utility(
        W_rep_rescaled, 1, (1, 2), "MFHG"
    ):
        fail("Rescaled MFHG replica failed to exhibit pairwise indifference tie")

    # POSITIVE_CHECK 2: X-core (s = |XVQ| = 10, v^x = 10/9)
    s = 10
    vx = Fraction(s, s - 1)
    W_x = [[vx if i != j else Fraction(0) for j in range(s)] for i in range(s)]
    all_x = tuple(range(s))
    if coalition_utility(W_x, 0, all_x, "FHG") != Fraction(1):
        fail("POSITIVE_CHECK X-core FHG utility != 1")
    if coalition_utility(W_x, 0, (0, 1), "FHG") >= Fraction(1):
        fail("POSITIVE_CHECK X-core FHG pair >= 1")
    # BOUNDARY_CHECK 2: X-core pair split gives 0 margin in MFHG for uniform weights
    W_x_uni = [[Fraction(1) if i != j else Fraction(0) for j in range(s)] for i in range(s)]
    grand = (all_x,)
    pair_split = tuple((2 * t, 2 * t + 1) for t in range(s // 2))
    m_fhg = popularity_margin(
        partition_utilities(W_x_uni, grand, "FHG"),
        partition_utilities(W_x_uni, pair_split, "FHG"),
    )
    m_mfhg = popularity_margin(
        partition_utilities(W_x_uni, grand, "MFHG"),
        partition_utilities(W_x_uni, pair_split, "MFHG"),
    )
    if not (m_fhg == s and m_mfhg == 0):
        fail(f"X-core pair split margin mismatch: FHG={m_fhg}, MFHG={m_mfhg}")


def verify_exhaustive_small_censuses(parts_cache, expected_censuses):
    """Independently re-run small exhaustive separation counts (sym_{0,1} n=2..5, dir_{0,1} n=2,3)."""
    import itertools

    def has_sp_fast(n, parts, W, mode):
        sums = [[0] * (1 << n) for _ in range(n)]
        for i in range(n):
            row = W[i]
            si = sums[i]
            for mask in range(1, 1 << n):
                lsb = mask & -mask
                j = lsb.bit_length() - 1
                si[mask] = si[mask ^ lsb] + (0 if j == i else row[j])
        vals = []
        for p in parts:
            pv = [None] * n
            for c in p:
                m = 0
                for u in c:
                    m |= 1 << u
                k = len(c)
                d = k if mode == "FHG" else (1 if k == 1 else k - 1)
                for u in c:
                    pv[u] = (sums[u][m], d)
            vals.append(pv)
        for a, va in enumerate(vals):
            ok = True
            for b, vb in enumerate(vals):
                if a == b:
                    continue
                margin = 0
                for (sa, da), (sb, db) in zip(va, vb):
                    lhs = sa * db
                    rhs = sb * da
                    if lhs > rhs:
                        margin += 1
                    elif lhs < rhs:
                        margin -= 1
                if margin <= 0:
                    ok = False
                    break
            if ok:
                return True
        return False

    checks = []
    for n in (2, 3, 4, 5):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        parts = parts_cache.setdefault(n, bell_partitions(n))
        cnt = {"FF": 0, "TF": 0, "FT": 0, "TT": 0}
        for vals in itertools.product((0, 1), repeat=len(edges)):
            W = [[0] * n for _ in range(n)]
            for (i, j), v in zip(edges, vals):
                W[i][j] = W[j][i] = v
            kf = has_sp_fast(n, parts, W, "FHG")
            km = has_sp_fast(n, parts, W, "MFHG")
            key = ("T" if kf else "F") + ("T" if km else "F")
            cnt[key] += 1
        checks.append((f"sym01_n{n}", cnt))

    for n in (2, 3):
        edges = [(i, j) for i in range(n) for j in range(n) if i != j]
        parts = parts_cache.setdefault(n, bell_partitions(n))
        cnt = {"FF": 0, "TF": 0, "FT": 0, "TT": 0}
        for vals in itertools.product((0, 1), repeat=len(edges)):
            W = [[0] * n for _ in range(n)]
            for (i, j), v in zip(edges, vals):
                W[i][j] = v
            kf = has_sp_fast(n, parts, W, "FHG")
            km = has_sp_fast(n, parts, W, "MFHG")
            key = ("T" if kf else "F") + ("T" if km else "F")
            cnt[key] += 1
        checks.append((f"dir01_n{n}", cnt))

    for name, got in checks:
        exp = expected_censuses[name]
        if got != exp:
            fail(f"Census mismatch for {name}: got {got} != {exp}")
    return len(checks)


def run_tamper_tests(witnesses, parts_cache):
    """Verify that tampering any separating witness triggers rejection."""
    mutations = [
        ("tamper_P3_break_edge_02", 0, lambda w: _set_sym(w, 0, 2, 0)),
        ("tamper_P3_close_K3_01", 0, lambda w: _set_sym(w, 0, 1, 1)),
        ("tamper_Paw_add_edge_01", 1, lambda w: _set_sym(w, 0, 1, 1)),
        ("tamper_dir3FT_drop_12", 4, lambda w: _set_dir(w, 1, 2, 0)),
    ]
    rejected = 0
    for tag, idx, mut in mutations:
        rec = dict(witnesses[idx])
        rec["id"] = tag
        w = [row[:] for row in witnesses[idx]["W"]]
        mut(w)
        rec["W"] = w
        try:
            verify_witness_record(rec, parts_cache)
        except RuntimeError:
            rejected += 1
        else:
            fail(f"Tamper check {tag} unexpectedly passed verification!")
    return rejected


def _set_sym(w, i, j, val):
    w[i][j] = w[j][i] = val


def _set_dir(w, i, j, val):
    w[i][j] = val


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    repo_data_path = os.path.join(os.path.dirname(here), "witnesses", "witnesses_and_stats.json")
    data_path = repo_data_path if os.path.exists(repo_data_path) else os.path.join(here, "witnesses_and_stats.json")
    with open(data_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    parts_cache = {}
    for rec in data["witnesses"]:
        verify_witness_record(rec, parts_cache)

    verify_pairwise_ceiling_theorem_checks()
    n_censuses = verify_exhaustive_small_censuses(parts_cache, data["exhaustive_censuses"])
    n_tamper = run_tamper_tests(data["witnesses"], parts_cache)

    # BOUNDARY_CHECK: Check K_4, K_5, K_6 fail MFHG SP explicitly on grand coalition
    for k in (4, 5, 6):
        Wk = [[0 if i == j else 1 for j in range(k)] for i in range(k)]
        parts_k = parts_cache.setdefault(k, bell_partitions(k))
        sp_m, mm_m, _ = find_strongly_popular_exact(Wk, "MFHG", parts_k)
        if sp_m is not None or mm_m != 0:
            fail(f"BOUNDARY_CHECK K_{k} should have MFHG sp=None, mm=0; got sp={sp_m}, mm={mm_m}")

    print(
        f"PASS: verify_mfhg_separation (-O immune): "
        f"{len(data['witnesses'])} exact witnesses, "
        f"{n_censuses} exhaustive censuses, "
        f"{n_tamper}/4 tamper rejections, "
        f"POSITIVE_CHECK+BOUNDARY_CHECK Gilboa Sec 6 & K_4..K_6 PASS."
    )


if __name__ == "__main__":
    main()
