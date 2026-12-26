#!/usr/bin/env python3
"""Independent stdlib-only (-O immune) verifier for epistemic-gossip-c4free.

Implements Cooper et al. (arXiv:1606.03244v2 Sec 2) epistemic fluent semantics from scratch,
verifies Epistemic Soundness Invariant (K_k f => f), checks all optimal witness protocols,
runs exact exhaustive BFS lower bounds (up to P_6 d=2), and validates negative tamper controls.
"""

import itertools
import json
from pathlib import Path


def fail(msg):
    """Raise deterministic RuntimeError (immune to python3 -O)."""
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def make_cooper_engine(n, d):
    """Build exact Cooper (2016) bitmask transition engine for depth 1..d fluents."""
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

    # Initial state: K_{i_1}...K_{i_r} s_j holds iff i_r == j (Cooper lines 161-164)
    init_mask = 0
    for r in range(1, d + 1):
        for tup in itertools.product(range(n), repeat=r + 1):
            if tup[-2] == tup[-1]:
                init_mask |= bit_of(r, tup)

    goal_mask = (1 << total_bits) - 1

    # Precompute rule pairs (trigger_mask, effect_mask) for every unordered pair (u, v)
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

    # Build soundness pairs (bit(K_k f), bit(f)) for depth >= 2 to verify K_k f => f invariant
    soundness_pairs = []
    for r in range(2, d + 1):
        for tup in itertools.product(range(n), repeat=r + 1):
            soundness_pairs.append((bit_of(r, tup), bit_of(r - 1, tup[1:])))

    return init_mask, goal_mask, step, soundness_pairs


def simulate_protocol(n, d, edges_allowed, proto, check_soundness=False):
    """Simulate protocol; verify edges are allowed and optionally assert K_k f => f."""
    allowed = {tuple(sorted(e)) for e in edges_allowed}
    init_m, goal_m, step, spairs = make_cooper_engine(n, d)
    st = init_m
    if check_soundness:
        for b_kf, b_f in spairs:
            if (st & b_kf) and not (st & b_f):
                fail("Soundness invariant violated at t=0")
    for e in proto:
        ne = tuple(sorted(e))
        if ne not in allowed:
            fail(f"Disallowed edge {ne} used in protocol")
        st = step(st, ne)
        if check_soundness:
            for b_kf, b_f in spairs:
                if (st & b_kf) and not (st & b_f):
                    fail(f"Soundness invariant violated after {ne}")
    return st == goal_m


def bfs_exact_opt(n, d, edges):
    """Exact BFS lower-bound verification: returns minimum call count."""
    norm_edges = [tuple(sorted(e)) for e in edges]
    init_m, goal_m, step, _ = make_cooper_engine(n, d)
    if init_m == goal_m:
        return 0
    visited = {init_m}
    frontier = [init_m]
    depth = 0
    while frontier:
        depth += 1
        nxt = []
        for st in frontier:
            for e in norm_edges:
                ns = step(st, e)
                if ns == goal_m:
                    return depth
                if ns not in visited:
                    visited.add(ns)
                    nxt.append(ns)
        frontier = nxt
    fail("Disconnected graph in BFS")


def main():
    here = Path(__file__).resolve().parent
    w_local = here / "gossip_witnesses.json"
    w_parent = here.parent / "witnesses" / "gossip_witnesses.json"
    w_path = w_local if w_local.exists() else w_parent
    with open(w_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    records = data["optimal_witnesses"]
    bfs_count = 0
    tamper_count = 0

    for idx, rec in enumerate(records):
        n, d = rec["n"], rec["d"]
        edges = [tuple(e) for e in rec["edges"]]
        proto = [tuple(e) for e in rec["proto"]]
        if len(proto) != rec["opt"]:
            fail(f"{rec['id']}: proto len {len(proto)} != opt {rec['opt']}")

        check_snd = (idx < 6)  # verify soundness invariant thoroughly on n=4 C_4, P_4 d=1..3
        if not simulate_protocol(n, d, edges, proto, check_soundness=check_snd):
            fail(f"{rec['id']}: protocol failed to reach goal T_{d+1}")

        if rec["bfs_lower_verified"]:
            got_opt = bfs_exact_opt(n, d, edges)
            if got_opt != rec["opt"]:
                fail(f"{rec['id']}: BFS opt {got_opt} != recorded {rec['opt']}")
            bfs_count += 1

        # Negative control / tamper check: dropping last call MUST NOT reach goal
        if simulate_protocol(n, d, edges, proto[:-1], check_soundness=False):
            fail(f"{rec['id']}: truncated protocol unexpectedly succeeded!")
        tamper_count += 1

    # Explicit negative control: removing shortcut edge (1,3) from Spider7+(1,3) rejects its 16-call proto
    sp7_plus = [r for r in records if r["id"] == "Spider7_plus_13_d2"][0]
    sp7_base_edges = [
        tuple(e) for e in next(r for r in records if r["id"] == "Spider7_d2")["edges"]
    ]
    rejected_shortcut = False
    try:
        simulate_protocol(7, 2, sp7_base_edges, [tuple(e) for e in sp7_plus["proto"]])
    except RuntimeError:
        rejected_shortcut = True
    if not rejected_shortcut:
        fail("Negative control failed: Spider7+(1,3) proto accepted without edge (1,3)")

    # Verify Cooper universal Hamiltonian bound 1+(d+1)(n-2) across all P_n records
    for rec in records:
        if rec["id"].startswith("P"):
            expected = 1 + (rec["d"] + 1) * (rec["n"] - 2)
            if rec["opt"] != expected:
                fail(f"{rec['id']}: expected 1+(d+1)(n-2)={expected}, got {rec['opt']}")

    print(
        f"PASS: verify_gossip_c4free (-O immune): "
        f"{len(records)}/{len(records)} protocols PASS, "
        f"{bfs_count} exact BFS optima matched, "
        f"{tamper_count}/{len(records)} truncation rejections + negative-control shortcut PASS."
    )


if __name__ == "__main__":
    main()
