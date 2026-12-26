from fractions import Fraction


def b_eff(h, b_hbm, beta):
    # 1 / B_eff = h / B_HBM + (1 - h) / B_HBF, where B_HBF = B_HBM / beta
    # => B_eff / B_HBM = 1 / (h + beta * (1 - h))
    return b_hbm / (h + beta * (Fraction(1, 1) - h))


def h_threshold(eta, beta):
    # Solve 1 / (h + beta*(1 - h)) >= eta  <=>  h*(beta - 1) >= beta - 1/eta
    return (beta - Fraction(1, 1) / eta) / (beta - Fraction(1, 1))


def compute():
    # Primary source: Park, An, ..., Joungho Kim (KAIST), IEEE CAL 25(2):259-262 (2026-07-01)
    # DOI: 10.1109/LCA.2026.3703982 (HBM-HBF-Centric Memory Pooling with Custom Base Die)
    b_hbm = Fraction(1, 1)    # Normalized HBM peak bandwidth = 1
    beta = Fraction(10, 1)    # HBM / HBF bandwidth ratio = 10:1
    eta = Fraction(1, 2)      # Target >= 50% of HBM peak bandwidth

    h_star = h_threshold(eta, beta)              # (10 - 2) / (10 - 1) = 8/9
    eff_at_star = b_eff(h_star, b_hbm, beta)     # Exactly 1/2
    eff_at_half = b_eff(Fraction(1, 2), b_hbm, beta)  # 2/11
    eff_at_80 = b_eff(Fraction(4, 5), b_hbm, beta)    # 5/14
    cliff_latency_mult = eff_at_star / eff_at_half    # (1/2)/(2/11) = 11/4 (2.75x slowdown)

    # Negative controls (3/3)
    # 1. Homogeneous HBM only (beta = 1) -> B_eff = B_HBM regardless of h
    nc1_ok = b_eff(Fraction(1, 5), b_hbm, Fraction(1, 1)) == b_hbm
    # 2. Below threshold h = 8/9 - 1/18 = 5/6 -> strictly below target eta = 1/2
    nc2_ok = b_eff(h_star - Fraction(1, 18), b_hbm, beta) < eta
    # 3. Complete HBM miss (h = 0) -> B_eff = B_HBM / beta = 1/10
    nc3_ok = b_eff(Fraction(0, 1), b_hbm, beta) == Fraction(1, 10)

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        h_star == Fraction(8, 9)
        and eff_at_star == eta
        and eff_at_half == Fraction(2, 11)
        and eff_at_80 == Fraction(5, 14)
        and cliff_latency_mult == Fraction(11, 4)
        and neg_ok == 3
    ):
        raise SystemExit("STUDY_FAIL_085")

    return (
        f"STUDY_85_PASS giant_joungho_kim_hbm_hbf h_star={h_star} "
        f"eff_half={eff_at_half} eff_80={eff_at_80} "
        f"cliff_mult={cliff_latency_mult} negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
