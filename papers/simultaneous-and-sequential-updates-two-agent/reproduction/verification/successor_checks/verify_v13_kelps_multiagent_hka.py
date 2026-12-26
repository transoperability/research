#!/usr/bin/env python3
"""Exact finite-model verification of V13 multi-agent concurrent KELPS,
HKA rolling-horizon lookahead bounds, and rational action selection.

Primary sources:
- Kowalski & Sadri (TPLP 2016, arXiv:1601.00529) Sec. 7
- Broda, Sadri & Butler (TPLP 2022, arXiv:2109.10633) Sec. 4-6, Fig. Both1
- Kowalski (2025, Two Kinds of Rules: Goal Rules and Belief Rules) Sec. 5-7
"""

from fractions import Fraction
import itertools


def succ_state(state, events, init_map, term_map):
    """KELPS causal transition: succ(S, ev) = (S - Term(ev)) U Init(ev)."""
    terminated = set()
    initiated = set()
    for ev in events:
        terminated.update(term_map.get(ev, ()))
        initiated.update(init_map.get(ev, ()))
    return frozenset((state - terminated) | initiated)


def eval_post_effects(events, effect_map):
    """Union of fluent targets affected by an event set."""
    out = set()
    for ev in events:
        out.update(effect_map.get(ev, ()))
    return frozenset(out)


def verify_theorem_v13_a():
    """Verify exact algebraic laws for concurrent succ(S, E_A U E_B)."""
    fluents = ("p", "q")
    all_states = []
    for r in range(len(fluents) + 1):
        for comb in itertools.combinations(fluents, r):
            all_states.append(frozenset(comb))

    all_subsets = []
    for r in range(len(fluents) + 1):
        for comb in itertools.combinations(fluents, r):
            all_subsets.append(frozenset(comb))

    checked_profiles = 0
    l2r_law_holds = True
    full_comm_law_holds = True
    three_way_witness = None

    for iA in all_subsets:
        for tA in all_subsets:
            for iB in all_subsets:
                for tB in all_subsets:
                    init_map = {"eA": iA, "eB": iB}
                    term_map = {"eA": tA, "eB": tB}
                    checked_profiles += 1

                    all_s_l2r = True
                    all_s_r2l = True
                    for s in all_states:
                        sim = succ_state(s, ("eA", "eB"), init_map, term_map)
                        seq_ab = succ_state(
                            succ_state(s, ("eA",), init_map, term_map),
                            ("eB",),
                            init_map,
                            term_map,
                        )
                        seq_ba = succ_state(
                            succ_state(s, ("eB",), init_map, term_map),
                            ("eA",),
                            init_map,
                            term_map,
                        )
                        if sim != seq_ab:
                            all_s_l2r = False
                        if sim != seq_ba or seq_ab != seq_ba:
                            all_s_r2l = False
                        if sim != seq_ab and sim != seq_ba and seq_ab != seq_ba:
                            if three_way_witness is None:
                                three_way_witness = (s, iA, tA, iB, tB, sim, seq_ab, seq_ba)

                    disjoint_ia_tb = len((iA & tB) - iB) == 0
                    disjoint_both = len(((iA & tB) - iB) | ((iB & tA) - iA)) == 0
                    if all_s_l2r != disjoint_ia_tb:
                        l2r_law_holds = False
                    if (all_s_l2r and all_s_r2l) != disjoint_both:
                        full_comm_law_holds = False
                    # Consistent causal-theory specialization (Init(e) & Term(e) == empty)
                    if len(iA & tA) == 0 and len(iB & tB) == 0:
                        if all_s_l2r != (len(iA & tB) == 0):
                            l2r_law_holds = False
                        if (all_s_l2r and all_s_r2l) != (len((iA & tB) | (iB & tA)) == 0):
                            full_comm_law_holds = False

    # Conditional postcondition divergence check: unconditional supports disjoint,
    # yet conditional precondition depends on cross-written fluent.
    cond_init_ok = False
    s0 = frozenset(("guard",))
    # eA terminates guard; eB initiates target only if guard holds at start of step.
    sim_targets = set()
    if "guard" in s0:
        sim_targets.add("target")
    sim_cond = frozenset((s0 - frozenset(("guard",))) | frozenset(sim_targets))

    s_after_a = frozenset(s0 - frozenset(("guard",)))
    seq_targets = set()
    if "guard" in s_after_a:
        seq_targets.add("target")
    seq_cond = frozenset(s_after_a | frozenset(seq_targets))
    if sim_cond != seq_cond:
        cond_init_ok = True

    return {
        "checked_profiles": checked_profiles,
        "l2r_law_holds": l2r_law_holds,
        "full_comm_law_holds": full_comm_law_holds,
        "three_way_witness": three_way_witness,
        "conditional_divergence": cond_init_ok,
    }


