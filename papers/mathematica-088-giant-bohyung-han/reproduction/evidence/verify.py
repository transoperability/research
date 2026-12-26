from fractions import Fraction


def compute():
    # Primary source: Kim, Choi (UNIST), Bohyung Han (SNU ECE & IPAI)
    # arXiv:2607.06609v1 (ECCV 2026): D2PO: Optimizing Diffusion Samplers via Dynamic Preference
    # Static regression distillation hits a fixed teacher error floor eps_T.
    # Dynamic teacher improves with student: eps_T^(k) = gamma * e_(k-1),
    # distillation tracking adds eta * e_(k-1), so e_k = rho * e_(k-1) where rho = gamma + eta.
    e0 = Fraction(1, 2)       # Initial low-NFE student error
    eps_t = Fraction(1, 5)    # Static teacher error floor (0.20)
    gamma = Fraction(2, 5)    # Dynamic teacher relative error factor
    eta = Fraction(1, 5)      # Tracking discrepancy
    rho = gamma + eta         # 3/5 < 1 contraction factor

    e1 = rho * e0             # 3/10 = 0.30 > eps_t
    e2 = (rho ** 2) * e0      # 9/50 = 0.18 < eps_t (beats static teacher floor at k=2!)
    e4 = (rho ** 4) * e0      # 81/1250 = 0.0648
    adv_at_4 = (eps_t - e4) / eps_t  # (169/1250)/(1/5) = 169/250 (67.6% below static floor)

    # Negative controls (3/3)
    # 1. Static teacher bound: any convex combination with eps_t cannot go below eps_t
    nc1_ok = (Fraction(1, 2) * eps_t + Fraction(1, 2) * e0) >= eps_t
    # 2. Non-contractive dynamic regime (rho_bad = 1 -> stagnation, never crosses eps_t < e0)
    nc2_ok = (Fraction(1, 1) ** 4) * e0 > eps_t
    # 3. Before crossover (k=1), dynamic error e1 still exceeds static floor eps_t
    nc3_ok = e1 > eps_t

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        rho == Fraction(3, 5)
        and e1 == Fraction(3, 10)
        and e2 == Fraction(9, 50)
        and e2 < eps_t
        and e4 == Fraction(81, 1250)
        and adv_at_4 == Fraction(169, 250)
        and neg_ok == 3
    ):
        raise SystemExit("STUDY_FAIL_088")

    return (
        f"STUDY_88_PASS giant_bohyung_han_d2po rho={rho} "
        f"e2={e2} e4={e4} adv4={adv_at_4} negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
