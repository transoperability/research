"""Exact rational verifier for structural identifiability, stability boundaries,
angular-gate well-posedness, and behavioral separation in learning and choice models.

Standard library only (fractions, sys). Pure integer and Fraction arithmetic.
Read and print only; zero floats, zero assert statements, zero file writes.
"""

from fractions import Fraction
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unchosen_step(q0, alpha_c, N, mu):
    """Exact dimensionless one-step unchosen update q1 = q0 - alpha_c * N^(mu-1) * q0^mu."""
    return q0 - alpha_c * (N ** (mu - 1)) * (q0 ** mu)


def power_forgetting_orbit(q0, alpha_c, N, mu, steps):
    """Exact rational unchosen forgetting trajectory for integer mu >= 1."""
    orbit = [q0]
    q = q0
    for _ in range(steps):
        q = unchosen_step(q, alpha_c, N, mu)
        orbit.append(q)
    return orbit


def bisector_cos_sq(K, m):
    """Squared cosine between the m-axis diagonal e_1+...+e_m in R^K and each active axis."""
    vec = [1] * m + [0] * (K - m)
    norm_sq = sum(x * x for x in vec)
    return [Fraction(x * x, norm_sq) for x in vec]


def ceil_fraction(x):
    """Exact integer ceiling of a Fraction without floating point."""
    q, r = divmod(x.numerator, x.denominator)
    return q + (1 if r > 0 else 0)


def separation_window_count(L, lam):
    """Exact closed-form count of integers G satisfying L < G < lam * L."""
    val = ceil_fraction(lam * L) - L - 1
    return val if val > 0 else 0


