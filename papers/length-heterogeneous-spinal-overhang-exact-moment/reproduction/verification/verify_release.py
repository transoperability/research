"""Independent pure-rational verifier for length-heterogeneous spinal overhang (v1.0.2)."""

from fractions import Fraction
import sys


def fdiv(num, den):
    """Exact rational division without using '/' or '//' operators."""
    num_f = Fraction(num)
    den_f = Fraction(den)
    if den_f == 0:
        raise ValueError("Zero denominator")
    return num_f * Fraction(den_f.denominator, den_f.numerator)


def round_6dp_str(frac):
    """Exact half-to-even rounding of a non-negative Fraction to 6 decimal places."""
    scale = 1000000
    scaled = frac * scale
    q, r = divmod(scaled.numerator, scaled.denominator)
    twice_r = 2 * r
    if twice_r > scaled.denominator or (twice_r == scaled.denominator and q % 2 == 1):
        q += 1
    whole, frac_part = divmod(q, scale)
    return f"{whole}.{frac_part:06d}"


def length_hetero_overhang(masses, lengths):
    """Return (top_block_reach, step_overhangs) for positive masses and lengths."""
    if len(masses) != len(lengths) or not masses:
        raise ValueError("Mismatched or empty inputs")
    total = Fraction(0, 1)
    cum = Fraction(0, 1)
    deltas = []
    half = Fraction(1, 2)
    for m, length in zip(masses, lengths):
        m_f = Fraction(m)
        l_f = Fraction(length)
        if m_f <= 0 or l_f <= 0:
            raise ValueError("Positive masses and lengths required")
        cum = cum + m_f
        d_k = half * fdiv(m_f * l_f, cum)
        deltas.append(d_k)
        total = total + d_k
    return total, deltas


def check_equilibrium_and_contact(masses, lengths, deltas, expected_slacks=None):
    """Verify exact right-edge equilibrium (or exact slacks), contact, and left-edge stability."""
    n = len(masses)
    x = [Fraction(0, 1)] * (n + 2)
    for k in range(n, 0, -1):
        x[k] = x[k + 1] + deltas[k - 1]
    half = Fraction(1, 2)
    cum_m = Fraction(0, 1)
    for k in range(1, n + 1):
        m_k = Fraction(masses[k - 1])
        l_k = Fraction(lengths[k - 1])
        cum_m = cum_m + m_k
        # Physical contact: 0 < x_k - x_{k+1} < L_k (or >= 0 when slacks are supplied)
        if expected_slacks is None:
            if deltas[k - 1] <= 0 or deltas[k - 1] >= l_k:
                return False
        else:
            if deltas[k - 1] >= l_k:
                return False
        # Substack center of mass X_k relative to right edge x_{k+1}
        moment = Fraction(0, 1)
        for j in range(1, k + 1):
            l_j = Fraction(lengths[j - 1])
            moment = moment + Fraction(masses[j - 1]) * (x[j] - half * l_j - x[k + 1])
        if expected_slacks is None:
            if moment != 0:
                return False
        else:
            s_k = Fraction(expected_slacks[k - 1])
            if moment != -cum_m * s_k:
                return False
        # Left-edge non-tipping on block k+1 (for k < n): X_k >= x_{k+1} - L_{k+1}
        if k < n:
            l_next = Fraction(lengths[k])
            if moment < -cum_m * l_next:
                return False
    return True


def slack_identity_rhs(masses, lengths, slacks):
    """Evaluate exact slack identity RHS for x_1 with X_k = x_{k+1} - slacks[k-1]."""
    n = len(masses)
    d_opt, _ = length_hetero_overhang(masses, lengths)
    cum = [Fraction(0, 1)]
    for m in masses:
        cum.append(cum[-1] + Fraction(m))
    penalty = Fraction(slacks[n - 1])
    for k in range(1, n):
        penalty = penalty + fdiv(Fraction(masses[k]), cum[k + 1]) * Fraction(slacks[k - 1])
    return d_opt - penalty


def construct_slacked_deltas(masses, lengths, slacks):
    """Construct delta_k = m_k L_k/(2 M_k) - s_k + (M_{k-1}/M_k) s_{k-1}."""
    half = Fraction(1, 2)
    cum_prev = Fraction(0, 1)
    s_prev = Fraction(0, 1)
    deltas = []
    for m, length, s in zip(masses, lengths, slacks):
        m_f = Fraction(m)
        l_f = Fraction(length)
        s_f = Fraction(s)
        cum_curr = cum_prev + m_f
        d_k = half * fdiv(m_f * l_f, cum_curr) - s_f + fdiv(cum_prev, cum_curr) * s_prev
        deltas.append(d_k)
        cum_prev = cum_curr
        s_prev = s_f
    return deltas


