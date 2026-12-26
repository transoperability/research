#!/usr/bin/env python3
"""Independent exact-rational and finite-horizon verifier for Round 24:
Sampled Halting-Postselection Oracle Hierarchy (arXiv:2611.20517v2 Sec 6.1).
Uses Python standard library `fractions.Fraction` ONLY (exact arithmetic, zero floats in proofs).
"""

from fractions import Fraction
import json
import math
import pathlib
import sys


def verify_cancellation_protocol() -> dict:
    """Verify exact sign-cancellation transition weights over finite-support `z`."""
    a = Fraction(3, 4)  # q_r = 3/4 when z_r = 1, 0 when z_r = 0
    one_minus_a = 1 - a
    max_c = 8
    T_of = lambda i: i + 10

    # 1. Exact per-step transition net flow check for i = 1..max_c
    step_checks = []
    W = [Fraction(1, 1)]
    for i in range(1, max_c + 1):
        Ti = T_of(i)
        p0 = one_minus_a ** Ti
        lam = p0 / (1 - p0)
        if not (0 < lam < 1): raise AssertionError(f'lambda out of range at i={i}: {lam}')

        # Case q = 0 (z_r = 0):
        cont_q0 = Fraction(1, 1) - 0 * lam
        hit_q0 = Fraction(0, 1)
        if not (cont_q0 == 1 and hit_q0 == 0): raise AssertionError('Check failed: cont_q0 == 1 and hit_q0 == 0')

        # Case q = a (z_r = 1):
        cont_qa = p0 - (1 - p0) * lam
        hit_qa = (1 - p0) * (1 - lam)
        if not (cont_qa == 0): raise AssertionError(f'cont_qa nonzero at i={i}: {cont_qa}')
        expected_hit = 1 - 2 * p0
        if not (hit_qa == expected_hit and hit_qa > Fraction(999999, 1000000)): raise AssertionError('Check failed: hit_qa == expected_hit and hit_qa > Fraction(999999, 1000000)')

        W.append(W[-1] * hit_qa)
        step_checks.append(
            {
                "i": i,
                "T_i": Ti,
                "lambda": str(lam),
                "cont_q0": str(cont_q0),
                "cont_qa": str(cont_qa),
                "hit_qa": str(hit_qa),
                "W_i": str(W[-1]),
            }
        )

    # 2. Exact full-chain simulation on concrete finite-support bitstrings z
    # including sparse gaps m_1 < m_2 < ... < m_c where 0s are arbitrarily spaced
    w = [Fraction(1, 8)] + [
        Fraction(3, 1) / (Fraction(2 ** (k + 3), 1) * W[k])
        for k in range(1, max_c + 1)
    ]
    total_budget = sum(w)
    if not (total_budget < Fraction(5, 8)): raise AssertionError('Check failed: total_budget < Fraction(5, 8)')

    test_vectors = [
        [],
        [1],
        [4],
        [1, 3],
        [2, 7],
        [1, 2, 5],
        [1, 3, 6, 9],
        [2, 4, 5, 8, 12],
        [1, 2, 3, 4, 5, 6],
        [1, 3, 4, 7, 8, 10, 11],
        [1, 2, 4, 6, 8, 9, 11, 13],
    ]
    parity_witnesses = []
    for hits in test_vectors:
        c = len(hits)
        n_pos = (hits[-1] + 2) if hits else 3
        z = [1 if (r in hits) else 0 for r in range(1, n_pos + 1)]

        # Propagate exact net signed mass `(pos - neg)` for each branch k = 0..max_c
        net_p1_minus_p0 = Fraction(0, 1)
        for k in range(max_c + 1):
            branch_out_sign = 1 if (k % 2 == 0) else -1  # k=0 -> 0 (-1? wait: let k=0 output 0 (-1), k=1 output 1 (+1))
            # Flip convention: k=0 outputs 0 (-1), k=1 outputs 1 (+1), matching PARITY = c mod 2
            desired_contrib_sign = -branch_out_sign
            if k == 0:
                surv = Fraction(1, 1)
            else:
                # Simulate sequential transition across r = 1..n_pos tracking exact state (hits_found in 0..k)
                state = [Fraction(0, 1)] * (k + 1)
                state[0] = Fraction(1, 1)
                halted_mass = Fraction(0, 1)
                for r in range(1, n_pos + 1):
                    qr = a if z[r - 1] == 1 else Fraction(0, 1)
                    next_state = [Fraction(0, 1)] * (k + 1)
                    for hits_so_far in range(k):
                        if state[hits_so_far] == 0:
                            continue
                        i = hits_so_far + 1
                        Ti = T_of(i)
                        prob_all_zero = (1 - qr) ** Ti
                        lam = (one_minus_a ** Ti) / (1 - (one_minus_a ** Ti))
                        cont_flow = prob_all_zero - (1 - prob_all_zero) * lam
                        hit_flow = (1 - prob_all_zero) * (1 - lam)
                        next_state[hits_so_far] += state[hits_so_far] * cont_flow
                        if hits_so_far + 1 == k:
                            halted_mass += state[hits_so_far] * hit_flow
                        else:
                            next_state[hits_so_far + 1] += state[hits_so_far] * hit_flow
                    state = next_state
                surv = halted_mass

            # Note: k=0 -> out=0 (-w_0), k=1 -> out=1 (+w_1), ..., k -> (-1)^(k+1) w_k * surv
            net_p1_minus_p0 += desired_contrib_sign * w[k] * surv

        expected = Fraction((-1) ** (c + 1), 2 ** (c + 3))
        if not (net_p1_minus_p0 == expected): raise AssertionError(f'Mismatch on hits={hits}: got {net_p1_minus_p0}, expected {expected}')
        predicted_parity = 1 if net_p1_minus_p0 > 0 else 0
        if not (predicted_parity == c % 2): raise AssertionError('Check failed: predicted_parity == c % 2')
        parity_witnesses.append(
            {
                "hits": hits,
                "c": c,
                "net_p1_minus_p0": str(net_p1_minus_p0),
                "expected": str(expected),
                "parity": c % 2,
            }
        )

    return {
        "a": str(a),
        "total_coin_budget_up_to_8": str(total_budget),
        "step_checks": step_checks,
        "parity_witnesses": parity_witnesses,
    }