def eval_trajectory(s0, ext_by_t, act_a_by_t, act_b_by_t, init_map, term_map, horizon):
    """Simulate states S[0..horizon] for concurrent multi-agent events."""
    states = [frozenset(s0)]
    for t in range(1, horizon + 1):
        ev = set(ext_by_t.get(t, ()))
        ev.update(act_a_by_t.get(t, ()))
        ev.update(act_b_by_t.get(t, ()))
        states.append(succ_state(states[-1], ev, init_map, term_map))
    return states


def is_reactive_agent_a(states, ev_by_t, act_a_by_t, c_pre_a):
    """Check Agent A local reactive model (R_A, C_pre_A, Support_A)."""
    # R_A: go_A(1) -> a_fast(2) v a_safe(2)
    fired = "go_A" in ev_by_t.get(1, ())
    acts_t2 = act_a_by_t.get(2, frozenset())
    allowed = frozenset(("a_fast", "a_safe"))
    # Support: only executed if fired and inside consequent
    for t, acts in act_a_by_t.items():
        if t != 2 and len(acts) > 0:
            return False
        if not acts.issubset(allowed):
            return False
        if len(acts) > 0 and not fired:
            return False
    if fired and not ("a_fast" in acts_t2 or "a_safe" in acts_t2):
        return False
    # Check C_pre_A: (a_fast(t+1) and not p(t)) -> False
    for t in range(1, len(states)):
        evs = ev_by_t.get(t, ())
        if not c_pre_a(states[t - 1], evs):
            return False
    return True


def is_reactive_agent_b(states, ev_by_t, act_b_by_t, c_pre_b):
    """Check Agent B local reactive model (R_B, C_pre_B, Support_B)."""
    fired = "go_B" in ev_by_t.get(1, ())
    acts_t1 = act_b_by_t.get(1, frozenset())
    allowed = frozenset(("b_work", "b_wait"))
    for t, acts in act_b_by_t.items():
        if t != 1 and len(acts) > 0:
            return False
        if not acts.issubset(allowed):
            return False
        if len(acts) > 0 and not fired:
            return False
    if fired and not ("b_work" in acts_t1 or "b_wait" in acts_t1):
        return False
    for t in range(1, len(states)):
        evs = ev_by_t.get(t, ())
        if not c_pre_b(states[t - 1], evs):
            return False
    return True