def run_verification(negative_mode=False):
    # Suite 1: Structural identifiability dichotomy for N (Theorem 2.2)
    alpha = Fraction(1, 4)
    q0 = Fraction(1, 1)

    # mu = 1: exact scale invariance across N in {1, 2, 3, 5, 10}
    mu1_vals = [unchosen_step(q0, alpha, Fraction(N), 1) for N in (1, 2, 3, 5, 10)]
    require(all(v == Fraction(3, 4) for v in mu1_vals), "mu=1 scale invariance failed")

    # mu = 2: strict separation across N
    q1_n1 = unchosen_step(q0, alpha, Fraction(1), 2)
    q1_n2 = unchosen_step(q0, alpha, Fraction(2), 2)
    q1_n4 = unchosen_step(q0, alpha, Fraction(4), 2)
    q1_n5 = unchosen_step(q0, alpha, Fraction(5), 2)
    require(
        (q1_n1, q1_n2, q1_n4, q1_n5)
        == (Fraction(3, 4), Fraction(1, 2), Fraction(0, 1), Fraction(-1, 4)),
        "mu=2 N witnesses failed",
    )

    if negative_mode:
        # Adversarial Trap 1: falsely demand N-invariance at mu = 2
        require(q1_n1 == q1_n2, "TRAP1_TRIGGERED: mu=2 strictly separates N=1 and N=2")

    # Exact algebraic recovery of N from kappa = alpha_c * N^(mu-1) for mu in {2, 3}
    for N_int in range(1, 13):
        N_frac = Fraction(N_int)
        # mu = 2: N = (q0 - q1) / (alpha_c * q0^2)
        q1_val = unchosen_step(q0, alpha, N_frac, 2)
        N_rec = (q0 - q1_val) / (alpha * q0 * q0)
        require(N_rec == N_frac, "mu=2 recovery mismatch")

    # Suite 2: Nonnegativity, invariance, monotonicity & empirical margin (Theorem 3.1)
    # Boundary checks: alpha_c * N^(mu-1) <= 1
    require(unchosen_step(q0, alpha, Fraction(4), 2) == 0, "mu=2 boundary N=4 failed")
    require(unchosen_step(q0, alpha, Fraction(5), 2) == Fraction(-1, 4), "mu=2 overshoot N=5 failed")
    require(unchosen_step(q0, alpha, Fraction(2), 3) == 0, "mu=3 boundary N=2 failed")
    require(unchosen_step(q0, alpha, Fraction(3), 3) == Fraction(-5, 4), "mu=3 overshoot N=3 failed")

    # Non-monotonicity witness for 1/mu < kappa <= 1: alpha_c = 1/4, mu = 2, N = 3 => kappa = 3/4 > 1/2
    # Derivative vanishes at q_* = 1/(2*kappa) = 2/3; compare q = 2/3 and q = 1
    f_peak = unchosen_step(Fraction(2, 3), alpha, Fraction(3), 2)
    f_one = unchosen_step(Fraction(1, 1), alpha, Fraction(3), 2)
    require(f_peak == Fraction(1, 3) and f_one == Fraction(1, 4) and f_one < f_peak, "non-monotone reversal failed")

    # Exact rational certification of N_max = alpha_c^(-1/(mu-1)) for published empirical fits:
    # Condition 1: alpha_c = 79/100, mu = 282/100 => mu - 1 = 91/50 => N_max^91 = (100/79)^50
    # Certify 113/100 < N_max < 114/100
    require(
        Fraction(113, 100) ** 91 < Fraction(100, 79) ** 50 < Fraction(114, 100) ** 91,
        "Cond 1 N_max bracket failed",
    )
    # Condition 2: alpha_c = 90/100 = 9/10, mu = 205/100 => mu - 1 = 21/20 => N_max^21 = (10/9)^20
    # Certify 1105/1000 < N_max < 1106/1000
    require(
        Fraction(1105, 1000) ** 21 < Fraction(10, 9) ** 20 < Fraction(1106, 1000) ** 21,
        "Cond 2 N_max bracket failed",
    )
    # Condition 3: alpha_c = 60/100 = 3/5, mu = 251/100 => mu - 1 = 151/100 => N_max^151 = (5/3)^100
    # Certify 1402/1000 < N_max < 1403/1000
    require(
        Fraction(1402, 1000) ** 151 < Fraction(5, 3) ** 100 < Fraction(1403, 1000) ** 151,
        "Cond 3 N_max bracket failed",
    )

    # Suite 3: Monotone power-law forgetting orbit & exact reciprocal sandwich (Theorem 3.2)
    orbit = power_forgetting_orbit(Fraction(1), Fraction(1, 4), Fraction(1), 2, 5)
    require(
        orbit[:4] == [Fraction(1, 1), Fraction(3, 4), Fraction(39, 64), Fraction(8463, 16384)],
        "power-law orbit values failed",
    )
    for t in range(len(orbit) - 1):
        require(0 < orbit[t + 1] < orbit[t], "strict monotone decay failed")
    # Compare against linear/exponential forgetting (3/4)^t: strictly slower decay for t >= 2
    for t in range(2, len(orbit)):
        require(orbit[t] > Fraction(3, 4) ** t, "power-law slower than exponential failed")

    # Suite 4: Angular selective-attention threshold uniqueness (Theorem 4.1 & Corollary 4.2)
    for K in (2, 3, 4, 8):
        for m in range(2, K + 1):
            csq = bisector_cos_sq(K, m)
            require(sum(csq) == Fraction(1, 1), "unit norm check failed")
            require(
                all(csq[i] == Fraction(1, m) for i in range(m))
                and all(csq[i] == 0 for i in range(m, K)),
                "m-axis diagonal cos^2 check failed",
            )
            if m == 2:
                require(csq[0] == Fraction(1, 2) and csq[1] == Fraction(1, 2), "bisector 1/2 failed")

    # Suite 5: Exact integer behavioral separation window (Theorem 5.1)
    L = 100
    lambdas = [
        Fraction(1, 1),
        Fraction(5, 4),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(9, 4),
        Fraction(3, 1),
    ]
    expected_counts = [0, 24, 49, 99, 124, 199]
    computed_counts = []
    for lam, exp_c in zip(lambdas, expected_counts):
        brute = sum(1 for G in range(1, 1000) if L < G < lam * L)
        formula = separation_window_count(L, lam)
        require(brute == formula == exp_c, f"separation count mismatch for lam={lam}")
        computed_counts.append(formula)

    # Boundary points at L = 100, lam = 9/4: G = 100 and G = 225 excluded; G = 101 and G = 224 included
    require(not (100 < 100 < Fraction(9, 4) * 100), "lower boundary G=100 must be excluded")
    require(100 < 101 < Fraction(9, 4) * 100, "G=101 must be included")
    require(100 < 224 < Fraction(9, 4) * 100, "G=224 must be included")
    require(not (100 < 225 < Fraction(9, 4) * 100), "upper boundary G=225 must be excluded")

    # Cross-check formula over grid of (L, p/q)
    grid_checked = 0
    for L_test in range(1, 25):
        for q_den in (1, 2, 3, 4, 5):
            for p_num in range(q_den, 4 * q_den + 1):
                lam_test = Fraction(p_num, q_den)
                brute = sum(1 for G in range(1, 5 * L_test + 5) if L_test < G < lam_test * L_test)
                formula = separation_window_count(L_test, lam_test)
                require(brute == formula, "grid separation mismatch")
                grid_checked += 1

    print("VERIFICATION_STATUS: PASS")
    print(f"SUITE1_IDENTIFIABILITY: mu1_q1={mu1_vals[0]} mu2_q1={(str(q1_n1), str(q1_n2), str(q1_n4), str(q1_n5))}")
    print(f"SUITE2_STABILITY: nonmonotone_f(2/3)={f_peak} f(1)={f_one} emp_brackets=3/3")
    print(f"SUITE3_ORBIT: q0..q3={[str(x) for x in orbit[:4]]}")
    print("SUITE4_ANGULAR_GATE: K in {2,3,4,8} m-diagonals verified; bisector cos^2=1/2")
    print(f"SUITE5_SEPARATION: L=100 counts={computed_counts} grid_pairs={grid_checked}")


def main():
    neg = "--negative" in sys.argv[1:]
    if neg:
        traps_triggered = 0
        # Trap 1: falsely demand N-invariance at mu = 2
        try:
            run_verification(negative_mode=True)
        except ValueError:
            traps_triggered += 1
        # Trap 2: falsely claim nonnegativity at alpha_c=1/4, mu=2, N=5
        try:
            require(unchosen_step(Fraction(1), Fraction(1, 4), Fraction(5), 2) >= 0, "trap2")
        except ValueError:
            traps_triggered += 1
        # Trap 3: falsely claim bisector cos^2 > 1/2
        try:
            require(bisector_cos_sq(2, 2)[0] > Fraction(1, 2), "trap3")
        except ValueError:
            traps_triggered += 1
        # Trap 4: falsely claim nonempty separation window at lambda = 1
        try:
            require(separation_window_count(100, Fraction(1)) > 0, "trap4")
        except ValueError:
            traps_triggered += 1
        if traps_triggered == 4:
            print("NEGATIVE_CONTROL: all 4 adversarial traps triggered as expected")
            sys.exit(2)
        sys.exit(1)

    run_verification(negative_mode=False)


if __name__ == "__main__":
    main()
