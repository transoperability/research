"""Independent pure-rational verifier for Contact-Margin Weighted Spinal Overhang (v1.0.2)."""

from fractions import Fraction


def fdiv(num, den):
    """Exact rational division without using '/' or '//' operators."""
    num_f = Fraction(num)
    den_f = Fraction(den)
    if den_f == 0:
        raise ValueError("Zero denominator")
    return num_f * Fraction(den_f.denominator, den_f.numerator)


def round6_half_up(frac):
    """Exact 6-decimal half-up formatting using integer arithmetic only."""
    scaled = frac * 1000000
    n = scaled.numerator
    d = scaled.denominator
    if n < 0:
        raise ValueError("Expected non-negative value")
    q, r = divmod(n, d)
    if 2 * r >= d:
        q = q + 1
    s = str(q)
    if len(s) <= 6:
        s = "0" * (7 - len(s)) + s
    return s[:-6] + "." + s[-6:]


def spinal_overhang_margin(masses, delta_margin):
    """Return (total_overhang, step_overhangs) under contact margin delta_margin in [0, 1/2)."""
    dm = Fraction(delta_margin)
    if dm < 0 or dm >= Fraction(1, 2):
        raise ValueError("Invalid contact margin")
    scale = Fraction(1, 2) - dm
    total = Fraction(0, 1)
    cum = Fraction(0, 1)
    deltas = []
    for m in masses:
        m_f = Fraction(m)
        cum = cum + m_f
        d_k = scale * fdiv(m_f, cum)
        deltas.append(d_k)
        total = total + d_k
    return total, deltas


def check_margin_equilibrium(masses, deltas, delta_margin):
    """Verify sum_{j=1}^k m_j (x_j - 1/2 - (x_{k+1} - delta_margin)) == 0 for every k."""
    dm = Fraction(delta_margin)
    n = len(masses)
    x = [Fraction(0, 1)] * (n + 2)
    for k in range(n, 0, -1):
        x[k] = x[k + 1] + deltas[k - 1]
    half = Fraction(1, 2)
    for k in range(1, n + 1):
        moment = Fraction(0, 1)
        for j in range(1, k + 1):
            moment = moment + Fraction(masses[j - 1]) * (x[j] - half - (x[k + 1] - dm))
        if moment != 0:
            return False
    return True


def check_dual_weights(masses, delta_margin):
    """Verify Theorem 1 dual weights: lambda_k > 0, M_i sum_{k>=i} lambda_k == 1, dual obj == primal."""
    n = len(masses)
    cum = []
    acc = Fraction(0, 1)
    for m in masses:
        acc = acc + Fraction(m)
        cum.append(acc)
    lam = []
    for k in range(n - 1):
        wk = fdiv(1, cum[k]) - fdiv(1, cum[k + 1])
        if wk <= 0:
            return False
        lam.append(wk)
    w_last = fdiv(1, cum[n - 1])
    if w_last <= 0:
        return False
    lam.append(w_last)
    for i in range(n):
        tail = Fraction(0, 1)
        for k in range(i, n):
            tail = tail + lam[k]
        if cum[i] * tail != 1:
            return False
    scale = Fraction(1, 2) - Fraction(delta_margin)
    dual_obj = Fraction(0, 1)
    primal_sum = Fraction(0, 1)
    for k in range(n):
        dual_obj = dual_obj + lam[k] * cum[k]
        primal_sum = primal_sum + fdiv(masses[k], cum[k])
    if scale * dual_obj != scale * primal_sum:
        return False
    return True