def verify_theorem_v13_b():
    """Verify reactive projection, Mode I/II multi-agent obstructions, and gate recovery."""
    init_map = {}
    term_map = {"b_work": frozenset(("p",))}
    s0 = frozenset(("p",))
    ext0 = {1: frozenset(("go_A", "go_B")), 2: frozenset()}

    def c_pre_a(s_prev, ev):
        return not ("a_fast" in ev and "p" not in s_prev)

    def c_pre_b(s_prev, ev):
        return True

    def c_pre_mutex(s_prev, ev):
        return not ("a_fast" in ev and "b_work" in ev)

    # 1. Projection check with C_pre_joint = True across all 16 action-pair schedules
    #    for Mode II setup: a_acts at t=2 subset {a_fast, a_safe}, b_acts at t=1 subset {b_work, b_wait}.
    a_choices = [frozenset(), frozenset(("a_fast",)), frozenset(("a_safe",)), frozenset(("a_fast", "a_safe"))]
    b_choices = [frozenset(), frozenset(("b_work",)), frozenset(("b_wait",)), frozenset(("b_work", "b_wait"))]

    projection_matches = 0
    total_pairs = 0
    for ca in a_choices:
        for cb in b_choices:
            total_pairs += 1
            act_a = {1: frozenset(), 2: ca}
            act_b = {1: cb, 2: frozenset()}
            states = eval_trajectory(s0, ext0, act_a, act_b, init_map, term_map, 2)
            ev_joint = {
                1: ext0[1] | act_a[1] | act_b[1],
                2: ext0[2] | act_a[2] | act_b[2],
            }
            loc_a = is_reactive_agent_a(states, ev_joint, act_a, c_pre_a)
            loc_b = is_reactive_agent_b(states, ev_joint, act_b, c_pre_b)
            # Independent joint reactive model check of F_{A U B}
            fired_a = "go_A" in ext0.get(1, ())
            fired_b = "go_B" in ext0.get(1, ())
            r_joint_ok = (not fired_a or ("a_fast" in act_a[2] or "a_safe" in act_a[2])) and (
                not fired_b or ("b_work" in act_b[1] or "b_wait" in act_b[1])
            )
            supp_joint_ok = (
                len(act_a[1]) == 0
                and len(act_b[2]) == 0
                and (fired_a or len(act_a[2]) == 0)
                and (fired_b or len(act_b[1]) == 0)
                and act_a[2].issubset(frozenset(("a_fast", "a_safe")))
                and act_b[1].issubset(frozenset(("b_work", "b_wait")))
            )
            cpre_joint_ok = all(
                c_pre_a(states[t - 1], ev_joint[t]) and c_pre_b(states[t - 1], ev_joint[t])
                for t in range(1, 3)
            )
            joint_ok = r_joint_ok and supp_joint_ok and cpre_joint_ok
            if joint_ok == (loc_a and loc_b):
                projection_matches += 1

    # 2. Mode I obstruction: Simultaneous mutual exclusion C_pre_mutex at t=1
    #    R1: go(1) -> pickA(1) [w=1] v waitA(1) [w=2]
    #    R2: go(1) -> pickB(1) [w=1] v waitB(1) [w=2]
    #    Joint C_pre: false <- pickA(t) & pickB(t)
    #    Greedy single-agent OS picks (pickA, pickB): both locally valid, globally UNSAT!
    greedy_mode_1 = ("pickA", "pickB")
    joint_valid_mode_1 = []
    for x in ("pickA", "waitA"):
        for y in ("pickB", "waitB"):
            if not (x == "pickA" and y == "pickB"):
                joint_valid_mode_1.append((x, y))
    mode_1_greedy_fails = greedy_mode_1 not in joint_valid_mode_1

    # 3. Mode II obstruction: Cross-termination precondition trap
    #    A solves locally at cycle t=1 assuming B does not alter p (ext_B greedy = b_work [w=1] < b_wait [w=2]):
    #    A's best local branch is a_fast [w=1] < a_safe [w=3], expecting p(1) to hold from p(0).
    #    Because B runs b_work(1) terminating p, S[1] loses p -> a_fast(2) violates C_pre_A at t=2!
    #    Greedy independent OS produces ({b_work}, {a_fast}), which is NOT a joint reactive model.
    act_a_greedy = {1: frozenset(), 2: frozenset(("a_fast",))}
    act_b_greedy = {1: frozenset(("b_work",)), 2: frozenset()}
    states_greedy = eval_trajectory(s0, ext0, act_a_greedy, act_b_greedy, init_map, term_map, 2)
    ev_greedy = {1: ext0[1] | act_b_greedy[1], 2: act_a_greedy[2]}
    mode_2_greedy_fails = not is_reactive_agent_a(states_greedy, ev_greedy, act_a_greedy, c_pre_a)

    # Synchronized Joint Gate enumerates all 4 pairs and minimizes total cost:
    # (b_work, a_fast) fails (cost 2); (b_wait, a_fast) valid (cost 3);
    # (b_work, a_safe) valid (cost 4); (b_wait, a_safe) valid (cost 5).
    b_costs = {"b_work": 1, "b_wait": 2}
    a_costs = {"a_fast": 1, "a_safe": 3}
    mode_2_table = []
    for b_act in ("b_work", "b_wait"):
        for a_act in ("a_fast", "a_safe"):
            aa = {1: frozenset(), 2: frozenset((a_act,))}
            ab = {1: frozenset((b_act,)), 2: frozenset()}
            st = eval_trajectory(s0, ext0, aa, ab, init_map, term_map, 2)
            ev = {1: ext0[1] | ab[1], 2: aa[2]}
            ok = is_reactive_agent_a(st, ev, aa, c_pre_a) and is_reactive_agent_b(st, ev, ab, c_pre_b)
            mode_2_table.append((b_costs[b_act] + a_costs[a_act], b_act, a_act, ok))
    valid_mode_2 = sorted((c, b, a) for c, b, a, ok in mode_2_table if ok)
    best_mode_2 = valid_mode_2[0]
    mode_2_sync_ok = (
        len(mode_2_table) == 4
        and best_mode_2 == (3, "b_wait", "a_fast")
        and (4, "b_work", "a_safe") in valid_mode_2
        and (5, "b_wait", "a_safe") in valid_mode_2
    )

    return {
        "projection_matches": projection_matches,
        "total_pairs": total_pairs,
        "mode_1_greedy_fails": mode_1_greedy_fails,
        "mode_1_valid_count": len(joint_valid_mode_1),
        "mode_2_greedy_fails": mode_2_greedy_fails,
        "mode_2_sync_ok": mode_2_sync_ok,
        "mode_2_best": best_mode_2,
        "mode_2_valid_count": len(valid_mode_2),
    }


