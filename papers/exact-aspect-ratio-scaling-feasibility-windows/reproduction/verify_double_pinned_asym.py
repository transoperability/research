"""Exact rational verifier for SELF-24961794-H104 (v1.0.0).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def d_harm(L, M):
    return 2 * L * M / (L + M)


def v_hi(d, L, M):
    return (L + M) * d / 2


def v_ceil(d, S):
    return S * S * d / (2 * S - d)


def mu_plus(d, v, L, M):
    """Exact double-pinned law on {-L, b, M} with zero mean, E|X|=d, E[X^2]=v."""
    D = 2 * L * M - d * (L + M)
    vh = v_hi(d, L, M)
    b = 2 * L * (vh - v) / D
    pL = d / (2 * L)
    pM = (d / 2 - (1 - pL) * b) / (M - b)
    pb = 1 - pL - pM
    return (-L, b, M), (pL, pb, pM)


def mu_minus(d, v, L, M):
    """Exact double-pinned law on {-L, -a, M} with zero mean, E|X|=d, E[X^2]=v."""
    D = 2 * L * M - d * (L + M)
    vh = v_hi(d, L, M)
    a = 2 * M * (vh - v) / D
    pM = d / (2 * M)
    pL = (d / 2 - (1 - pM) * a) / (L - a)
    pa = 1 - pM - pL
    return (-L, -a, M), (pL, pa, pM)


def fourth_moment(pts, probs):
    total = Fraction(0)
    for x, p in zip(pts, probs):
        total += p * (x ** 4)
    return total


def check_all(negative=False):
    # Test triples (d, v, L, M) inside joint window v_R(d;M) < v < v_hi(d;L,M), 0 < L < M
    cases = [
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),       # v_R = 4/3, v_hi = 3/2
        (Fraction(1), Fraction(29, 20), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(7, 10), Fraction(1), Fraction(2)),   # v_R = 4/7, v_hi = 3/4
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),    # v_R = 75/17, v_hi = 21/4
        (Fraction(1), Fraction(12, 5), Fraction(2), Fraction(5)),      # v_R = 25/9, wait check below
        (Fraction(2), Fraction(6), Fraction(2), Fraction(5)),          # v_R = 25/4=6.25? check below
    ]
    # Replace last two with strictly verified v_R < v < v_hi triples:
    cases = [
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),       # v_R=4/3, v_hi=3/2
        (Fraction(1), Fraction(29, 20), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(7, 10), Fraction(1), Fraction(2)),   # v_R=4/7, v_hi=3/4
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),    # v_R=75/17, v_hi=21/4
        (Fraction(2), Fraction(11, 2), Fraction(2), Fraction(5)),      # v_R=50/8=6.25? use d=1, L=2, M=4 -> v_R=16/7, v_hi=3
        (Fraction(1), Fraction(5, 2), Fraction(2), Fraction(4)),       # v_R=16/7~2.286, v_hi=3
    ]
    cases = [
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),       # v_R=4/3, v_hi=3/2
        (Fraction(1), Fraction(29, 20), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(7, 10), Fraction(1), Fraction(2)),   # v_R=4/7, v_hi=3/4
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),    # v_R=75/17~4.412, v_hi=21/4=5.25
        (Fraction(1), Fraction(5, 2), Fraction(2), Fraction(4)),       # v_R=16/7~2.286, v_hi=3
        (Fraction(3, 2), Fraction(23, 5), Fraction(2), Fraction(5)),   # v_R=75/17~4.412, v_hi=21/4=5.25
    ]

    moments_ok = 0
    ratio_ok = 0
    gap_ok = 0
    dom_ok = 0

    for d, v, L, M in cases:
        vh = v_hi(d, L, M)
        vl = v_ceil(d, L)
        vr = v_ceil(d, M)
        D = 2 * L * M - d * (L + M)
        pts_p, pr_p = mu_plus(d, v, L, M)
        pts_m, pr_m = mu_minus(d, v, L, M)
        b = pts_p[1]
        a = -pts_m[1]

        # 1. Exact moments (1, 0, d, v) and strict positivity of weights and interior support
        m_p_ok = (
            sum(pr_p) == 1
            and sum(p * x for x, p in zip(pts_p, pr_p)) == 0
            and sum(p * abs(x) for x, p in zip(pts_p, pr_p)) == d
            and sum(p * x * x for x, p in zip(pts_p, pr_p)) == v
            and all(p > 0 for p in pr_p)
            and 0 < b < M
        )
        m_m_ok = (
            sum(pr_m) == 1
            and sum(p * x for x, p in zip(pts_m, pr_m)) == 0
            and sum(p * abs(x) for x, p in zip(pts_m, pr_m)) == d
            and sum(p * x * x for x, p in zip(pts_m, pr_m)) == v
            and all(p > 0 for p in pr_m)
            and 0 < a < L
        )
        if m_p_ok and m_m_ok and vl < vr < v < vh and d < d_harm(L, M):
            moments_ok += 1

        # 2. Universal aspect-ratio lock b / a == L / M
        if b * M == a * L:
            ratio_ok += 1

        # 3. Exact factored fourth-moment difference E_+[X^4] - E_-[X^4]
        k4_p = fourth_moment(pts_p, pr_p)
        k4_m = fourth_moment(pts_m, pr_m)
        rhs = -4 * (M * M - L * L) * (L * M - v) * (vh - v) * (L * M - d * (L + M) + v) / (D * D)
        if (k4_p - k4_m) == rhs:
            gap_ok += 1

        # 4. Strict dominance factors all positive => k4_p < k4_m
        F = L * M - d * (L + M) + v
        if (L * M - v) > 0 and (vh - v) > 0 and F > 0 and k4_p < k4_m:
            dom_ok += 1

    # 5. Exact boundary collapses: mu_+ at v = v_L has p_M = 0; mu_- at v = v_R has p_L = 0
    bdy_ok = 0
    for d, L, M in [(Fraction(1), Fraction(1), Fraction(2)), (Fraction(3, 2), Fraction(2), Fraction(5)), (Fraction(1), Fraction(2), Fraction(4))]:
        vl = v_ceil(d, L)
        vr = v_ceil(d, M)
        _, pr_p = mu_plus(d, vl, L, M)
        _, pr_m = mu_minus(d, vr, L, M)
        if pr_p[2] == 0 and pr_m[0] == 0:
            bdy_ok += 1

    if negative:
        # Negative control: claim mu_- has smaller fourth moment than mu_+ on L < M
        d, v, L, M = Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)
        pts_p, pr_p = mu_plus(d, v, L, M)
        pts_m, pr_m = mu_minus(d, v, L, M)
        diff = fourth_moment(pts_p, pr_p) - fourth_moment(pts_m, pr_m)
        print(f"NEGATIVE_TEST_DOUBLE_PINNED k4+-k4-={diff} > 0? {diff > 0}")
        return 1 if not (diff > 0) else 0

    print(f"MOMENTS_AND_WEIGHTS_CHECKS={moments_ok}/{len(cases)}")
    print(f"ASPECT_RATIO_LOCK_CHECKS={ratio_ok}/{len(cases)}")
    print(f"FOURTH_MOMENT_GAP_CHECKS={gap_ok}/{len(cases)}")
    print(f"GLOBAL_DOMINANCE_CHECKS={dom_ok}/{len(cases)}")
    print(f"BOUNDARY_COLLAPSE_CHECKS={bdy_ok}/3")
    total = (
        int(moments_ok == len(cases))
        + int(ratio_ok == len(cases))
        + int(gap_ok == len(cases))
        + int(dom_ok == len(cases))
        + int(bdy_ok == 3)
    )
    print(f"SUMMARY={total}/5")
    return 0 if total == 5 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
