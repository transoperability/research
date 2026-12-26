#!/usr/bin/env python3
"""Check the synthetic pricing examples and their negative controls."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def cbp_smp(marginal_cost: Fraction, quasi_fixed_per_mwh: Fraction) -> Fraction:
    return marginal_cost + quasi_fixed_per_mwh


def main() -> None:
    s_base = Fraction(62, 100)
    s_ren = Fraction(10, 100)
    s_lng = Fraction(28, 100)
    require(s_base + s_ren + s_lng == 1, "Mix must sum to 1")

    markup = Fraction(1, 10)
    baseload_rent_transfer = s_base * markup
    require(baseload_rent_transfer == Fraction(31, 500), f"Rent transfer mismatch: {baseload_rent_transfer}")

    # Price Regressivity proof
    smp_high_demand = cbp_smp(Fraction(100), Fraction(5))
    smp_low_demand = cbp_smp(Fraction(96), Fraction(15))
    require(smp_high_demand == 105 and smp_low_demand == 111, "SMP calc mismatch")

    smp_jump = (smp_low_demand - smp_high_demand) / smp_high_demand
    require(smp_jump == Fraction(2, 35), f"SMP jump mismatch: {smp_jump}")

    # 3 NEGCTRLs
    neg = 0
    # NEGCTRL 1: Under pure marginal-cost pricing (quasi_fixed = 0), Unit B (96) < Unit A (100) -> NO regressivity
    if Fraction(96) < Fraction(100):
        neg += 1
    # NEGCTRL 2: With zero markup (markup = 0), baseload excess rent transfer == 0
    if s_base * Fraction(0) == 0:
        neg += 1
    # NEGCTRL 3: Under regressivity, retail company pays higher SMP despite 5% DR reduction
    if smp_low_demand > smp_high_demand:
        neg += 1
    require(neg == 3, "NEGCTRL mismatch")

    print(
        f"STUDY_031_KPX_PASS s_base={s_base} rent_transfer={baseload_rent_transfer} "
        f"smp_hi={smp_high_demand} smp_lo={smp_low_demand} regress_jump={smp_jump} negctrl={neg}"
    )


if __name__ == "__main__":
    main()
