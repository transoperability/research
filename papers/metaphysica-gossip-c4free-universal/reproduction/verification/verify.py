#!/usr/bin/env python3
"""
Standalone exact pure-Python verifier for:
  Universal C4-Free Lower Bounds and All-Depth Spider Protocols
  in Bidirectional Epistemic Gossip (Henry Chan Jung, December 2026).

Requirements:
  - Python 3.9+ standard library only
  - Zero float literals/operations, zero assert statements (safe under python3 -I -B -O)
"""

import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAIL: " + msg + "\n")
    sys.exit(1)


def init_state(n, d):
    state = []
    for j in range(n):
        by_r = [None] + [set() for _ in range(d)]
        by_r[1].add((j,))
        for r in range(1, d):
            by_r[r + 1] = {(a,) + t for a in range(n) for t in by_r[r]}
        state.append(by_r)
    return state


def apply_call(state, n, d, u, v):
    for j in range(n):
        by_r = state[j]
        for r in range(1, d + 1):
            new_r = set()
            for t in by_r[r]:
                if t[0] == u:
                    new_r.add((v,) + t[1:])
                elif t[0] == v:
                    new_r.add((u,) + t[1:])
            by_r[r].update(new_r)
        for r in range(1, d):
            add_next = set()
            for t in by_r[r]:
                if t[0] == u or t[0] == v:
                    add_next.add((u,) + t)
                    add_next.add((v,) + t)
            by_r[r + 1].update(add_next)


def depth_complete(state, n, r):
    target = n ** r
    for j in range(n):
        if len(state[j][r]) != target:
            return False
    return True


def check_factivity(state, n, d):
    for j in range(n):
        by_r = state[j]
        for r in range(1, d):
            for t in by_r[r + 1]:
                if t[1:] not in by_r[r]:
                    return False
    return True


def simulate_protocol(n, edges, calls, d, audit_lemmas=False):
    edge_set = {(min(u, v), max(u, v)) for (u, v) in edges}
    for u, v in calls:
        if (min(u, v), max(u, v)) not in edge_set:
            return False, "illegal_edge"

    state = init_state(n, d)
    if audit_lemmas and not check_factivity(state, n, d):
        fail("Factivity failed at t=0")

    # Track Lemma 2 witnesses for each depth r in 1..d-1
    t_r = {}
    witness = {}  # r -> (j, f_tuple, knower_set)
    lemma2_steps = 0

    for step, (u, v) in enumerate(calls, 1):
        prev_incomplete = []
        if audit_lemmas:
            for r in range(1, d):
                if r not in t_r and not depth_complete(state, n, r):
                    prev_incomplete.append(r)

        # Snapshot missing fluents for any r that might complete on this step
        missing_before = {}
        if audit_lemmas and prev_incomplete:
            for r in prev_incomplete:
                # Find one missing fluent (j, t) of depth r
                found = None
                for j in range(n):
                    if len(state[j][r]) < n ** r:
                        # Construct one missing tuple deterministically
                        # (only used on small audit graphs)
                        stack = [()]
                        while stack and found is None:
                            pref = stack.pop()
                            if len(pref) == r:
                                if pref not in state[j][r]:
                                    found = (j, pref)
                            else:
                                for a in range(n - 1, -1, -1):
                                    stack.append(pref + (a,))
                        if found is not None:
                            break
                if found is not None:
                    missing_before[r] = found

        apply_call(state, n, d, u, v)

        if audit_lemmas:
            if not check_factivity(state, n, d):
                fail("Factivity failed at step " + str(step))

            # Check existing witnesses for single-new-knower propagation
            for r, (wj, wf, prev_I) in list(witness.items()):
                cur_I = {w for w in range(n) if (w,) + wf in state[wj][r + 1]}
                if not prev_I.issubset(cur_I):
                    fail("Knower monotonicity violated")
                if wf[0] not in cur_I:
                    fail("Outermost-agent lock violated")
                if len(cur_I - prev_I) > 1:
                    fail("Single-new-knower propagation violated")
                witness[r] = (wj, wf, cur_I)
                lemma2_steps += 1

            # Check newly completed depths
            for r in prev_incomplete:
                if depth_complete(state, n, r):
                    t_r[r] = step
                    wj, wf = missing_before[r]
                    if wf[0] not in (u, v):
                        fail("Outermost agent not in completing call endpoints")
                    cur_I = {w for w in range(n) if (w,) + wf in state[wj][r + 1]}
                    if cur_I != {u, v}:
                        fail("Initial knower set I(t_r) != {u, v}")
                    witness[r] = (wj, wf, cur_I)

    for r in range(1, d + 1):
        if not depth_complete(state, n, r):
            return False, "incomplete_depth_" + str(r)

    if audit_lemmas:
        for r in range(1, d):
            if r not in t_r:
                fail("Depth " + str(r) + " completion step not recorded")
            if r + 1 in t_r and t_r[r + 1] - t_r[r] < n - 2:
                fail("Depth increment < n - 2")

    return True, lemma2_steps


