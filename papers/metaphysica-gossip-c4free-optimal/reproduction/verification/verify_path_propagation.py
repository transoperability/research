#!/usr/bin/env python3
"""Pure-Python stdlib-only (-O immune, 5-ZERO: 0 floats, 0 asserts, 0 divisions)
verifier for path endpoint-flow, mandatory edge overlap, reflexive self-knowledge,
and single-knower propagation in bidirectional epistemic gossip.
"""

import itertools
import json
from pathlib import Path


def fail(msg):
    """Raise deterministic RuntimeError (immune to python3 -O)."""
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def make_engine(n, d):
    """Build exact Cooper et al. (2016) bitmask transition engine."""
    offsets = {}
    cur = 0
    for r in range(1, d + 1):
        offsets[r] = cur
        cur += n ** (r + 1)
    total_bits = cur

    def bit_of(r, tup):
        val = 0
        for x in tup:
            val = val * n + x
        return 1 << (offsets[r] + val)

    init_mask = 0
    for r in range(1, d + 1):
        for tup in itertools.product(range(n), repeat=r + 1):
            if tup[-2] == tup[-1]:
                init_mask |= bit_of(r, tup)

    goal_mask = (1 << total_bits) - 1

    rules = {}
    for u in range(n):
        for v in range(u + 1, n):
            uv_rules = []
            for r in range(1, d + 1):
                for tail in itertools.product(range(n), repeat=r):
                    trig = bit_of(r, (u,) + tail) | bit_of(r, (v,) + tail)
                    eff = 0
                    for m in range(0, d - r + 1):
                        for pref in itertools.product((u, v), repeat=m + 1):
                            eff |= bit_of(r + m, pref + tail)
                    uv_rules.append((trig, eff))
            rules[(u, v)] = uv_rules

    def step(state, edge):
        u, v = edge if edge[0] < edge[1] else (edge[1], edge[0])
        nxt = state
        for trig, eff in rules[(u, v)]:
            if state & trig:
                nxt |= eff
        return nxt

    return init_mask, goal_mask, step, bit_of


def check_invariants_bfs(n, d, edges):
    """Verify reflexive self-knowledge (K_a g => K_a K_a g) and
    single-knower propagation (at most 1 new knower per call for any true fluent)
    across all reachable states.
    """
    init_m, _, step, bit_of = make_engine(n, d)
    fluents = []
    for r in range(1, d):
        for tup in itertools.product(range(n), repeat=r + 1):
            bf = bit_of(r, tup)
            b_self = bit_of(r + 1, (tup[0],) + tup)
            knower_bits = tuple(bit_of(r + 1, (a,) + tup) for a in range(n))
            fluents.append((bf, b_self, knower_bits))

    visited = {init_m}
    frontier = [init_m]
    while frontier:
        nxt = []
        for st in frontier:
            for bf, b_self, _ in fluents:
                if (st & bf) and not (st & b_self):
                    fail(f"Reflexive self-knowledge failed on n={n}, d={d}")
            for e in edges:
                ns = step(st, e)
                for bf, _, kbits in fluents:
                    if st & bf:
                        k_before = sum(1 for kb in kbits if st & kb)
                        k_after = sum(1 for kb in kbits if ns & kb)
                        if k_after - k_before >= 2:
                            fail(f"Single-knower propagation failed on n={n}, d={d}, edge={e}")
                if ns not in visited:
                    visited.add(ns)
                    nxt.append(ns)
        frontier = nxt
    return len(visited)


def check_p4_p5_edge_patterns():
    """Verify that ALL optimal d=2 protocols on P_4 (len 7) and P_5 (len 10)
    have the unique edge-multiplicity pattern (2, 3, ..., 3, 2).
    """
    # P_4, d=2, len 7
    init_4, goal_4, step_4, _ = make_engine(4, 2)
    edges_4 = [(0, 1), (1, 2), (2, 3)]
    layers_4 = [{(init_4, (0, 0, 0))}]
    for _ in range(7):
        nxt = set()
        for st, cnt in layers_4[-1]:
            for idx, e in enumerate(edges_4):
                ns = step_4(st, e)
                nc = list(cnt)
                nc[idx] += 1
                nxt.add((ns, tuple(nc)))
        layers_4.append(nxt)
    opt_4 = {cnt for st, cnt in layers_4[7] if st == goal_4}
    if opt_4 != {(2, 3, 2)}:
        fail(f"P_4 d=2 optimal edge counts {opt_4} != {{(2, 3, 2)}}")

    # P_5, d=2, len 10
    init_5, goal_5, step_5, _ = make_engine(5, 2)
    edges_5 = [(0, 1), (1, 2), (2, 3), (3, 4)]
    layers_5 = [{(init_5, (0, 0, 0, 0))}]
    for _ in range(10):
        nxt = set()
        for st, cnt in layers_5[-1]:
            for idx, e in enumerate(edges_5):
                ns = step_5(st, e)
                nc = list(cnt)
                nc[idx] += 1
                nxt.add((ns, tuple(nc)))
        layers_5.append(nxt)
    opt_5 = {cnt for st, cnt in layers_5[10] if st == goal_5}
    if opt_5 != {(2, 3, 3, 2)}:
        fail(f"P_5 d=2 optimal edge counts {opt_5} != {{(2, 3, 3, 2)}}")


