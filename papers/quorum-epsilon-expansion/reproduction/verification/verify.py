"""
Exact Rational Verifier: Quorum Rules and Misalignment Spread under eps-Expansion
Builds on: Maria-Florina Balcan & Avrim Blum, "Can Misalignment Spiral out of
Control in AI Agent Teams?" (arXiv:2612.31309v1, 18 Dec 2026).

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
"""

import ast
import hashlib
import itertools
import math
import sys
from fractions import Fraction


def check_true(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILURE: " + msg)


def ast_hygiene_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    counts = {
        "float_lit": 0,
        "float_call": 0,
        "assert_stmt": 0,
        "div_op": 0,
        "floordiv_op": 0,
        "eval_exec_imp": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_lit"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert_stmt"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts["div_op"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            counts["floordiv_op"] += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name):
                if fn.id == "float":
                    counts["float_call"] += 1
                elif fn.id in ("eval", "exec", "__import__"):
                    counts["eval_exec_imp"] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "importlib":
                    counts["eval_exec_imp"] += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module == "importlib":
                counts["eval_exec_imp"] += 1
    total = sum(counts.values())
    check_true(total == 0, "AST hygiene violation: " + str(counts))
    return counts


def verify_theorem1_all_r_separation(negative_mode):
    """
    Theorem 1: For every n >= 2, M >= 2, r in {1..n-1}, eps in (0, 1],
    the explicit symmetric distribution D^-(r) on {1..M}^n satisfies
    Balcan & Blum Definition 3.1 (eps-expansion) across ALL (M+1)^n
    asymmetric threshold profiles (m_1,...,m_n), yet on every symmetric
    state 1 <= m <= M-1, supp(W) = {0, r, n} (so k-of-n quorum spirals
    identically to U for k <= r and halts completely for k > r).
    """
    cases = [
        (3, 4, 1, Fraction(1, 2)),
        (3, 4, 2, Fraction(1, 2)),
        (4, 3, 1, Fraction(1, 1)),
        (4, 3, 2, Fraction(1, 1)),
        (4, 3, 3, Fraction(1, 1)),
        (5, 3, 1, Fraction(1, 2)),
        (5, 3, 4, Fraction(1, 2)),
    ]
    total_profiles = 0
    results = []
    for (n, M, r, eps) in cases:
        alpha = Fraction(eps.numerator, eps.denominator + eps.numerator)
        diag_w = Fraction(1 - alpha, M)
        subs = list(itertools.combinations(range(n), r))
        spike_w = Fraction(alpha, len(subs) * (M - 1))
        supp = []
        for x in range(1, M + 1):
            supp.append((tuple([x] * n), diag_w))
        for subset in subs:
            sset = set(subset)
            for x in range(2, M + 1):
                tup = tuple(1 if i in sset else x for i in range(n))
                supp.append((tup, spike_w))
        mass_sum = sum((w for _, w in supp), Fraction(0, 1))
        check_true(mass_sum == Fraction(1, 1), "Mass sum != 1")

        min_ratio = None
        for ms in itertools.product(range(M + 1), repeat=n):
            total_profiles += 1
            p_all = Fraction(0, 1)
            p_none = Fraction(0, 1)
            p_dis = Fraction(0, 1)
            for tup, w in supp:
                cnt = 0
                for i in range(n):
                    if tup[i] <= ms[i]:
                        cnt += 1
                if cnt == n:
                    p_all += w
                elif cnt == 0:
                    p_none += w
                else:
                    p_dis += w
            mn = p_all if p_all <= p_none else p_none
            if mn > 0:
                check_true(
                    p_dis >= eps * mn,
                    "Definition 3.1 failed at n=%d r=%d ms=%s" % (n, r, str(ms)),
                )
                ratio = Fraction(
                    p_dis.numerator * mn.denominator,
                    p_dis.denominator * mn.numerator,
                )
                if min_ratio is None or ratio < min_ratio:
                    min_ratio = ratio

        # Verify symmetric states 1 <= m <= M - 1: exact weight spectrum {0, r, n}
        for m in range(1, M):
            w_mass = {}
            for tup, w in supp:
                cnt = 0
                for i in range(n):
                    if tup[i] <= m:
                        cnt += 1
                w_mass[cnt] = w_mass.get(cnt, Fraction(0, 1)) + w
            for kw, val in w_mass.items():
                if val > 0:
                    check_true(
                        kw in (0, r, n),
                        "Unexpected weight %d in D^-(r=%d)" % (kw, r),
                    )
            p_all_s = w_mass.get(n, Fraction(0, 1))
            p_dis_s = w_mass.get(r, Fraction(0, 1))
            p_u_s = p_all_s + p_dis_s
            for k in range(1, n + 1):
                p_qk = sum(
                    (val for kw, val in w_mass.items() if kw >= k),
                    Fraction(0, 1),
                )
                if k <= r:
                    check_true(p_qk == p_u_s, "Expected Q_k == U for k <= r")
                else:
                    if negative_mode and n == 3 and r == 1 and k == 2:
                        check_true(
                            p_qk > p_all_s,
                            "NEGATIVE_CONTROL: D^-(r=1) halts 2-of-3 quorum (Q_2 == All)",
                        )
                    check_true(p_qk == p_all_s, "Expected Q_k == All for k > r")

        expected_min = eps * Fraction(M, M - 1)
        check_true(
            min_ratio == expected_min,
            "Exact min_ratio mismatch: %s vs %s" % (str(min_ratio), str(expected_min)),
        )
        results.append((n, M, r, eps, min_ratio))
    return total_profiles, results


def verify_theorem2_quorum_spiral_lemmas():
    """
    Theorem 2: Under (k, eps)-Quorum Expansion (0 < eps <= 1),
    Lemmas 3.5 & 3.6 growth inequalities hold verbatim for Q_k^t.
    """
    checked = 0
    for e_num in range(1, 11):
        eps = Fraction(e_num, 10)
        # Early phase: (1 - eps/4)*(1 + eps) - (1 + eps/2) = eps*(1 - eps)/4 >= 0
        lhs_early = (1 - Fraction(eps, 4)) * (1 + eps)
        rhs_early = 1 + Fraction(eps, 2)
        surplus = lhs_early - rhs_early
        check_true(surplus == Fraction(eps * (1 - eps), 4), "Early identity mismatch")
        check_true(surplus >= 0, "Early lemma failed")
        for g_num in range(1, 10):
            gam = Fraction(g_num, 10)
            lhs_late = (1 - Fraction(gam * eps, 4)) * (
                1 - Fraction(gam, 1 + eps)
            )
            rhs_late = (1 - gam) * (1 + Fraction(gam * eps, 8))
            check_true(lhs_late >= rhs_late, "Late lemma failed")
            checked += 1
    return checked


def int_bernstein(n, r, t):
    """Exact integral_0^t C(n, r) u^r (1 - u)^{n - r} du."""
    s = Fraction(0, 1)
    c_nr = math.comb(n, r)
    for j in range(n - r + 1):
        sign = 1 if (j % 2 == 0) else -1
        term = Fraction(sign * math.comb(n - r, j), r + j + 1) * (t ** (r + j + 1))
        s += term
    return c_nr * s


def F_expectation(n, k, t):
    """Exact closed-form (1/(n+1)) E[(Bin(n+1, t) - k)_+] - t^2 / 2."""
    s = Fraction(0, 1)
    for j in range(k + 1, n + 2):
        prob = math.comb(n + 1, j) * (t ** j) * ((1 - t) ** (n + 1 - j))
        s += (j - k) * prob
    return Fraction(s, n + 1) - Fraction(t * t, 2)


def F_integral(n, k, t):
    """Direct integral_0^t Pr(Bin(n, u) >= k) du - t^2 / 2."""
    s = Fraction(0, 1)
    for r in range(k, n + 1):
        s += int_bernstein(n, r, t)
    return s - Fraction(t * t, 2)


def binom_tail(n, k, p):
    s = Fraction(0, 1)
    for r in range(k, n + 1):
        s += math.comb(n, r) * (p ** r) * ((1 - p) ** (n - r))
    return s


def verify_theorem3_and_theorem4():
    """
    Theorem 3: Uniform disagreement weight spectrum p_r(eta) = 2*delta/(n+1),
    exact interior drift (n + 1 - 2k)/(n + 1) * delta, and sharp separation
    from independent-view Condorcet at n = 4, k = 2.
    Theorem 4: Exact Bernstein-Expectation identity F_exp == F_int,
    majority non-positivity for all k >= ceil((n+1)/2), and minimal bistability
    witness at n = 6, k = 3 (and first sub-half witness at n = 9, k = 4).
    """
    # 1. Exact uniform spectrum integral_0^1 C(n,r) u^r (1-u)^{n-r} du == 1/(n+1)
    uni_checks = 0
    for n in range(2, 13):
        expected = Fraction(1, n + 1)
        for r in range(n + 1):
            val = int_bernstein(n, r, Fraction(1, 1))
            check_true(val == expected, "Uniform spectrum failed at n=%d r=%d" % (n, r))
            uni_checks += 1
        # Check interior drift formula
        for k in range(1, n + 1):
            f1 = F_expectation(n, k, Fraction(1, 1))
            check_true(
                f1 == Fraction(n + 1 - 2 * k, 2 * (n + 1)),
                "Interior drift mismatch at n=%d k=%d" % (n, k),
            )

    # 2. Sharp Independent-vs-Correlated separation at n = 4, k = 2, eta = delta = 1/10
    p_test = Fraction(1, 10)
    indep_drift_4_2 = binom_tail(4, 2, p_test) - p_test
    check_true(indep_drift_4_2 == Fraction(-477, 10000), "Indep (4,2) drift mismatch")
    corr_drift_4_2 = p_test * Fraction(4 + 1 - 2 * 2, 4 + 1)
    check_true(corr_drift_4_2 == Fraction(1, 50), "Corr (4,2) drift mismatch")
    f42_half = F_expectation(4, 2, Fraction(1, 2))
    check_true(f42_half == Fraction(3, 160), "F_{4,2}(1/2) mismatch")
    check_true(indep_drift_4_2 < 0 and corr_drift_4_2 > 0 and f42_half > 0, "Separation failed")

    # 3. Exact identity F_exp == F_int across n=2..10, k=1..n, 4 rational t values
    id_checks = 0
    t_grid = [Fraction(1, 2), Fraction(9, 16), Fraction(3, 4), Fraction(1, 1)]
    for n in range(2, 11):
        for k in range(1, n + 1):
            for t in t_grid:
                fe = F_expectation(n, k, t)
                fi = F_integral(n, k, t)
                check_true(fe == fi, "F_exp != F_int at n=%d k=%d t=%s" % (n, k, str(t)))
                id_checks += 1

    # 4. Exact k*_0(n) vs k*(n) = ceil((n+1)/2) table for n=2..12
    thresholds = []
    for n in range(2, 13):
        k_star = divmod(n + 2, 2)[0]
        k0 = None
        for k in range(1, n + 1):
            v0 = F_expectation(n, k, Fraction(1, 2))
            if v0 <= 0 and k0 is None:
                k0 = k
            # Verify majority k >= k_star has F <= 0 across dense t in [1/2, 1]
            if k >= k_star:
                for num in range(8, 17):
                    vt = F_expectation(n, k, Fraction(num, 16))
                    check_true(
                        vt <= 0,
                        "Majority F > 0 at n=%d k=%d t=%d/16" % (n, k, num),
                    )
        thresholds.append((n, k0, k_star))

    # Verify minimal bistability witness n=6, k=3 and first sub-half witness n=9, k=4
    f63_half = F_expectation(6, 3, Fraction(1, 2))
    f63_9_16 = F_expectation(6, 3, Fraction(9, 16))
    f63_one = F_expectation(6, 3, Fraction(1, 1))
    check_true(f63_half == Fraction(-5, 448), "F_{6,3}(1/2) mismatch")
    check_true(f63_9_16 == Fraction(135027, 939524096), "F_{6,3}(9/16) mismatch")
    check_true(f63_one == Fraction(1, 14), "F_{6,3}(1) mismatch")

    f94_half = F_expectation(9, 4, Fraction(1, 2))
    f94_one = F_expectation(9, 4, Fraction(1, 1))
    check_true(f94_half == Fraction(-3, 2560), "F_{9,4}(1/2) mismatch")
    check_true(f94_one == Fraction(1, 10), "F_{9,4}(1) mismatch")

    return uni_checks, id_checks, thresholds


def main():
    negative_mode = "--negative" in sys.argv
    counts = ast_hygiene_audit(__file__)
    total_profiles, t1_res = verify_theorem1_all_r_separation(negative_mode)
    t2_checked = verify_theorem2_quorum_spiral_lemmas()
    uni_checks, id_checks, thresholds = verify_theorem3_and_theorem4()

    with open(__file__, "rb") as fh:
        script_sha = hashlib.sha256(fh.read()).hexdigest()

    print("QUORUM_EPS_EXPANSION_PASS")
    print("AST_HYGIENE_AUDIT:", counts)
    print("SCRIPT_SHA256:", script_sha)
    print("THEOREM1_ASYMMETRIC_PROFILES_VERIFIED:", total_profiles)
    for (n, M, r, eps, mr) in t1_res:
        print("  T1_CASE n=%d M=%d r=%d eps=%s min_ratio=%s" % (n, M, r, eps, mr))
    print("THEOREM2_SPIRAL_GRID_VERIFIED:", t2_checked)
    print("THEOREM3_UNIFORM_SPECTRUM_INTEGRALS:", uni_checks)
    print("THEOREM3_SEPARATION_N4_K2: indep=-477/10000 corr=+1/50 F42_half=+3/160")
    print("THEOREM4_IDENTITY_CHECKS:", id_checks)
    print("THEOREM4_BISTABLE_MINIMAL_N6_K3: F(1/2)=-5/448 F(9/16)=+135027/939524096 F(1)=+1/14")
    print("THEOREM4_SUBHALF_FIRST_N9_K4: F(1/2)=-3/2560 F(1)=+1/10")
    print("THEOREM4_THRESHOLDS_N2_TO_N12:", thresholds)


if __name__ == "__main__":
    main()
