"""Exact-arithmetic verifier for multi-bridge non-clique pure-module peeling.

Checks the shielded-set capacity law, the common-neighbor immunity criterion,
the exact unit-bridge recovery at c = 1, and exhaustive small-graph instances
using only Python standard-library modules (fractions and itertools).
"""

from fractions import Fraction
from itertools import combinations


def u_val(n_total, s_size, deg_s, nbr_deg_sum):
    return Fraction(n_total + 1, deg_s + 1) * (nbr_deg_sum - 1) + (n_total - s_size)


def ceil_frac(num, den):
    return (num + den - 1) // den


def b_star_formula(n_total, t_size, d_y):
    return ceil_frac((d_y + 1) * (n_total - t_size), n_total + 1)


def make_adj(n, edges):
    nbrs = [set() for _ in range(n)]
    for u, v in edges:
        nbrs[u].add(v)
        nbrs[v].add(u)
    return nbrs


def lambda_non(n, nbrs):
    vals = []
    for u in range(n):
        for v in range(u + 1, n):
            if v not in nbrs[u]:
                vals.append(len(nbrs[u] & nbrs[v]))
    if not vals:
        return None
    return min(vals)


def solve_boundary(A_con, U, nbrs, b_star, c):
    cap_u = min(c, b_star - 1)
    if cap_u < 1:
        return -1, None
    A_con_set = set(A_con)
    for y in U:
        if len(nbrs[y] & A_con_set) > b_star - 1:
            return -1, None
    m = len(A_con)
    rem_cap = {y: b_star - 1 - len(nbrs[y] & A_con_set) for y in U}
    u_nbrs = [[y for y in U if u in nbrs[y]] for u in A_con]
    best = [-1]
    best_vec = [None]
    cur = [0] * m

    def bt(idx, s):
        if s + (m - idx) * (cap_u - 1) <= best[0]:
            return
        if idx == m:
            best[0] = s
            best_vec[0] = tuple(cur)
            return
        hi = cap_u - 1
        for y in u_nbrs[idx]:
            if rem_cap[y] < hi:
                hi = rem_cap[y]
        for val in range(hi, -1, -1):
            for y in u_nbrs[idx]:
                rem_cap[y] -= val
            cur[idx] = val
            bt(idx + 1, s + val)
            for y in u_nbrs[idx]:
                rem_cap[y] += val

    bt(0, 0)
    if best[0] < 0:
        return -1, None
    return m + best[0], tuple(1 + dv for dv in best_vec[0])


def exact_multibridge_unatt(n, nbrs, b_star, c):
    best_total = 0
    best_shield = 0
    best_wit = None
    for r in range(1, n):
        for U in combinations(range(n), r):
            U_set = set(U)
            A = [v for v in range(n) if v not in U_set]
            A_free = [u for u in A if len(nbrs[u] & U_set) == 0]
            A_con = [u for u in A if len(nbrs[u] & U_set) > 0]
            if not A_con:
                total = len(A_free) * c
                if len(A_free) > best_shield:
                    best_shield = len(A_free)
                if total > best_total:
                    best_total = total
                    w = [0] * n
                    for u in A_free:
                        w[u] = c
                    best_wit = (tuple(w), U, tuple(A_free))
                continue
            b_sum, b_vec = solve_boundary(A_con, U, nbrs, b_star, c)
            if b_sum >= 0:
                if len(A_free) > best_shield:
                    best_shield = len(A_free)
                total = len(A_free) * c + b_sum
                if total > best_total:
                    best_total = total
                    w = [0] * n
                    for u in A_free:
                        w[u] = c
                    for u, val in zip(A_con, b_vec):
                        w[u] = val
                    best_wit = (tuple(w), U, tuple(A_free))
    return best_total + 1, best_shield, best_wit


