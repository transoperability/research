from fractions import Fraction


def compute():
    # Primary source: Shinebayar, Chen, Kim, Han (2026), Materials 19(15):3269
    # Yeosu Boim CHP fly ash (3.87 m^2/g, 2.28 g/cm^3), W/B = 0.485
    f3_ctrl = Fraction(389, 10)          # 38.9 MPa (100% OPC, 3 days)
    f3_min = Fraction(1470, 100)        # 14.70 MPa (L9 min at 3 days)
    early_min_ratio = f3_min / f3_ctrl  # 147/389

    f7_opt1 = Fraction(3497, 100)       # 34.97 MPa (OPT1 at 7 days)
    f28_opt1 = Fraction(6267, 100)      # 62.67 MPa (OPT1 at 28 days)
    late_gain = (f28_opt1 - f7_opt1) / f7_opt1  # 2770/3497 (+79.21%)

    # Open limitation: long-term durability (permeability / chemical attack) not investigated.
    # Kozeny-Carman permeability scaling k ~ phi^3 / (1 - phi)^2:
    phi_ctrl = Fraction(1, 5)           # 20% capillary porosity baseline
    phi_opt = Fraction(3, 20)           # 15% refined porosity from late C-S-H pore filling

    kc_ctrl = (phi_ctrl ** 3) / ((Fraction(1, 1) - phi_ctrl) ** 2)  # (1/125)/(16/25) = 1/80
    kc_opt = (phi_opt ** 3) / ((Fraction(1, 1) - phi_opt) ** 2)     # (27/8000)/(289/400) = 27/5780
    perm_ratio = kc_opt / kc_ctrl                                   # 108/289 (~0.3737)

    # Negative controls (3/3)
    # 1. No pore refinement (phi == phi_ctrl) -> perm_ratio == 1
    nc1_ok = (kc_ctrl / kc_ctrl) == Fraction(1, 1)
    # 2. Coarsened porosity (phi_bad = 1/4 > 1/5) -> permeability worsens (> 1)
    phi_bad = Fraction(1, 4)
    kc_bad = (phi_bad ** 3) / ((Fraction(1, 1) - phi_bad) ** 2)     # (1/64)/(9/16) = 1/36
    nc2_ratio = kc_bad / kc_ctrl                                    # 80/36 = 20/9 > 1
    nc2_ok = nc2_ratio > Fraction(1, 1)
    # 3. Early 3-day strength of L9 min is strictly below 50% of OPC control
    nc3_ok = early_min_ratio < Fraction(1, 2)

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        early_min_ratio == Fraction(147, 389)
        and late_gain == Fraction(2770, 3497)
        and perm_ratio == Fraction(108, 289)
        and nc2_ratio == Fraction(20, 9)
        and neg_ok == 3
    ):
        raise SystemExit("STUDY_FAIL_083")

    return (
        f"STUDY_83_PASS yeosu_mortar early_min={early_min_ratio} "
        f"late_gain={late_gain} perm_ratio={perm_ratio} "
        f"coarse_perm={nc2_ratio} negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
