"""
Strict pure-integer dual-mode verifier for:
  Exact Pure-Ray Envelope-Jump Attainment, Parity Dichotomy, and Three-Generator Clipping Rigidity
  (Version 1.0.4, December 25, 2026)

Checks:
  C1. k = 1 exact witness: x=6, G0=(4,5), h=7 (dM=7, Ev={1}, F0=7, F1=3).
  C2. Even branch k=2m (d=4m-2, x=12m-4, G0=(8m-2,12m-5), h=12m-3), m=1..40 (k=2..80).
  C3. Odd branch k=2m+1 (d=4m-1, x=12m-1, G0=(8m,12m-2), h=12m), m=1..40 (k=3..81).
  C4. Weak-boundary universal ceiling chain dM_ray <= a* h == w1(a* h mod x) <= w0(a* h mod x) <= F0 + x (80 instances).
  C5. Three-generator clipping rigidity (|G0|=1 => strict base clipping & dM_ray < a* h),
      exhaustive over x in 3..11, g1 in x+1..x+6 with gcd(x,g1)=1, h in 2..x+5 not in S0 (306 extensions).
  C6. Negative-jump contrast family: x=2(k+1), G0=(k+1, 1+2k(k+1)), h=k+2, k=1..40
      (k=1: dM_ray=+3; k>=2: L0=(1,k), L1=(1,0), a*(h)=k, dM_ray=-k*(k+1)*(2*k-1)).
  C7. Base and Apery monotonicity: w1(r) <= w0(r) and lb_S(g_j) <= lb_{S0}(g_j) (80 instances).
  C8. Frobenius parity dichotomy: F1 < F0 (even) and F1 == F0 (odd) for m=1..40.
  C9. Notation disambiguation witness: S=<7,2,3> at pivot x=7 has M_ray(S)=14.

No floats, no division operators (/, //, %), no assert statements, stdlib sys only.
"""
import sys


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a
        while t >= b:
            t = t - b
        a = b
        b = t
    return a


def mod_pos(val, modulus):
    r = val
    while r >= modulus:
        r = r - modulus
    while r < 0:
        r = r + modulus
    return r


def apery_table(x, gens):
    inf = 1000000000000
    w = [inf] * x
    w[0] = 0
    used = [0] * x
    count = 0
    while count < x:
        best_r = -1
        best_d = inf
        r = 0
        while r < x:
            if used[r] == 0 and w[r] < best_d:
                best_d = w[r]
                best_r = r
            r = r + 1
        if best_r < 0:
            break
        used[best_r] = 1
        count = count + 1
        for g in gens:
            nr = mod_pos(best_r + g, x)
            nd = best_d + g
            if nd < w[nr]:
                w[nr] = nd
    return w


def lower_bound(x, w, g):
    m = 0
    while 1:
        nxt = m + 1
        val = nxt * g
        if val == w[mod_pos(val, x)]:
            m = nxt
        else:
            return m


def max_list(vals):
    best = vals[0]
    for v in vals:
        if v > best:
            best = v
    return best


def eval_extension(x, g0_tuple, h):
    gens0 = (x,) + g0_tuple
    gens1 = (x,) + g0_tuple + (h,)
    w0 = apery_table(x, gens0)
    w1 = apery_table(x, gens1)
    l0 = tuple(lower_bound(x, w0, g) for g in g0_tuple)
    l1 = tuple(lower_bound(x, w1, g) for g in g0_tuple)
    a_star = lower_bound(x, w1, h)
    m0 = 0
    m1 = 0
    i = 0
    while i < len(g0_tuple):
        m0 = m0 + g0_tuple[i] * l0[i]
        m1 = m1 + g0_tuple[i] * l1[i]
        i = i + 1
    m1 = m1 + h * a_star
    ev = []
    r = 0
    while r < x:
        if w1[r] < w0[r]:
            ev.append(r)
        r = r + 1
    f0 = max_list(w0) - x
    f1 = max_list(w1) - x
    return (w0, w1, l0, l1, a_star, m1 - m0, ev, f0, f1)


def check_gcd_one(x, g0_tuple):
    g = x
    for v in g0_tuple:
        g = int_gcd(g, v)
    return g == 1


def record(results, name, ok, detail):
    results.append((name, ok, detail))