def run_all():
    thm1_ok = 0
    dual_ok = 0
    thm2_ok = 0
    thm2p_ok = 0
    thm3_ok = 0
    tab1_ok = 0
    neg_ctrl = 0

    margins = [Fraction(0, 1), Fraction(1, 1000), Fraction(1, 100), Fraction(1, 20)]
    schedules = {
        "unif": lambda n: [Fraction(1, 1) for _ in range(1, n + 1)],
        "lin": lambda n: [Fraction(k, 1) for k in range(1, n + 1)],
        "geo2": lambda n: [Fraction(2 ** (k - 1), 1) for k in range(1, n + 1)],
    }

    # 1. Theorem 1: Exact Contact-Margin Scaling Law and dual-weight optimality certificate
    for n in range(20, 32):
        for name, fn in schedules.items():
            m = fn(n)
            s0, _ = spinal_overhang_margin(m, Fraction(0, 1))
            for dm in margins:
                sd, d_vec = spinal_overhang_margin(m, dm)
                if sd != (1 - 2 * dm) * s0:
                    raise SystemExit(f"Scaling failed for {name} N={n} dm={dm}")
                if not check_margin_equilibrium(m, d_vec, dm):
                    raise SystemExit(f"Equilibrium failed for {name} N={n} dm={dm}")
                if not check_dual_weights(m, dm):
                    raise SystemExit(f"Dual weight check failed for {name} N={n} dm={dm}")
                thm1_ok = thm1_ok + 1
                dual_ok = dual_ok + 1

    # 2. Theorem 2: Uniform vs Linear vs Geometric persistence under eps = 1/50, dm = 1/1000
    dm = Fraction(1, 1000)
    eps = Fraction(1, 50)
    for n in range(20, 32):
        _, d_unif = spinal_overhang_margin(schedules["unif"](n), dm)
        _, d_lin = spinal_overhang_margin(schedules["lin"](n), dm)
        _, d_geo2 = spinal_overhang_margin(schedules["geo2"](n), dm)

        unif_min = min(d_unif)
        lin_min = min(d_lin)
        geo_min = min(d_geo2)

        if n <= 24 and not (unif_min >= eps):
            raise SystemExit(f"Uniform should pass eps=1/50 at N={n}")
        if n >= 25 and not (unif_min < eps):
            raise SystemExit(f"Uniform should fail eps=1/50 at N={n}")
        if not (lin_min >= eps and geo_min > Fraction(1, 4) - dm):
            raise SystemExit(f"Linear/Geo persistence failed at N={n}")
        thm2_ok = thm2_ok + 1

    # 3. Theorem 2 boundary/asymptotic checks (verifier counter thm3)
    eps64 = Fraction(1, 64)
    _, d_u31 = spinal_overhang_margin(schedules["unif"](31), dm)
    _, d_u32 = spinal_overhang_margin(schedules["unif"](32), dm)
    if not (min(d_u31) >= eps64 and min(d_u32) < eps64):
        raise SystemExit("N=31/32 boundary failed")
    thm3_ok = thm3_ok + 1

    _, d_g100 = spinal_overhang_margin(schedules["geo2"](100), dm)
    if not (min(d_g100) > (Fraction(1, 2) - dm) * Fraction(1, 2)):
        raise SystemExit("Geometric N=100 persistence failed")
    thm3_ok = thm3_ok + 1

    # Critical geometric sharpness witness: delta=0, eps=1/5 => q_crit=5/3
    eps5 = Fraction(1, 5)
    q_crit = Fraction(5, 3)
    if Fraction(1, 2) * fdiv(q_crit - 1, q_crit) != eps5:
        raise SystemExit("Critical infimum mismatch for q=5/3")
    m_crit = [q_crit ** (k - 1) for k in range(1, 21)]
    _, d_crit = spinal_overhang_margin(m_crit, Fraction(0, 1))
    for idx in (0, 4, 9, 19):
        if not (d_crit[idx] > eps5):
            raise SystemExit(f"Critical q=5/3 failed strict bound at k={idx + 1}")
    thm3_ok = thm3_ok + 1

    # Subcritical geometric sharpness witness: delta=0, eps=1/5, q=8/5 < 5/3 fails first at k=6
    q_sub = Fraction(8, 5)
    if Fraction(1, 2) * fdiv(q_sub - 1, q_sub) != Fraction(3, 16):
        raise SystemExit("Subcritical infimum mismatch for q=8/5")
    m_sub = [q_sub ** (k - 1) for k in range(1, 10)]
    _, d_sub = spinal_overhang_margin(m_sub, Fraction(0, 1))
    first_fail = None
    for idx, val in enumerate(d_sub):
        if val < eps5:
            first_fail = idx + 1
            break
    if first_fail != 6:
        raise SystemExit(f"Expected first fail at k=6 for q=8/5, got {first_fail}")
    thm3_ok = thm3_ok + 1

    # 3b. Theorem 3 (CHANGELOG Theorem 2', verifier counter thm2p): arbitrary-step floor cutoffs
    def floor_feasible(masses, dm_val, eps_val):
        cum_m = Fraction(0, 1)
        sum_cum = Fraction(0, 1)
        for mv in masses:
            cum_m = cum_m + Fraction(mv)
            sum_cum = sum_cum + cum_m
            if eps_val * sum_cum > (Fraction(1, 2) - dm_val) * cum_m:
                return False
        return True

    for eps_val, u_max, l_max in (
        (Fraction(1, 50), 48, 72),
        (Fraction(1, 64), 62, 93),
    ):
        if not (floor_feasible(schedules["unif"](u_max), dm, eps_val)
                and not floor_feasible(schedules["unif"](u_max + 1), dm, eps_val)):
            raise SystemExit(f"Theorem 3 uniform cutoff failed for eps={eps_val}")
        thm2p_ok = thm2p_ok + 1
        if not (floor_feasible(schedules["lin"](l_max), dm, eps_val)
                and not floor_feasible(schedules["lin"](l_max + 1), dm, eps_val)):
            raise SystemExit(f"Theorem 3 linear cutoff failed for eps={eps_val}")
        thm2p_ok = thm2p_ok + 1

    # 3c. Verify all 30 entries of Table 1 (6-decimal half-up rounding)
    expected_table1 = {
        20: ("0.024950", "0.047524", "0.249500", "1.795272", "2.640068", "5.390870"),
        24: ("0.020792", "0.039920", "0.249500", "1.884203", "2.810326", "6.388870"),
        25: ("0.019960", "0.038385", "0.249500", "1.904163", "2.848711", "6.638370"),
        31: ("0.016097", "0.031188", "0.249500", "2.009595", "3.052378", "8.135370"),
        32: ("0.015594", "0.030242", "0.249500", "2.025189", "3.082621", "8.384870"),
    }
    for n, exp_row in expected_table1.items():
        su, du = spinal_overhang_margin(schedules["unif"](n), dm)
        sl, dl = spinal_overhang_margin(schedules["lin"](n), dm)
        sg, dg = spinal_overhang_margin(schedules["geo2"](n), dm)
        got_row = (
            round6_half_up(min(du)),
            round6_half_up(min(dl)),
            round6_half_up(min(dg)),
            round6_half_up(su),
            round6_half_up(sl),
            round6_half_up(sg),
        )
        for col_idx in range(6):
            if got_row[col_idx] != exp_row[col_idx]:
                raise SystemExit(
                    f"Table 1 mismatch at N={n} col={col_idx}: got {got_row[col_idx]} exp {exp_row[col_idx]}"
                )
            tab1_ok = tab1_ok + 1

    # 4. Negative controls (6 total)
    # 4a. Equilibrium margin violation (+1/1000 on delta_N for linear N=20, 25, 31)
    for n in (20, 25, 31):
        m = schedules["lin"](n)
        _, d_vec = spinal_overhang_margin(m, dm)
        d_bad = list(d_vec)
        d_bad[n - 1] = d_bad[n - 1] + Fraction(1, 1000)
        if check_margin_equilibrium(m, d_bad, dm):
            raise SystemExit(f"Negative control (equilibrium) failed at N={n}")
        neg_ctrl = neg_ctrl + 1

    # 4b. Step-overhang floor violations (uniform N=25 at eps=1/50, N=32 at eps=1/64)
    _, d_u25 = spinal_overhang_margin(schedules["unif"](25), dm)
    if not (min(d_u25) < eps):
        raise SystemExit("Negative control (eps=1/50 floor) failed at N=25")
    neg_ctrl = neg_ctrl + 1
    if not (min(d_u32) < eps64):
        raise SystemExit("Negative control (eps=1/64 floor) failed at N=32")
    neg_ctrl = neg_ctrl + 1

    # 4c. Subcritical geometric taper fails floor at k=6 (delta=0, eps=1/5, q=8/5)
    if not (d_sub[5] < eps5 and all(d_sub[i] >= eps5 for i in range(5))):
        raise SystemExit("Negative control (subcritical geo q=8/5) failed")
    neg_ctrl = neg_ctrl + 1

    print(
        f"MARGIN_WEIGHTED_PASS thm1={thm1_ok} thm2={thm2_ok} "
        f"thm2p={thm2p_ok} thm3={thm3_ok} dual={dual_ok} tab1={tab1_ok} neg_ctrl={neg_ctrl}"
    )


if __name__ == "__main__":
    run_all()