def spanning_order_protocol(edge_order, d):
    m = len(edge_order)
    seq = list(edge_order)
    for s in range(1, d + 1):
        if s % 2 == 1:
            seq.extend(edge_order[m - 2::-1])
        else:
            seq.extend(edge_order[1:])
    return seq


def spider_sk_protocol(k, d):
    edges = []
    for i in range(1, k + 1):
        edges.append((0, 2 * i - 1))
        edges.append((2 * i - 1, 2 * i))
    seq = []
    for i in range(2, k + 1):
        seq.append((2 * i - 1, 2 * i))
    for i in range(2, k + 1):
        seq.append((0, 2 * i - 1))
    seq.append((0, 1))
    seq.append((1, 2))
    for c in range(d - 1):
        src = 1 if c % 2 == 0 else 2
        dst = 2 if c % 2 == 0 else 1
        seq.append((0, 2 * src - 1))
        for j in range(3, k + 1):
            seq.append((0, 2 * j - 1))
            seq.append((2 * j - 1, 2 * j))
            seq.append((0, 2 * j - 1))
        seq.append((0, 2 * dst - 1))
        seq.append((2 * dst - 1, 2 * dst))
    cur = 1 if (d - 1) % 2 == 0 else 2
    seq.append((0, 2 * cur - 1))
    for j in range(1, k + 1):
        if j != cur:
            seq.append((0, 2 * j - 1))
    for j in range(1, k + 1):
        if j != cur:
            seq.append((2 * j - 1, 2 * j))
    return 2 * k + 1, edges, seq


