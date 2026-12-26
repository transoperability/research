#!/usr/bin/env python3
"""Independent stdlib-only (-O immune, pure-integer) verifier for all 23 non-isomorphic n=8 trees
under Gossip_T(2) (both Cooper et al. M_2 and repeated-owner R_2 initial states) and constructive
alternating-sweep upper bounds.
"""

import itertools
import json
import os
import random


def fail(msg):
    """Raise RuntimeError unconditionally even under python -O."""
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
    """True iff removing leaves leaves a path (or <=1 vertex)."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    nonleaves = [i for i in range(n) if len(adj[i]) > 1]
    for i in nonleaves:
        if sum(1 for w in adj[i] if len(adj[w]) > 1) > 2:
            return False
    return True


def canon_graph(n, edges):
    """Exact S_n canonical form (for n<=8, 8!=40320)."""
    best = None
    for perm in itertools.permutations(range(n)):
        relabelled = tuple(sorted((min(perm[u], perm[v]), max(perm[u], perm[v])) for u, v in edges))
        if best is None or relabelled < best:
            best = relabelled
    return best


def count_consec_orders(edges):
    """Count edge permutations where every consecutive pair shares an endpoint."""
    count = 0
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
    return count


def simulate(edges, proto, init_m, goal_m, step, d1_goal_mask=None):
    allowed = {tuple(sorted(e)) for e in edges}
    st = init_m
    d1_step = 0
    for idx, e in enumerate(proto, 1):
        ne = tuple(sorted(e))
        if ne not in allowed:
            fail(f"Disallowed edge {ne}")
        st = step(st, ne)
        if d1_goal_mask is not None and d1_step == 0 and (st & d1_goal_mask) == d1_goal_mask:
            d1_step = idx
    return st == goal_m, d1_step


def build_caterpillar_schedule(n, edges, d):
    """Exact alternating hair-collecting spine sweep achieving 1 + (d+1)(n-2)."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    core = [i for i in range(n) if len(adj[i]) > 1]
    if len(core) == 1:
        c = core[0]
        leaves = sorted(v for v in range(n) if v != c)
        xL, xR = leaves[0], leaves[-1]
        mid = leaves[1:-1]
        seq = [(c, l) for l in leaves]
        for k in range(1, d + 1):
            if k % 2 == 1:
                seq.extend([(c, l) for l in mid] + [(c, xL)])
            else:
                seq.extend([(c, l) for l in mid] + [(c, xR)])
        return seq

    core_set = set(core)
    core_adj = {v: [u for u in adj[v] if u in core_set] for v in core}
    ends = [v for v in core if len(core_adj[v]) == 1]
    if len(ends) != 2:
        fail("Not a caterpillar")
    spine = [ends[0]]
    prev = -1
    cur = ends[0]
    while len(spine) < len(core):
        nxts = [w for w in core_adj[cur] if w != prev]
        if len(nxts) != 1:
            fail("Non-path spine")
        prev, cur = cur, nxts[0]
        spine.append(cur)
    hairs = {v: sorted(u for u in adj[v] if u not in core_set) for v in spine}
    if not hairs[spine[0]] or not hairs[spine[-1]]:
        fail("Spine endpoint missing leaf")

    seq = []
    for i, v in enumerate(spine):
        for h in hairs[v]:
            seq.append((v, h))
        if i + 1 < len(spine):
            seq.append((v, spine[i + 1]))
    for k in range(1, d + 1):
        if k % 2 == 1:
            for i in range(len(spine) - 1, -1, -1):
                v = spine[i]
                hs = hairs[v][:-1] if i == len(spine) - 1 else hairs[v]
                for h in hs:
                    seq.append((v, h))
                if i > 0:
                    seq.append((v, spine[i - 1]))
        else:
            for i, v in enumerate(spine):
                hs = hairs[v][:-1] if i == 0 else hairs[v]
                for h in hs:
                    seq.append((v, h))
                if i + 1 < len(spine):
                    seq.append((v, spine[i + 1]))
    return seq



