from fractions import Fraction


def err(r, alpha, lam):
    return alpha * r + lam * ((Fraction(1, 1) - r) ** 2)


def compute():
    # Primary source: Lee, Ko, Kim (Yonsei), Park (Dankook Univ., Yongin)
    # arXiv:2508.12833v2 (2025-12-23): Storage-Aware Learning with Compressed Data (JPEG)
    # Fixed storage budget B: E_var(r) = alpha * r + lam * (1 - r)^2
    # where r = s(q)/s0 in (0, 1], N(q) = N0 / r, alpha = A / N0.
    alpha = Fraction(1, 5)
    lam = Fraction(1, 4)

    # Exact algebraic optimum via completing the square:
    # r* = 1 - alpha / (2 * lam) = 1 - (1/5)/(1/2) = 3/5
    r_star = Fraction(1, 1) - alpha / (2 * lam)
    e_star = err(r_star, alpha, lam)         # (1/5)*(3/5) + (1/4)*(4/25) = 4/25
    e_raw = err(Fraction(1, 1), alpha, lam)  # r = 1 (uncompressed) -> 1/5 = 5/25
    e_min = err(Fraction(0, 1), alpha, lam)  # r -> 0 (extreme compression) -> 1/4

    gain_vs_raw = (e_raw - e_star) / e_raw   # (1/25)/(1/5) = 1/5 (20% error reduction)
    gain_vs_min = (e_min - e_star) / e_min   # (9/100)/(1/4) = 9/25 (36% error reduction)
    sample_mult = Fraction(1, 1) / r_star    # 5/3x more training samples under fixed B

    # Negative controls (3/3)
    # 1. Sample-scarce / mild-distortion regime (alpha >= 2*lam, e.g., alpha=1/2, lam=1/5):
    # r* = 1 - alpha/(2*lam) <= 0, so E_var(r) is strictly increasing on [0, 1] (no interior minimum)
    nc1_r_unc = Fraction(1, 1) - Fraction(1, 2) / (2 * Fraction(1, 5))  # -1/4 <= 0
    nc1_ok = (
        nc1_r_unc <= Fraction(0, 1)
        and err(Fraction(0, 1), Fraction(1, 2), Fraction(1, 5))
        < err(Fraction(1, 2), Fraction(1, 2), Fraction(1, 5))
        < err(Fraction(1, 1), Fraction(1, 2), Fraction(1, 5))
    )
    # 2. Infinite samples limit (alpha = 0) -> r* = 1 (no reason to compress)
    nc2_ok = (Fraction(1, 1) - Fraction(0, 1) / (2 * lam)) == Fraction(1, 1)
    # 3. Strict convexity check: neighbors r* +/- 1/10 give strictly higher error
    nc3_ok = (
        err(r_star - Fraction(1, 10), alpha, lam) > e_star
        and err(r_star + Fraction(1, 10), alpha, lam) > e_star
    )

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        r_star == Fraction(3, 5)
        and e_star == Fraction(4, 25)
        and gain_vs_raw == Fraction(1, 5)
        and gain_vs_min == Fraction(9, 25)
        and sample_mult == Fraction(5, 3)
        and neg_ok == 3
    ):
        raise SystemExit("STUDY_FAIL_084")

    return (
        f"STUDY_84_PASS yongin_dankook_jpeg r_star={r_star} "
        f"sample_mult={sample_mult} e_star={e_star} "
        f"gain_raw={gain_vs_raw} gain_extreme={gain_vs_min} negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