def main():
    # 1. Verify Cooper et al. Theorem 4 counterexample on P_4 (01, 23, 12, 01, 23)
    p4_edges = [(0, 1), (1, 2), (2, 3)]
    ce_calls = [(0, 1), (2, 3), (1, 2), (0, 1), (2, 3)]
    st = init_state(4, 2)
    for u, v in ce_calls:
        apply_call(st, 4, 2, u, v)
    if not depth_complete(st, 4, 1):
        fail("P4 counterexample did not complete depth 1")
    if (0,) not in st[2][1]:
        fail("K_0 s_2 should be true at step 5")
    if (2, 0) in st[2][2] or (3, 0) in st[2][2]:
        fail("Cooper et al. counterexample check failed: K_2 K_0 s_2 or K_3 K_0 s_2 was true")
    # Also verify a fluent newly completed on call 5 (2, 3), namely K_3 s_0:
    if (2, 3) not in st[0][2] or (3, 3) not in st[0][2]:
        fail("Lemma 2 initial knower set failed on P4 counterexample")
    if (0, 3) in st[0][2] or (1, 3) in st[0][2]:
        fail("Lemma 2 knower set exceeded {2, 3} on P4 counterexample")

    # 2. Lemma 1 + Lemma 2 full step-by-step audit on 6 representative protocols
    lemma_audit_cases = [
        ("C4_d3", 4, [(0, 1), (1, 2), (2, 3), (3, 0)],
         [(0, 1), (2, 3), (1, 2), (3, 0), (0, 1), (2, 3), (1, 2), (3, 0)], 3),
        ("P4_d3", 4, p4_edges, spanning_order_protocol(p4_edges, 3), 3),
        ("K13_d3", 4, [(0, 1), (0, 2), (0, 3)],
         spanning_order_protocol([(0, 1), (0, 2), (0, 3)], 3), 3),
        ("P5_d2", 5, [(0, 1), (1, 2), (2, 3), (3, 4)],
         spanning_order_protocol([(0, 1), (1, 2), (2, 3), (3, 4)], 2), 2),
        ("T_d2", 6, [(1, 4), (0, 1), (0, 5), (0, 2), (2, 3)],
         spanning_order_protocol([(1, 4), (0, 1), (0, 5), (0, 2), (2, 3)], 2), 2),
        ("S3_d2", 7, spider_sk_protocol(3, 2)[1], spider_sk_protocol(3, 2)[2], 2),
    ]
    total_lemma_steps = 0
    for name, n, edges, calls, d in lemma_audit_cases:
        ok, steps = simulate_protocol(n, edges, calls, d, audit_lemmas=True)
        if not ok:
            fail("Lemma audit failed on " + name)
        total_lemma_steps += steps

    # 3. Theorem 2 spanning-order optimal protocols: m(G, d) = 1 + (d + 1)(n - 2)
    spanning_specs = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], [1, 2, 3]),
        ("P5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2, 3]),
        ("P6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2, 3]),
        ("P7", 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], [1, 2, 3]),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)], [1, 2, 3]),
        ("K1,4", 5, [(0, 1), (0, 2), (0, 3), (0, 4)], [1, 2]),
        ("K1,5", 6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [1, 2]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2]),
        ("C6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2]),
        ("T", 6, [(1, 4), (0, 1), (0, 5), (0, 2), (2, 3)], [1, 2, 3, 4]),
        ("S+", 7, [(1, 2), (1, 3), (3, 4), (0, 3), (0, 5), (5, 6)], [1, 2, 3]),
    ]
    spanning_checked = 0
    for name, n, ord_edges, ds in spanning_specs:
        for d in ds:
            seq = spanning_order_protocol(ord_edges, d)
            expected = 1 + (d + 1) * (n - 2)
            if len(seq) != expected:
                fail("Spanning length mismatch on " + name)
            ok, _ = simulate_protocol(n, ord_edges, seq, d, audit_lemmas=False)
            if not ok:
                fail("Spanning protocol failed on " + name + " d=" + str(d))
            spanning_checked += 1

    # 4. Theorem 3 universal symmetric-spider protocols: (3k - 3)d + (k + 2)
    spider_specs = [
        (3, [1, 2, 3, 4]),
        (4, [1, 2, 3]),
    ]
    spider_checked = 0
    for k, ds in spider_specs:
        for d in ds:
            n, edges, seq = spider_sk_protocol(k, d)
            expected = (3 * k - 3) * d + (k + 2)
            if len(seq) != expected:
                fail("Spider length mismatch on S_" + str(k))
            ok, _ = simulate_protocol(n, edges, seq, d, audit_lemmas=False)
            if not ok:
                fail("Spider protocol failed on S_" + str(k) + " d=" + str(d))
            spider_checked += 1

    # 5. Negative controls (3/3)
    neg_pass = 0
    # negative_control 1: truncate S_3 d=4 (29 -> 28 calls) must fail
    n3, e3, seq3_4 = spider_sk_protocol(3, 4)
    ok_nc1, _ = simulate_protocol(n3, e3, seq3_4[:-1], 4, audit_lemmas=False)
    if ok_nc1:
        fail("NEGATIVE_CONTROL 1 failed: truncated S_3 d=4 succeeded")
    neg_pass += 1

    # negative_control 2: replay S+ d=2 (16 calls using edge 13) on S_3 (no edge 13) must reject
    sp_seq_2 = spanning_order_protocol([(1, 2), (1, 3), (3, 4), (0, 3), (0, 5), (5, 6)], 2)
    ok_nc2, reason_nc2 = simulate_protocol(7, e3, sp_seq_2, 2, audit_lemmas=False)
    if ok_nc2 or reason_nc2 != "illegal_edge":
        fail("NEGATIVE_CONTROL 2 failed: S+ shortcut was not rejected on S_3")
    neg_pass += 1

    # negative_control 3: truncate P_7 d=3 (21 -> 20 calls) must fail
    p7_ord = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
    p7_seq_3 = spanning_order_protocol(p7_ord, 3)
    ok_nc3, _ = simulate_protocol(7, p7_ord, p7_seq_3[:-1], 3, audit_lemmas=False)
    if ok_nc3:
        fail("NEGATIVE_CONTROL 3 failed: truncated P_7 d=3 succeeded")
    neg_pass += 1

    print(
        "METAPHYSICA_GOSSIP_PASS "
        "ce_p4=1/1 "
        "lemma_audits=" + str(len(lemma_audit_cases)) + "/" + str(len(lemma_audit_cases)) + " "
        "lemma2_steps=" + str(total_lemma_steps) + " "
        "spanning_opt=" + str(spanning_checked) + "/" + str(spanning_checked) + " "
        "spider_all_d=" + str(spider_checked) + "/" + str(spider_checked) + " "
        "negative_control=" + str(neg_pass) + "/3"
    )


if __name__ == "__main__":
    main()
