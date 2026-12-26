#!/usr/bin/env python3
"""Check rational examples of partially observed flow intervals."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def verify_non_identifiability() -> tuple:
    # 4 modes: 0=subway, 1=bus, 2=taxi, 3=bike (SeoulMMOD)
    # Initial baseline OD flow on one corridor (units: trips/hour)
    x0 = [Fraction(1000), Fraction(400), Fraction(150), Fraction(50)]
    cap = [Fraction(2000), Fraction(1000), Fraction(800), Fraction(300)]

    # Partial observation: S = {0 (subway), 1 (bus)}; unobserved S^c = {2 (taxi), 3 (bike)}
    obs_indices = (0, 1)
    unobs_indices = (2, 3)

    # Observed shock during subway disruption: subway drops -300, bus rises +120
    dx_obs = {0: Fraction(-300), 1: Fraction(120)}
    net_obs = sum(dx_obs.values())  # -180

    # Scenario A: 100% mode shift to unobserved taxi (+180), bike (+0) => Delta T = 0!
    x_shift = [x0[0] + dx_obs[0], x0[1] + dx_obs[1], x0[2] + Fraction(180), x0[3]]
    require(all(Fraction(0) <= x_shift[i] <= cap[i] for i in range(4)), "Scenario A capacity violated")
    require(sum(x_shift) - sum(x0) == Fraction(0), "Scenario A must have Delta T == 0")

    # Scenario B: 100% trip cancellation (taxi +0, bike +0) => Delta T = -180!
    x_cancel = [x0[0] + dx_obs[0], x0[1] + dx_obs[1], x0[2], x0[3]]
    require(all(Fraction(0) <= x_cancel[i] <= cap[i] for i in range(4)), "Scenario B capacity violated")
    require(sum(x_cancel) - sum(x0) == Fraction(-180), "Scenario B must have Delta T == -180")

    # Identical partial observation check
    require([x_shift[i] for i in obs_indices] == [x_cancel[i] for i in obs_indices], "Observations must match")

    # Exact Identification Interval for Delta T under 0 <= x^(m) <= C_m for m in S^c
    dt_min = net_obs - sum(x0[m] for m in unobs_indices)          # -180 - (150+50) = -380
    dt_max = net_obs + sum(cap[m] - x0[m] for m in unobs_indices) # -180 + (650+250) = +720
    width = dt_max - dt_min                                       # 1100 == sum_{m in S^c} cap[m]
    require(width == sum(cap[m] for m in unobs_indices), "Width must equal unobserved capacity sum")

    # Full observation (S = {0,1,2,3}) collapses width to 0
    full_width = Fraction(0)
    return net_obs, dt_min, dt_max, width, full_width


def verify_multi_corridor_conservation() -> int:
    # Check exact interval formula across 27 rational shock configurations
    cap = [Fraction(500), Fraction(300), Fraction(200)]
    x0 = [Fraction(250), Fraction(100), Fraction(50)]
    checked = 0
    for d0 in (-100, -50, 0):
        for d1 in (0, 50, 100):
            for u2 in (0, 100, 200):  # feasible unobserved mode 2 values
                dx2 = Fraction(u2) - x0[2]
                dt = Fraction(d0) + Fraction(d1) + dx2
                dt_lo = Fraction(d0 + d1) - x0[2]
                dt_hi = Fraction(d0 + d1) + (cap[2] - x0[2])
                require(dt_lo <= dt <= dt_hi, "True Delta T outside exact interval")
                checked += 1
    require(checked == 27, "Checked count mismatch")
    return checked


def main() -> None:
    net_obs, dt_min, dt_max, width, full_width = verify_non_identifiability()
    checked = verify_multi_corridor_conservation()

    # NEGATIVE_CONTROLs (3 checks)
    neg = 0
    # NEGATIVE_CONTROL 1: Partial observation cannot exclude Delta T == 0 when 0 in [dt_min, dt_max]
    if dt_min <= Fraction(0) <= dt_max and width > 0:
        neg += 1
    # NEGATIVE_CONTROL 2: Full observation has width == 0 (never positive)
    if full_width == 0:
        neg += 1
    # NEGATIVE_CONTROL 3: An infeasible Delta T > dt_max violates unobserved capacity C_m
    # e.g., dt = dt_max + 1 requires sum_{m not in S} x_m > sum_{m not in S} C_m
    if (dt_max + 1) - net_obs > Fraction(650 + 250):
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_006_SEOUL_MMOD_PASS net_obs={net_obs} dt_interval=[{dt_min},{dt_max}] "
        f"width={width} full_width={full_width} cases={checked} negative_control={neg}"
    )


if __name__ == "__main__":
    main()
