#!/usr/bin/env python3
"""Independent verifier for concurrent KELPS successor laws, 2-fluent profile census
(144/256 agreeing vs 256/256 4-fluent orthogonal configs), termination-wins dual,
and H_D lookahead k*=D for D=2..12 using pure integer and Fraction arithmetic.
"""

from fractions import Fraction
import itertools


def succ_init(state, init_set, term_set):
    return (state - term_set) | init_set


def succ_term(state, init_set, term_set):
    return (state | init_set) - term_set


def check_two_fluent_census():
    fluents = ("p", "q")
    subsets = [
        frozenset(comb)
        for r in range(len(fluents) + 1)
        for comb in itertools.combinations(fluents, r)
    ]
    profiles_total = 0
    l2r_agree_count = 0
    all3_agree_count = 0
    both_x_nonempty_count = 0
    one_x_nonempty_count = 0
    law_exact = True
    diff_exact = True
    term_law_exact = True
    term_agree_count = 0

    for iA in subsets:
        for tA in subsets:
            for iB in subsets:
                for tB in subsets:
                    profiles_total += 1
                    x_ab = (iA & tB) - iB
                    x_ba = (iB & tA) - iA
                    x_term_ab = (iB & tA) - tB
                    x_term_ba = (iA & tB) - tA

                    states_l2r = []
                    states_3way = []
                    states_distinct_counts = set()
                    term_l2r = []
                    term_3way = []
                    for s in subsets:
                        sim = succ_init(s, iA | iB, tA | tB)
                        ab = succ_init(succ_init(s, iA, tA), iB, tB)
                        ba = succ_init(succ_init(s, iB, tB), iA, tA)
                        states_l2r.append(sim == ab)
                        states_3way.append(sim == ab == ba)
                        states_distinct_counts.add(len({sim, ab, ba}))
                        if not (ab <= sim and (sim - ab) == x_ab):
                            diff_exact = False

                        tsim = succ_term(s, iA | iB, tA | tB)
                        tab = succ_term(succ_term(s, iA, tA), iB, tB)
                        tba = succ_term(succ_term(s, iB, tB), iA, tA)
                        term_l2r.append(tsim == tab)
                        term_3way.append(tsim == tab == tba)
                        if not (tsim <= tab and (tab - tsim) == x_term_ab):
                            term_law_exact = False

                    all_l2r = all(states_l2r)
                    some_l2r = any(states_l2r)
                    all_3 = all(states_3way)
                    some_3 = any(states_3way)

                    if all_l2r != some_l2r or all_l2r != (len(x_ab) == 0):
                        law_exact = False
                    if all_3 != some_3 or all_3 != (len(x_ab) == 0 and len(x_ba) == 0):
                        law_exact = False

                    if all_l2r:
                        l2r_agree_count += 1
                    if all_3:
                        all3_agree_count += 1
                        if states_distinct_counts != {1}:
                            law_exact = False
                    elif len(x_ab) > 0 and len(x_ba) > 0:
                        both_x_nonempty_count += 1
                        if states_distinct_counts != {3}:
                            law_exact = False
                    else:
                        one_x_nonempty_count += 1
                        if states_distinct_counts != {2}:
                            law_exact = False

                    if all(term_l2r) != (len(x_term_ab) == 0):
                        term_law_exact = False
                    if all(term_3way) != (len(x_term_ab) == 0 and len(x_term_ba) == 0):
                        term_law_exact = False
                    if all(term_3way):
                        term_agree_count += 1

    return {
        "total": profiles_total,
        "l2r_agree": l2r_agree_count,
        "all3_agree": all3_agree_count,
        "one_x": one_x_nonempty_count,
        "both_x": both_x_nonempty_count,
        "law_exact": law_exact and diff_exact,
        "term_agree": term_agree_count,
        "term_law_exact": term_law_exact,
    }


def check_orthogonal_4fluent_baseline():
    fluents = ("fa", "ga", "fb", "gb")
    init_map = {"a1": frozenset(("fa",)), "b1": frozenset(("fb",))}
    term_map = {"a2": frozenset(("ga",)), "b2": frozenset(("gb",))}
    all_s = [
        frozenset(c)
        for r in range(5)
        for c in itertools.combinations(fluents, r)
    ]
    a_acts = ((), ("a1",), ("a2",), ("a1", "a2"))
    b_acts = ((), ("b1",), ("b2",), ("b1", "b2"))
    total = 0
    ok = True
    for s in all_s:
        for ea in a_acts:
            for eb in b_acts:
                total += 1
                ia = frozenset().union(*(init_map.get(e, frozenset()) for e in ea))
                ta = frozenset().union(*(term_map.get(e, frozenset()) for e in ea))
                ib = frozenset().union(*(init_map.get(e, frozenset()) for e in eb))
                tb = frozenset().union(*(term_map.get(e, frozenset()) for e in eb))
                sim = succ_init(s, ia | ib, ta | tb)
                ab = succ_init(succ_init(s, ia, ta), ib, tb)
                ba = succ_init(succ_init(s, ib, tb), ia, ta)
                if not (sim == ab == ba):
                    ok = False
    return total == 256 and ok, total