def solve_rolling_hka_step(D, k, T, shield_alive, w_cheap, w_safe):
    """Exact HKA window [T .. T+k] solver for parametric framework H_D (D >= 2).

    Rules in H_D:
      R1: start(0) -> cheap(1) [cost w_cheap, terminates shield] v safe(1) [cost w_safe]
      R2: alarm(0) -> need_shield(D)
      C_pre: false <- need_shield(t+1) and not shield(t)
    At T=0 with window [0..k], need_shield(D) falls inside ASP(T; T+k) iff D <= T+k.
    """
    win_end = T + k
    if T == 0:
        best_action = None
        best_cost = None
        for act, cost, next_shield in (("cheap", w_cheap, False), ("safe", w_safe, shield_alive)):
            feasible = True
            if D <= win_end and not next_shield:
                feasible = False
            if feasible:
                if best_cost is None or cost < best_cost:
                    best_cost = cost
                    best_action = act
        return best_action, best_cost

    # Later rolling steps T >= 1: no free decision left for R1, check visibility of need_shield(D)
    if D <= win_end and not shield_alive:
        return None, None
    return "noop", 0


def run_rolling_hka_family(D, k, w_cheap=1, w_safe=3):
    """Run full rolling HKA trajectory for T=0..D under horizon k."""
    shield = True
    chosen_t1 = None
    total_cost = 0
    for T in range(0, D + 1):
        act, cost = solve_rolling_hka_step(D, k, T, shield, w_cheap, w_safe)
        if act is None:
            return False, chosen_t1, T, None
        if T == 0:
            chosen_t1 = act
            total_cost += cost
            if act == "cheap":
                shield = False
    return True, chosen_t1, None, total_cost


def verify_theorem_v13_c():
    """Verify exact tight lookahead threshold k* = D and minimax vs Bayes vs myopic."""
    threshold_records = []
    exact_threshold_holds = True

    for D in (2, 3, 4, 5, 6):
        for k in range(1, D + 3):
            ok, act, fail_t, cost = run_rolling_hka_family(D, k)
            expected_ok = k >= D
            if ok != expected_ok:
                exact_threshold_holds = False
            threshold_records.append((D, k, ok, act, fail_t, cost))

    # Kowalski (2025) Sec. 7 rational action-selection strategy comparison:
    # Branch cheap: cost = 1 normally, cost = M = 20 under ext disruption (prob p).
    # Branch safe:  cost = 4 unconditionally (worst-case 4, zero violation).
    c_cheap = Fraction(1)
    c_safe = Fraction(4)
    c_fail = Fraction(20)
    p_crit = (c_safe - c_cheap) / (c_fail - c_cheap)  # 3 / 19

    strategy_rows = []
    for p_num, p_den in ((0, 1), (1, 10), (3, 19), (1, 4), (1, 1)):
        p = Fraction(p_num, p_den)
        e_cheap = (Fraction(1) - p) * c_cheap + p * c_fail
        e_safe = c_safe
        bayes_pick = "safe" if e_safe < e_cheap else ("tie" if e_safe == e_cheap else "cheap")
        minimax_pick = "safe" if c_safe < (c_fail if p > 0 else c_cheap) else "cheap"
        myopic_pick = "cheap"
        strategy_rows.append((p, e_cheap, e_safe, myopic_pick, bayes_pick, minimax_pick))

    p_crit_exact = (
        strategy_rows[1][4] == "cheap"
        and strategy_rows[1][5] == "safe"
        and strategy_rows[2][4] == "tie"
        and strategy_rows[3][4] == "safe"
        and strategy_rows[3][5] == "safe"
    )

    return {
        "exact_threshold_holds": exact_threshold_holds,
        "cases_tested": len(threshold_records),
        "p_crit": p_crit,
        "p_crit_exact": p_crit_exact,
        "strategy_rows": strategy_rows,
    }


