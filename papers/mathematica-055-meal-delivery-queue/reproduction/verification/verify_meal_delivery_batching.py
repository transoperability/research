#!/usr/bin/env python3
"""Independent exact rational verifier of fixed-tour meal-delivery batching.
Proves & verifies with exact Fraction arithmetic:
  Per arXiv:2408.01047v2, Sec. 3.3, Eq. (2) (v1, Sec. 3.2, Eq. (6); n_k-batching via microhubs):
    - Batch-accumulation wait for batch size n at Poisson order arrival rate delta: W_batch(n) = (n - 1) / (2 * delta).
  Weng and Yu (arXiv:2109.14156v1) do not state this formula: their Q1/Q2 are a food-processing
  queue and a waiting queue of prepared food, with riders as negative arrivals, and no order batching.
    - Single-order rider round-trip = tau_1 = 12 min; 2-order batch tour = tau_2 = 18 min (saving 6 min/2-orders = 3 min/order).
  Exact Demand-Regime Crossover Theorem:
    1) Peak dinner rush (delta = 1 order/min):
       Batch wait W_batch(2) = 1 / 2 = 0.5 min << 3 min/order rider-service saving!
       Rider-hour efficiency gain = 24 / 18 = 4/3 (+33.3% effective rider capacity).
    2) Off-peak late night (delta = 1/20 order/min):
       Batch wait W_batch(2) = 1 / (2 * 1/20) = 10 min >> 3 min/order rider saving!
       Exact crossover arrival rate where W_batch(2) == 3 min saving: delta* = 1/6 order/min (10 orders/hr)!
Zero third-party packages, zero assert, zero float comparisons.
"""

from fractions import Fraction
import sys


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def batch_wait(n: int, delta: Fraction) -> Fraction:
    return Fraction(n - 1) / (Fraction(2) * delta)


def main() -> None:
    if len(sys.argv) > 1:
        print(f"ERROR: unsupported argument(s): {' '.join(sys.argv[1:])}", file=sys.stderr)
        raise SystemExit(2)
    tau1 = Fraction(12)
    tau2 = Fraction(18)
    saving_per_order = (Fraction(2) * tau1 - tau2) / Fraction(2)  # 3 min/order
    cap_gain_2 = (Fraction(2) * tau1) / tau2

    require(saving_per_order == 3, f"Saving mismatch: {saving_per_order}")
    require(cap_gain_2 == Fraction(4, 3), f"Cap gain mismatch: {cap_gain_2}")

    w_peak = batch_wait(2, Fraction(1))
    w_offpeak = batch_wait(2, Fraction(1, 20))
    delta_cross = Fraction(1) / (Fraction(2) * saving_per_order)

    require(w_peak == Fraction(1, 2), f"Peak batch wait mismatch: {w_peak}")
    require(w_offpeak == 10, f"Offpeak batch wait mismatch: {w_offpeak}")
    require(delta_cross == Fraction(1, 6), f"Crossover delta mismatch: {delta_cross}")
    require(batch_wait(2, delta_cross) == saving_per_order, "Crossover identity failed")

    # 3 INVALID_INPUTs
    neg = 0
    # INVALID_INPUT 1: Single-order dispatch (n=1) always has 0 batch-accumulation wait
    if batch_wait(1, Fraction(1, 20)) == 0:
        neg += 1
    # INVALID_INPUT 2: At peak (delta=1), batch wait (1/2) < saving (3); at off-peak (1/20), wait (10) > saving (3)
    if w_peak < saving_per_order < w_offpeak:
        neg += 1
    # INVALID_INPUT 3: At zero rider tour synergy (tau2 == 2*tau1 = 24), saving == 0 so batching NEVER beats single-order
    tau2_no_synergy = Fraction(24)
    saving_no_synergy = (Fraction(2) * tau1 - tau2_no_synergy) / Fraction(2)
    if saving_no_synergy == 0:
        try:
            Fraction(1) / (Fraction(2) * saving_no_synergy)
        except ZeroDivisionError:
            neg += 1
    require(neg == 3, "INVALID_INPUT mismatch")

    print(
        f"MEAL_DELIVERY_BATCHING_PASS cap_gain={cap_gain_2} save_ord={saving_per_order} "
        f"w_peak={w_peak} w_off={w_offpeak} delta_star={delta_cross} invalid_input={neg}"
    )


if __name__ == "__main__":
    main()