def check_d2_propagation(n, edges, proto, repeated_owner):
    """Independently verify the (2n-3)+(n-2) depth-2 propagation invariant under M2 or R2."""
    init_m, goal_m, step = make_gossip_engine(n, 2, repeated_owner)
    d1_goal = (1 << (n * n)) - 1
    d2_off = n * n

    def d1_bit(i, j):
        return 1 << (i * n + j)

    def d2_bit(a, i, j):
        return 1 << (d2_off + (a * n + i) * n + j)

    for a in range(n):
        for i in range(n):
            for j in range(n):
                if i != j and (init_m & d2_bit(a, i, j)):
                    fail(f"Initial state violation for K_{a}K_{i}s_{j} (repeated_owner={repeated_owner})")

    states = [init_m]
    st = init_m
    c_idx = 0
    for idx, e in enumerate(proto, 1):
        st = step(st, e)
        states.append(st)
        if c_idx == 0 and (st & d1_goal) == d1_goal:
            c_idx = idx
    if c_idx == 0:
        fail("Depth-1 never completed")

    prev_st = states[c_idx - 1]
    curr_st = states[c_idx]
    acquired = [
        (i, j)
        for i in range(n)
        for j in range(n)
        if i != j and not (prev_st & d1_bit(i, j)) and (curr_st & d1_bit(i, j))
    ]
    if not acquired:
        fail("No new depth-1 fact acquired at depth-1 completion call")

    for i, j in acquired:
        before_cnt = sum(1 for a in range(n) if prev_st & d2_bit(a, i, j))
        if before_cnt != 0:
            fail(f"Pre-call knowledge nonzero for last-acquired K_{i}s_{j}")
        after_cnt = sum(1 for a in range(n) if curr_st & d2_bit(a, i, j))
        if after_cnt > 2:
            fail(f"Post-call knowledge >2 ({after_cnt}) for K_{i}s_{j}")
        if not (curr_st & d2_bit(i, i, j)):
            fail(f"Agent {i} missing self-knowledge K_{i}K_{i}s_{j} after call {c_idx}")
        prev_cnt = after_cnt
        for t in range(c_idx + 1, len(states)):
            cnt = sum(1 for a in range(n) if states[t] & d2_bit(a, i, j))
            if cnt < prev_cnt or cnt - prev_cnt > 1:
                fail(f"Step {t} increment out of [0,1]: {prev_cnt} -> {cnt}")
            prev_cnt = cnt
        if prev_cnt != n:
            fail(f"Final knowledge count {prev_cnt} != {n}")
    return c_idx, len(proto) - c_idx