def check_minimal_breaking_cases(witness_path):
    """Verify the three minimal breaking cases / scope boundaries."""
    # 1. Completing-call knowledge assumption breaks on P_4 d=1: 01,23,12,01,23
    init_4, goal_4, step_4, bit_4 = make_engine(4, 2)
    d1_mask = (1 << 16) - 1
    st = init_4
    seq = [(0, 1), (2, 3), (1, 2), (0, 1)]
    for e in seq:
        st = step_4(st, e)
    if (st & d1_mask) == d1_mask:
        fail("P_4 d=1 unexpectedly complete after 4 calls")
    st_after = step_4(st, (2, 3))
    if (st_after & d1_mask) != d1_mask:
        fail("P_4 d=1 sequence did not complete at call 5")
    k0s2 = bit_4(1, (0, 2))
    k2k0s2 = bit_4(2, (2, 0, 2))
    k3k0s2 = bit_4(2, (3, 0, 2))
    if not (st_after & k0s2) or (st_after & k2k0s2) or (st_after & k3k0s2):
        fail("Completing-call counterexample condition not observed on P_4 d=1")

    # 2. Pendant-edge multiplicity >= 2 breaks at d=1 on P_4 (edge (2,3) used once)
    with open(witness_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    records = {r["id"]: r for r in data["optimal_witnesses"]}
    p4_d1_proto = [tuple(sorted(e)) for e in records["P4_d1"]["proto"]]
    if p4_d1_proto.count((2, 3)) != 1:
        fail("Expected P4_d1 witness to use pendant edge (2,3) exactly once")

    # 3. Verify P_6 d=2 witness has edge counts (2, 3, 3, 3, 2) and negative control fails
    p6_d2_proto = [tuple(sorted(e)) for e in records["P6_d2"]["proto"]]
    p6_counts = tuple(p6_d2_proto.count((i, i + 1)) for i in range(5))
    if p6_counts != (2, 3, 3, 3, 2):
        fail(f"P6_d2 edge counts {p6_counts} != (2, 3, 3, 3, 2)")

    # Negative control: verify that no 6-call protocol reaches P_4 d=2 goal
    init_4, goal_4, step_4, _ = make_engine(4, 2)
    edges_4 = [(0, 1), (1, 2), (2, 3)]
    frontier = {init_4}
    for _ in range(6):
        nxt = set()
        for s in frontier:
            for e in edges_4:
                nxt.add(step_4(s, e))
        frontier = nxt
        if goal_4 in frontier:
            fail("Negative control failed: P_4 d=2 reached in <= 6 calls")


def main():
    here = Path(__file__).resolve().parent
    w_local = here / "gossip_witnesses.json"
    w_parent = here.parent / "witnesses" / "gossip_witnesses.json"
    witness_path = w_local if w_local.exists() else w_parent

    s_p4_d2 = check_invariants_bfs(4, 2, [(0, 1), (1, 2), (2, 3)])
    s_p4_d3 = check_invariants_bfs(4, 3, [(0, 1), (1, 2), (2, 3)])
    s_c4_d3 = check_invariants_bfs(4, 3, [(0, 2), (0, 3), (1, 2), (1, 3)])
    s_k13_d3 = check_invariants_bfs(4, 3, [(0, 1), (0, 2), (0, 3)])
    s_p5_d2 = check_invariants_bfs(5, 2, [(0, 1), (1, 2), (2, 3), (3, 4)])

    check_p4_p5_edge_patterns()
    check_minimal_breaking_cases(witness_path)

    print(
        "PASS: verify_path_propagation (5-ZERO, -O immune): "
        f"BFS states checked ({s_p4_d2},{s_p4_d3},{s_c4_d3},{s_k13_d3},{s_p5_d2}), "
        "0 self-knowledge/propagation violations, "
        "unique P4/P5 edge-multiplicity patterns + P6 (2,3,3,3,2) + 3 boundary/control checks PASS."
    )


if __name__ == "__main__":
    main()
