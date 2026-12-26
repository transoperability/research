"""Pure-integer dual-mode verifier for Sharp Envelope-Jump Bounds.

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


def run_suite(name, x, base_gens, h, expected_delta):
    """Verify universal jump chain Delta M*_env <= a* h <= max w_1(r) <= F_0."""
    ap0 = compute_apery(x, base_gens)
    if h >= ap0[mod_sub(h, x)]:
        return (False, name, "h_is_redundant")
    ext_gens = base_gens + (h,)
    ap1 = compute_apery(x, ext_gens)
    ev = []
    for r in range(x):
        if ap1[r] < ap0[r]:
            ev.append(r)
    if len(ev) == 0:
        return (False, name, "no_eviction")

    a_star = 0
    max_w1_ev = 0
    for r in ev:
        w1 = ap1[r]
        if w1 > max_w1_ev:
            max_w1_ev = w1
        reps = all_reps(w1, ext_gens)
        mn_a = reps[0][len(base_gens)]
        for c in reps:
            if c[len(base_gens)] < mn_a:
                mn_a = c[len(base_gens)]
        if mn_a < 1:
            return (False, name, "evicted_without_h")
        if mn_a > a_star:
            a_star = mn_a

    F0 = max(ap0) - x
    ah = a_star * h
    if ah > max_w1_ev or max_w1_ev > F0:
        return (False, name, "chain_bound_failed")

    e0 = compute_min_envelope(ap0, base_gens)
    e1 = compute_min_envelope(ap1, ext_gens)
    delta = e1 - e0
    if delta > ah:
        return (False, name, "envelope_bound_violated")
    if delta != expected_delta:
        return (False, name, "delta_mismatch")

    lb0 = compute_lb(ap0, base_gens)
    lb1 = compute_lb(ap1, ext_gens)
    g0 = e0 - dot(lb0, base_gens)
    g1 = e1 - dot(lb1, ext_gens)

    msg = (
        "x=" + str(x)
        + " G0=" + str(base_gens)
        + " h=" + str(h)
        + " ev=" + str(len(ev))
        + " a*=" + str(a_star)
        + " ah=" + str(ah)
        + " maxw1=" + str(max_w1_ev)
        + " F0=" + str(F0)
        + " env=" + str(e0) + "->" + str(e1)
        + " d=" + str(delta)
        + " L=" + str(lb0) + "->" + str(lb1)
        + " gap=" + str(g0) + "->" + str(g1)
    )
    return (True, name, msg)


def main():
    neg_mode = "--negative" in sys.argv
    suites = [
        ("S1_exact_F0_4_6", 9, (4, 6), 11, 11),
        ("S2_exact_F0_5_6", 9, (5, 6), 13, 13),
        ("S3_exact_F0_6_7", 9, (6, 7), 17, 17),
        ("S4_exact_a2_jump", 15, (9, 11), 17, 34),
        ("S5_exact_a1_ev2", 9, (4, 6), 5, 6 if neg_mode else 5),
        ("S6_strict_below_ah", 11, (3, 7), 8, 5),
        ("S7_negative_drop", 19, (6, 9), 5, -23),
        ("S8_exact_a1_5_6", 9, (5, 6), 8, 8),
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
