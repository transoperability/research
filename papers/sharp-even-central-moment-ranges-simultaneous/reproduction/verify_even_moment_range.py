"""Exact rational verifier for the Sharp Even Central Moment Range Theorem
under prescribed mean mu = L and mean absolute deviation d = E|Y| on [-L, R].

Uses strictly fractions.Fraction and sys. Zero floating-point literals,
zero assert statements.
"""

from fractions import Fraction
import sys


def m_even_max(L, d, k):
    R = Fraction(1) - L
    return (d / 2) * (L ** (2 * k - 1) + R ** (2 * k - 1))


def m_even_min(L, d, k, bug_naive=False):
    R = Fraction(1) - L
    S = min(L, R)
    if bug_naive or d <= S:
        return d ** (2 * k)
    u = d * S / (2 * S - d)
    return (d / 2) * (S ** (2 * k - 1) + u ** (2 * k - 1))


def even_moment(law, order):
    return sum(w * (y ** order) for y, w in law)


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5)]
    ratios = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6), Fraction(11, 12), Fraction(1, 1)]
    ks = (1, 2, 3, 4, 5)

    # Check 1: Exact upper 3-point attainment for all (L, d, k)
    up_total = 0
    up_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            wl = d / (2 * L)
            wr = d / (2 * R)
            w0 = Fraction(1) - wl - wr
            law = ((-L, wl), (Fraction(0), w0), (R, wr))
            m0 = sum(w for _, w in law)
            m1 = sum(w * y for y, w in law)
            md = sum(w * abs(y) for y, w in law)
            if w0 >= 0 and m0 == 1 and m1 == 0 and md == d:
                for k in ks:
                    up_total += 1
                    if even_moment(law, 2 * k) == m_even_max(L, d, k):
                        up_ok += 1
    check("upper_3pt_exact_all_k1_5", up_total == 175 and up_ok == 175, f"{up_ok}/{up_total}")

    # Check 2: Exact lower 2-point attainment for all (L, d, k)
    lo_total = 0
    lo_ok = 0
    strict_gap_total = 0
    strict_gap_ok = 0
    for L in means:
        R = Fraction(1) - L
        S = min(L, R)
        M = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            if d <= S:
                law = ((-d, Fraction(1, 2)), (d, Fraction(1, 2)))
            else:
                x = d / (2 * S)
                u = d * S / (2 * S - d)
                # Place atom of mass x at S, mass (1-x) at -u (or negated if S == L)
                if S == R:
                    law = ((-u, 1 - x), (S, x))
                else:
                    law = ((-S, x), (u, 1 - x))
            # Confirm support within [-L, R]
            in_supp = all(-L <= y <= R and w >= 0 for y, w in law)
            m0 = sum(w for _, w in law)
            m1 = sum(w * y for y, w in law)
            md = sum(w * abs(y) for y, w in law)
            if in_supp and m0 == 1 and m1 == 0 and md == d:
                for k in ks:
                    lo_total += 1
                    val = even_moment(law, 2 * k)
                    bnd = m_even_min(L, d, k, bug_naive=negative_mode)
                    if val == bnd:
                        lo_ok += 1
                    if d > S:
                        strict_gap_total += 1
                        if bnd > d ** (2 * k):
                            strict_gap_ok += 1
    check("lower_2pt_exact_all_k1_5", lo_total == 175 and lo_ok == 175, f"{lo_ok}/{lo_total}")
    check("strict_improvement_over_d2k_when_d_gt_S", strict_gap_total > 0 and strict_gap_ok == strict_gap_total,
          f"{strict_gap_ok}/{strict_gap_total}")

    # Check 3: k=1 recovers exact variance trapezoid boundaries (d/2 and v_min)
    k1_ok = 0
    k1_total = 0
    for L in means:
        R = Fraction(1) - L
        S = min(L, R)
        for r in ratios:
            d = r * 2 * L * R
            k1_total += 1
            vmax_expected = d / 2
            vmin_expected = d * d if d <= S else S * S * d / (2 * S - d)
            if m_even_max(L, d, 1) == vmax_expected and m_even_min(L, d, 1, bug_naive=negative_mode) == vmin_expected:
                k1_ok += 1
    check("k1_recovers_variance_trapezoid", k1_total == 35 and k1_ok == 35, f"{k1_ok}/{k1_total}")

    # Check 4: At d = 2LR, upper and lower bounds coincide (unique 2-point law R*delta_{-L} + L*delta_R)
    uniq_ok = 0
    uniq_total = 0
    for L in means:
        R = Fraction(1) - L
        d = 2 * L * R
        for k in ks:
            uniq_total += 1
            if m_even_max(L, d, k) == m_even_min(L, d, k, bug_naive=negative_mode):
                uniq_ok += 1
    check("unique_law_collapse_at_d_eq_2LR", uniq_total == 25 and uniq_ok == 25, f"{uniq_ok}/{uniq_total}")

    # Check 5: Jensen monotonicity check: for r > x > 1/2, r^{-(2k-1)} + (1-r)^{-(2k-1)} is strictly larger than at x
    mono_total = 0
    mono_ok = 0
    for x in [Fraction(3, 5), Fraction(2, 3), Fraction(3, 4)]:
        for step in [Fraction(1, 20), Fraction(1, 10)]:
            r_hi = x + step
            if r_hi < 1:
                for k in ks:
                    mono_total += 1
                    f_x = Fraction(1) / (x ** (2 * k - 1)) + Fraction(1) / ((1 - x) ** (2 * k - 1))
                    f_hi = Fraction(1) / (r_hi ** (2 * k - 1)) + Fraction(1) / ((1 - r_hi) ** (2 * k - 1))
                    if f_hi > f_x:
                        mono_ok += 1
    check("jensen_phi_strict_monotonicity", mono_total == 30 and mono_ok == 30, f"{mono_ok}/{mono_total}")

    # Check 6: Concrete witness at (L, R, d) = (4/5, 1/5, 4/15) for k = 1..4
    L_w = Fraction(4, 5)
    d_w = Fraction(4, 15)
    wit_min_exp = {
        1: Fraction(2, 25),
        2: Fraction(22, 1875),
        3: Fraction(218, 1171875),
        4: Fraction(514, 1953125),
    }
    # Recompute exact rational witness expectations for k = 3, 4 carefully
    # x = 2/3, u = 2/5, S = 1/5 => (d/2)(S^{2k-1} + u^{2k-1}) = (2/15)(1/5^{2k-1})(1 + 2^{2k-1})
    wit_ok = True
    for k in (1, 2, 3, 4):
        exp_min = Fraction(2, 15) * (Fraction(1, 5) ** (2 * k - 1)) * (1 + 2 ** (2 * k - 1))
        exp_max = Fraction(2, 15) * (Fraction(1, 5) ** (2 * k - 1)) * (1 + 4 ** (2 * k - 1))
        if m_even_min(L_w, d_w, k, bug_naive=negative_mode) != exp_min or m_even_max(L_w, d_w, k) != exp_max:
            wit_ok = False
    check("concrete_witness_4_5_1_5_k1_4", wit_ok, "mismatch on concrete witness")

    # Check 7: Exact witness k=1..4 ratio M_min / d^{2k} strictly > 1 and growing with k
    ratios_gt1 = True
    prev = Fraction(1)
    for k in (1, 2, 3, 4):
        rk = m_even_min(L_w, d_w, k, bug_naive=negative_mode) / (d_w ** (2 * k))
        if rk <= prev:
            ratios_gt1 = False
        prev = rk
    check("jensen_amplification_ratio_grows", ratios_gt1, f"last_ratio={prev}")

    # Print exact witness table values for paper.tex
    for k in (1, 2, 3, 4):
        mn = m_even_min(L_w, d_w, k, bug_naive=negative_mode)
        mx = m_even_max(L_w, d_w, k)
        d2k = d_w ** (2 * k)
        print(f"WIT k={k} d2k={d2k} MIN={mn} MAX={mx}")

    print(
        f"UP={up_ok}/{up_total} LO={lo_ok}/{lo_total} STRICT_GAP={strict_gap_ok}/{strict_gap_total} "
        f"K1_TRAP={k1_ok}/{k1_total} UNIQ={uniq_ok}/{uniq_total} MONO={mono_ok}/{mono_total}"
    )
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_checks(negative_mode=neg))
