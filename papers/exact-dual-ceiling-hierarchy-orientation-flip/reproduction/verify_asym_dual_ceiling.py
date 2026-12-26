"""Exact rational verifier for SELF-24961794-H103 (v1.0.1).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def d_harm(L, M):
    return 2 * L * M / (L + M)


def v_ceil(d, S):
    return S * S * d / (2 * S - d)


def v_hi(d, L, M):
    return (L + M) * d / 2


def g_3pt(d, v, S):
    a3 = 2 * v / d - S
    return d * (S ** 3 + a3 ** 3) / 2


def g_unpin(d, v):
    return v * v * (4 * v / (d * d) - 3)


def check_all(negative=False):
    # 1. Dual-ceiling ordering on asymmetric supports 0 < L < M, 0 < d < d_harm
    ceil_cases = [
        (Fraction(1, 2), Fraction(1), Fraction(2)),   # d < L < M
        (Fraction(1), Fraction(1), Fraction(2)),      # d = L (touches v_L = d^2)
        (Fraction(6, 5), Fraction(1), Fraction(2)),   # L < d < d_harm = 4/3
        (Fraction(3, 4), Fraction(2), Fraction(5)),   # d < L < M
        (Fraction(2), Fraction(2), Fraction(5)),      # d = L
        (Fraction(5, 2), Fraction(2), Fraction(5)),   # L < d < d_harm = 20/7
    ]
    order_ok = 0
    for d, L, M in ceil_cases:
        dh = d_harm(L, M)
        vl = v_ceil(d, L)
        vr = v_ceil(d, M)
        vh = v_hi(d, L, M)
        dl = vl - d * d
        dl_rhs = d * (L - d) ** 2 / (2 * L - d)
        drl = vr - vl
        drl_rhs = d * (M - L) * (2 * L * M - d * (L + M)) / ((2 * L - d) * (2 * M - d))
        dhr = vh - vr
        dhr_rhs = d * (2 * L * M - d * (L + M)) / (2 * (2 * M - d))
        dhl = vh - vl
        dhl_rhs = d * (2 * L * M - d * (L + M)) / (2 * (2 * L - d))
        lo_strict = (dl == 0) if (d == L) else (dl > 0)
        if (
            d < dh
            and (2 * L - d) > 0
            and dl == dl_rhs
            and lo_strict
            and drl == drl_rhs
            and drl > 0
            and dhr == dhr_rhs
            and dhr > 0
            and dhl == dhl_rhs
            and dhl > 0
        ):
            order_ok += 1

    # 2. Triple coalescence at harmonic endpoint d = d_harm(L, M)
    harm_pairs = [
        (Fraction(1), Fraction(2)),
        (Fraction(2), Fraction(5)),
        (Fraction(3), Fraction(4)),
        (Fraction(3, 2), Fraction(7, 2)),
    ]
    coalesce_ok = 0
    for L, M in harm_pairs:
        dh = d_harm(L, M)
        if (
            v_ceil(dh, L) == L * M
            and v_ceil(dh, M) == L * M
            and v_hi(dh, L, M) == L * M
            and dh < 2 * L
            and (2 * L - dh) == 2 * L * L / (L + M)
        ):
            coalesce_ok += 1

    # 3. Exact fourth-moment gap identities across regimes
    gap_cases = [
        (Fraction(1, 2), Fraction(2, 5), Fraction(1), Fraction(2)),    # v < v_L < v_R < v_hi
        (Fraction(1, 2), Fraction(3, 5), Fraction(1), Fraction(2)),    # v_L < v < v_R < v_hi
        (Fraction(1, 2), Fraction(7, 10), Fraction(1), Fraction(2)),   # v_L < v_R < v < v_hi
        (Fraction(1), Fraction(6, 5), Fraction(1), Fraction(2)),       # v_L=1 < v < v_R=4/3 < v_hi=3/2
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),       # v_R < v < v_hi
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),    # v_L < v_R < v < v_hi
    ]
    gap_ok = 0
    for d, v, L, M in gap_cases:
        vl = v_ceil(d, L)
        vr = v_ceil(d, M)
        vh = v_hi(d, L, M)
        gR3 = g_3pt(d, v, M)
        gL3 = g_3pt(d, v, L)
        gU = g_unpin(d, v)
        rl_rhs = 6 * v * (M - L) * (vh - v) / d
        ru_rhs = 3 * v * (2 * M - d) * (vr - v) / d
        lu_rhs = 3 * v * (2 * L - d) * (vl - v) / d
        if (gR3 - gL3) == rl_rhs and (gR3 - gU) == ru_rhs and (gL3 - gU) == lu_rhs:
            gap_ok += 1

    # 4. Exact boundary agreement at v = v_hi (gR3 == gL3 == d(L^3 + M^3)/2)
    hi_ok = 0
    for d, L, M in ceil_cases:
        vh = v_hi(d, L, M)
        g_expected = d * (L ** 3 + M ** 3) / 2
        if g_3pt(d, vh, M) == g_expected and g_3pt(d, vh, L) == g_expected:
            hi_ok += 1

    # 5. Strict advantage of shorter-endpoint pinning (gL3 < gR3) on v_L < v < v_hi
    adv_ok = 0
    test_adv = [
        (Fraction(1), Fraction(6, 5), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),
    ]
    for d, v, L, M in test_adv:
        if g_3pt(d, v, L) < g_3pt(d, v, M) and g_3pt(d, v, L) < g_unpin(d, v):
            adv_ok += 1


    # 6. Exact lower boundary v_min(d;L) and infeasibility of d^2 <= v < v_L for d > L
    def v_min(d, L):
        return d * d if d <= L else v_ceil(d, L)

    feas_ok = 0
    # Case (a): d = 6/5 > L = 1, M = 2, v = 29/20 in [d^2, v_L) is infeasible
    d_ex, L_ex, M_ex, v_ex = Fraction(6, 5), Fraction(1), Fraction(2), Fraction(29, 20)
    vl_ex = v_ceil(d_ex, L_ex)
    # Quadratic t^2 - (2v/d)t + v evaluated at S = L_ex is negative iff r_- < L_ex < r_+
    quad_at_L = L_ex * L_ex - (2 * v_ex / d_ex) * L_ex + v_ex
    # Also exact lower-boundary root at v = v_L is r_- = L_ex, r_+ = L_ex*d_ex/(2*L_ex - d_ex) <= M_ex
    r_plus_min = L_ex * d_ex / (2 * L_ex - d_ex)
    if (
        d_ex > L_ex
        and d_ex < d_harm(L_ex, M_ex)
        and d_ex * d_ex <= v_ex < vl_ex
        and quad_at_L > 0
        and (v_ex / d_ex) > L_ex  # vertex lies strictly right of L_ex => both roots > L_ex
        and v_min(d_ex, L_ex) == vl_ex == Fraction(3, 2)
        and L_ex < r_plus_min <= M_ex
    ):
        feas_ok += 1
    # Case (b): general check for L < d <= d_harm that v_min = v_L > d^2 and r_+ <= M
    for d, L, M in [
        (Fraction(6, 5), Fraction(1), Fraction(2)),
        (Fraction(4, 3), Fraction(1), Fraction(2)),
        (Fraction(5, 2), Fraction(2), Fraction(5)),
        (Fraction(20, 7), Fraction(2), Fraction(5)),
    ]:
        rp = L * d / (2 * L - d)
        if d > L and d <= d_harm(L, M) and v_min(d, L) == v_ceil(d, L) > d * d and L < rp <= M:
            feas_ok += 1
    feas_total = 5

    if negative:
        # Negative control: reverse orientation claiming g_3pt(M) < g_3pt(L) for L < M, v < v_hi
        d, v, L, M = Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)
        diff = g_3pt(d, v, M) - g_3pt(d, v, L)
        print(f"NEGATIVE_TEST_ORIENTATION_FLIP g3R-g3L={diff} < 0? {diff < 0}")
        return 1 if not (diff < 0) else 0

    print(f"DUAL_CEILING_ORDERING_CHECKS={order_ok}/{len(ceil_cases)}")
    print(f"HARMONIC_COALESCENCE_CHECKS={coalesce_ok}/{len(harm_pairs)}")
    print(f"FOURTH_MOMENT_GAP_CHECKS={gap_ok}/{len(gap_cases)}")
    print(f"UPPER_BOUNDARY_MATCH_CHECKS={hi_ok}/{len(ceil_cases)}")
    print(f"SHORTER_ENDPOINT_ADV_CHECKS={adv_ok}/{len(test_adv)}")
    print(f"DOMAIN_LOWER_BOUND_FEAS_CHECKS={feas_ok}/{feas_total}")
    total_pass = (
        int(order_ok == len(ceil_cases))
        + int(coalesce_ok == len(harm_pairs))
        + int(gap_ok == len(gap_cases))
        + int(hi_ok == len(ceil_cases))
        + int(adv_ok == len(test_adv))
        + int(feas_ok == feas_total)
    )
    print(f"SUMMARY={total_pass}/6")
    return 0 if total_pass == 6 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
