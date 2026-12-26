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


def moments_3pt(a, b, x, theta):
    p2 = theta * a / (a + b)
    p3 = (1 - theta) * a / (a + x)
    p1 = 1 - p2 - p3
    d = 2 * a * p1
    v = a * a * p1 + b * b * p2 + x * x * p3
    g = -a * a * a * p1 + b * b * b * p2 + x * x * x * p3
    k = a * a * a * a * p1 + b * b * b * b * p2 + x * x * x * x * p3
    return (p1, p2, p3), (d, v, g, k)


def dual_slack(a, b, M):
    denom = M * (b - a) - 2 * a * a
    r = a * a * (2 * M + b + 3 * a) / denom
    alpha = -(2 * a + 2 * b + M + r)
    beta = b * b * M * r / (a * a)
    sp = poly_mul(poly_mul([-b, F(1)], [-b, F(1)]),
                  poly_mul([-M, F(1)], [-r, F(1)]))
    sm = poly_mul(poly_mul([a, F(1)], [a, F(1)]),
                  [beta, alpha, F(1)])
    return r, alpha, beta, denom, sm, sp


def run_all(negative=False):
    crossover_cases = [
        ("C1", F(1), F(2), F(1, 2)),
        ("C2", F(1), F(3, 2), F(1, 2)),
        ("C3", F(1), F(5, 2), F(1, 3)),
        ("C4", F(1, 4), F(1, 2), F(1, 2)),
        ("C5", F(1, 3), F(1, 2), F(2, 3)),
        ("C6", F(1), F(7, 4), F(3, 4)),
    ]

    pinned_cases = [
        ("P1", F(1), F(2), F(4), F(1, 2)),
        ("P2", F(1), F(2), F(3), F(1, 2)),
        ("P3", F(2, 5), F(4, 5), F(1), F(1, 2)),
        ("P4", F(1, 4), F(1, 2), F(1), F(1, 3)),
        ("P5", F(1, 3), F(2, 3), F(1), F(2, 3)),
        ("P6", F(1, 2), F(9, 10), F(3, 2), F(2, 5)),
    ]

    failure_cases = [
        ("F1", F(1), F(3, 2), F(2), F(1, 2)),
        ("F2", F(1), F(4, 3), F(2), F(1, 2)),
        ("F3", F(1, 2), F(3, 4), F(1), F(1, 3)),
    ]

    c_ok = 0
    for name, a, b, th in crossover_cases:
        M = a * (3 * a + b) / (b - a)
        (p1, p2, p3), (d, v, g, k) = moments_3pt(a, b, M, th)
        K_a = (3 * M - d) * a * a + (M * M - 2 * M * d - v) * a + M * (v - M * d)
        K_0 = M * (v - M * d)
        K_d = (3 * M - d) * d * d + (M * M - 2 * M * d - v) * d + M * (v - M * d)
        K_d_id = (M - d) * (v + d * d)
        K_M3 = (3 * M - d) * (M / 3) ** 2 + (M * M - 2 * M * d - v) * (M / 3) + M * (v - M * d)
        K_M3_id = F(2, 9) * M * (3 * v - 8 * M * d + 3 * M * M)
        g_cross = (v * v - 3 * d * v * a + 3 * v * a * a - d * a * a * a) / (d - a)
        r, alpha, beta, denom, sm, sp = dual_slack(a, b, M)
        r_diff_id = (M + a) * (a * (3 * a + b) - M * (b - a)) / denom
        out_gap = g * g * d * d - 4 * v * v * v * (v - d * d)
        cond = (
            K_a == 0
            and K_0 < 0
            and K_d == K_d_id and K_d > 0
            and K_M3 == K_M3_id and K_M3 > 0
            and F(0) < a < d and a < M / 3
            and g == g_cross
            and r == M
            and r - M == r_diff_id
            and out_gap > 0
            and p1 > 0 and p2 > 0 and p3 > 0
            and sm[4] == sp[4] and sm[3] == sp[3] and sm[2] == sp[2] and sm[0] == sp[0]
        )
        if cond:
            c_ok += 1
        print(f"CROSSOVER {name} M={M} d={d} v={v} g={g} K(a)={K_a} r={r} ok={cond}")

    p_ok = 0
    for name, a, b, M, th in pinned_cases:
        bmin = a + 2 * a * a / M
        bmax_unc = a * (M + 3 * a) / (M - a)
        bmax = bmax_unc if bmax_unc < M else M
        (p1, p2, p3), (d, v, g, k) = moments_3pt(a, b, M, th)
        r, alpha, beta, denom, sm, sp = dual_slack(a, b, M)
        r_diff_id = (M + a) * (a * (3 * a + b) - M * (b - a)) / denom
        # Check strong duality: E[g(X)] = k - E[S(X)]
        e_slack = p1 * poly_eval(sm, -a) + p2 * poly_eval(sp, b) + p3 * poly_eval(sp, M)
        # Check sample grid points on [-M, 0] and [0, M]
        neg_grid = [poly_eval(sm, -M * F(j, 8)) >= 0 for j in range(9)]
        pos_grid = [poly_eval(sp, M * F(j, 8)) >= 0 for j in range(9)]
        # Also verify negative-side quadratic vertex -alpha/2 > 0 and q_-(0) = beta > 0
        q_vertex = -alpha / 2
        if negative and name == "P1":
            # Deliberately test false claim r == M inside pinned domain
            r_check = (r == M)
            print(f"NEGATIVE_TEST_{name} r={r} == M={M}? {r_check}")
            return 1
        cond = (
            F(0) < a < M / 2
            and bmin < b < bmax
            and denom > 0
            and r > M
            and r - M == r_diff_id
            and alpha < 0 and beta > 0 and q_vertex > 0
            and sm[4] == sp[4] and sm[3] == sp[3] and sm[2] == sp[2] and sm[0] == sp[0]
            and e_slack == 0
            and all(neg_grid) and all(pos_grid)
            and p1 > 0 and p2 > 0 and p3 > 0
            and v < M * d
            and g * g * d * d > 4 * v * v * v * (v - d * d)
        )
        if cond:
            p_ok += 1
        print(f"PINNED {name} a={a} b={b} M={M} bmin={bmin} bmax={bmax} r={r} alpha={alpha} beta={beta} eS={e_slack} ok={cond}")

    f_ok = 0
    for name, a, b, M, th in failure_cases:
        bmin = a + 2 * a * a / M
        r, alpha, beta, denom, sm, sp = dual_slack(a, b, M)
        sp0 = poly_eval(sp, F(0))
        sp0_id = b * b * M * r
        cond = (
            a < b < bmin
            and denom < 0
            and r < 0
            and sp0 == sp0_id
            and sp0 < 0
        )
        if cond:
            f_ok += 1
        print(f"FAILURE {name} a={a} b={b} M={M} bmin={bmin} denom={denom} r={r} Sp(0)={sp0} ok={cond}")

    # Converse negative control: M=1, d=9/20, v=17/48 satisfies 3v+3M^2>8Md
    # and gives a_M=1/4, g_cross=47/144, P(a_M;g_cross)=0, yet lies outside C_out
    # and admits no positive-weight law {-a_M, b_M, M}.
    nc_M, nc_d, nc_v = F(1), F(9, 20), F(17, 48)
    nc_a = F(1, 4)
    nc_K = (3 * nc_M - nc_d) * nc_a * nc_a + (nc_M * nc_M - 2 * nc_M * nc_d - nc_v) * nc_a + nc_M * (nc_v - nc_M * nc_d)
    nc_g = (nc_v * nc_v - 3 * nc_d * nc_v * nc_a + 3 * nc_v * nc_a * nc_a - nc_d * nc_a ** 3) / (nc_d - nc_a)
    nc_P = nc_d * nc_a ** 3 - 3 * nc_v * nc_a ** 2 + 3 * nc_d * nc_v * nc_a - nc_v ** 2 + (nc_d - nc_a) * nc_g
    nc_lhs = nc_g * nc_g * nc_d * nc_d
    nc_rhs = 4 * nc_v ** 3 * (nc_v - nc_d * nc_d)
    nc_b = nc_a * (nc_M + 3 * nc_a) / (nc_M - nc_a)
    nc_p1 = nc_d / (2 * nc_a)
    nc_rem = 1 - nc_p1
    nc_ok = (
        nc_d * nc_d < nc_v < nc_M * nc_d
        and 3 * nc_v + 3 * nc_M * nc_M > 8 * nc_M * nc_d
        and nc_K == 0
        and F(0) < nc_a < nc_M / 3 < nc_d
        and nc_g == F(47, 144)
        and nc_P == 0
        and nc_lhs < nc_rhs
        and nc_b == F(7, 12)
        and nc_p1 == F(9, 10)
        and nc_d / 2 > nc_M * nc_rem
    )
    print(f"CONVERSE_NEGATIVE_CONTROL M={nc_M} d={nc_d} v={nc_v} a_M={nc_a} g_cross={nc_g} b_M={nc_b} lhs={nc_lhs} rhs={nc_rhs} p1={nc_p1} ok={nc_ok}")

    s_ok = (
        int(c_ok == len(crossover_cases))
        + int(p_ok == len(pinned_cases))
        + int(f_ok == len(failure_cases))
        + int(nc_ok)
    )
    print(f"CROSSOVER_SURFACE_CHECKS={c_ok}/{len(crossover_cases)}")
    print(f"PINNED_DUALITY_CHECKS={p_ok}/{len(pinned_cases)}")
    print(f"FAILURE_BELOW_BMIN_CHECKS={f_ok}/{len(failure_cases)}")
    print(f"CROSSOVER_CONVERSE_NEGATIVE_CONTROL={int(nc_ok)}/1")
    print(f"SUMMARY={s_ok}/4")
    return 0 if s_ok == 4 else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv[1:]
    sys.exit(run_all(negative=neg))
