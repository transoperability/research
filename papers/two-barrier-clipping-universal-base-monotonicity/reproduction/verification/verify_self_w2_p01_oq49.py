"""Pure-integer dual-mode verifier for Non-Redundant Extension Clipping.

Uses only sys from the Python standard library.
Zero floats, zero division operators, zero modulo operators, zero assert
statements; byte-identical output under -I -B and -I -B -O.
Checks every Table 1 quantity against expected values across nine suites.
"""

import sys


def mod_sub(val, m):
    """Return val mod m using repeated subtraction (val >= 0, m > 0)."""
    r = val
    while r >= m:
        r = r - m
    return r


def compute_apery(x, gens):
    """Compute Ap(S; x) via exact residue shortest-path relaxation."""
    INF = 1000000000
    best = [INF] * x
    best[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(x):
            base = best[r]
            if base == INF:
                continue
            for g in gens:
                cand = base + g
                nr = mod_sub(cand, x)
                if cand < best[nr]:
                    best[nr] = cand
                    changed = True
    return best


def all_reps(target, gens, idx=0, cur=None, out=None):
    """Enumerate all non-negative integer representations of target in gens."""
    if cur is None:
        cur = [0] * len(gens)
    if out is None:
        out = []
    if idx == len(gens):
        if target == 0:
            out.append(tuple(cur))
        return out
    g = gens[idx]
    k = 0
    rem = target
    while rem >= 0:
        cur[idx] = k
        all_reps(rem, gens, idx + 1, cur, out)
        rem = rem - g
        k = k + 1
    cur[idx] = 0
    return out


def compute_lb(apery, gens):
    """Compute coordinatewise lower-bound vector lb_S(gens)."""
    m = len(gens)
    lbs = [0] * m
    for w in apery:
        if w == 0:
            continue
        reps = all_reps(w, gens)
        for j in range(m):
            mn = reps[0][j]
            for c in reps:
                if c[j] < mn:
                    mn = c[j]
            if mn > lbs[j]:
                lbs[j] = mn
    return tuple(lbs)


def dot(a, b):
    s = 0
    for i in range(len(a)):
        s = s + a[i] * b[i]
    return s


def compute_min_envelope(apery, gens):
    """Exact optimal coordinate-envelope weight via integer branch-and-bound."""
    m = len(gens)
    rep_lists = []
    for w in apery:
        if w == 0:
            continue
        rep_lists.append(all_reps(w, gens))
    rep_lists.sort(key=len)
    cur = [0] * m
    for reps in rep_lists:
        c0 = reps[0]
        for j in range(m):
            if c0[j] > cur[j]:
                cur[j] = c0[j]
    best = [dot(cur, gens)]

    def dfs(pos, env, weight):
        if weight >= best[0]:
            return
        if pos == len(rep_lists):
            best[0] = weight
            return
        reps = rep_lists[pos]
        for c in reps:
            ok = True
            for j in range(m):
                if c[j] > env[j]:
                    ok = False
                    break
            if ok:
                dfs(pos + 1, env, weight)
                return
        for c in reps:
            new_env = list(env)
            new_w = weight
            for j in range(m):
                if c[j] > new_env[j]:
                    delta = c[j] - new_env[j]
                    new_env[j] = c[j]
                    new_w = new_w + delta * gens[j]
            if new_w < best[0]:
                dfs(pos + 1, new_env, new_w)

    dfs(0, [0] * m, 0)
    return best[0]


def verify_pure_ray_lb(apery_set, gens, lbs):
    """Verify pure-ray rigidity on every coordinate of gens."""
    m = len(gens)
    for j in range(m):
        g = gens[j]
        L = lbs[j]
        for k in range(L + 1):
            w = k * g
            if w not in apery_set:
                return False
            reps = all_reps(w, gens)
            pure = [0] * m
            pure[j] = k
            if len(reps) != 1 or reps[0] != tuple(pure):
                return False
        w_next = (L + 1) * g
        if w_next in apery_set:
            reps_next = all_reps(w_next, gens)
            pure_next = [0] * m
            pure_next[j] = L + 1
            if len(reps_next) == 1 and reps_next[0] == tuple(pure_next):
                return False
    return True


def compute_barriers(ap1_set, base_gens, h, lb0):
    """Compute Apery eviction K_j(h) and bifurcation U_j(h) barriers."""
    ext_gens = base_gens + (h,)
    m = len(base_gens)
    K_list = []
    U_list = []
    pred = []
    for j in range(m):
        g = base_gens[j]
        L = lb0[j]
        Kj = None
        Uj = None
        for k in range(1, L + 1):
            w = k * g
            if w not in ap1_set:
                if Kj is None:
                    Kj = k
            else:
                reps = all_reps(w, ext_gens)
                for c in reps:
                    if c[m] >= 1:
                        if Uj is None:
                            Uj = k
                        break
        K_list.append(Kj)
        U_list.append(Uj)
        val = L
        if Kj is not None and Kj - 1 < val:
            val = Kj - 1
        if Uj is not None and Uj - 1 < val:
            val = Uj - 1
        pred.append(val)
    return tuple(K_list), tuple(U_list), tuple(pred)


def run_suite(name, x, base_gens, h, expected):
    """Check every Table 1 quantity against expected tuple:
    (evicted, F0, F1, K_list, U_list, lb0, lb1_base, lb_h, env0, env1, gap0, gap1).
    """
    (
        exp_ev, exp_f0, exp_f1, exp_K, exp_U,
        exp_lb0, exp_lb1, exp_lbh, exp_env0, exp_env1, exp_gap0, exp_gap1
    ) = expected

    ap0 = compute_apery(x, base_gens)
    r_h = mod_sub(h, x)
    if h >= ap0[r_h]:
        return (False, name, "h_is_redundant")

    ext_gens = base_gens + (h,)
    ap1 = compute_apery(x, ext_gens)
    ap1_set = set(ap1)

    evicted = 0
    for r in range(x):
        if ap1[r] > ap0[r]:
            return (False, name, "apery_increased")
        if ap1[r] < ap0[r]:
            evicted = evicted + 1

    lb0 = compute_lb(ap0, base_gens)
    lb1_full = compute_lb(ap1, ext_gens)
    lb1_base = lb1_full[:len(base_gens)]
    lb_h = lb1_full[len(base_gens)]

    if not verify_pure_ray_lb(set(ap0), base_gens, lb0):
        return (False, name, "base_rigidity_failed")
    if not verify_pure_ray_lb(ap1_set, ext_gens, lb1_full):
        return (False, name, "ext_rigidity_failed")

    for j in range(len(base_gens)):
        if lb1_base[j] > lb0[j]:
            return (False, name, "base_lb_increased")
    if lb_h < 1:
        return (False, name, "lb_h_not_positive")

    K_list, U_list, pred_base = compute_barriers(ap1_set, base_gens, h, lb0)
    if lb1_base != pred_base:
        return (False, name, "two_barrier_mismatch")

    env0 = compute_min_envelope(ap0, base_gens)
    env1 = compute_min_envelope(ap1, ext_gens)
    gap0 = env0 - dot(lb0, base_gens)
    gap1 = env1 - dot(lb1_full, ext_gens)
    f0 = max(ap0) - x
    f1 = max(ap1) - x

    if evicted != exp_ev:
        return (False, name, "evicted_mismatch")
    if f0 != exp_f0 or f1 != exp_f1:
        return (False, name, "frobenius_mismatch")
    if K_list != exp_K:
        return (False, name, "K_barrier_mismatch")
    if U_list != exp_U:
        return (False, name, "U_barrier_mismatch")
    if lb0 != exp_lb0 or lb1_base != exp_lb1:
        return (False, name, "base_lb_mismatch")
    if lb_h != exp_lbh:
        return (False, name, "lb_h_mismatch")
    if env0 != exp_env0 or env1 != exp_env1:
        return (False, name, "envelope_mismatch")
    if gap0 != exp_gap0 or gap1 != exp_gap1:
        return (False, name, "gap_mismatch")

    msg = (
        "x=" + str(x)
        + " G0=" + str(base_gens)
        + " h=" + str(h)
        + " evict=" + str(evicted)
        + " F=" + str(f0) + "->" + str(f1)
        + " L0=" + str(lb0)
        + " K=" + str(K_list)
        + " U=" + str(U_list)
        + " L1=" + str(lb1_base)
        + " lbh=" + str(lb_h)
        + " env=" + str(env0) + "->" + str(env1)
        + " gap=" + str(gap0) + "->" + str(gap1)
    )
    return (True, name, msg)


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        mode = "normal"
    elif args == ["--negative"]:
        mode = "neg_lb"
    elif args == ["--negative-env"]:
        mode = "neg_env"
    else:
        sys.stderr.write("Usage: verify_self_w2_p01_oq49.py [--negative|--negative-env]\n")
        sys.exit(2)

    s5_lbh = 2 if mode == "neg_lb" else 1
    s9_env1 = 8 if mode == "neg_env" else 9

    suites = [
        ("S1_both_barriers", 11, (5, 7), 3, (5, 13, 4, (4, 2), (2, None), (4, 2), (1, 1), 3, 34, 21, 0, 0)),
        ("S2_pure_bifurcation", 17, (2, 5), 3, (1, 3, 1, (None, None), (3, 1), (4, 1), (2, 0), 1, 20, 18, 7, 11)),
        ("S3_pure_eviction", 9, (3, 7), 5, (3, 11, 4, (None, 2), (None, None), (2, 2), (2, 1), 1, 20, 18, 0, 0)),
        ("S4_zero_clip_immune", 19, (6, 9), 5, (11, 41, 13, (None, None), (None, None), (2, 1), (2, 1), 2, 60, 37, 39, 6)),
        ("S5_env_increase", 11, (3, 7), 8, (1, 8, 5, (None, None), (5, None), (5, 1), (4, 1), s5_lbh, 22, 27, 0, 0)),
        ("S6_triple_base", 17, (4, 7, 10), 5, (3, 13, 6, (None, None, None), (3, None, 1), (4, 1, 1), (2, 1, 0), 1, 37, 30, 4, 10)),
        ("S7_deep_ray_clip", 19, (3, 11), 4, (6, 16, 5, (9, None), (4, 1), (9, 1), (3, 0), 2, 38, 24, 0, 7)),
        ("S8_dual_drop", 13, (4, 6), 3, (5, 15, 5, (None, None), (None, 1), (2, 1), (2, 0), 1, 28, 21, 14, 10)),
        ("S9_small_env_increase", 5, (2, 4), 3, (1, 3, 1, (None, None), (None, None), (1, 0), (1, 0), 1, 8, s9_env1, 6, 4)),
    ]
    passed = 0
    failed = 0
    for s in suites:
        ok, name, info = run_suite(s[0], s[1], s[2], s[3], s[4])
        if ok:
            passed = passed + 1
            sys.stdout.write("PASS " + name + " | " + info + "\n")
        else:
            failed = failed + 1
            sys.stdout.write("FAIL " + name + " | " + info + "\n")
    sys.stdout.write(
        "SUMMARY passed=" + str(passed) + " failed=" + str(failed) + "\n"
    )
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