def resolve_witness_path():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "tree8_all23.json"),
        os.path.join(os.path.dirname(here), "witnesses", "tree8_all23.json"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    fail("Could not locate tree8_all23.json")


def main():
    witness_path = resolve_witness_path()
    with open(witness_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    records = data["trees"]
    if len(records) != 23:
        fail(f"Expected 23 trees on n=8, got {len(records)}")

    init_m, goal_m, step_m = make_gossip_engine(8, 2, False)
    init_r, goal_r, step_r = make_gossip_engine(8, 2, True)
    d1_goal_8 = (1 << 64) - 1

    canon_seen = set()
    cats = 0
    noncats = 0
    tampers = 0

    for rec in records:
        edges = [tuple(e) for e in rec["edges"]]
        if len(edges) != 7:
            fail(f"{rec['id']}: expected 7 edges")
        cg = canon_graph(8, edges)
        if cg in canon_seen:
            fail(f"{rec['id']}: duplicate isomorphism class")
        canon_seen.add(cg)

        cat = check_caterpillar(8, edges)
        if cat != rec["is_caterpillar"]:
            fail(f"{rec['id']}: caterpillar mismatch")

        consec_cnt = count_consec_orders(edges)
        if cat:
            cats += 1
            if rec["opt_d2"] != 19:
                fail(f"{rec['id']}: expected len=19 for caterpillar")
            if consec_cnt < 2:
                fail(f"{rec['id']}: expected >=2 consecutive-incident edge orders, got {consec_cnt}")
            sched = build_caterpillar_schedule(8, edges, 2)
            ok_m, d1_m = simulate(edges, sched, init_m, goal_m, step_m, d1_goal_8)
            ok_r, d1_r = simulate(edges, sched, init_r, goal_r, step_r, d1_goal_8)
            if len(sched) != 19 or not ok_m or not ok_r or d1_m != 13 or d1_r != 13:
                fail(f"{rec['id']}: closed-form caterpillar construction failed M2/R2")
        else:
            noncats += 1
            if rec.get("schedule_len") != 20:
                fail(f"{rec['id']}: expected schedule_len=20 for non-caterpillar, got {rec.get('schedule_len')}")
            if rec.get("opt_d2") is not None:
                fail(f"{rec['id']}: expected opt_d2=None (completeness open), got {rec.get('opt_d2')}")
            if not rec.get("drat_verified"):
                fail(f"{rec['id']}: missing DRAT verification")
            if consec_cnt != 0:
                fail(f"{rec['id']}: expected 0 consecutive-incident edge orders, got {consec_cnt}")

        proto = rec["proto"]
        if len(proto) != rec["schedule_len"]:
            fail(f"{rec['id']}: proto len mismatch")
        ok_m, d1_m = simulate(edges, proto, init_m, goal_m, step_m, d1_goal_8)
        ok_r, d1_r = simulate(edges, proto, init_r, goal_r, step_r, d1_goal_8)
        if not ok_m or not ok_r:
            fail(f"{rec['id']}: witness failed M2/R2 simulator")
        if cat and (d1_m != 13 or d1_r != 13):
            fail(f"{rec['id']}: expected depth-1 at call 13, got {d1_m}/{d1_r}")
        if (not cat) and (d1_m != 14 or d1_r != 14):
            fail(f"{rec['id']}: expected depth-1 at call 14, got {d1_m}/{d1_r}")

        ok_tm, _ = simulate(edges, proto[:-1], init_m, goal_m, step_m)
        ok_tr, _ = simulate(edges, proto[:-1], init_r, goal_r, step_r)
        if ok_tm or ok_tr:
            fail(f"{rec['id']}: tamper check failed (truncated protocol reached goal)")
        tampers += 1

    if cats != 20 or noncats != 3:
        fail(f"Expected 20 caterpillars + 3 non-caterpillars, got {cats} + {noncats}")

    rng = random.Random(20261130)
    im6, gm6, step6 = make_gossip_engine(6, 2, False)
    for _ in range(30):
        st = rng.randint(0, gm6) | im6
        e1 = (0, 1)
        e2 = (2, 3)
        if step6(step6(st, e1), e1) != step6(st, e1):
            fail("Idempotence violation")
        if step6(step6(st, e1), e2) != step6(step6(st, e2), e1):
            fail("Disjoint commutation violation")

    im9, gm9, step9 = make_gossip_engine(9, 2, False)
    ir9, gr9, step9_r = make_gossip_engine(9, 2, True)
    cats_n9 = [
        [(0, i) for i in range(1, 9)],
        [(i, i + 1) for i in range(8)],
        [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (1, 6), (2, 7), (4, 8)],
        [(0, 1), (0, 2), (0, 3), (0, 4), (4, 5), (4, 6), (4, 7), (4, 8)],
    ]
    for edges in cats_n9:
        sched = build_caterpillar_schedule(9, edges, 2)
        ok9_m, _ = simulate(edges, sched, im9, gm9, step9)
        ok9_r, _ = simulate(edges, sched, ir9, gr9, step9_r)
        if len(sched) != 22 or not ok9_m or not ok9_r:
            fail(f"n=9 caterpillar formula failed on {edges}")

    prop_checks = 0
    for rec in records:
        edges = [tuple(e) for e in rec["edges"]]
        proto = [tuple(e) for e in rec["proto"]]
        for rep in (False, True):
            c_idx, rem = check_d2_propagation(8, edges, proto, rep)
            if rem < 6:
                fail(f"{rec['id']}: fewer than n-2=6 calls after d1 completion")
            prop_checks += 1
        if rec["is_caterpillar"]:
            sched = build_caterpillar_schedule(8, edges, 2)
            for rep in (False, True):
                c_idx, rem = check_d2_propagation(8, edges, sched, rep)
                if rem < 6:
                    fail(f"{rec['id']} sweep: fewer than n-2=6 calls after d1 completion")
                prop_checks += 1

    print(
        f"ALL TREE8 + CATERPILLAR VERIFICATIONS PASSED (-O IMMUNE, PURE-INTEGER): "
        f"iso=23/23 cats=20/20(len=19,M2+R2,d1=13) noncats=3/3(len=20,M2+R2,d1=14,consec=0/5040,DRAT-flag-only) "
        f"tampers={tampers}/23 d2_prop={prop_checks}/86 n9_caterpillars=4/4(len=22,M2+R2)"
    )


if __name__ == "__main__":
    main()
