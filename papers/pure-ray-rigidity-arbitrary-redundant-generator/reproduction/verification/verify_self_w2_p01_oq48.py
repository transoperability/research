"""Pure-integer dual-mode verifier for Pure-Ray Rigidity and Exact Clipping.

Uses only sys from the Python standard library.
Strict 5-ZERO hygiene: zero floats, zero division operators, zero modulo,
zero assert statements, dual-mode invariant (-I -B vs -I -B -O).
"""

import sys


def mod_sub(val, m):
    """Return val mod m using repeated subtraction (val >= 0, m > 0)."""
    r = val
    while r >= m:
        r = r - m
    return r


def exact_quot(num, den):
    """Return q if num == q * den exactly, else None (num >= 0, den > 0)."""
    q = 0
    rem = num
    while rem >= den:
        rem = rem - den
        q = q + 1
    if rem == 0:
        return q
    return None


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


def check_pure_ray_rigidity(apery_set, gens, lbs):
    """Verify L_j is largest k with k*g_j in Ap and R(k*g_j) = {k*e_j}."""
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


def compute_q_ratios(gens, adds):
    """Compute q_j(H) = min{ell >= 1 : ell * g_j in H}, None for infinity."""
    ratios = []
    for g in gens:
        qmin = None
        for h in adds:
            q = exact_quot(h, g)
            if q is not None and q >= 1:
                if qmin is None or q < qmin:
                    qmin = q
        ratios.append(qmin)
    return tuple(ratios)


def compute_min_envelope(apery, gens):
    """Exact optimal coordinate-envelope weight via integer branch-and-bound."""
    m = len(gens)
    rep_lists = []
    for w in apery:
        if w == 0:
            continue
        rep_lists.append(all_reps(w, gens))
    # Sort most constrained first (fewest representations)
    rep_lists.sort(key=len)
    # Initial upper bound from coordinatewise max of first representation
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
        # Check if already covered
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


def dot(a, b):
    s = 0
    for i in range(len(a)):
        s = s + a[i] * b[i]
    return s


def run_suite(name, x, base_gens, adds, expected_dgap):
    """Run full pure-ray rigidity, clipping, and envelope verification."""
    ap0 = compute_apery(x, base_gens)
    ap0_set = set(ap0)
    all_gens = base_gens + adds
    ap1 = compute_apery(x, all_gens)
    if ap0 != ap1:
        return (False, name, "apery_mismatch")

    lb0 = compute_lb(ap0, base_gens)
    if not check_pure_ray_rigidity(ap0_set, base_gens, lb0):
        return (False, name, "rigidity_failed")

    lb1_full = compute_lb(ap1, all_gens)
    lb1_base = lb1_full[:len(base_gens)]
    lb1_adds = lb1_full[len(base_gens):]

    q_ratios = compute_q_ratios(base_gens, adds)
    pred_base = []
    pred_dgap = 0
    for j in range(len(base_gens)):
        q = q_ratios[j]
        if q is None:
            pj = lb0[j]
        else:
            cand = q - 1
            if cand < lb0[j]:
                pj = cand
            else:
                pj = lb0[j]
        pred_base.append(pj)
        if lb0[j] > pj:
            pred_dgap = pred_dgap + base_gens[j] * (lb0[j] - pj)
    pred_base = tuple(pred_base)

    if lb1_base != pred_base:
        return (False, name, "clipping_mismatch")
    for v in lb1_adds:
        if v != 0:
            return (False, name, "added_lb_nonzero")

    env0 = compute_min_envelope(ap0, base_gens)
    env1 = compute_min_envelope(ap1, all_gens)
    if env0 != env1:
        return (False, name, "envelope_mismatch")

    gap0 = env0 - dot(lb0, base_gens)
    gap1 = env1 - dot(lb1_full, all_gens)
    dgap = gap1 - gap0
    if dgap != pred_dgap or dgap != expected_dgap:
        return (False, name, "dgap_mismatch")

    msg = (
        "x=" + str(x)
        + " G0=" + str(base_gens)
        + " H=" + str(adds)
        + " L0=" + str(lb0)
        + " L1=" + str(lb1_base)
        + " q=" + str(q_ratios)
        + " env=" + str(env0)
        + " gap=" + str(gap0) + "->" + str(gap1)
        + " dgap=" + str(dgap)
    )
    return (True, name, msg)


def main():
    neg_mode = "--negative" in sys.argv
    suites = [
        ("S1_OQ46_multi_block", 7, (2, 3), (4, 6), 2),
        ("S2_OQ47_nonuniform", 19, (3, 5), (6, 9, 20), 9),
        ("S3_mixed_immunity", 17, (2, 5), (7, 9, 12), 1 if neg_mode else 0),
        ("S4_pivot_immunity", 17, (2, 5), (19, 22), 0),
        ("S5_hybrid_pure_mixed", 17, (2, 5), (6, 7, 10, 19), 4),
        ("S6_duplicate_copy", 7, (2, 3), (2,), 4),
        ("S7_triple_large_mult", 11, (4, 5, 7), (8, 12, 15, 25), 4),
        ("S8_sharpness_witness", 7, (2, 9), (6, 10), 8),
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
