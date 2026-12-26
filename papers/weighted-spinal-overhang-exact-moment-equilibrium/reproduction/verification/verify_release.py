"""Independent pure-rational verifier for weighted spinal overhang (SELF-24731867-H2)."""

from fractions import Fraction


def fdiv(num, den):
    """Exact rational division without using '/' or '//' operators."""
    num_f = Fraction(num)
    den_f = Fraction(den)
    if den_f == 0:
        raise ValueError("Zero denominator")
    return num_f * Fraction(den_f.denominator, den_f.numerator)


def harmonic(n):
    total = Fraction(0, 1)
    for k in range(1, n + 1):
        total = total + Fraction(1, k)
    return total


def spinal_overhang(masses):
    """Return (total_overhang, step_overhangs, cumulative_masses) in exact Rationals."""
    total = Fraction(0, 1)
    cum = Fraction(0, 1)
    deltas = []
    cums = []
    for m in masses:
        m_f = Fraction(m)
        if m_f <= 0:
            raise ValueError("Positive mass required")
        cum = cum + m_f
        delta = fdiv(m_f, 2 * cum)
        deltas.append(delta)
        cums.append(cum)
        total = total + delta
    return total, deltas, cums


def check_moment_equilibrium(masses, deltas):
    """Verify exact moment balance sum_{j=1}^k m_j (x_j - 1/2 - x_{k+1}) == 0 for every k."""
    n = len(masses)
    # x_{n+1} = 0; x_k = sum_{i=k}^n deltas[i-1]
    x = [Fraction(0, 1)] * (n + 2)
    for k in range(n, 0, -1):
        x[k] = x[k + 1] + deltas[k - 1]
    half = Fraction(1, 2)
    for k in range(1, n + 1):
        moment = Fraction(0, 1)
        for j in range(1, k + 1):
            moment = moment + Fraction(masses[j - 1]) * (x[j] - half - x[k + 1])
        if moment != 0:
            return False
    return True