def check_hd_D2_to_D12():
    ok = True
    pairs = 0
    for D in range(2, 13):
        for k in range(1, D + 4):
            pairs += 1
            shield = True
            failed_t = None
            for T in range(0, D + 1):
                win_end = T + k
                if T == 0:
                    if not (D <= win_end):
                        shield = False
                else:
                    if D <= win_end and not shield:
                        failed_t = T
                        break
            succ = failed_t is None
            if succ != (k >= D):
                ok = False
            if k < D and failed_t != D - k:
                ok = False
    return ok, pairs


def check_pcrit():
    c_cheap = Fraction(1)
    c_safe = Fraction(4)
    c_fail = Fraction(20)
    p_crit = Fraction(3, 19)
    vals = []
    for p in (Fraction(0), Fraction(3, 20), Fraction(3, 19), Fraction(4, 19), Fraction(1)):
        exp_cheap = (Fraction(1) - p) * c_cheap + p * c_fail
        vals.append((p, exp_cheap, c_safe))
    return (
        vals[1][1] < vals[1][2]
        and vals[2][1] == vals[2][2]
        and vals[3][1] > vals[3][2]
        and p_crit == (c_safe - c_cheap) / (c_fail - c_cheap)
    )


def main():
    c2 = check_two_fluent_census()
    pos_orth, orth_n = check_orthogonal_4fluent_baseline()
    hd_ok, hd_pairs = check_hd_D2_to_D12()
    pc_ok = check_pcrit()

    # Baseline 1: H_D threshold succeeds at k = D = 2..12; Baseline 2: 256/256 4-fluent orthogonal configs
    baseline_hd_threshold_ok = hd_ok and hd_pairs == 110
    baseline_orthogonal_4fluent_ok = pos_orth

    # Counter-check 1: One-X-nonempty produces ONLY 2 distinct successors, refuting naive "one nonempty => all 3 pairwise distinct"
    s0 = frozenset()
    sim1 = succ_init(s0, frozenset(("p",)), frozenset(("p",)))
    ab1 = succ_init(succ_init(s0, frozenset(("p",)), frozenset()), frozenset(), frozenset(("p",)))
    ba1 = succ_init(succ_init(s0, frozenset(), frozenset(("p",))), frozenset(("p",)), frozenset())
    countercheck_one_x_two_outcomes = (len({sim1, ab1, ba1}) == 2) and (c2["one_x"] > 0)

    # Counter-check 2: Both-X-nonempty forces all 3 distinct; subthreshold H_D fails at T = D - k
    countercheck_both_x_three_outcomes = (c2["both_x"] == 8)
    # Counter-check 3: 2-fluent three-order agreement is strictly 144/256 (NOT 256/256 profiles)
    countercheck_two_fluent_144_of_256 = (c2["all3_agree"] == 144 and c2["total"] == 256)

    overall = (
        c2["total"] == 256
        and c2["l2r_agree"] == 196
        and c2["all3_agree"] == 144
        and c2["law_exact"]
        and c2["term_agree"] == 144
        and c2["term_law_exact"]
        and baseline_hd_threshold_ok
        and baseline_orthogonal_4fluent_ok
        and pc_ok
        and countercheck_one_x_two_outcomes
        and countercheck_both_x_three_outcomes
        and countercheck_two_fluent_144_of_256
    )

    print(f"C2_TWO_FLUENT_PROFILES    : {c2['total']} (all3_agree={c2['all3_agree']}, l2r_agree={c2['l2r_agree']}, one_x={c2['one_x']}, both_x={c2['both_x']})")
    print(f"C1_INIT_WINS_LAW_EXACT    : {c2['law_exact']}")
    print(f"C1_TERM_WINS_LAW_EXACT    : {c2['term_law_exact']} (all3_agree={c2['term_agree']})")
    print(f"C4_HD_D2_TO_D12_PAIRS     : {hd_ok} ({hd_pairs} pairs)")
    print(f"C5_PCRIT_3_19_EXACT       : {pc_ok}")
    print(f"BASELINE-1 (H_D k>=D)      : {baseline_hd_threshold_ok}")
    print(f"BASELINE-2 (4-fl orth 256) : {baseline_orthogonal_4fluent_ok} ({orth_n}/256)")
    print(f"COUNTERCHECK-1 (1-X => 2)  : {countercheck_one_x_two_outcomes}")
    print(f"COUNTERCHECK-2 (2-X => 3)  : {countercheck_both_x_three_outcomes}")
    print(f"COUNTERCHECK-3 (144 != 256): {countercheck_two_fluent_144_of_256}")
    print(f"OVERALL PASS              : {overall}")
    raise SystemExit(0 if overall else 1)


if __name__ == "__main__":
    main()