def n_rho_eta(rho: Fraction, eta: Fraction) -> int:
    a = Fraction(1, 2) + eta
    R = a / (1 - a)
    j = 0
    val = rho
    while val * R <= 1:
        val *= R
        j += 1
    return j


def verify_side_channel_section4() -> dict:
    """Verify exact Section 4 (H_rho, C_eta) side-channel margin & Theorem B override."""
    cases = []
    for m in [5, 8, 10]:
        eps = Fraction(1, m)
        rho = 1 - eps
        eta = Fraction(1, 2) - eps
        n_single = n_rho_eta(rho, eta)
        if not (n_single == 0): raise AssertionError(f'Expected n=0 at m={m}, got {n_single}')

        # Level-1 N(y): q_N = 1 (non-HALT), q_N = 1 - eps (HALT)
        q1_nonhalt = Fraction(1, 1)
        q1_halt = 1 - eps
        if not (q1_nonhalt >= Fraction(1, 2) + eta): raise AssertionError('Check failed: q1_nonhalt >= Fraction(1, 2) + eta')
        if not (q1_halt >= Fraction(1, 2) + eta): raise AssertionError('Check failed: q1_halt >= Fraction(1, 2) + eta')

        # Level-2 M_2(e) for TOT (sigma = eps_2):
        # Choose block offset C_2 so total false-zero sum <= eps_2 / 1000
        # Using q1_halt^(n+C_2): sum_{n>=0} (1-eps)^(n+C_2) = (1-eps)^C_2 / eps
        C2 = math.ceil(math.log(float(eps) / 1000) / math.log(float(1 - eps)))
        if C2 < 1:
            C2 = 1
        while ((1 - eps) ** C2) / eps > Fraction(1, 1000):
            C2 += 1
        false_sum_upper = ((1 - eps) ** C2) / eps
        if not (false_sum_upper <= Fraction(1, 1000)): raise AssertionError('Check failed: false_sum_upper <= Fraction(1, 1000)')

        # Check M_2 conditional output bounds when M_2 has (H_{1-eps}, C_{1/2-eps}) (so n_2 = 0 too!)
        # p_1 = 1 - eps always; on e in TOT, p_0 <= eps * false_sum_upper; on e not in TOT, p_0 >= eps * (1 - false_sum_upper)
        p1 = 1 - eps
        q2_tot_min = p1 / (p1 + eps * false_sum_upper)
        q2_nontot_max = p1 / (p1 + eps * (1 - false_sum_upper))
        gap_2 = q2_tot_min - q2_nontot_max
        if not (q2_tot_min > q2_nontot_max): raise AssertionError('Check failed: q2_tot_min > q2_nontot_max')
        if not (q2_nontot_max >= Fraction(1, 2) + eta): raise AssertionError('Check failed: q2_nontot_max >= Fraction(1, 2) + eta')
        if not (gap_2 > eps * (1 - eps) / 2): raise AssertionError('Check failed: gap_2 > eps * (1 - eps) / 2')

        cases.append(
            {
                "m": m,
                "eps": str(eps),
                "rho": str(rho),
                "eta": str(eta),
                "n_rho_eta": n_single,
                "C2_offset": C2,
                "false_sum_upper": str(false_sum_upper),
                "q2_tot_min": str(q2_tot_min),
                "q2_nontot_max": str(q2_nontot_max),
                "level2_side_channel_gap": str(gap_2),
            }
        )

    # Also verify Theorem B relativized strict-slack margin for n_M >= 1
    slack_cases = []
    for rho, eta, expected_n in [
        (Fraction(1, 3), Fraction(1, 6), 1),
        (Fraction(1, 5), Fraction(1, 6), 2),
        (Fraction(1, 10), Fraction(1, 6), 3),
    ]:
        a = Fraction(1, 2) + eta
        R = a / (1 - a)
        n = n_rho_eta(rho, eta)
        if not (n == expected_n): raise AssertionError('Check failed: n == expected_n')
        slack = 1 - rho * (R ** n)
        if not (slack > 0): raise AssertionError('Check failed: slack > 0')
        slack_cases.append(
            {
                "rho": str(rho),
                "eta": str(eta),
                "n": n,
                "slack_1_minus_rhoRn": str(slack),
            }
        )

    return {"n0_side_channel_cases": cases, "strict_slack_cases": slack_cases}


def main() -> int:
    cancel = verify_cancellation_protocol()
    sec4 = verify_side_channel_section4()
    report = {
        "round": 24,
        "card": "MATH-postselection-halting-nesting",
        "arxiv": "2611.20517v2",
        "cancellation_verification": cancel,
        "section4_side_channel_verification": sec4,
        "status": "ALL_CHECKS_PASSED",
    }
    script_dir = pathlib.Path(__file__).resolve().parent
    base_dir = script_dir.parent
    witness_rel = base_dir / "witnesses/postselection_witnesses.json"
    if witness_rel.exists():
        stored = json.loads(witness_rel.read_text(encoding="utf-8"))
        if not (stored == report):
            raise AssertionError("Stored witness JSON does not match exact recomputation")
    print(f"VERIFIED_OK parity_cases={len(cancel['parity_witnesses'])} sec4_cases={len(sec4['n0_side_channel_cases'])} slack_cases={len(sec4['strict_slack_cases'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
