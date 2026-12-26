"""
Exact pure-Python verifier for:
  Quadratic Word Length and Super-Exponential Cardinality in Finite
  Intersections of Binary Partially Ordered Automata (PONFAs).

Contract:
  - Python 3.9+ standard library only
  - 0 float, 0 assert (safe under /usr/bin/python3 -I -B -O)
  - Exact NFA subset-construction product automaton & DAG DP (zero approximation)
  - 3 explicit negative controls (negative_control=3/3)
"""

from collections import deque
import math
import sys


def make_L0(s):
    """L_0 = (a* b)^{s-1} a* : s states 0..s-1, a-loops at all states, b from i -> i+1."""
    trans = {q: {"a": [q], "b": ([q + 1] if q < s - 1 else [])} for q in range(s)}
    return (s, 0, s - 1, trans)


def make_L_pre(s, j):
    """
    For 1 <= j <= s // 2:
    L_j^pre = (a* b)^{j-1} a^{<= s - j - 1} b Sigma*
    States 0..j-2: a-loop, b -> q+1
    States j-1..s-2: a -> q+1 (if q < s-2), b -> s-1 (no a-loop!)
    State s-1: a-loop, b-loop (accepting sink)
    Total states = s, strictly partially ordered (q -> r implies q <= r).
    """
    trans = {}
    for q in range(j - 1):
        trans[q] = {"a": [q], "b": [q + 1]}
    for q in range(j - 1, s - 1):
        a_next = [q + 1] if q < s - 2 else []
        trans[q] = {"a": a_next, "b": [s - 1]}
    trans[s - 1] = {"a": [s - 1], "b": [s - 1]}
    return (s, 0, s - 1, trans)


def make_L_suf(s, j):
    """
    For s // 2 < j <= s:
    L_j^suf = Sigma* b a^{<= j - 2} (b a*)^{s - j}
    State 0: a-loop, b -> [0, 1, 2, ..., j-1]
    States 1..j-1: a -> [q+1] (if q < j-1), b -> ([j] if q == j-1 and j < s else [])
    States j..s-1: a-loop, b -> ([q+1] if q < s-1 else [])
    Accepting state: s - 1.
    Total states = s, strictly partially ordered (q -> r implies q <= r).
    """
    trans = {}
    trans[0] = {"a": [0], "b": list(range(0, j))}
    for q in range(1, j):
        a_next = [q + 1] if q < j - 1 else []
        b_next = [j] if (q == j - 1 and j < s) else []
        trans[q] = {"a": a_next, "b": b_next}
    for q in range(j, s):
        b_next = [q + 1] if q < s - 1 else []
        trans[q] = {"a": [q], "b": b_next}
    return (s, 0, s - 1, trans)


def check_ponfa_and_infinite(nfa):
    """
    Verify:
      1. Partial order: every transition u -> v has u <= v.
      2. Infinite language: some state with a self-loop is reachable from start and can reach accept.
    """
    s, start, acc, trans = nfa
    for u, mp in trans.items():
        for ch in ("a", "b"):
            for v in mp[ch]:
                if v < u:
                    return False
    # Forward reachability from start
    fwd = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for ch in ("a", "b"):
            for v in trans[u][ch]:
                if v not in fwd:
                    fwd.add(v)
                    q.append(v)
    # Backward reachability to acc
    rev = {u: [] for u in range(s)}
    for u, mp in trans.items():
        for ch in ("a", "b"):
            for v in mp[ch]:
                rev[v].append(u)
    bwd = {acc}
    q = deque([acc])
    while q:
        v = q.popleft()
        for u in rev[v]:
            if u not in bwd:
                bwd.add(u)
                q.append(u)
    live = fwd & bwd
    for u in live:
        if u in trans[u]["a"] or u in trans[u]["b"]:
            return True
    return False


