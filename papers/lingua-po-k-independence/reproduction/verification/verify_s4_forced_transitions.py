#!/usr/bin/env python3
"""Exact integer/bitmask verifier for the s=4, k=6 mandatory-transition structure."""

import itertools
from collections import deque


# Bitmask alphabet: a = 1, b = 2, Sigma = 3.
BIT_TO_CHAR = {1: "a", 2: "b"}
CHAR_TO_BIT = {"a": 1, "b": 2}

# Six 4-state monomials: (name, (loops_0..3, steps_1..3))
S4_FACTORS = [
    ("L1", "bbaSigma*", ((0, 0, 0, 3), (2, 2, 1))),
    ("L2", "Sigma*baa", ((3, 0, 0, 0), (2, 1, 1))),
    ("L3", "b*aabSigma*", ((2, 0, 0, 3), (1, 1, 2))),
    ("L4", "Sigma*baba*", ((3, 0, 0, 1), (2, 1, 2))),
    ("L5", "b*aa*baSigma*", ((2, 1, 0, 3), (1, 2, 1))),
    ("L6", "b*aa*ba*ba*", ((2, 1, 1, 1), (1, 2, 2))),
]


def acc_mono(m, w):
    loops, steps = m
    r = len(steps)
    cur = 1
    for bit in w:
        nxt = 0
        for q in range(r + 1):
            if (cur >> q) & 1:
                if loops[q] & bit:
                    nxt |= 1 << q
                if q < r and steps[q] == bit:
                    nxt |= 1 << (q + 1)
        cur = nxt
        if not cur:
            return False
    return bool((cur >> r) & 1)


def all_accepting_runs(m, w):
    """Return all accepting state sequences (q_0, ..., q_n) for chain m on word w."""
    loops, steps = m
    r = len(steps)
    runs = [(0,)]
    for bit in w:
        nxt_runs = []
        for run in runs:
            q = run[-1]
            if loops[q] & bit:
                nxt_runs.append(run + (q,))
            if q < r and steps[q] == bit:
                nxt_runs.append(run + (q + 1,))
        runs = nxt_runs
    return [run for run in runs if run[-1] == r]


def trace_dead_branches(m, w):
    """Return (dead_branches, accepting_runs) where dead entries are (pos_1based, prefix_run)."""
    loops, steps = m
    r = len(steps)
    runs = [(0,)]
    dead = []
    for pos, bit in enumerate(w, 1):
        nxt_runs = []
        for run in runs:
            q = run[-1]
            moved = False
            if loops[q] & bit:
                nxt_runs.append(run + (q,))
                moved = True
            if q < r and steps[q] == bit:
                nxt_runs.append(run + (q + 1,))
                moved = True
            if not moved:
                dead.append((pos, run))
        runs = nxt_runs
    return dead, [run for run in runs if run[-1] == r]


def exact_dfa_stats(ms):
    """Subset construction + Kahn topological cycle/length/count/edge/trim test."""
    init = tuple(1 for _ in ms)
    vis = {init: ""}
    q = deque([init])
    edges = {init: {}}
    while q:
        u = q.popleft()
        for bit in (1, 2):
            nsts = []
            ok = True
            for st, (loops, steps) in zip(u, ms):
                r = len(steps)
                nxt = 0
                for qq in range(r + 1):
                    if (st >> qq) & 1:
                        if loops[qq] & bit:
                            nxt |= 1 << qq
                        if qq < r and steps[qq] == bit:
                            nxt |= 1 << (qq + 1)
                if not nxt:
                    ok = False
                    break
                nsts.append(nxt)
            if ok:
                v = tuple(nsts)
                edges[u][bit] = v
                if v not in vis:
                    vis[v] = vis[u] + BIT_TO_CHAR[bit]
                    edges[v] = {}
                    q.append(v)
    edge_cnt = sum(len(d) for d in edges.values())
    acc_n = {u for u in vis if all((st >> len(m[1])) & 1 for st, m in zip(u, ms))}
    if not acc_n:
        return True, len(vis), edge_cnt, 0, 0, -1, 0, vis, edges, set()
    rev = {u: [] for u in vis}
    for u, d in edges.items():
        for v in d.values():
            rev[v].append(u)
    co = set(acc_n)
    cq = deque(acc_n)
    while cq:
        v = cq.popleft()
        for u in rev[v]:
            if u not in co:
                co.add(u)
                cq.append(u)
    co_edge_cnt = sum(1 for u in co for v in edges[u].values() if v in co)
    indeg = {u: 0 for u in co}
    for u in co:
        for v in edges[u].values():
            if v in co:
                indeg[v] += 1
    kahn = deque(u for u in co if indeg[u] == 0)
    order = []
    while kahn:
        u = kahn.popleft()
        order.append(u)
        for v in edges[u].values():
            if v in co:
                indeg[v] -= 1
                if indeg[v] == 0:
                    kahn.append(v)
    if len(order) < len(co):
        return False, len(vis), edge_cnt, len(co), co_edge_cnt, -1, -1, vis, edges, co
    dist = {u: -1000000 for u in co}
    dist[init] = 0
    ways = {u: 0 for u in co}
    ways[init] = 1
    for u in order:
        for v in edges[u].values():
            if v in co:
                if dist[u] + 1 > dist[v]:
                    dist[v] = dist[u] + 1
                ways[v] += ways[u]
    return (
        True,
        len(vis),
        edge_cnt,
        len(co),
        co_edge_cnt,
        max(dist[u] for u in acc_n),
        sum(ways[u] for u in acc_n),
        vis,
        edges,
        co,
    )


