#!/usr/bin/env python3
"""Independent stdlib-only (-O immune) pure-integer verifier for all 11 non-isomorphic n=7 trees (Gossip d=2)."""

import itertools
import json
import os


def fail(msg):
    """Raise RuntimeError regardless of -O."""
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def make_gossip_engine(n, d, repeated_owner):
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
            if repeated_owner:
                if all(x == tup[-1] for x in tup):
                    init_mask |= bit_of(r, tup)
            else:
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

    return init_mask, goal_mask, step


def check_caterpillar(n, edges):
    """True iff removing leaves leaves a path (or single vertex / empty)."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    nonleaves = [i for i in range(n) if len(adj[i]) > 1]
    for i in nonleaves:
        if sum(1 for w in adj[i] if len(adj[w]) > 1) > 2:
            return False
    return True


def count_consec_orders(edges):
    """Count edge permutations where each consecutive pair shares a vertex; return (count, first_order)."""
    count = 0
    first_order = None
    for perm in itertools.permutations(edges):
        ok = True
        for idx in range(len(perm) - 1):
            a, b = perm[idx]
            c, d = perm[idx + 1]
            if a != c and a != d and b != c and b != d:
                ok = False
                break
        if ok:
            count += 1
            if first_order is None:
                first_order = list(perm)
    return count, first_order


def simulate(edges, proto, init_m, goal_m, step):
    allowed = {tuple(sorted(e)) for e in edges}
    st = init_m
    for e in proto:
        ne = tuple(sorted(e))
        if ne not in allowed:
            fail(f"Disallowed edge {ne}")
        st = step(st, ne)
    return st == goal_m


def resolve_witness_path():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "tree7_all11.json"),
        os.path.join(os.path.dirname(here), "witnesses", "tree7_all11.json"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    fail("Could not locate tree7_all11.json")


def main():
    witness_path = resolve_witness_path()
    with open(witness_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    records = data["trees"]
    if len(records) != 11:
        fail(f"Expected 11 non-isomorphic n=7 trees, got {len(records)}")

    canon_seen = set()
    init_m, goal_m, step_m = make_gossip_engine(7, 2, False)
    init_r, goal_r, step_r = make_gossip_engine(7, 2, True)
    cats = 0
    noncats = 0
    tampers = 0
    sweeps_ok = 0

    for rec in records:
        edges = [tuple(e) for e in rec["edges"]]
        proto = [tuple(e) for e in rec["proto"]]
        adj = [[0] * 7 for _ in range(7)]
        for u, v in edges:
            adj[u][v] = adj[v][u] = 1
        best = None
        for perm in itertools.permutations(range(7)):
            seq = tuple(adj[perm[i]][perm[j]] for i in range(7) for j in range(i + 1, 7))
            if best is None or seq < best:
                best = seq
        if best in canon_seen:
            fail(f"Duplicate isomorphism class at {rec['id']}")
        canon_seen.add(best)

        is_cat = check_caterpillar(7, edges)
        if is_cat != rec["is_caterpillar"]:
            fail(f"Caterpillar flag mismatch on {rec['id']}")

        consec_cnt, first_order = count_consec_orders(edges)
        if is_cat:
            cats += 1
            if rec["opt_d2"] != 16:
                fail(f"Expected 16-call bound for caterpillar {rec['id']}, got {rec['opt_d2']}")
            if consec_cnt == 0 or first_order is None:
                fail(f"Expected consecutive-incident edge ordering for caterpillar {rec['id']}")
            sweep16 = first_order + list(reversed(first_order[:-1])) + first_order[1:]
            if len(sweep16) != 16:
                fail(f"Expected 16-call sweep on {rec['id']}, got {len(sweep16)}")
            if not simulate(edges, sweep16, init_m, goal_m, step_m):
                fail(f"16-call consecutive sweep failed under Cooper M2 on {rec['id']}")
            if not simulate(edges, sweep16, init_r, goal_r, step_r):
                fail(f"16-call consecutive sweep failed under repeated-owner R2 on {rec['id']}")
            sweeps_ok += 1
        else:
            noncats += 1
            if rec["opt_d2"] != 17:
                fail(f"Expected 17-call witness for non-caterpillar {rec['id']}, got {rec['opt_d2']}")
            if consec_cnt != 0:
                fail(f"Expected 0 consecutive-incident edge orderings for {rec['id']}, got {consec_cnt}")

        if len(proto) != rec["opt_d2"]:
            fail(f"Proto length mismatch on {rec['id']}")
        if not simulate(edges, proto, init_m, goal_m, step_m):
            fail(f"Archived protocol failed under Cooper M2 on {rec['id']}")
        if not simulate(edges, proto, init_r, goal_r, step_r):
            fail(f"Archived protocol failed under repeated-owner R2 on {rec['id']}")
        if simulate(edges, proto[:-1], init_m, goal_m, step_m):
            fail(f"Tamper truncation unexpectedly succeeded under M2 on {rec['id']}")
        if simulate(edges, proto[:-1], init_r, goal_r, step_r):
            fail(f"Tamper truncation unexpectedly succeeded under R2 on {rec['id']}")
        tampers += 1

    if cats != 10 or noncats != 1 or sweeps_ok != 10:
        fail(f"Expected 10 caterpillars (10 sweeps) and 1 non-caterpillar, got {cats}/{sweeps_ok}/{noncats}")

    print(
        f"PASS: verify_tree7_all11 (-O immune, pure-integer): 11/11 non-isomorphic n=7 trees verified "
        f"(10 caterpillars 16-call M2/R2 + consecutive-sweep verified, 1 spider S_2,2,2 17-call M2/R2 verified "
        f"with 0/720 consecutive orderings), {tampers}/11 tampers rejected."
    )


if __name__ == "__main__":
    main()