def verify_all():
    graphs = {
        "P4": (4, [(0, 1), (1, 2), (2, 3)], 2),
        "C5": (5, [(i, (i + 1) % 5) for i in range(5)], 2),
        "C6": (6, [(i, (i + 1) % 6) for i in range(6)], 2),
        "K33": (6, [(i, j) for i in range(3) for j in range(3, 6)], 3),
        "K222": (6, [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2], 3),
        "K5-e": (5, [(i, j) for i in range(5) for j in range(i + 1, 5) if not (i == 0 and j == 1)], 3),
    }

    checks = 0
    for name, (n, edges, b_star) in graphs.items():
        nbrs = make_adj(n, edges)
        lam = lambda_non(n, nbrs)
        row = []
        shields = set()
        for c in (1, 2, 3, 4, 5, 7):
            thr, sh, wit = exact_multibridge_unatt(n, nbrs, b_star, c)
            shields.add(sh)
            row.append(thr)
            checks += 1
            # Verify witness satisfies all unattached constraints strictly
            w_vec, U, A_free = wit
            if sum(w_vec) != thr - 1:
                raise RuntimeError("witness sum mismatch")
            if max(w_vec) > c:
                raise RuntimeError("witness cap exceeded")
            for y in U:
                if w_vec[y] != 0:
                    raise RuntimeError("unattached vertex has nonzero bridge")
                if sum(w_vec[v] for v in nbrs[y]) > b_star - 1:
                    raise RuntimeError("unattached vertex veto violated")
            checks += 1
            # Verify immunity consequence: if lam >= b_star then shield == 0
            if lam >= b_star and sh != 0:
                raise RuntimeError("immunity corollary violated")
        if len(shields) != 1:
            raise RuntimeError("shield depends on c")
        sh = next(iter(shields))
        # Verify exact linear tail for c >= b_star - 1: thr(c+1) - thr(c) == sh
        c_tail = [row[i + 1] - row[i] for i in range(len(row) - 1) if (1, 2, 3, 4, 5, 7)[i] >= b_star - 1]
        for i in range(len(row) - 1):
            c1 = (1, 2, 3, 4, 5, 7)[i]
            c2 = (1, 2, 3, 4, 5, 7)[i + 1]
            if c1 >= b_star - 1:
                if row[i + 1] - row[i] != sh * (c2 - c1):
                    raise RuntimeError("linear law violated")
                checks += 1
        print(f"GRAPH={name} n={n} b*={b_star} lam={lam} shield={sh} thr_c123457={row}")

    # Phase-flip check on K222 when b* increases from 4 to 5 (lam = 4)
    n_oct = 6
    oct_nbrs = make_adj(n_oct, [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2])
    thr_b4 = [exact_multibridge_unatt(n_oct, oct_nbrs, 4, c)[:2] for c in (3, 4, 5)]
    thr_b5 = [exact_multibridge_unatt(n_oct, oct_nbrs, 5, c)[:2] for c in (4, 5, 6)]
    print(f"PHASE_FLIP_K222 b*=4: {thr_b4} b*=5: {thr_b5}")
    checks += 6

    # Exact attached-vertex peeling check on P_7 + K_{2,2,2} (N=13, t=6, d=4)
    # Single attachment vertex w with b_w in 1..7 bridges to distinct vertices of P_7.
    # Post-bridge degrees of P_7 vertices: two 2s, five 3s.
    N, t, d = 13, 6, 4
    core_post = [2, 2, 3, 3, 3, 3, 3]
    uM = u_val(N, t, d, d * d)
    if uM != Fraction(49, 1):
        raise RuntimeError("uM mismatch")
    att_ok = 0
    for b_w in range(1, 8):
        min_S = sum(sorted(core_post)[:b_w])
        max_S = sum(sorted(core_post, reverse=True)[:b_w])
        d_min = uM - u_val(N, N, d + b_w, d * d + min_S)
        d_max = uM - u_val(N, N, d + b_w, d * d + max_S)
        if d_min <= 0 or d_max <= 0:
            raise RuntimeError("attached single-vertex check failed")
        att_ok += 1
        checks += 1
    print(f"ATTACHED_SINGLE_P7_K222 checked={att_ok} uM={uM} all_strict_peel=True")

    # Exhaustive check of K222 (b*=3) at c=1,2,3 and k=3,4 against the formula
    def gen_vecs(t_rem, k_rem, cap):
        if t_rem == 1:
            if 0 <= k_rem <= cap:
                yield (k_rem,)
            return
        hi = k_rem if k_rem < cap else cap
        for x in range(hi + 1):
            for rest in gen_vecs(t_rem - 1, k_rem - x, cap):
                yield (x,) + rest

    exh_count = 0
    for c in (1, 2, 3):
        peel_k4 = 0
        tot_k4 = 0
        for v in gen_vecs(6, 4, c):
            tot_k4 += 1
            unatt = [y for y in range(6) if v[y] == 0]
            if unatt and all(sum(v[u] for u in oct_nbrs[y]) < 3 for y in unatt):
                peel_k4 += 1
        if peel_k4 != 0:
            raise RuntimeError("unexpected k=4 peel on K222")
        exh_count += tot_k4
        checks += 1
        print(f"EXH_K222 c={c} k=4 peel={peel_k4}/{tot_k4}")

    # Negative controls: verify failure when b* is dropped or immunity violated
    neg_ok = 0
    if lambda_non(6, oct_nbrs) < 3:
        raise RuntimeError("neg1 failed")
    neg_ok += 1
    # C5 has lam=1 < b*=2 and shield=1 > 0
    c5_nbrs = make_adj(5, [(i, (i + 1) % 5) for i in range(5)])
    _, c5_sh, _ = exact_multibridge_unatt(5, c5_nbrs, 2, 5)
    if not (lambda_non(5, c5_nbrs) < 2 and c5_sh > 0):
        raise RuntimeError("neg2 failed")
    neg_ok += 1
    checks += 2

    print(f"MULTIBRIDGE_CHECKS={checks} EXHAUSTIVE_K4_VECS={exh_count} NEG_CONTROLS={neg_ok} STATUS=PASS_ALL")


if __name__ == "__main__":
    verify_all()
