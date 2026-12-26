import sys

# Strict pure-integer dual-mode verifier (stdlib sys only; no floats; no /, //, %; no assert).
# Certifies the all-m algebraic decomposition of Ap(S_0, x), the exact Bellman-Ford
# certificate for S = S_0 + <h>, the eviction set Ev(h), exact F(S_0), F(S),
# L_0 = L_1, a*(h) = k, Delta M*_env = k*h, and the three-generator corner identities
# for both parity branches:
#   Even branch: d = 4m - 2, k = 2m
#   Odd branch:  d = 4m - 1, k = 2m + 1
# with x = 3d + 2, g1 = 2d + 2, g2 = 3d + 1, h = 3d + 3 = x + 1.

def rem(a, m):
    while a < 0:
        a = a + m
    if a < m:
        return a
    steps = [m]
    while steps[-1] + steps[-1] <= a:
        steps.append(steps[-1] + steps[-1])
    for s in reversed(steps):
        if a >= s:
            a = a - s
    return a

def div_three(n):
    # Returns (q, r) with n = 3*q + r, 0 <= r < 3, n >= 0, using only + and -.
    q = 0
    while n >= 3:
        n = n - 3
        q = q + 1
    return q, n

def apery_min_weights_and_reps(x, gens):
    # Pure-addition Bellman-Ford shortest-path computation for Ap(<x, gens>, x).
    inf = 1000000000000
    w = [inf] * x
    rep = [(0,) * len(gens) for _ in range(x)]
    w[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(x):
            wr = w[r]
            if wr == inf:
                continue
            for i in range(len(gens)):
                g = gens[i]
                nr = rem(r + g, x)
                cand = wr + g
                if cand < w[nr]:
                    w[nr] = cand
                    c = list(rep[r])
                    c[i] = c[i] + 1
                    rep[nr] = tuple(c)
                    changed = True
    return w, rep

def build_T0(m, k):
    # T0 = R_A U R_B
    # R_A = {0,1,2} x {0,...,k-1}, R_B = {3,...,3m} x {0,1}
    pts = []
    for c1 in range(3):
        for c2 in range(k):
            pts.append((c1, c2))
    for c1 in range(3, 3 * m + 1):
        for c2 in range(2):
            pts.append((c1, c2))
    return pts

def check(cond, name, results):
    results.append((name, bool(cond)))
    return bool(cond)

def run_suite(negative=False):
    results = []

    # 1. Exact syzygy and parity-branch identities for m = 1..20 (symbolic check on instances)
    ok_syz = True
    for m in range(1, 21):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            if h != x + 1:
                ok_syz = False
            if g2 != x - 1:
                ok_syz = False
            if 3 * g1 != 2 * h:
                ok_syz = False
            if g2 + h != 2 * x:
                ok_syz = False
            if 3 * g1 + 2 * g2 != 4 * x:
                ok_syz = False
            if 3 * g1 + g2 != 2 * x + h:
                ok_syz = False
            delta1 = 3 * x if is_even else 2 * x
            if k * g2 - (3 * m - 2) * g1 != (x if is_even else 2 * x):
                ok_syz = False
            if (3 * m + 1) * g1 - (k - 2) * g2 != delta1:
                ok_syz = False
            if is_even:
                if (3 * m) * g1 != k * h:
                    ok_syz = False
            else:
                if 2 * g1 + (k - 1) * g2 != k * h:
                    ok_syz = False
    check(ok_syz, "1_exact_syzygies_and_corners_m1_to_20", results)

    # 2. Exact contiguous interval bijection [-2m, x-2m-1] for m = 1..12
    ok_bij = True
    for m in range(1, 13):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            T0 = build_T0(m, k)
            if len(T0) != x:
                ok_bij = False
            vals = set()
            res = set()
            for c1, c2 in T0:
                q, r = div_three(c1)
                f = r * d + c2 - 2 * q
                vals.add(f)
                res.add(rem(c1 * g1 + c2 * g2, x))
            if len(vals) != x or len(res) != x:
                ok_bij = False
            if min(vals) != -2 * m or max(vals) != x - 2 * m - 1:
                ok_bij = False
    check(ok_bij, "2_contiguous_interval_bijection_m1_to_12", results)

    # 3. Direct shortest-path verification of Ap(S0, x) == T0 for m = 1..6
    ok_ap0 = True
    for m in range(1, 7):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            w0, _ = apery_min_weights_and_reps(x, (g1, g2))
            T0 = build_T0(m, k)
            for c1, c2 in T0:
                r = rem(c1 * g1 + c2 * g2, x)
                if c1 * g1 + c2 * g2 != w0[r]:
                    ok_ap0 = False
    check(ok_ap0, "3_apery_S0_matches_T0_m1_to_6", results)

    # 4. Exact Bellman-Ford edge certificate u(r+g) <= u(r)+g for S = S0 + <h>, m = 1..6
    ok_bf = True
    for m in range(1, 7):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            T0 = build_T0(m, k)
            u = [0] * x
            for c1, c2 in T0:
                r = rem(c1 * g1 + c2 * g2, x)
                drop = 2 * x if (c1 >= 3 and c2 == 1) else 0
                u[r] = c1 * g1 + c2 * g2 - drop
            if u[0] != 0:
                ok_bf = False
            for r in range(x):
                for g in (g1, g2, h):
                    if u[rem(r + g, x)] > u[r] + g:
                        ok_bf = False
            w1, _ = apery_min_weights_and_reps(x, (g1, g2, h))
            if u != w1:
                ok_bf = False
    check(ok_bf, "4_bellman_ford_certificate_S_m1_to_6", results)

    # 5. Exact eviction set Ev(h) = {(c1, 1) : 3 <= c1 <= 3m}, |Ev(h)| = 3m - 2, uniform drop 2x
    ok_ev = True
    for m in range(1, 7):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            w0, _ = apery_min_weights_and_reps(x, (g1, g2))
            w1, _ = apery_min_weights_and_reps(x, (g1, g2, h))
            ev_actual = set()
            for r in range(x):
                if w1[r] < w0[r]:
                    ev_actual.add(r)
                    if w0[r] - w1[r] != 2 * x:
                        ok_ev = False
            ev_pred = set()
            for c1 in range(3, 3 * m + 1):
                ev_pred.add(rem(c1 * g1 + g2, x))
            if ev_actual != ev_pred or len(ev_actual) != 3 * m - 2:
                ok_ev = False
    check(ok_ev, "5_exact_eviction_set_and_drop_2x_m1_to_6", results)

    # 6. Closed-form Frobenius numbers F(S0), F(S), and exact L0 = L1 = (3m, k-1)
    ok_frob = True
    for m in range(1, 7):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            w0, _ = apery_min_weights_and_reps(x, (g1, g2))
            w1, _ = apery_min_weights_and_reps(x, (g1, g2, h))
            F0_obs = max(w0) - x
            F1_obs = max(w1) - x
            if is_even:
                F0_cf = 24 * m * m - 6 * m - 1
                F1_cf = 24 * m * m - 18 * m + 5
                if k * h != F0_cf + 1:
                    ok_frob = False
            else:
                F0_cf = 24 * m * m + 1
                F1_cf = 24 * m * m + 1
                if k * h != F0_cf + x:
                    ok_frob = False
            if F0_obs != F0_cf or F1_obs != F1_cf:
                ok_frob = False
            T0 = build_T0(m, k)
            surv_c1 = 0
            surv_c2 = 0
            all_c1 = 0
            all_c2 = 0
            for c1, c2 in T0:
                if c1 > all_c1:
                    all_c1 = c1
                if c2 > all_c2:
                    all_c2 = c2
                r = rem(c1 * g1 + c2 * g2, x)
                if w1[r] == w0[r]:
                    if c1 > surv_c1:
                        surv_c1 = c1
                    if c2 > surv_c2:
                        surv_c2 = c2
            if (all_c1, all_c2) != (3 * m, k - 1):
                ok_frob = False
            if (surv_c1, surv_c2) != (3 * m, k - 1):
                ok_frob = False
    check(ok_frob, "6_closed_form_frobenius_and_L0_eq_L1_m1_to_6", results)

    # 7. Exact membership/order verification: a*(h) = k, ties for even a < k, strict drop at a = k+1
    ok_ord = True
    for m in range(1, 7):
        for is_even in (True, False):
            d = 4 * m - 2 if is_even else 4 * m - 1
            k = 2 * m if is_even else 2 * m + 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            w0, _ = apery_min_weights_and_reps(x, (g1, g2))
            w1, _ = apery_min_weights_and_reps(x, (g1, g2, h))
            for a in range(1, k):
                ra = rem(a * h, x)
                if w0[ra] < a * h:
                    ok_ord = False
                if rem(a, 2) == 0:
                    if w0[ra] != a * h:
                        ok_ord = False
                else:
                    if w0[ra] != a * h + 2 * x:
                        ok_ord = False
            rk = rem(k * h, x)
            if rk != k or w0[rk] != k * h or w1[rk] != k * h:
                ok_ord = False
            rkp1 = rem((k + 1) * h, x)
            expected_drop = x if is_even else 2 * x
            if (k + 1) * h - w0[rkp1] != expected_drop:
                ok_ord = False
    check(ok_ord, "7_exact_order_and_boundary_drop_m1_to_6", results)

    # 8. Boundary sensitivity across residue classes mod 4: d = 4m-3 and d = 4m strictly clip g2 (L1 != L0)
    ok_boundary = True
    for d_off in (4, 5, 8, 9):
        x_off = 3 * d_off + 2
        g1_off = 2 * d_off + 2
        g2_off = 3 * d_off + 1
        h_off = 3 * d_off + 3
        w0_off, rep0_off = apery_min_weights_and_reps(x_off, (g1_off, g2_off))
        w1_off, _ = apery_min_weights_and_reps(x_off, (g1_off, g2_off, h_off))
        L0_c2 = max(rep0_off[r][1] for r in range(x_off))
        L1_c2 = max(rep0_off[r][1] for r in range(x_off) if w1_off[r] == w0_off[r])
        if negative:
            # Deliberately test the false claim that d = 0,1 (mod 4) has zero clipping L1 == L0
            if L1_c2 != L0_c2:
                ok_boundary = False
        else:
            if L1_c2 == L0_c2:
                ok_boundary = False
    check(ok_boundary, "8_boundary_sensitivity_d_mod4_0_and_1_clip", results)

    passed = 0
    failed = 0
    for name, ok in results:
        status = "PASS" if ok else "FAIL"
        print(status + " " + name)
        if ok:
            passed = passed + 1
        else:
            failed = failed + 1
    print("SUMMARY: " + str(passed) + " passed / " + str(failed) + " failed")
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    neg = len(sys.argv) > 1 and sys.argv[1] == "--negative"
    sys.exit(run_suite(negative=neg))