def main():
    checks = 0
    fails = 0

    def rec(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    ms = [m for _, _, m in S4_FACTORS]
    word_str = "bbaababaa"
    word = tuple(CHAR_TO_BIT[c] for c in word_str)

    # Check 1: Two-language bound 2(s-1)=6 with 69 words vs k=6 budget 6(s-1)=18 at s=4.
    s = 4
    k2_words = [
        w
        for L in range(2 * s)
        for w in itertools.product((1, 2), repeat=L)
        if w.count(1) <= s - 1 and w.count(2) <= s - 1
    ]
    k2_max_len = max(len(w) for w in k2_words)
    rec(len(k2_words) == 69 and k2_max_len == 2 * (s - 1) == 6 and 6 * (s - 1) == 18)

    # Check 2: Every factor has a unique accepting run on bbaababaa, every position advances >=1 factor,
    # and the total number of strict forward transitions equals 18 = 6*(4-1).
    runs = []
    unique_runs_ok = True
    for _, _, m in S4_FACTORS:
        rs = all_accepting_runs(m, word)
        if len(rs) != 1:
            unique_runs_ok = False
        else:
            runs.append(rs[0])
    advances_per_pos = []
    if unique_runs_ok:
        for t in range(len(word)):
            adv = [
                S4_FACTORS[i][0]
                for i in range(len(S4_FACTORS))
                if runs[i][t + 1] > runs[i][t]
            ]
            advances_per_pos.append(adv)
    expected_counts = [1, 1, 4, 1, 4, 2, 3, 1, 1]
    actual_counts = [len(a) for a in advances_per_pos]
    rec(
        unique_runs_ok
        and len(word) == 9
        and actual_counts == expected_counts
        and sum(actual_counts) == 18
        and all(c >= 1 for c in actual_counts)
    )

    # Check 3: Substring occurrence vs. suffix acceptance for L2 = Sigma*baa on bbaababaa.
    # 'baa' occurs twice: 1-based spans (2, 4) and (7, 9). Taking the first occurrence reaches
    # state 3 at position 4 with unread suffix 'babaa' and dies at position 5; only the suffix
    # occurrence at (7, 9) yields an accepting run.
    baa_spans = [
        (i + 1, i + 3)
        for i in range(len(word_str) - 2)
        if word_str[i : i + 3] == "baa"
    ]
    l2_dead, l2_acc = trace_dead_branches(S4_FACTORS[1][2], word)
    early_match_failed = (5, (0, 0, 1, 2, 3)) in l2_dead
    suffix_match_unique = l2_acc == [(0, 0, 0, 0, 0, 0, 0, 1, 2, 3)]
    rec(baa_spans == [(2, 4), (7, 9)] and early_match_failed and suffix_match_unique)

    # Check 4: Exhaustive binary scan for lengths 0..10 (2,047 words) finds solely bbaababaa,
    # and lengths 0..9 (1,023 words) both with and without L5 find solely bbaababaa.
    sub_no_l5 = [m for j, m in enumerate(ms) if j != 4]
    accepted_le10 = []
    accepted_le9_with_l5 = []
    accepted_le9_no_l5 = []
    total_scanned = 0
    for L in range(11):
        for w in itertools.product((1, 2), repeat=L):
            total_scanned += 1
            in_6 = all(acc_mono(m, w) for m in ms)
            if in_6:
                s_w = "".join(BIT_TO_CHAR[b] for b in w)
                accepted_le10.append(s_w)
                if L <= 9:
                    accepted_le9_with_l5.append(s_w)
            if L <= 9 and all(acc_mono(m, w) for m in sub_no_l5):
                accepted_le9_no_l5.append("".join(BIT_TO_CHAR[b] for b in w))
    rec(
        total_scanned == 2047
        and accepted_le10 == [word_str]
        and accepted_le9_with_l5 == [word_str]
        and accepted_le9_no_l5 == [word_str]
    )

    # Check 5: Exact product DFA confirms 17 reachable states, 20 transitions, 10 trim states,
    # 9 trim edges, finite, max length 9, count 1.
    fin, dfa_sz, edge_sz, co_sz, co_edge_sz, mlen, cnt, vis6, e6, _ = exact_dfa_stats(ms)
    rec(
        fin
        and dfa_sz == 17
        and edge_sz == 20
        and co_sz == 10
        and co_edge_sz == 9
        and mlen == 9
        and cnt == 1
    )

    # Check 6: Single-factor omission sensitivity & state-count vs. automaton-identity distinction.
    # Dropping L1, L2, L3, L4, or L6 yields infinite intersection. Dropping L5 preserves singleton
    # {bbaababaa}, reachable state count 17, and 10-state/9-edge trim path, but increases reachable
    # transitions from 20 to 21 via one extra non-co-accessible b-edge from 'bbaab' to 'bbaabb'.
    omission_inf = 0
    for idx in (0, 1, 2, 3, 5):
        sub = [m for j, m in enumerate(ms) if j != idx]
        f_sub = exact_dfa_stats(sub)[0]
        if not f_sub:
            omission_inf += 1
    f_l5, dfa_l5, edge_l5, co_l5, co_edge_l5, mlen_l5, cnt_l5, vis5, e5, co5 = exact_dfa_stats(
        sub_no_l5
    )
    extra_edges = []
    for u5, pref5 in vis5.items():
        for b, v5 in e5[u5].items():
            for u6 in vis6:
                if (u6[:4] + u6[5:]) == u5 and b not in e6[u6]:
                    extra_edges.append((pref5, BIT_TO_CHAR[b], vis5[v5], v5 in co5))
    rec(
        omission_inf == 5
        and f_l5
        and dfa_l5 == 17
        and edge_l5 == 21
        and edge_l5 != edge_sz
        and co_l5 == 10
        and co_edge_l5 == 9
        and mlen_l5 == 9
        and cnt_l5 == 1
        and extra_edges == [("bbaab", "b", "bbaabb", False)]
    )

    # Check 7: Extension-blocking requires BOTH L2's loopless accept state and L6's two post-a 'b's.
    # (a) Adding an 'a'-loop at state 3 of L2 makes the intersection infinite (bbaababaa a*).
    # (b) Retaining L2's loopless accept state while omitting L6 allows proper extensions of
    # bbaababaa, witnessed explicitly by bbaababaababaa in (L1..L5) \ L6.
    ms_pert = list(ms)
    ms_pert[1] = ((3, 0, 0, 1), (2, 1, 1))
    f_pert = exact_dfa_stats(ms_pert)[0]
    ext_word_str = "bbaababaababaa"
    ext_word = tuple(CHAR_TO_BIT[c] for c in ext_word_str)
    ext_in_l1_to_l5 = all(acc_mono(ms[i], ext_word) for i in (0, 1, 2, 3, 4))
    ext_not_in_l6 = not acc_mono(ms[5], ext_word)
    rec(
        (not f_pert)
        and ext_word_str.startswith(word_str)
        and len(ext_word_str) == 14
        and ext_in_l1_to_l5
        and ext_not_in_l6
    )

    status = "S4_FORCED_TRANSITIONS_PASS" if fails == 0 else "S4_FORCED_TRANSITIONS_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"k2_max_len={k2_max_len}_cnt={len(k2_words)} "
        f"k6_word={word_str}_len={mlen}_advances={sum(actual_counts)} "
        f"baa_occs={len(baa_spans)}_l2_acc_runs={len(l2_acc)} "
        f"scanned_le10={total_scanned}_acc={len(accepted_le10)} "
        f"omit_inf={omission_inf}_l5_states={dfa_l5}_edges6={edge_sz}_edges5={edge_l5} "
        f"pert_inf={int(not f_pert)}_ext_no_l6={int(ext_in_l1_to_l5 and ext_not_in_l6)}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