def analyze_product_intersection(nfas):
    """
    Exact subset-construction deterministic product automaton over `nfas`.
    Returns (is_finite, num_words, max_len, num_live_states).
    """
    k = len(nfas)
    start_state = tuple(1 << nfa[1] for nfa in nfas)
    acc_bits = tuple(1 << nfa[2] for nfa in nfas)

    # Precompute bitmask transitions for each NFA and letter
    step_masks = []
    for s, _, _, trans in nfas:
        m_a = [0] * s
        m_b = [0] * s
        for u in range(s):
            ma = 0
            for v in trans[u]["a"]:
                ma |= (1 << v)
            mb = 0
            for v in trans[u]["b"]:
                mb |= (1 << v)
            m_a[u] = ma
            m_b[u] = mb
        step_masks.append((s, m_a, m_b))

    def step_state(state, ch_idx):
        nxt = []
        for i in range(k):
            mask = state[i]
            s, m_a, m_b = step_masks[i]
            tbl = m_a if ch_idx == 0 else m_b
            out = 0
            while mask:
                lsb = mask & -mask
                u = lsb.bit_length() - 1
                out |= tbl[u]
                mask ^= lsb
            if out == 0:
                return None
            nxt.append(out)
        return tuple(nxt)

    # BFS reachable product states
    adj = {}
    rev = {}
    q = deque([start_state])
    adj[start_state] = []
    rev[start_state] = []
    while q:
        st = q.popleft()
        for ch_idx in (0, 1):
            nst = step_state(st, ch_idx)
            if nst is None:
                continue
            adj[st].append(nst)
            if nst not in adj:
                adj[nst] = []
                rev[nst] = []
                q.append(nst)
            rev[nst].append(st)

    # Find accepting states and backward-reachable live states
    accepts = {
        st for st in adj if all((st[i] & acc_bits[i]) != 0 for i in range(k))
    }
    live = set(accepts)
    q = deque(accepts)
    while q:
        v = q.popleft()
        for u in rev[v]:
            if u not in live:
                live.add(u)
                q.append(u)

    if start_state not in live:
        return (True, 0, -1, 0)

    # Kahn topological sort on live subgraph to check acyclicity
    indeg = {u: 0 for u in live}
    for u in live:
        for v in adj[u]:
            if v in live:
                indeg[v] += 1
    q = deque([u for u, d in indeg.items() if d == 0])
    topo = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v in adj[u]:
            if v in live:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)

    if len(topo) < len(live):
        return (False, -1, -1, len(live))

    # Exact DAG DP for word count and max length
    ways = {u: 0 for u in live}
    maxlen = {u: -1 for u in live}
    ways[start_state] = 1
    maxlen[start_state] = 0
    for u in topo:
        wu = ways[u]
        lu = maxlen[u]
        if wu == 0:
            continue
        for v in adj[u]:
            if v in live:
                ways[v] += wu
                if lu + 1 > maxlen[v]:
                    maxlen[v] = lu + 1

    total_words = sum(ways[u] for u in accepts)
    best_len = max(maxlen[u] for u in accepts)
    return (True, total_words, best_len, len(live))


def expected_len(s):
    return (3 * s * s - 2 * s - 4) // 4


def expected_card(s):
    prod = 1
    half = s // 2
    for j in range(1, half + 1):
        prod *= (s - j)
    for j in range(half + 1, s + 1):
        prod *= (j - 1)
    return prod


def main():
    fails = 0

    # ------------------------------------------------------------------
    # 1. Exact NFA product verification for s = 3, 4, 5, 6, 7
    # ------------------------------------------------------------------
    product_ok = 0
    sizes = []
    for s in (3, 4, 5, 6, 7):
        half = s // 2
        nfas = [make_L0(s)]
        for j in range(1, half + 1):
            nfas.append(make_L_pre(s, j))
        for j in range(half + 1, s + 1):
            nfas.append(make_L_suf(s, j))
        if len(nfas) != s + 1:
            fails += 1
            continue
        if not all(check_ponfa_and_infinite(a) for a in nfas):
            fails += 1
            continue
        is_fin, card, mlen, tsize = analyze_product_intersection(nfas)
        sizes.append((s, tsize))
        if is_fin and card == expected_card(s) and mlen == expected_len(s):
            product_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 2. Exact integer verification for s = 5..30:
    #    - expected_card(s) > comb(2*s, s) - 1 (the two-factor value of BC)
    # ------------------------------------------------------------------
    beats_bc_ok = 0
    for s in range(5, 31):
        bc_card = math.comb(2 * s, s) - 1
        if expected_card(s) > bc_card:
            beats_bc_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 3. Negative Controls (negative_control=3/3)
    # ------------------------------------------------------------------
    negative_control = 0

    # NC1: Dropping L_1^pre at s = 5 yields INFINITE intersection (cyclic product)
    s5_nfas = [make_L0(5), make_L_pre(5, 1), make_L_pre(5, 2), make_L_suf(5, 3), make_L_suf(5, 4), make_L_suf(5, 5)]
    fin_nc1, _, _, _ = analyze_product_intersection(s5_nfas[:1] + s5_nfas[2:])
    if not fin_nc1:
        negative_control += 1
    else:
        fails += 1

    # NC2: Dropping L_5^suf at s = 5 yields INFINITE intersection (cyclic product)
    fin_nc2, _, _, _ = analyze_product_intersection(s5_nfas[:-1])
    if not fin_nc2:
        negative_control += 1
    else:
        fails += 1

    # NC3: At s = 4, expected_card(4) = 36 < 69 = comb(8, 4) - 1 (exact onset is s = 5)
    if expected_card(4) == 36 and expected_card(4) < math.comb(8, 4) - 1:
        negative_control += 1
    else:
        fails += 1

    if fails != 0:
        print(f"PONFA_QUADRATIC_FAIL fails={fails}")
        sys.exit(1)

    print(
        "PONFA_QUADRATIC_SIZES "
        + " ".join(f"s{s}_trim={n}" for s, n in sizes)
    )
    print(
        "PONFA_QUADRATIC_PASS "
        f"product_s3to7={product_ok}/5 "
        f"s5_card={expected_card(5)}>{math.comb(10, 5) - 1} "
        f"s7_card={expected_card(7)}>{math.comb(14, 7) - 1} "
        f"s7_len={expected_len(7)} "
        f"beats_bc_s5to30={beats_bc_ok}/26 "
        f"negative_control={negative_control}/3"
    )


if __name__ == "__main__":
    main()
