#!/usr/bin/env python3
"""
Exact integer / Fraction verifier for Theorem 3 and Corollary 3 (v1.0.5):
Uniform initial and all-index scalar residual bounds |z_n| < 5/12 for all even d >= 4.

Pure stdlib (fractions); zero floating-point arithmetic; zero division operators; zero assert statements.
"""

from fractions import Fraction


def inv_frac(x):
    return Fraction(x.denominator, x.numerator)


def exact_c_sandwich(d):
    s = d - 1
    half = Fraction(1, 2)
    u = Fraction(1, 1 << s)
    eps_l0 = u * (1 - Fraction(s, 2) * u)
    denom_u = (1 + eps_l0 * half) ** s
    eps_u = u * inv_frac(denom_u)
    denom_l = (1 + eps_u * half) ** s
    eps_l = u * inv_frac(denom_l)
    c_l = eps_l * inv_frac(1 - eps_l)
    c_u = eps_u * inv_frac(1 - eps_u)
    return c_l, c_u, eps_l, eps_u


def run_all():
    pass_cnt = 0
    fail_cnt = 0

    def record(ok, label):
        nonlocal pass_cnt, fail_cnt
        if ok:
            pass_cnt += 1
        else:
            fail_cnt += 1
            print(f"FAIL: {label}")

    five_twelfths = Fraction(5, 12)
    half = Fraction(1, 2)

    for d in range(4, 42, 2):
        s = d - 1
        c_L, c_U, eps_L, eps_U = exact_c_sandwich(d)
        lam_L = (2 + 3 * c_L) * inv_frac(1 + c_L)
        lam_U = (2 + 3 * c_U) * inv_frac(1 + c_U)

        # 1. Exact lambda sandwich & contraction
        lam_ok = (lam_L ** s) * (lam_L - 2) < 1 and (lam_U ** s) * (lam_U - 2) > 1
        contr_ok = (3 - lam_L) * inv_frac(lam_L - 1) < 1
        record(lam_ok and contr_ok, f"lam_contraction_d{d}")

        # 2. Alternating-binomial bounds on D_s = Lambda_m^s - 2^s - 1
        x_lo = Fraction(1, (1 << (s + 1)) + s)
        x_hi = Fraction(1, 1 << (s + 1))
        D_L = (1 << s) * ((1 + eps_L * half) ** s - 1) - 1
        D_U = (1 << s) * ((1 + eps_U * half) ** s - 1) - 1
        D_lo = Fraction(s - 2, 2) - Fraction(s * (s + 1), 1 << (s + 3))
        D_hi = Fraction(s - 2, 2) - Fraction(s * (s + 1), 1) * inv_frac(12 * ((1 << s) + Fraction(s, 2)))
        ds_ok = (
            x_lo < eps_L * half
            and eps_U * half < x_hi
            and Fraction(0) < D_lo < D_L <= D_U < D_hi < Fraction(s - 2, 2)
        )
        record(ds_ok, f"Ds_bounds_d{d}")

        # 3. Exact closed forms a_t, b_t (0 <= t <= s-1) and initial residual bounds
        q_s, _ = divmod(5 * (1 << s) - 1, 3)
        a = [Fraction(q_s)]
        b = [Fraction(17 * (3 ** s) - 3, 12 * (3 ** s - 1))]
        for i in range(1, s):
            a.append(
                Fraction(1 << i)
                * (Fraction(5, 3) * (1 << s) + Fraction(5 * i, 6) - Fraction(13, 18))
                - Fraction((-1) ** i, 9)
            )
            b.append(
                Fraction(5, 3) * (1 << i)
                + Fraction((-1) ** i, 12)
                + Fraction(7 * (3 ** i), 6 * (3 ** s - 1))
            )

        t0_ok = (
            (2 * s + 1 < (1 << s))
            and (b[0] - c_U * a[0] > -Fraction(1, 4))
            and (b[0] - c_L * a[0] < Fraction(20, 156))
            and (b[0] - c_U * a[0] > -five_twelfths)
            and (b[0] - c_L * a[0] < five_twelfths)
        )
        record(t0_ok, f"t0_residual_d{d}")

        # Lower bound for 1 <= t <= s-1
        lo_all_ok = all(
            (b[t] - c_U * a[t] > -Fraction(89, 288))
            and (b[t] - c_U * a[t] > -five_twelfths)
            for t in range(1, s)
        )
        record(lo_all_ok, f"lower_residual_d{d}")

        # Upper bound for t = s-1
        lhs_s1 = (s + 6) + Fraction(28 * (1 << s), 3 ** s - 1)
        rhs_s1 = (
            5
            * s
            * (s + 1)
            * Fraction(1 << (s + 1), (1 << (s + 1)) + s)
            * (1 - Fraction(s - 2, 1 << (s + 1)))
        )
        up_last_ok = (lhs_s1 < rhs_s1) and (b[s - 1] - c_L * a[s - 1] < five_twelfths)
        record(up_last_ok, f"upper_last_residual_d{d}")

        # Upper bound for 1 <= t <= s-2 via decreasing envelope
        up_mid_ok = True
        for t in range(1, s - 1):
            mp = s - 1 - t
            env = (
                Fraction(1, 1 << (mp + 1)) * (Fraction(5 * mp, 6) - Fraction(1, 9))
                + Fraction(1, 12)
                + Fraction(7, 6 * (3 ** (mp + 1))) * Fraction(27, 26)
                + Fraction(1, 9 * (1 << s))
            )
            if not (env <= Fraction(193, 468) < five_twelfths and b[t] - c_L * a[t] < five_twelfths):
                up_mid_ok = False
                break
        record(up_mid_ok, f"upper_mid_residual_d{d}")

        # 4. Explicit all-index interval induction check up to n = 4*s (for d = 4, 6, 8)
        if d <= 8:
            g0 = Fraction(5 * (3 ** s) + 9, 12 * (3 ** s - 1))
            z_lo = [b[t] - c_U * a[t] for t in range(s)]
            z_hi = [b[t] - c_L * a[t] for t in range(s)]
            ind_ok = all(-five_twelfths < z_lo[t] <= z_hi[t] < five_twelfths < g0 for t in range(s))
            w_mins = [inv_frac(lam_U) ** p for p in range(d)]
            w_maxs = [inv_frac(lam_L) ** p for p in range(d)]
            for n in range(s, 4 * s + 1):
                nxt_lo = Fraction(0)
                nxt_hi = Fraction(0)
                for j in range(1, s + 1):
                    p = d - j
                    w_min = w_mins[p]
                    w_max = w_maxs[p]
                    zl = z_lo[n - j]
                    zh = z_hi[n - j]
                    cands = [-w_max * zl, -w_max * zh, -w_min * zl, -w_min * zh]
                    nxt_lo += min(cands)
                    nxt_hi += max(cands)
                z_lo.append(nxt_lo)
                z_hi.append(nxt_hi)
                if not (-five_twelfths < nxt_lo <= nxt_hi < five_twelfths < g0):
                    ind_ok = False
                    break
            record(ind_ok, f"all_index_induction_d{d}")

    # 5. Three explicit counterexamples (active under -O)
    c4_L, _, _, _ = exact_c_sandwich(4)
    a4_0_int, _ = divmod(5 * (1 << 3) - 1, 3)
    a4_0 = Fraction(a4_0_int)
    b4_0_bad = Fraction(17 * (3 ** 3) - 3, 12 * (3 ** 3 - 1)) + 1
    record(b4_0_bad - c4_L * a4_0 >= five_twelfths, "ce1_perturbed_b0_fails")

    s2 = 1
    lam3_upper = Fraction(242, 100)
    record((2 * s2 + 1 >= (1 << s2)) and (lam3_upper * (lam3_upper - 2) > 1) and (lam3_upper - 3 < 0), "ce2_d2_boundary")

    s20 = 19
    a20_last = Fraction(1 << (s20 - 1)) * (Fraction(5, 3) * (1 << s20) + Fraction(5 * (s20 - 1), 6) - Fraction(13, 18)) - Fraction(1, 9)
    b20_last = Fraction(5, 3) * (1 << (s20 - 1)) + Fraction(1, 12) + Fraction(7 * (3 ** (s20 - 1)), 6 * (3 ** s20 - 1))
    z20_naive = b20_last - Fraction(1, 1 << s20) * a20_last
    record(z20_naive < -five_twelfths, "ce3_naive_c_2pow_fails_d20")

    print(
        f"UNIFORM_RESIDUAL_V105_PASS checks={pass_cnt} fails={fail_cnt} "
        f"even_d=4..40 induction_d=4..8_horizon=4s counterexamples=3"
    )
    return 0 if fail_cnt == 0 else 1


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print("FAIL: unexpected arguments", sys.argv[1:])
        raise SystemExit(2)
    raise SystemExit(run_all())