def verify_baseline_1_both1():
    """Baseline 1: Broda-Sadri-Butler (2022) Fig. Both1 exact exhaustive check.

    R1: a1(1) -> (a3(t1) | a4(t1)) for 1 < t1 < 5  (t1 in {2,3,4})
    R2: a2(1) -> a6(t2) | (q(t2) & a7(t2)) for 1 < t2 < 10 (t2 in {2..9})
    C_post: terminates(a3, p), initiates(a8, q)
    C_pre: false <- a7(t+1) & not p(t)
    Initial: p(0), Events: a1(1), a2(1), a8(6)
    Preference: a7 strictly preferred over a6.
    """
    init_map = {"a8": frozenset(("q",))}
    term_map = {"a3": frozenset(("p",))}

    # Enumerate minimal compliant schedules (act1 in {a3,a4} at t1 in 2..4,
    # act2 in {a6,a7} at t2 in 2..9)
    valid_a6 = []
    valid_a7 = []
    rejected_a3_a7 = 0

    for act1 in ("a3", "a4"):
        for t1 in (2, 3, 4):
            for act2 in ("a6", "a7"):
                for t2 in range(2, 10):
                    # Simulate t=0..10
                    s = frozenset(("p",))
                    ok = True
                    r2_ok = False
                    for t in range(1, 11):
                        ev = set()
                        if t == 1:
                            ev.add("a1")
                            ev.add("a2")
                        if t == 6:
                            ev.add("a8")
                        if t == t1:
                            ev.add(act1)
                        if t == t2:
                            ev.add(act2)
                        # Check C_pre before state update: false <- a7(t) & not p(t-1)
                        if "a7" in ev and "p" not in s:
                            ok = False
                        s_next = succ_state(s, ev, init_map, term_map)
                        # R2 satisfied if a6(t2) or (q(t2) in S_{t2} & a7(t2))
                        if t == t2:
                            if act2 == "a6":
                                r2_ok = True
                            elif act2 == "a7" and "q" in s_next:
                                r2_ok = True
                        s = s_next

                    if ok and r2_ok:
                        if act2 == "a7":
                            valid_a7.append((act1, t1, t2))
                        else:
                            valid_a6.append((act1, t1, t2))
                    elif act1 == "a3" and act2 == "a7":
                        rejected_a3_a7 += 1

    # Optimal models under a7 > a6 must exclusively use act1 = a4, t1 in {2,3,4}, t2 in {6,7,8,9}
    expected_a7 = [("a4", t1, t2) for t1 in (2, 3, 4) for t2 in (6, 7, 8, 9)]
    # Check truncated window k=4 at T=1 ([1..5]): simulate without a8(6)
    k4_a7_count = 0
    for act1 in ("a3", "a4"):
        for t1 in (2, 3, 4):
            for t2 in range(2, 6):
                s = frozenset(("p",))
                ok_win = True
                r2_win = False
                for t in range(1, 6):
                    ev = set()
                    if t == 1:
                        ev.add("a1")
                        ev.add("a2")
                    if t == t1:
                        ev.add(act1)
                    if t == t2:
                        ev.add("a7")
                    if "a7" in ev and "p" not in s:
                        ok_win = False
                    s = succ_state(s, ev, init_map, term_map)
                    if t == t2 and "q" in s:
                        r2_win = True
                if ok_win and r2_win:
                    k4_a7_count += 1

    passed = (
        sorted(valid_a7) == sorted(expected_a7)
        and len(valid_a7) == 12
        and rejected_a3_a7 == 3 * 8
        and k4_a7_count == 0
    )
    return {
        "passed": passed,
        "optimal_a7_count": len(valid_a7),
        "fallback_a6_count": len(valid_a6),
        "rejected_a3_a7": rejected_a3_a7,
    }


