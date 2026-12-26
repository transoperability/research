#!/usr/bin/env python3
"""Check exact finite examples of coverage under cyclic windows."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def exact_miss_probability_24h(blind_hours: Fraction, tau_p: Fraction) -> Fraction:
    # Anomaly interval [t0, t0 + tau_p) mod 24 is completely missed iff [t0, t0 + tau_p) subseteq [0, blind_hours)
    # Wait: t0 in [0, blind_hours - tau_p] (for tau_p < blind_hours) has measure (blind_hours - tau_p) out of 24!
    if tau_p >= blind_hours:
        return Fraction(0)
    return (blind_hours - tau_p) / Fraction(24)


def verify_discrete_grid_exactness(blind_hours: int, tau_p: int, subdiv: int = 12) -> Fraction:
    # Verify on fine 24*subdiv circular time grid that exact missed fraction equals (blind - tau_p)/24
    total = 24 * subdiv
    blind_len = blind_hours * subdiv
    anom_len = tau_p * subdiv
    missed = 0
    for t0 in range(total):
        # Midpoint-sampled interval [t0 + 1/2, t0 + 1/2 + anom_len) mod total inside [0, blind_len)
        all_in_blind = True
        for dt in range(anom_len + 1):
            pos2 = (2 * ((t0 + dt) % total)) + 1
            if pos2 >= 2 * blind_len:
                all_in_blind = False
                break
        if all_in_blind:
            missed += 1
    return Fraction(missed, total)


def main() -> None:
    # 1. Full 3-station operation: blind_hours = 0 -> P_miss == 0 for all tau_p > 0
    for tau in (1, 2, 4, 6):
        require(exact_miss_probability_24h(Fraction(0), Fraction(tau)) == 0, "Full 3-station must have 0 miss")

    # 2. 1-station outage: blind_hours = 8h
    # Check tau_p = 2h (Earth-mass planet): P_miss = 6/24 = 1/4 (25%)
    p_earth = exact_miss_probability_24h(Fraction(8), Fraction(2))
    g_earth = verify_discrete_grid_exactness(8, 2)
    require(p_earth == Fraction(1, 4) and g_earth == p_earth, f"Earth anomaly mismatch: {p_earth} vs {g_earth}")

    # Check tau_p = 4h (Neptune-mass planet): P_miss = 4/24 = 1/6 (16.67%)
    p_nep = exact_miss_probability_24h(Fraction(8), Fraction(4))
    g_nep = verify_discrete_grid_exactness(8, 4)
    require(p_nep == Fraction(1, 6) and g_nep == p_nep, f"Neptune anomaly mismatch: {p_nep} vs {g_nep}")

    # Check primary microlensing event (tau_event = 24h >= 8h): P_miss = 0
    p_prim = exact_miss_probability_24h(Fraction(8), Fraction(24))
    g_prim = verify_discrete_grid_exactness(8, 24)
    require(p_prim == 0 and g_prim == 0, "Primary event must never be 100% missed")

    # 3. 2-station outage (16h blind): Earth-mass miss jumps to 14/24 = 7/12 (58.33%)
    p_earth_2out = exact_miss_probability_24h(Fraction(16), Fraction(2))
    require(p_earth_2out == Fraction(7, 12), "2-station outage mismatch")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: Longer anomaly strictly cannot increase miss rate
    if p_nep <= p_earth:
        neg += 1
    # NEGATIVE_CONTROL 2: Event >= 8h cannot have positive complete-miss rate under 1-station outage
    if exact_miss_probability_24h(Fraction(8), Fraction(8)) == 0:
        neg += 1
    # NEGATIVE_CONTROL 3: Mutating blind window from 8h to 0h collapses Earth-mass miss to 0
    if exact_miss_probability_24h(Fraction(0), Fraction(2)) == 0:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_015_KMTNET_PASS full_miss=0 earth_1out={p_earth} neptune_1out={p_nep} "
        f"primary_1out={p_prim} earth_2out={p_earth_2out} negative_control={neg}"
    )


if __name__ == "__main__":
    main()