def run_all(inject_bug):
    results = []

    # C1: k = 1 exact witness (x=6, G0=(4,5), h=7)
    w0, w1, l0, l1, a_star, dm, ev, f0, f1 = eval_extension(6, (4, 5), 7)
    ok1 = (
        check_gcd_one(6, (4, 5))
        and 7 < w0[mod_pos(7, 6)]
        and l0 == (2, 1)
        and l1 == (2, 1)
        and a_star == 1
        and dm == 7
        and len(ev) == 1
        and ev[0] == 1
        and f0 == 7
        and f1 == 3
    )
    record(results, "C1_k1_exact_witness", ok1, "x=6 G0=(4,5) h=7 dM_ray=" + str(dm))

    # C2: Even family k = 2m, m = 1..40 (k = 2..80)
    ok2 = True
    m_first_dm = 0
    m_last_dm = 0
    m = 1
    while m <= 40:
        x = 12 * m - 4
        g1 = 8 * m - 2
        g2 = 12 * m - 5
        h = 12 * m - 3
        k = 2 * m
        if inject_bug and m == 2:
            h = h + 1
        w0, w1, l0, l1, a_star, dm, ev, f0, f1 = eval_extension(x, (g1, g2), h)
        if m == 1:
            m_first_dm = dm
        if m == 40:
            m_last_dm = dm
        exp_l = (3 * m, 2 * m - 1)
        exp_f0 = 24 * m * m - 6 * m - 1
        exp_dm = k * h
        cond = (
            check_gcd_one(x, (g1, g2))
            and h < w0[mod_pos(h, x)]
            and l0 == exp_l
            and l1 == exp_l
            and a_star == k
            and dm == exp_dm
            and dm == exp_f0 + 1
            and len(ev) == 3 * m - 2
            and f0 == exp_f0
        )
        if not cond:
            ok2 = False
        m = m + 1
    record(
        results,
        "C2_even_family_m1_to_40",
        ok2,
        "m=1..40 k=2..80 dM_ray_m1=" + str(m_first_dm) + " dM_ray_m40=" + str(m_last_dm),
    )

    # C3: Odd family k = 2m+1, m = 1..40 (k = 3..81)
    ok3 = True
    o_first_dm = 0
    o_last_dm = 0
    m = 1
    while m <= 40:
        x = 12 * m - 1
        g1 = 8 * m
        g2 = 12 * m - 2
        h = 12 * m
        k = 2 * m + 1
        w0, w1, l0, l1, a_star, dm, ev, f0, f1 = eval_extension(x, (g1, g2), h)
        if m == 1:
            o_first_dm = dm
        if m == 40:
            o_last_dm = dm
        exp_l = (3 * m, 2 * m)
        exp_f0 = 24 * m * m + 1
        exp_dm = k * h
        cond = (
            check_gcd_one(x, (g1, g2))
            and h < w0[mod_pos(h, x)]
            and l0 == exp_l
            and l1 == exp_l
            and a_star == k
            and dm == exp_dm
            and dm == exp_f0 + x
            and len(ev) == 3 * m - 2
            and f0 == exp_f0
            and f1 == exp_f0
            and all(h < w0[r] for r in ev)
        )
        if not cond:
            ok3 = False
        m = m + 1
    record(
        results,
        "C3_odd_family_m1_to_40",
        ok3,
        "m=1..40 k=3..81 dM_ray_m1=" + str(o_first_dm) + " dM_ray_m40=" + str(o_last_dm),
    )

    # C4: Universal weak-boundary ceiling chain across m=1..40 (80 instances)
    ok4 = True
    c4_count = 0
    m = 1
    while m <= 40:
        for parity in (0, 1):
            if parity == 0:
                d = 4 * m - 2
            else:
                d = 4 * m - 1
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            w0, w1, l0, l1, a_star, dm, ev, f0, f1 = eval_extension(x, (g1, g2), h)
            ra = mod_pos(a_star * h, x)
            if not (dm <= a_star * h and a_star * h == w1[ra] and w1[ra] <= w0[ra] and w0[ra] <= f0 + x):
                ok4 = False
            c4_count = c4_count + 1
        m = m + 1
    record(results, "C4_universal_ceiling_chain", ok4, str(c4_count) + "_instances_checked")

    # C5: 3-generator clipping rigidity (|G0|=1 => strict base clipping & dM_ray < a* h)
    ok5 = True
    checked5 = 0
    x = 3
    while x <= 11:
        g1 = x + 1
        while g1 <= x + 6:
            if int_gcd(x, g1) == 1:
                w0 = apery_table(x, (x, g1))
                h = 2
                while h <= x + 5:
                    if h < w0[mod_pos(h, x)]:
                        w0_t, w1_t, l0_t, l1_t, a_star, dm, ev, f0, f1 = eval_extension(x, (g1,), h)
                        checked5 = checked5 + 1
                        if not (l0_t[0] == x - 1 and l1_t[0] < l0_t[0] and dm < a_star * h):
                            ok5 = False
                    h = h + 1
            g1 = g1 + 1
        x = x + 1
    record(results, "C5_three_gen_clipping_rigidity", ok5, "checked=" + str(checked5))

    # C6: Contrast family k = 1..40
    ok6 = True
    dm_k1 = 0
    dm_k2 = 0
    dm_k40 = 0
    k = 1
    while k <= 40:
        x = 2 * (k + 1)
        g1 = k + 1
        g2 = 1 + 2 * k * (k + 1)
        h = k + 2
        w0, w1, l0, l1, a_star, dm, ev, f0, f1 = eval_extension(x, (g1, g2), h)
        if k == 1:
            dm_k1 = dm
            cond = (
                check_gcd_one(x, (g1, g2))
                and h < w0[mod_pos(h, x)]
                and a_star == 1
                and l0 == (1, 1)
                and l1 == (1, 1)
                and dm == 3
            )
        else:
            if k == 2:
                dm_k2 = dm
            if k == 40:
                dm_k40 = dm
            exp_dm = 0 - k * (k + 1) * (2 * k - 1)
            cond = (
                check_gcd_one(x, (g1, g2))
                and h < w0[mod_pos(h, x)]
                and a_star == k
                and l0[0] == 1
                and l1[0] == 1
                and l0[1] == k
                and l1[1] == 0
                and dm == exp_dm
            )
        if not cond:
            ok6 = False
        k = k + 1
    record(
        results,
        "C6_negative_jump_contrast_family",
        ok6,
        "k=1..40 dM_k1=" + str(dm_k1) + " dM_k2=" + str(dm_k2) + " dM_k40=" + str(dm_k40),
    )

    # C7: Universal base monotonicity & Apery monotonicity across m=1..40 (80 instances)
    ok7 = True
    c7_count = 0
    m = 1
    while m <= 40:
        for d in (4 * m - 2, 4 * m - 1):
            x = 3 * d + 2
            g1 = 2 * d + 2
            g2 = 3 * d + 1
            h = 3 * d + 3
            w0, w1, l0, l1, a_star, dm, ev, f0, f1 = eval_extension(x, (g1, g2), h)
            r = 0
            while r < x:
                if w1[r] > w0[r]:
                    ok7 = False
                r = r + 1
            if l1[0] > l0[0] or l1[1] > l0[1]:
                ok7 = False
            c7_count = c7_count + 1
        m = m + 1
    record(results, "C7_base_and_apery_monotonicity", ok7, str(c7_count) + "_instances_checked")

    # C8: Exact Frobenius parity dichotomy for m=1..40
    ok8 = True
    m = 1
    while m <= 40:
        d_e = 4 * m - 2
        _, _, _, _, _, _, _, f0e, f1e = eval_extension(3 * d_e + 2, (2 * d_e + 2, 3 * d_e + 1), 3 * d_e + 3)
        d_o = 4 * m - 1
        _, _, _, _, _, _, _, f0o, f1o = eval_extension(3 * d_o + 2, (2 * d_o + 2, 3 * d_o + 1), 3 * d_o + 3)
        if not (f1e < f0e and f1o == f0o):
            ok8 = False
        m = m + 1
    record(results, "C8_frobenius_parity_dichotomy", ok8, "m=1..40_verified")

    # C9: Notation disambiguation witness S=<7,2,3>, pivot x=7 => M_ray=14
    w_ex = apery_table(7, (7, 2, 3))
    lb2 = lower_bound(7, w_ex, 2)
    lb3 = lower_bound(7, w_ex, 3)
    m_ray_ex = 2 * lb2 + 3 * lb3
    ok9 = (w_ex == [0, 8, 2, 3, 4, 5, 6] and lb2 == 4 and lb3 == 2 and m_ray_ex == 14)
    record(results, "C9_notation_disambiguation_witness", ok9, "S=<7,2,3> x=7 M_ray=" + str(m_ray_ex))

    return results


def main():
    args = sys.argv[1:]
    if args not in ([], ["--negative"]):
        sys.stdout.write("usage: verify_pure_ray_envelope.py [--negative]\n")
        sys.exit(2)
    inject_bug = args == ["--negative"]
    results = run_all(inject_bug)
    passed = 0
    failed = 0
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed = passed + 1
        else:
            failed = failed + 1
        sys.stdout.write(status + " " + name + " " + detail + "\n")
    sys.stdout.write("SUMMARY passed=" + str(passed) + " failed=" + str(failed) + "\n")
    if failed > 0:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
