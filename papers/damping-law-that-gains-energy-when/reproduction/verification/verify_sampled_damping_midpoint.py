"""Exact rational verifier for sampled zero-order-hold damping and the causal
implicit midpoint torque rule on a single-joint inertia.

Checks:
  1. G1_midpoint_identity (2,700 grid cases):
     For I in {1/10, 1, 3}, k in {1, 50, 100}, h in {1/400, 1/20, 1},
     d in {0, 2, 3, 100}, q in {-2..2}, v in {-2..2}, verifies:
       - strictly positive denominator 1 + k*h^2/(4*I) + d*h/(2*I) > 0,
       - midpoint relation u = -k*(q + Q)/2 - d*(v + V)/2,
       - exact energy balance E(Q, V) - E(q, v) = -h * d * w^2 <= 0,
       - exact conservation E(Q, V) = E(q, v) when d = 0.
  2. G2_start_rest_counterexample (108 nonzero-q grid cases + worked example):
     Verifies E(Q, V) - E(q, 0) = k^3 * h^4 * q^2 / (8 * I^2) > 0
     for all nonzero q and all tested (I, k, h), independent of damping d >= 0,
     and confirms the exact value 1/16384 J at (I, k, h, q) = (1/10, 50, 1/400, 1).
  3. G3_history_dependent_softsign (10-step trajectory):
     Verifies strict step-by-step non-increase E_{n+1} <= E_n and exact
     per-step identity for d_n = 2 + softsign(10 * v_n)^2 over Q.

Pure Python standard library only (fractions, itertools, sys).
Read-only and stdout-only: no file writes, no network, no exec/eval, no floats,
no assert statements.
"""
from fractions import Fraction
from itertools import product
import sys


def energy(q, v, inertia, k):
    return (inertia * v * v + k * q * q) / 2


def zoh_step(q, v, inertia, h, u):
    q_next = q + h * v + h * h * u / (2 * inertia)
    v_next = v + h * u / inertia
    return q_next, v_next


def midpoint_torque(q, v, inertia, k, h, d):
    denom = Fraction(1, 1) + k * h * h / (4 * inertia) + d * h / (2 * inertia)
    numer = -(k * (q + h * v / 2) + d * v)
    return numer / denom, denom


def softsign_q(x):
    ax = x if x >= 0 else -x
    return x / (Fraction(1, 1) + ax)


def main():
    neg = "--negative" in sys.argv
    shift = Fraction(1, 1) if neg else Fraction(0, 1)

    inertias = (Fraction(1, 10), Fraction(1, 1), Fraction(3, 1))
    stiffnesses = (Fraction(1, 1), Fraction(50, 1), Fraction(100, 1))
    steps = (Fraction(1, 400), Fraction(1, 20), Fraction(1, 1))
    dampings = (Fraction(0, 1), Fraction(2, 1), Fraction(3, 1), Fraction(100, 1))
    positions = tuple(Fraction(i, 1) for i in (-2, -1, 0, 1, 2))
    velocities = tuple(Fraction(i, 1) for i in (-2, -1, 0, 1, 2))

    # Gate 1: implicit midpoint exact balance (2,700 cases)
    g1_ok = 0
    g1_tot = 0
    cons_ok = 0
    cons_tot = 0
    for inertia, k, h, d, q, v in product(
        inertias, stiffnesses, steps, dampings, positions, velocities
    ):
        if neg:
            u = -k * q - d * v
            denom = Fraction(1, 1)
        else:
            u, denom = midpoint_torque(q, v, inertia, k, h, d)
        q_next, v_next = zoh_step(q, v, inertia, h, u)
        w = (v + v_next) / 2
        q_bar = (q + q_next) / 2
        de = energy(q_next, v_next, inertia, k) - energy(q, v, inertia, k)
        g1_tot += 1
        if (
            denom > 0
            and u == -k * q_bar - d * w
            and de == -h * d * w * w
            and de <= 0
        ):
            g1_ok += 1
        if d == 0:
            cons_tot += 1
            if de == 0:
                cons_ok += 1

    # Gate 2: ZOH start-from-rest counterexample (108 nonzero-q cases)
    g2_ok = 0
    g2_tot = 0
    for inertia, k, h, q in product(inertias, stiffnesses, steps, positions):
        if q == 0:
            continue
        u = -k * q
        q_next, v_next = zoh_step(q, Fraction(0, 1), inertia, h, u)
        de = energy(q_next, v_next, inertia, k) - energy(q, Fraction(0, 1), inertia, k)
        expected = k * k * k * h * h * h * h * q * q / (8 * inertia * inertia) + shift
        g2_tot += 1
        if de == expected and de > 0:
            g2_ok += 1

    # Worked example at 400 Hz
    de_worked = (
        energy(*zoh_step(Fraction(1, 1), Fraction(0, 1), Fraction(1, 10), Fraction(1, 400), Fraction(-50, 1)), Fraction(1, 10), Fraction(50, 1))
        - energy(Fraction(1, 1), Fraction(0, 1), Fraction(1, 10), Fraction(50, 1))
    )
    worked_ok = de_worked == Fraction(1, 16384) + shift

    # Gate 3: 10-step history-dependent softsign damping trajectory over exact Q
    q_s, v_s = Fraction(1, 1), Fraction(0, 1)
    inertia_s, k_s, h_s = Fraction(1, 10), Fraction(50, 1), Fraction(1, 400)
    d0 = Fraction(2, 1)
    beta = Fraction(10, 1)
    g3_ok = 0
    g3_tot = 10
    for _ in range(g3_tot):
        ss = softsign_q(beta * v_s)
        d_eff = d0 + ss * ss
        if neg:
            u = -k_s * q_s - d_eff * v_s
        else:
            u, _ = midpoint_torque(q_s, v_s, inertia_s, k_s, h_s, d_eff)
        q_next, v_next = zoh_step(q_s, v_s, inertia_s, h_s, u)
        w = (v_s + v_next) / 2
        de = energy(q_next, v_next, inertia_s, k_s) - energy(q_s, v_s, inertia_s, k_s)
        if de == -h_s * d_eff * w * w and de <= 0:
            g3_ok += 1
        q_s, v_s = q_next, v_next

    print("G1_midpoint_identity: " + str(g1_ok) + "/" + str(g1_tot))
    print("G1_d0_conservation: " + str(cons_ok) + "/" + str(cons_tot))
    print("G2_start_rest_counterexample: " + str(g2_ok) + "/" + str(g2_tot))
    print("G2_worked_400Hz_1_over_16384: " + ("PASS" if worked_ok else "FAIL") + " (delta=" + str(de_worked) + ")")
    print("G3_softsign_damping_steps: " + str(g3_ok) + "/" + str(g3_tot))

    all_ok = (g1_ok == g1_tot) and (g2_ok == g2_tot) and worked_ok and (g3_ok == g3_tot)
    if all_ok:
        print("STATUS: PASS")
        return 0
    print("STATUS: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