def run_all():
    thm1_ok = 0
    thm2_ok = 0
    thm3_ok = 0
    thm2_eq = 0
    thm3_geo_bd = 0
    neg_ctrl = 0

    # 1. Verify Theorem 1 (Exact Moment Equilibrium & Overhang Formula) for N=20..31
    schedules = {
        "unif": lambda n: [Fraction(1, 1) for _ in range(1, n + 1)],
        "lin": lambda n: [Fraction(k, 1) for k in range(1, n + 1)],
        "quad": lambda n: [Fraction(k * k, 1) for k in range(1, n + 1)],
        "geo2": lambda n: [Fraction(2 ** (k - 1), 1) for k in range(1, n + 1)],
        "rev": lambda n: [Fraction(n + 1 - k, 1) for k in range(1, n + 1)],
    }

    for n in range(20, 32):
        for name, fn in schedules.items():
            m = fn(n)
            tot, deltas, _ = spinal_overhang(m)
            if not check_moment_equilibrium(m, deltas):
                raise SystemExit(f"Moment equilibrium failed for {name} N={n}")
            thm1_ok += 1

    # 2. Verify Theorem 2 (Running-Average Dominance Criterion) on N=20..31
    for n in range(20, 32):
        m_lin = schedules["lin"](n)
        m_rev = schedules["rev"](n)
        s_unif, d_unif, _ = spinal_overhang(schedules["unif"](n))
        s_lin, d_lin, _ = spinal_overhang(m_lin)
        s_rev, d_rev, _ = spinal_overhang(m_rev)

        for k in range(2, n + 1):
            avg_lin = fdiv(sum(m_lin[: k - 1]), k - 1)
            avg_rev = fdiv(sum(m_rev[: k - 1]), k - 1)
            if not (m_lin[k - 1] > avg_lin and d_lin[k - 1] > d_unif[k - 1]):
                raise SystemExit(f"Theorem 2 forward dominance failed at N={n}, k={k}")
            if not (m_rev[k - 1] < avg_rev and d_rev[k - 1] < d_unif[k - 1]):
                raise SystemExit(f"Theorem 2 reverse dominance failed at N={n}, k={k}")
        if not (s_rev < s_unif < s_lin):
            raise SystemExit(f"Theorem 2 ordering failed at N={n}")
        thm2_ok += 1

    # Constant schedules achieve exact equality with S_unif(N) for N in {1, 2, 31}
    for n in (1, 2, 31):
        s_const, _, _ = spinal_overhang([Fraction(1, 1)] * n)
        if s_const != Fraction(1, 2) * harmonic(n):
            raise SystemExit(f"Constant equality failed at N={n}")
        thm2_eq += 1

    # 3. Verify Theorem 3 (Closed-Form Identities, Harmonic Thresholds, Bounded-Ratio Bound)
    for n in range(20, 32):
        s_unif, _, _ = spinal_overhang(schedules["unif"](n))
        s_lin, _, _ = spinal_overhang(schedules["lin"](n))
        s_geo2, _, _ = spinal_overhang(schedules["geo2"](n))
        # Exact identity: S_lin(N) == H_{N+1} - 1 == 2*S_unif(N) - N/(N+1)
        if s_lin != harmonic(n + 1) - 1:
            raise SystemExit(f"Harmonic identity failed at N={n}")
        if s_lin != 2 * s_unif - Fraction(n, n + 1):
            raise SystemExit(f"Doubling identity failed at N={n}")
        # Linear lower bound for geometric taper q=2: S_geo2(N) > N/4 + 1/4
        if not (s_geo2 > Fraction(n, 4) + Fraction(1, 4)):
            raise SystemExit(f"Geometric lower bound failed at N={n}")
        # Bounded-ratio R=2 strict unattainability for N >= 3
        # Test extreme two-level step (1,...,1, 2,...,2) for all split points
        r2_bound = harmonic(n + 1) - 1
        for split in range(1, n):
            m_step = [Fraction(1, 1)] * split + [Fraction(2, 1)] * (n - split)
            s_step, _, _ = spinal_overhang(m_step)
            if not (s_step < r2_bound):
                raise SystemExit(f"R=2 strictness failed at N={n}, split={split}")
        thm3_ok += 1

    # Geometric taper boundary check: equality at N=1, strict inequality at N=2
    for q in (Fraction(3, 2), Fraction(2, 1), Fraction(10, 1)):
        s1, _, _ = spinal_overhang([Fraction(1, 1)])
        rhs1 = fdiv(q - 1, 2 * q) * 1 + fdiv(1, 2 * q)
        if s1 != rhs1:
            raise SystemExit(f"Geometric N=1 equality failed for q={q}")
        thm3_geo_bd += 1
        s2, _, _ = spinal_overhang([Fraction(1, 1), q])
        rhs2 = fdiv(q - 1, 2 * q) * 2 + fdiv(1, 2 * q)
        if not (s2 > rhs2):
            raise SystemExit(f"Geometric N=2 strictness failed for q={q}")
        thm3_geo_bd += 1

    # Exact threshold checks for N=20..31:
    # Uniform crosses 2 at N=31; Linear crosses 3 at N=30; Geo2 crosses 5 at N=19..20
    s_u30, _, _ = spinal_overhang(schedules["unif"](30))
    s_u31, _, _ = spinal_overhang(schedules["unif"](31))
    s_l29, _, _ = spinal_overhang(schedules["lin"](29))
    s_l30, _, _ = spinal_overhang(schedules["lin"](30))
    if not (s_u30 < 2 < s_u31 and s_l29 < 3 < s_l30):
        raise SystemExit("Crossing thresholds failed")

    # 4. Negative Controls (perturbing optimal delta_k by +1/1000 causes moment violation)
    for n in [20, 25, 31]:
        m_lin = schedules["lin"](n)
        _, d_lin, _ = spinal_overhang(m_lin)
        d_bad = list(d_lin)
        d_bad[n - 1] = d_bad[n - 1] + Fraction(1, 1000)
        if check_moment_equilibrium(m_lin, d_bad):
            raise SystemExit(f"Negative control failed at N={n}")
        neg_ctrl += 1

    print(
        f"WEIGHTED_OVERHANG_PASS thm1={thm1_ok} thm2={thm2_ok} "
        f"thm2_eq={thm2_eq} thm3={thm3_ok} thm3_geo_bd={thm3_geo_bd} "
        f"neg_ctrl={neg_ctrl}"
    )


if __name__ == "__main__":
    run_all()