def run_all():
    thm1_ok = 0
    thm2_ok = 0
    gen_swap_ok = 0
    thm3_ok = 0
    table_ok = 0
    neg_ctrl = 0

    # 1. Theorem 1: Exact equilibrium, contact, and constructive slack identity across N=20..31
    for n in range(20, 32):
        schedules = [
            ([Fraction(1, 1) for _ in range(n)], [Fraction(k, 1) for k in range(1, n + 1)]),
            ([Fraction(k, 1) for k in range(1, n + 1)], [Fraction(n + 1 - k, 1) for k in range(1, n + 1)]),
            ([Fraction(k, 1) for k in range(1, n + 1)], [Fraction(k, 1) for k in range(1, n + 1)]),
            ([Fraction(2 ** (k - 1), 1) for k in range(1, n + 1)], [Fraction(1, 2 ** (k - 1)) for k in range(1, n + 1)]),
        ]
        for m, l_vec in schedules:
            tot, d_vec = length_hetero_overhang(m, l_vec)
            if not check_equilibrium_and_contact(m, l_vec, d_vec):
                raise SystemExit(f"Equilibrium/contact failed at N={n}")
            if slack_identity_rhs(m, l_vec, [Fraction(0, 1)] * n) != tot:
                raise SystemExit(f"Zero-slack identity failed at N={n}")
            # Constructive arbitrary-slack check
            slacks = [fdiv(Fraction(1, 1), Fraction((k + 10) * 1000)) * l_vec[k - 1] for k in range(1, n + 1)]
            d_slacked = construct_slacked_deltas(m, l_vec, slacks)
            if not check_equilibrium_and_contact(m, l_vec, d_slacked, expected_slacks=slacks):
                raise SystemExit(f"Constructive slack equilibrium failed at N={n}")
            x1_actual = sum(d_slacked, Fraction(0, 1))
            x1_rhs = slack_identity_rhs(m, l_vec, slacks)
            if x1_actual != x1_rhs or not (x1_actual < tot):
                raise SystemExit(f"Constructive slack identity mismatch at N={n}")
            thm1_ok += 1

    # 1b. Two-block counterexample showing D_N is top-block reach, not max over all blocks
    # L1 = m1 = 1 (top), L2 = m2 = 2 (bottom), x1 = -1/6, x2 = 4/3, x3 = 0
    ce_m = [Fraction(1, 1), Fraction(2, 1)]
    ce_l = [Fraction(1, 1), Fraction(2, 1)]
    ce_x1 = Fraction(-1, 6)
    ce_x2 = Fraction(4, 3)
    ce_d2, _ = length_hetero_overhang(ce_m, ce_l)
    # Top block CoM equals left edge of lower block: x1 - L1/2 == x2 - L2
    c1 = ce_x1 - Fraction(1, 2) * ce_l[0]
    c2 = ce_x2 - Fraction(1, 2) * ce_l[1]
    X2 = fdiv(ce_m[0] * c1 + ce_m[1] * c2, ce_m[0] + ce_m[1])
    overlap = ce_x1 - (ce_x2 - ce_l[1])
    if c1 != ce_x2 - ce_l[1] or X2 != 0 or overlap <= 0 or not (ce_x2 > ce_d2):
        raise SystemExit("Two-block counterexample check failed")

    # 2. Theorem 2: Homogeneous-density adjacent-swap identity & top-two symmetry
    for n in range(20, 32):
        l_asc = [Fraction(k, 1) for k in range(1, n + 1)]
        l_desc = [Fraction(n + 1 - k, 1) for k in range(1, n + 1)]

        l_asc_swap12 = [l_asc[1], l_asc[0]] + l_asc[2:]
        d_asc, _ = length_hetero_overhang(l_asc, l_asc)
        d_asc_s12, _ = length_hetero_overhang(l_asc_swap12, l_asc_swap12)
        if d_asc != d_asc_s12:
            raise SystemExit(f"Top-two symmetry failed at N={n}")

        k_idx = divmod(n, 2)[0]
        l_swapped = list(l_desc)
        l_swapped[k_idx - 1], l_swapped[k_idx] = l_swapped[k_idx], l_swapped[k_idx - 1]
        d_desc, _ = length_hetero_overhang(l_desc, l_desc)
        d_swap, _ = length_hetero_overhang(l_swapped, l_swapped)

        s_prev = sum(l_desc[: k_idx - 1], Fraction(0, 1))
        x_val = l_desc[k_idx - 1]
        y_val = l_desc[k_idx]
        expected_diff = fdiv(
            s_prev * x_val * y_val * (x_val - y_val),
            2 * (s_prev + x_val) * (s_prev + x_val + y_val) * (s_prev + y_val),
        )
        if d_desc - d_swap != expected_diff or not (d_desc > d_asc):
            raise SystemExit(f"Adjacent-swap identity failed at N={n}")
        thm2_ok += 1

        # General (m, L) adjacent-swap identity (Remark / Proposition)
        m_gen = [Fraction(k + 2, 1) for k in range(1, n + 1)]
        l_gen = [Fraction((n + 1 - k) * 3 + 1, 1) for k in range(1, n + 1)]
        m_swap = list(m_gen)
        l_gswap = list(l_gen)
        m_swap[k_idx - 1], m_swap[k_idx] = m_swap[k_idx], m_swap[k_idx - 1]
        l_gswap[k_idx - 1], l_gswap[k_idx] = l_gswap[k_idx], l_gswap[k_idx - 1]
        dg1, _ = length_hetero_overhang(m_gen, l_gen)
        dg2, _ = length_hetero_overhang(m_swap, l_gswap)
        a_prev = sum(m_gen[: k_idx - 1], Fraction(0, 1))
        mk, mk1 = m_gen[k_idx - 1], m_gen[k_idx]
        lk, lk1 = l_gen[k_idx - 1], l_gen[k_idx]
        expected_gdiff = fdiv(mk * mk1, 2 * (a_prev + mk + mk1)) * (
            fdiv(lk, a_prev + mk) - fdiv(lk1, a_prev + mk1)
        )
        if dg1 - dg2 != expected_gdiff:
            raise SystemExit(f"General (m,L) swap identity failed at N={n}")
        gen_swap_ok += 1

    # 3. Theorem 3: Total-length bound D_hom < L_tot/2 & uniform-mass asymmetry
    for n in range(20, 32):
        l_desc = [Fraction(n + 1 - k, 1) for k in range(1, n + 1)]
        d_desc, _ = length_hetero_overhang(l_desc, l_desc)
        l_tot = sum(l_desc, Fraction(0, 1))
        if not (d_desc < Fraction(1, 2) * l_tot):
            raise SystemExit(f"Total-length bound failed at N={n}")
        m_unif = [Fraction(1, 1)] * n
        l_swap12 = [l_desc[1], l_desc[0]] + l_desc[2:]
        du1, _ = length_hetero_overhang(m_unif, l_desc)
        du2, _ = length_hetero_overhang(m_unif, l_swap12)
        if du1 - du2 != fdiv(l_desc[0] - l_desc[1], Fraction(4, 1)):
            raise SystemExit(f"Uniform-mass top-two asymmetry failed at N={n}")
        thm3_ok += 1

    # Geometric decreasing lengths: L_k = 2^(-(k-1)) converges strictly below 1 (D_50 ~ 0.606695)
    l_geodec = [fdiv(Fraction(1, 1), Fraction(2 ** (k - 1), 1)) for k in range(1, 51)]
    d_geodec, _ = length_hetero_overhang(l_geodec, l_geodec)
    if not (d_geodec < Fraction(1, 1)):
        raise SystemExit("Geometric decreasing bound failed")
    thm3_ok += 1

    # Exact Table 1 row assertions (6 decimal places, exact Fraction rounding)
    expected_table = {
        20: ("105.000000", "17.354641", "25.339623", "10.000000", "27.776266"),
        24: ("150.000000", "21.184042", "32.189574", "12.000000", "35.199477"),
        25: ("162.500000", "22.145580", "33.953279", "12.500000", "37.107456"),
        31: ("248.000000", "27.941505", "44.909937", "15.500000", "48.935923"),
    }
    for n, exp in expected_table.items():
        l_asc = [Fraction(k, 1) for k in range(1, n + 1)]
        l_desc = [Fraction(n + 1 - k, 1) for k in range(1, n + 1)]
        m_unif = [Fraction(1, 1)] * n
        half_tot = Fraction(1, 2) * sum(l_asc, Fraction(0, 1))
        d_ha, _ = length_hetero_overhang(l_asc, l_asc)
        d_hd, _ = length_hetero_overhang(l_desc, l_desc)
        d_ua, _ = length_hetero_overhang(m_unif, l_asc)
        d_ud, _ = length_hetero_overhang(m_unif, l_desc)
        got = (
            round_6dp_str(half_tot),
            round_6dp_str(d_ha),
            round_6dp_str(d_hd),
            round_6dp_str(d_ua),
            round_6dp_str(d_ud),
        )
        if got != exp:
            raise SystemExit(f"Table mismatch at N={n}: got {got}, expected {exp}")
        table_ok += 1

    # 4. Negative controls: perturbing top overhang breaks equilibrium
    for n in [20, 25, 31]:
        l_desc = [Fraction(n + 1 - k, 1) for k in range(1, n + 1)]
        _, d_vec = length_hetero_overhang(l_desc, l_desc)
        d_bad = list(d_vec)
        d_bad[0] = d_bad[0] + Fraction(1, 1000)
        if check_equilibrium_and_contact(l_desc, l_desc, d_bad):
            raise SystemExit(f"Negative control failed at N={n}")
        neg_ctrl += 1

    print(
        f"LENGTH_HETERO_PASS thm1={thm1_ok} thm2={thm2_ok} "
        f"gen_swap={gen_swap_ok} thm3={thm3_ok} table={table_ok} neg_ctrl={neg_ctrl}"
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print("usage: verify_release.py")
        sys.exit(2)
    run_all()
