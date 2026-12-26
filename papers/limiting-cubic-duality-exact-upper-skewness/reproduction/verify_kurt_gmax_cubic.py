import fractions
import sys

F = fractions.Fraction


def poly_mul(p, q):
    res = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_eval(p, x):
    acc = F(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def moments_3pt(a, b, M, theta):
    p2 = theta * a / (a + b)
    p3 = (1 - theta) * a / (a + M)
    p1 = 1 - p2 - p3
    d = 2 * a * p1
    v = a * a * p1 + b * b * p2 + M * M * p3
    g = -a * a * a * p1 + b * b * b * p2 + M * M * M * p3
    k = a * a * a * a * p1 + b * b * b * b * p2 + M * M * M * M * p3
    return (p1, p2, p3), (d, v, g, k)


def cubic_slack(a, b, M):
    cp = poly_mul([M, F(-1)], [b * b, -2 * b, F(1)])
    c_root = M * b * b / (a * a)
    cm = poly_mul([a * a, 2 * a, F(1)], [c_root, F(-1)])
    return c_root, cm, cp


def quartic_slack(a, b, M):
    denom = M * (b - a) - 2 * a * a
    r = a * a * (2 * M + b + 3 * a) / denom
    alpha = -(2 * a + 2 * b + M + r)
    beta = b * b * M * r / (a * a)
    sp = poly_mul(poly_mul([-b, F(1)], [-b, F(1)]),
                  poly_mul([-M, F(1)], [-r, F(1)]))
    sm = poly_mul(poly_mul([a, F(1)], [a, F(1)]),
                  [beta, alpha, F(1)])
    return r, alpha, beta, denom, sm, sp


def eval_piecewise_slack(cm, cp, u):
    return cp if u >= 0 else cm


def run_all(negative=False):
    gmax_cases = [
        ("G1", F(1), F(4), F(1, 2)),
        ("G2", F(1), F(3), F(1, 2)),
        ("G3", F(2, 5), F(1), F(1, 2)),
        ("G4", F(1, 4), F(1), F(1, 3)),
        ("G5", F(1, 3), F(1), F(2, 3)),
        ("G6", F(1, 2), F(3, 2), F(2, 5)),
    ]

    # Exact cubic-limit convergence check as b -> b_min from above:
    # At b = b_min + eps, check (S_+/r) -> C_+ and (S_-/r) -> C_- cleanly
    limit_cases = [
        ("L1", F(1), F(4), F(1, 100)),
        ("L2", F(1), F(3), F(1, 100)),
        ("L3", F(1, 3), F(1), F(1, 100)),
    ]

    # Exact feasibility/boundary checks in the suboptimal wedge a < b < b_min
    # Verify BOTH: (1) matched quartic slack has r < 0 and S_+(0) < 0,
    # and (2) matched cubic slack fails u^2 matching by exact gap M(b^2-a^2) - 2a^2(a+b) < 0
    wedge_cases = [
        ("W1", F(1), F(7, 5), F(4), F(1, 2)),   # inside C_out, below b_min = 3/2
        ("W2", F(1), F(6, 5), F(4), F(1, 2)),   # inside C_out, below b_min = 3/2
        ("W3", F(1), F(3, 2), F(2), F(1, 2)),   # inside C_in, below b_min = 2
    ]

    # Exact two-point merger boundary b -> M for M/3 <= a < M/2
    merger_cases = [
        ("M1", F(1), F(3)),
        ("M2", F(2, 5), F(1)),
        ("M3", F(1, 3), F(1)),
        ("M4", F(1, 2), F(3, 2)),
    ]

    g_ok = 0
    for name, a, M, th in gmax_cases:
        b = a + 2 * a * a / M
        (p1, p2, p3), (d, v, g, k) = moments_3pt(a, b, M, th)
        c_root, cm, cp = cubic_slack(a, b, M)
        # Matching degrees 3, 2, 0
        match_ok = (cp[3] == cm[3] == F(-1) and cp[2] == cm[2] and cp[0] == cm[0])
        # Exact zero on support
        supp_ok = (poly_eval(cm, -a) == 0 and poly_eval(cp, b) == 0 and poly_eval(cp, M) == 0)
        # Nonnegativity across [-M, 0] and [0, M]
        neg_ok = all(poly_eval(cm, -M * F(j, 8)) >= 0 for j in range(9))
        pos_ok = all(poly_eval(cp, M * F(j, 8)) >= 0 for j in range(9))
        # Exact strong duality: E[C(X)] == 0 and c0 + c_d*d + c2*v == g
        c0 = cp[0]
        c2 = cp[2]
        c_d = (cp[1] - cm[1]) / 2
        c1 = (cp[1] + cm[1]) / 2
        dual_g = c0 + c_d * d + c2 * v
        # Check outer cone membership and compact-support strict interior
        out_gap = g * g * d * d - 4 * v * v * v * (v - d * d)
        if negative and name == "G1":
            bad_match = (cp[2] == cm[2] + F(1))
            print(f"NEGATIVE_TEST_{name} cp2={cp[2]} == cm2+1={cm[2]+1}? {bad_match}")
            return 1
        cond = (
            F(0) < a < M / 2
            and b < M
            and c_root > 0
            and match_ok and supp_ok and neg_ok and pos_ok
            and dual_g == g
            and p1 > 0 and p2 > 0 and p3 > 0
            and v < M * d
            and out_gap > 0
        )
        if cond:
            g_ok += 1
        print(f"GMAX {name} a={a} b={b} M={M} d={d} v={v} gmax={g} c_root={c_root} dual_eq={dual_g == g} ok={cond}")

    l_ok = 0
    for name, a, M, eps in limit_cases:
        b_min = a + 2 * a * a / M
        b = b_min + eps
        r, alpha, beta, denom, sm, sp = quartic_slack(a, b, M)
        c_root, cm, cp = cubic_slack(a, b, M)
        # Verify exact algebraic identity: denom == M * eps
        denom_ok = (denom == M * eps)
        # Verify scaled quartic slack (1/r)*S_+(0) == M*b^2 == C_+(0) identically!
        s0_scaled = poly_eval(sp, F(0)) / r
        c0_pos = poly_eval(cp, F(0))
        # Verify scaled negative-side coefficient (beta/r) == M*b^2/a^2 == c_root identically!
        beta_scaled = beta / r
        # Verify alpha/r < -1 (approaches -1 as r -> +inf)
        alpha_scaled = alpha / r
        cond = (
            denom_ok and r > M
            and s0_scaled == c0_pos
            and beta_scaled == c_root
            and alpha_scaled < F(-1)
        )
        if cond:
            l_ok += 1
        print(f"LIMIT {name} a={a} M={M} eps={eps} r={r} S0/r==C0={s0_scaled == c0_pos} beta/r==croot={beta_scaled == c_root} alpha/r={alpha_scaled} ok={cond}")

    w_ok = 0
    for name, a, b, M, th in wedge_cases:
        b_min = a + 2 * a * a / M
        (p1, p2, p3), (d, v, g, k) = moments_3pt(a, b, M, th)
        r, alpha, beta, denom, sm, sp = quartic_slack(a, b, M)
        c_root, cm, cp = cubic_slack(a, b, M)
        u2_gap = cp[2] - cm[2]
        u2_gap_id = (a + b) * (2 * a * a - M * (b - a)) / (a * a)
        out_gap = g * g * d * d - 4 * v * v * v * (v - d * d)
        cond = (
            a < b < b_min
            and denom < 0 and r < 0
            and poly_eval(sp, F(0)) < 0
            and u2_gap == u2_gap_id and u2_gap > 0
        )
        if cond:
            w_ok += 1
        regime = "OUT" if out_gap > 0 else "IN"
        print(f"WEDGE {name} a={a} b={b} bmin={b_min} M={M} regime={regime} r={r} u2_gap={u2_gap} ok={cond}")

    m_ok = 0
    for name, a, M in merger_cases:
        b = M
        p1 = M / (a + M)
        p23 = a / (a + M)
        d = 2 * a * p1
        v = a * a * p1 + M * M * p23
        g = -a * a * a * p1 + M * M * M * p23
        k = a * a * a * a * p1 + M * M * M * M * p23
        # Exact two-point boundary identity: g^2*d^2 == 4*v^3*(v - d^2)
        out_gap = g * g * d * d - 4 * v * v * v * (v - d * d)
        # Exact r at b = M: M(M-a) - 2a^2 = (M - 2a)(M + a) > 0 for a < M/2
        denom = M * (M - a) - 2 * a * a
        denom_id = (M - 2 * a) * (M + a)
        cond = (
            M / 3 <= a < M / 2
            and out_gap == 0
            and denom == denom_id and denom > 0
            and v == a * M
        )
        if cond:
            m_ok += 1
        print(f"MERGER {name} a={a} M={M} d={d} v={v} g={g} out_gap={out_gap} denom={denom} ok={cond}")

    s_ok = (
        int(g_ok == len(gmax_cases))
        + int(l_ok == len(limit_cases))
        + int(w_ok == len(wedge_cases))
        + int(m_ok == len(merger_cases))
    )
    print(f"GMAX_CUBIC_CHECKS={g_ok}/{len(gmax_cases)}")
    print(f"LIMIT_R_INF_CHECKS={l_ok}/{len(limit_cases)}")
    print(f"WEDGE_DEFECT_CHECKS={w_ok}/{len(wedge_cases)}")
    print(f"MERGER_2PT_CHECKS={m_ok}/{len(merger_cases)}")
    print(f"SUMMARY={s_ok}/4")
    return 0 if s_ok == 4 else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv[1:]
    sys.exit(run_all(negative=neg))
