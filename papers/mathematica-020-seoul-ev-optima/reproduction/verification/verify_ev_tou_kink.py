#!/usr/bin/env python3
"""Exact rational verifier for the depot time-of-use charging kink.

Model: a depot with M chargers and an off-peak window of W_off hours offers
K_off = M * W_off off-peak charger-hours; each of N buses needs tau hours.
  - For N <= N* = K_off / tau the bill is C(N) = N * tau * c_off.
  - For N > N* the spillover (N * tau - K_off) is charged at c_peak, so the
    marginal cost jumps by the exact factor r = c_peak / c_off and the average
    follows C(N)/N = tau * c_off * (1 + (r - 1) * max(0, 1 - N*/N)).
Benchmark instance: M = 40, W_off = 6 h, tau = 6/5 h (72 min), K_off = 240,
N* = 200, c_off = 100 and c_peak = 250 currency units per charger-hour, r = 5/2.
  - N = 200: average 120, no spillover.
  - N = 250: peak share 1/5, average 156 (+3/10), the 201st bus costs 5/2 times the 200th.

Standard library only; every quantity is a Fraction; no assert statement and no
floating-point comparison -- every check raises RuntimeError on a mismatch.
"""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def fleet_charging_cost(n_bus: int, m_chargers: int, w_off: Fraction, tau: Fraction, c_off: Fraction, c_peak: Fraction):
    cap_off = Fraction(m_chargers) * w_off
    n_star = cap_off / tau
    demand = Fraction(n_bus) * tau
    if demand <= cap_off:
        total = demand * c_off
        spill_frac = Fraction(0)
    else:
        spill = demand - cap_off
        total = cap_off * c_off + spill * c_peak
        spill_frac = spill / demand
    return total, total / Fraction(n_bus), n_star, spill_frac


def main() -> None:
    m_ch = 40
    w_off = Fraction(6)
    tau = Fraction(6, 5)
    c_off = Fraction(100)
    c_peak = Fraction(250)

    t200, avg200, n_star, sp200 = fleet_charging_cost(200, m_ch, w_off, tau, c_off, c_peak)
    t250, avg250, _, sp250 = fleet_charging_cost(250, m_ch, w_off, tau, c_off, c_peak)
    t201, _, _, _ = fleet_charging_cost(201, m_ch, w_off, tau, c_off, c_peak)
    t199, _, _, _ = fleet_charging_cost(199, m_ch, w_off, tau, c_off, c_peak)

    require(n_star == 200, f"Threshold N* mismatch: {n_star}")
    require(sp200 == 0 and avg200 == 120, "N=200 mismatch")
    require(sp250 == Fraction(1, 5) and avg250 == 156, f"N=250 mismatch: sp={sp250}, avg={avg250}")

    avg_jump = (avg250 - avg200) / avg200
    mc_before = t200 - t199
    mc_after = t201 - t200
    mc_ratio = mc_after / mc_before

    require(avg_jump == Fraction(3, 10), f"Avg jump mismatch: {avg_jump}")
    require(mc_before == 120 and mc_after == 300 and mc_ratio == Fraction(5, 2), "MC jump mismatch")

    # Two parameter changes of Proposition 2 and one comparison for convexity.
    controls = 0
    # (a) Flat tariff (c_peak == c_off) removes the kink: the 201st bus costs what the 200th cost.
    tf201, _, _, _ = fleet_charging_cost(201, m_ch, w_off, tau, c_off, c_off)
    tf200, _, _, _ = fleet_charging_cost(200, m_ch, w_off, tau, c_off, c_off)
    if (tf201 - tf200) == mc_before:
        controls += 1
    # (b) M = 50 chargers move N* to 250 and leave 250 buses fully off peak.
    _, avg250_m50, n_star_50, sp250_m50 = fleet_charging_cost(250, 50, w_off, tau, c_off, c_peak)
    if n_star_50 == 250 and sp250_m50 == 0 and avg250_m50 == 120:
        controls += 1
    convex = 0
    # (c) C(200) < (C(150) + C(250)) / 2.
    t150, _, _, _ = fleet_charging_cost(150, m_ch, w_off, tau, c_off, c_peak)
    if t200 < (t150 + t250) / Fraction(2):
        convex += 1
    require(controls == 2, "Controls mismatch")
    require(convex == 1, "Convexity check mismatch")

    print(
        f"EV_TOU_KINK_PASS n_star={n_star} sp250={sp250} avg200={avg200} avg250={avg250} "
        f"avg_jump={avg_jump} mc_ratio={mc_ratio} controls={controls} convex={convex}"
    )


if __name__ == "__main__":
    main()