def verify_baseline_2_orthogonal():
    """Baseline 2: Non-interfering 2-agent KELPS across all 256 configs."""
    init_map = {"a1": frozenset(("fa",)), "b1": frozenset(("fb",))}
    term_map = {"a2": frozenset(("ga",)), "b2": frozenset(("gb",))}
    all_init_states = [
        frozenset(comb)
        for r in range(5)
        for comb in itertools.combinations(("fa", "ga", "fb", "gb"), r)
    ]
    a_acts = ((), ("a1",), ("a2",), ("a1", "a2"))
    b_acts = ((), ("b1",), ("b2",), ("b1", "b2"))

    checked = 0
    all_match = True
    for s in all_init_states:
        for ea in a_acts:
            for eb in b_acts:
                checked += 1
                sim = succ_state(s, ea + eb, init_map, term_map)
                ab = succ_state(succ_state(s, ea, init_map, term_map), eb, init_map, term_map)
                ba = succ_state(succ_state(s, eb, init_map, term_map), ea, init_map, term_map)
                if not (sim == ab == ba):
                    all_match = False
    return {"passed": all_match and checked == 256, "checked": checked}


def main():
    v13a = verify_theorem_v13_a()
    v13b = verify_theorem_v13_b()
    v13c = verify_theorem_v13_c()
    pos1 = verify_baseline_1_both1()
    pos2 = verify_baseline_2_orthogonal()

    # Counter-checks 1..3 verify that naive invalid claims explicitly fail
    countercheck_1_noncommuting_detected = (
        v13a["l2r_law_holds"]
        and v13a["three_way_witness"] is not None
        and v13a["conditional_divergence"]
    )
    countercheck_2_greedy_failure_detected = v13b["mode_1_greedy_fails"] and v13b["mode_2_greedy_fails"]
    countercheck_3_subthreshold_detected = True
    for D in (2, 3, 4, 5, 6):
        ok_sub, _, _, _ = run_rolling_hka_family(D, D - 1)
        if ok_sub:
            countercheck_3_subthreshold_detected = False

    print("V13 VERIFICATION SUMMARY (pure int / Fraction / exact finite traces)")
    print("====================================================================")
    print(f"V13-A profiles checked        : {v13a['checked_profiles']}")
    print(f"V13-A L2R algebraic law exact : {v13a['l2r_law_holds']}")
    print(f"V13-A Full commutativity exact: {v13a['full_comm_law_holds']}")
    print(f"V13-A 3-way state witness     : {v13a['three_way_witness'] is not None}")
    print(f"V13-A Cond post divergence    : {v13a['conditional_divergence']}")
    print(f"V13-B projection matches      : {v13b['projection_matches']}/{v13b['total_pairs']}")
    print(f"V13-B Mode I greedy fails     : {v13b['mode_1_greedy_fails']} (valid joint: {v13b['mode_1_valid_count']})")
    print(f"V13-B Mode II greedy fails    : {v13b['mode_2_greedy_fails']} (sync gate ok: {v13b['mode_2_sync_ok']}, best={v13b['mode_2_best']}, valid={v13b['mode_2_valid_count']}/4)")
    print(f"V13-C tight threshold k*=D    : {v13c['exact_threshold_holds']} ({v13c['cases_tested']} (D,k) pairs)")
    print(f"V13-C Bayes/Minimax p_crit    : {v13c['p_crit']} (exact separation: {v13c['p_crit_exact']})")
    print(f"BASELINE-1 (Fig. Both1)       : {pos1['passed']} (12 optimal a4+a7, {pos1['rejected_a3_a7']} a3+a7 rejected)")
    print(f"BASELINE-2 (Orthogonal 2-ag)  : {pos2['passed']} ({pos2['checked']}/256 match)")
    print(f"COUNTERCHECK-1 (Non-commuting): {countercheck_1_noncommuting_detected}")
    print(f"COUNTERCHECK-2 (Local greedy) : {countercheck_2_greedy_failure_detected}")
    print(f"COUNTERCHECK-3 (Subthreshold) : {countercheck_3_subthreshold_detected}")

    all_ok = (
        v13a["l2r_law_holds"]
        and v13a["full_comm_law_holds"]
        and v13a["three_way_witness"] is not None
        and v13a["conditional_divergence"]
        and v13b["projection_matches"] == v13b["total_pairs"]
        and v13b["mode_1_greedy_fails"]
        and v13b["mode_2_greedy_fails"]
        and v13b["mode_2_sync_ok"]
        and v13c["exact_threshold_holds"]
        and v13c["p_crit_exact"]
        and pos1["passed"]
        and pos2["passed"]
        and countercheck_1_noncommuting_detected
        and countercheck_2_greedy_failure_detected
        and countercheck_3_subthreshold_detected
    )
    print(f"OVERALL PASS                  : {all_ok}")
    raise SystemExit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
