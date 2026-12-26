from fractions import Fraction


def compute():
    # Primary source: Zhao & Bang (2026), Energies 19(16):3807, DOI: 10.3390/en19163807
    # Saemangeum seawall inner-side wind-farm re-planning
    cap_base = Fraction(992, 10)   # 99.2 MW public proxy baseline
    cap_new = Fraction(132, 1)     # 132 MW (20 turbines)
    cap_ratio = cap_new / cap_base # 165/124 (+41/124 = +33.0645%)

    # Reported aggregate ratios in abstract:
    # +33.1% capacity, +43.4% total modeled energy, +7.8% energy per MW
    rep_cap_mult = Fraction(1331, 1000)
    rep_eff_mult = Fraction(1078, 1000)
    rep_energy_prod = rep_cap_mult * rep_eff_mult  # 717409/500000

    # Non-leap 2019 calendar partition: 5088 valid Jan-Jul hours, 3672 Aug-Dec hours
    held_hours = Fraction(5088, 1)
    miss_hours = Fraction(3672, 1)
    annual_hours = Fraction(8760, 1)
    held_cov = held_hours / annual_hours  # 212/365
    miss_cov = miss_hours / annual_hours  # 153/365
    amp_factor = Fraction(1, 1) / miss_cov  # 365/153

    # Exact period denominators (MWh) and capacity factors for 132 MW layout
    denom_2018_mwh = cap_new * annual_hours  # 1,156,320 MWh
    denom_obs_mwh = cap_new * held_hours     # 671,616 MWh
    denom_miss_mwh = cap_new * miss_hours    # 484,704 MWh

    e_2018_mwh = Fraction(288700, 1)         # 288.7 GWh
    e_obs_mwh = Fraction(159000, 1)          # 159.0 GWh
    y_2018 = e_2018_mwh / denom_2018_mwh     # 14435/57816 (~24.9671%)
    y_obs = e_obs_mwh / denom_obs_mwh        # 125/528 (~23.6742%, reported 23.7%)

    # Physical annual bounds [y_min, y_max] = [0, 1]
    y_ann_min = held_cov * y_obs             # 1325/9636 (~13.7505%)
    y_ann_max = y_ann_min + miss_cov         # 26821/48180 (~55.6683%)

    # Aug-Dec capacity factor required to match E_2018 = 288.7 GWh
    e_miss_match_mwh = e_2018_mwh - e_obs_mwh  # 129,700 MWh (129.7 GWh)
    y_miss_match = e_miss_match_mwh / denom_miss_mwh  # 32425/121176 (~26.7586%)

    # Example 4(2): 5% annual shortfall relative to exact y_obs = 125/528
    alpha = Fraction(1, 20)        # 5% total annualized cost reduction
    factor_5pct = Fraction(1, 1) - amp_factor * alpha  # 539/612
    y_miss_5pct_obs = factor_5pct * y_obs              # 6125/29376 (~20.850354%)
    e_miss_5pct_obs_gwh = y_miss_5pct_obs * denom_miss_mwh / 1000  # 1617/16 = 101.0625 GWh

    # 5% annual shortfall relative to E_2018 = 288.7 GWh
    e_miss_5pct_2018_mwh = Fraction(19, 20) * e_2018_mwh - e_obs_mwh  # 115,265 MWh
    y_miss_5pct_2018 = e_miss_5pct_2018_mwh / denom_miss_mwh          # 115265/484704 (~23.7805%)

    # Dual-Pareto LCOE reversal ratio: (1 - alpha) / (1 - delta)
    delta_mild = Fraction(1, 25)   # 4% wind drop -> net gain
    delta_severe = Fraction(1, 10) # 10% wind drop -> LCOE worsens

    lcoe_ratio_mild = (Fraction(1, 1) - alpha) / (Fraction(1, 1) - delta_mild)      # 95/96
    lcoe_ratio_severe = (Fraction(1, 1) - alpha) / (Fraction(1, 1) - delta_severe)  # 19/18
    lcoe_ratio_tie = (Fraction(1, 1) - alpha) / (Fraction(1, 1) - alpha)            # 1

    # Negative controls (3/3)
    nc1_ok = (Fraction(1, 1) / (Fraction(1, 1) - delta_mild)) > Fraction(1, 1)
    nc2_ok = lcoe_ratio_tie == Fraction(1, 1)
    nc3_ok = lcoe_ratio_severe > Fraction(1, 1)
    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        cap_ratio == Fraction(165, 124)
        and held_cov == Fraction(212, 365)
        and miss_cov == Fraction(153, 365)
        and amp_factor == Fraction(365, 153)
        and y_2018 == Fraction(14435, 57816)
        and y_obs == Fraction(125, 528)
        and y_ann_min == Fraction(1325, 9636)
        and y_ann_max == Fraction(26821, 48180)
        and y_miss_match == Fraction(32425, 121176)
        and factor_5pct == Fraction(539, 612)
        and y_miss_5pct_obs == Fraction(6125, 29376)
        and e_miss_5pct_obs_gwh == Fraction(1617, 16)
        and y_miss_5pct_2018 == Fraction(115265, 484704)
        and lcoe_ratio_mild == Fraction(95, 96)
        and lcoe_ratio_severe == Fraction(19, 18)
        and neg_ok == 3
    ):
        raise SystemExit("WIND_HOLDOUT_FAIL")

    return (
        f"WIND_HOLDOUT_PASS saemangeum_wind cap_ratio={cap_ratio} "
        f"held_cov={held_cov} y_obs={y_obs} y_miss_match={y_miss_match} "
        f"y_miss_5pct_obs={y_miss_5pct_obs} lcoe_mild={lcoe_ratio_mild} "
        f"lcoe_severe={lcoe_ratio_severe} prod_check={rep_energy_prod} negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
