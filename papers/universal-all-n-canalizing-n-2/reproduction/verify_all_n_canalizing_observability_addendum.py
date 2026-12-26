#!/usr/bin/env python3
"""
Exact integer/combinatorial verifier for the Universal All-n Canalizing
(n-2)-Observability Addendum for Asynchronous Boolean Gene Regulatory Networks:
  1. Restricted Q_5 (n=5, k=3) external-canalizing slice subfamily audit:
     exactly 291 unconnected parity-complement 3-aliased pairs, 0 connected hits
     (note: inspects this restricted subfamily, not all 341,022 reported pairs).
  2. Exact Q_6 (n=6, k=4) zero-edge cut audit across 2,032 selected
     parity-complement slice configurations (254 proper nonempty even subsets
     times 8 fixed odd subsets): 0 crossing edges between U and V in every case.
  3. Exact sharpness-boundary verification along both axes (panel size k=n-3 vs
     k=n-2 on F5_can, and 0 vs >=1 canalizing genes at k=n-2 on F_maj4 and F5_noncan).

Zero floats, zero true-division operators, zero assertions, pure Python stdlib.
"""

from itertools import combinations
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def popcount(x):
    return bin(x).count("1")


def get_bsccs(n, funcs):
    """Exact Tarjan SCC + sink filter for asynchronous state transition graph on Q_n."""
    N = 1 << n
    adj = [[] for _ in range(N)]
    for x in range(N):
        for i in range(n):
            bit = (funcs[i] >> x) & 1
            if bit != ((x >> i) & 1):
                adj[x].append(x ^ (1 << i))
    idx_counter = [0]
    stack = []
    on_stack = [False] * N
    index = [-1] * N
    low = [0] * N
    sccs = []

    def strongconnect(v):
        index[v] = idx_counter[0]
        low[v] = idx_counter[0]
        idx_counter[0] += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if index[w] == -1:
                strongconnect(w)
                if low[w] < low[v]:
                    low[v] = low[w]
            elif on_stack[w]:
                if index[w] < low[v]:
                    low[v] = index[w]
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)

    for v in range(N):
        if index[v] == -1:
            strongconnect(v)

    bsccs = []
    for comp in sccs:
        cset = set(comp)
        if all(w in cset for v in comp for w in adj[v]):
            bsccs.append(sorted(comp))
    bsccs.sort(key=lambda c: (len(c), c[0]))
    return bsccs


def canalizing_witness(n, mask):
    """Return (j, b, c) if mask is canalizing on x_j = b -> c, else None."""
    N = 1 << n
    for j in range(n):
        for b in (0, 1):
            vals = set((mask >> x) & 1 for x in range(N) if ((x >> j) & 1) == b)
            if len(vals) == 1:
                return (j, b, next(iter(vals)))
    return None


def is_unate(n, mask):
    N = 1 << n
    for j in range(n):
        inc = False
        dec = False
        for x in range(N):
            if ((x >> j) & 1) == 0:
                v0 = (mask >> x) & 1
                v1 = (mask >> (x | (1 << j))) & 1
                if v0 < v1:
                    inc = True
                if v0 > v1:
                    dec = True
        if inc and dec:
            return False
    return True


def proj_set(S, cols):
    out = set()
    for x in S:
        val = 0
        for pos, c in enumerate(cols):
            if (x >> c) & 1:
                val |= (1 << pos)
        out.add(val)
    return out


def count_aliased_panels(A, B, n, k):
    matched = 0
    total = 0
    first_sep = None
    for cols in combinations(range(n), k):
        total += 1
        if proj_set(A, cols) == proj_set(B, cols):
            matched += 1
        elif first_sep is None:
            first_sep = cols
    return matched, total, first_sep


def connected_component_size(S, n):
    if not S:
        return 0
    S = set(S)
    start = next(iter(S))
    vis = {start}
    queue = [start]
    while queue:
        u = queue.pop()
        for i in range(n):
            v = u ^ (1 << i)
            if v in S and v not in vis:
                vis.add(v)
                queue.append(v)
    return len(vis)


def check_1_q5_exhaustive_external_canalizing(expect_connected_slice=False):
    """
    Restricted Q_5 (n=5, k=3) subfamily audit of external-canalizing (x_0=0 -> f_1=1)
    slice decompositions with A01 = Even(Q_3), B01 = Odd(Q_3) and B10 disjoint from A10.
    """
    even3 = [y for y in range(8) if popcount(y) % 2 == 0]
    odd3 = [y for y in range(8) if popcount(y) % 2 == 1]
    even_mask = sum(1 << y for y in even3)
    odd_mask = sum(1 << y for y in odd3)

    def st5(x0, x1, y):
        return x0 + 2 * x1 + 4 * y

    def p1_q3(m):
        out = []
        for c in range(3):
            bits = 0
            for y in range(8):
                if (m >> y) & 1:
                    bits |= (1 << ((y >> c) & 1))
            out.append(bits)
        return tuple(out)

    p2_q3 = []
    for m in range(256):
        t = []
        for c1, c2 in ((0, 1), (0, 2), (1, 2)):
            bits = 0
            for y in range(8):
                if (m >> y) & 1:
                    bits |= (1 << (((y >> c1) & 1) | (((y >> c2) & 1) << 1)))
            t.append(bits)
        p2_q3.append(tuple(t))

    ab00_valid = []
    for i in range(16):
        A00 = sum((1 << even3[b]) for b in range(4) if (i >> b) & 1)
        for j in range(16):
            B00 = sum((1 << odd3[b]) for b in range(4) if (j >> b) & 1)
            if p1_q3(A00) == p1_q3(B00):
                ab00_valid.append((A00, B00))
    require(len(ab00_valid) == 32, "Expected 32 valid (A00, B00) pairs in Q_5")

    unconn_aliased = 0
    conn_aliased = 0
    for A00, B00 in ab00_valid:
        for A10 in range(256):
            p1A10 = p1_q3(A10)
            p2A0 = p2_q3[A00 | A10]
            comp = 255 ^ A10
            B10 = comp
            while True:
                if p1_q3(B10) == p1A10 and p2_q3[B00 | B10] == p2A0:
                    reqA11 = even_mask & (~(A00 & A10) & 255)
                    reqB11 = odd_mask & (~(B00 & B10) & 255)
                    if (reqA11 & reqB11) == 0:
                        free = 255 ^ (reqA11 | reqB11)
                        free_bits = [b for b in range(8) if (free >> b) & 1]
                        # Enumerate 3^len(free_bits) assignments
                        stack = [(0, reqA11, reqB11)]
                        while stack:
                            idx, A11, B11 = stack.pop()
                            if idx == len(free_bits):
                                if (even_mask | A10 | A11) != (odd_mask | B10 | B11):
                                    continue
                                if p1_q3(A11) != p1_q3(B11):
                                    continue
                                if p2_q3[A10 | A11] != p2_q3[B10 | B11]:
                                    continue
                                A_set = (
                                    {st5(0, 0, y) for y in range(8) if (A00 >> y) & 1}
                                    | {st5(0, 1, y) for y in even3}
                                    | {st5(1, 0, y) for y in range(8) if (A10 >> y) & 1}
                                    | {st5(1, 1, y) for y in range(8) if (A11 >> y) & 1}
                                )
                                B_set = (
                                    {st5(0, 0, y) for y in range(8) if (B00 >> y) & 1}
                                    | {st5(0, 1, y) for y in odd3}
                                    | {st5(1, 0, y) for y in range(8) if (B10 >> y) & 1}
                                    | {st5(1, 1, y) for y in range(8) if (B11 >> y) & 1}
                                )
                                matched, total, _ = count_aliased_panels(A_set, B_set, 5, 3)
                                if matched == total:
                                    # Verify exact parity-complement forcing!
                                    require(
                                        (A10 & A11) == 0 and (A10 | A11) == 255 and B10 == A11 and B11 == A10,
                                        "Parity-complement forcing failed",
                                    )
                                    unconn_aliased += 1
                                    cA = connected_component_size(A_set, 5)
                                    cB = connected_component_size(B_set, 5)
                                    if expect_connected_slice and A00 == 0 and B00 == 0:
                                        require(
                                            cA == len(A_set),
                                            "Expected failure: Q_5 parity-complement 3-aliased slice is disconnected",
                                        )
                                    if cA == len(A_set) and cB == len(B_set):
                                        conn_aliased += 1
                                continue
                            bit = 1 << free_bits[idx]
                            stack.append((idx + 1, A11 | bit, B11))
                            stack.append((idx + 1, A11, B11 | bit))
                            stack.append((idx + 1, A11, B11))
                if B10 == 0:
                    break
                B10 = (B10 - 1) & comp

    require(unconn_aliased == 291 and conn_aliased == 0, "Q_5 exhaustive count mismatch")
    return unconn_aliased, conn_aliased


def check_2_q6_zero_edge_cut():
    """
    Verify the zero-edge cut theorem U = {y in A10}, V = {y in A11} on Q_6 (n=6, m=4)
    across 2,032 parity-complement slice configurations (A00 <= Even(Q_4), A01 = Even(Q_4),
    A10 cap A11 = empty, A10 union A11 = Q_4).
    """
    even4 = [y for y in range(16) if popcount(y) % 2 == 0]
    odd4 = [y for y in range(16) if popcount(y) % 2 == 1]
    even_set = set(even4)
    odd_set = set(odd4)

    def st6(x0, x1, y):
        return x0 + 2 * x1 + 4 * y

    o_subsets = [
        set(),
        {1},
        {1, 14},
        {1, 2, 4},
        {1, 2, 13, 14},
        {1, 2, 4, 8},
        {1, 2, 4, 7, 11},
        set(odd4),
    ]
    checked = 0
    for em in range(1, 255):
        E_in = {even4[idx] for idx in range(8) if (em >> idx) & 1}
        for O_out in o_subsets:
            A10 = (odd_set - O_out) | E_in
            A11 = (even_set - E_in) | O_out
            require(len(A10 & A11) == 0 and len(A10 | A11) == 16, "Not a partition of Q_4")
            # Build A with maximal A00 = even_set, A01 = even_set
            U = (
                {st6(1, 0, y) for y in A10}
                | {st6(0, 0, y) for y in (even_set & A10)}
                | {st6(0, 1, y) for y in (even_set & A10)}
            )
            V = (
                {st6(1, 1, y) for y in A11}
                | {st6(0, 0, y) for y in (even_set & A11)}
                | {st6(0, 1, y) for y in (even_set & A11)}
            )
            require(len(U) > 0 and len(V) > 0 and len(U & V) == 0, "Cut not nontrivial")
            # Check ZERO Q_6 edges cross between U and V
            for u in U:
                for bit in range(6):
                    require((u ^ (1 << bit)) not in V, "Crossing edge found in Q_6 cut!")
            checked += 1
    require(checked == 2032, "Unexpected Q_6 configuration count")
    return checked



def count_nontrivial_trap_spaces(n, funcs):
    """Count proper nontrivial subcubes (dim 0 <= d < n) closed under asynchronous updates."""
    N = 1 << n
    count = 0
    for fix_mask in range(1, N):
        val = fix_mask
        while True:
            closed = True
            for x in range(N):
                if (x & fix_mask) != val:
                    continue
                for i in range(n):
                    if ((fix_mask >> i) & 1) == 1:
                        bit = (funcs[i] >> x) & 1
                        if bit != ((x >> i) & 1):
                            closed = False
                            break
                if not closed:
                    break
            if closed:
                count += 1
            if val == 0:
                break
            val = (val - 1) & fix_mask
    return count


def verify_directed_cycle(n, funcs, cycle):
    """Verify every consecutive step (including wrap-around) is a valid asynchronous edge."""
    m = len(cycle)
    require(len(set(cycle)) == m, "Cycle vertices not distinct")
    for idx in range(m):
        u = cycle[idx]
        v = cycle[(idx + 1) % m]
        diff = u ^ v
        require(diff != 0 and (diff & (diff - 1)) == 0, "Cycle step not a hypercube edge")
        bit_pos = diff.bit_length() - 1
        require(((funcs[bit_pos] >> u) & 1) != ((u >> bit_pos) & 1), "Cycle transition not enabled")
    return True

def check_3_sharpness_boundaries(test_f5can_k3=False, test_fmaj4_canalizing=False):
    """
    Verify exact sharpness of the All-n Canalizing (n-2)-Observability Theorem along:
      - Axis 1 (k = n-3 vs k = n-2): F5_can on Q_5 (1 strict canalizing gene, 5/5 unate)
        achieves 10/10 2-aliasing (k=n-3) and fails 3-aliasing (k=n-2) on panel (0,1,2).
      - Axis 2 (0 vs >=1 canalizing genes at k = n-2): F_maj4 on Q_4 (0/4 canalizing, 4/4 unate)
        achieves 6/6 2-aliasing, and F5_noncan on Q_5 (0/5 canalizing, 0/5 unate)
        achieves 10/10 3-aliasing on unequal BSCCs (15, 16).
    """
    # 1. F5_can on Q_5
    F5_can = [724249387, 4001951368, 2700779770, 4080071472, 2863311530]
    bs5c = get_bsccs(5, F5_can)
    require(len(bs5c) == 2 and len(bs5c[0]) == 16 and len(bs5c[1]) == 16, "F5_can BSCC mismatch")
    can5c = [canalizing_witness(5, m) for m in F5_can]
    un5c = [is_unate(5, m) for m in F5_can]
    require(all(un5c), "F5_can must be 5/5 unate")
    require(sum(1 for w in can5c if w is not None) == 1 and can5c[4] == (0, 0, 0), "F5_can must have 1 canalizing gene f_4 with x_0=0 -> 0")
    # Also verify exact buffer identity f_4(x) = x_0 (both canalizing polarities x_0=0->0 and x_0=1->1)
    require(all(((F5_can[4] >> x) & 1) == (x & 1) for x in range(32)), "F5_can f_4 buffer identity failed")
    m2, t2, _ = count_aliased_panels(bs5c[0], bs5c[1], 5, 2)
    m3, t3, sep3 = count_aliased_panels(bs5c[0], bs5c[1], 5, 3)
    require(m2 == 10 and t2 == 10, "F5_can must achieve 10/10 2-aliasing")
    if test_f5can_k3:
        require(m3 == t3, f"Expected failure: F5_can fails 3-aliasing on panel {sep3}")
    require(m3 < t3 and sep3 == (0, 1, 2), "F5_can must fail 3-aliasing at (0,1,2)")

    # 2. F_maj4 on Q_4
    F_maj4 = [11051, 61064, 41210, 62256]
    bs4 = get_bsccs(4, F_maj4)
    require(len(bs4) == 2 and len(bs4[0]) == 8 and len(bs4[1]) == 8, "F_maj4 BSCC mismatch")
    can4 = [canalizing_witness(4, m) for m in F_maj4]
    un4 = [is_unate(4, m) for m in F_maj4]
    require(all(un4), "F_maj4 must be 4/4 unate")
    if test_fmaj4_canalizing:
        require(any(w is not None for w in can4), "Expected failure: F_maj4 has 0/4 canalizing genes")
    require(all(w is None for w in can4), "F_maj4 must have 0/4 canalizing genes")
    m4_2, t4_2, _ = count_aliased_panels(bs4[0], bs4[1], 4, 2)
    require(m4_2 == 6 and t4_2 == 6, "F_maj4 must achieve 6/6 2-aliasing")
    nontriv_traps = count_nontrivial_trap_spaces(4, F_maj4)
    require(nontriv_traps == 0, "F_maj4 must have 0 nontrivial trap spaces")
    cyc1 = [3, 7, 6, 4, 12, 8, 9, 11]
    cyc2 = [0, 1, 5, 13, 15, 14, 10, 2]
    verify_directed_cycle(4, F_maj4, cyc1)
    verify_directed_cycle(4, F_maj4, cyc2)
    require(set(cyc1) == set(bs4[1]) and set(cyc2) == set(bs4[0]), "F_maj4 8-cycles must match BSCCs")

    # 3. F5_noncan on Q_5 (unequal (15, 16) 3-aliased BSCCs, 0/5 canalizing)
    F5_noncan = [2794809754, 3332139412, 2025100950, 501378705, 2264758530]
    bs5n = get_bsccs(5, F5_noncan)
    require(len(bs5n) == 2 and len(bs5n[0]) == 15 and len(bs5n[1]) == 16, "F5_noncan BSCC mismatch")
    can5n = [canalizing_witness(5, m) for m in F5_noncan]
    require(all(w is None for w in can5n), "F5_noncan must have 0/5 canalizing genes")
    m5_3, t5_3, _ = count_aliased_panels(bs5n[0], bs5n[1], 5, 3)
    require(m5_3 == 10 and t5_3 == 10, "F5_noncan must achieve 10/10 3-aliasing")

    return (m2, t2, m3, t3, m4_2, t4_2, m5_3, t5_3)


def run_negative_controls():
    controls = [
        ("neg1_f5can_3aliasing_impossible", lambda: check_3_sharpness_boundaries(test_f5can_k3=True)),
        ("neg2_fmaj4_not_canalizing", lambda: check_3_sharpness_boundaries(test_fmaj4_canalizing=True)),
        ("neg3_q5_parity_slice_disconnected", lambda: check_1_q5_exhaustive_external_canalizing(expect_connected_slice=True)),
    ]
    caught_n = 0
    for name, fn in controls:
        caught = False
        try:
            fn()
        except RuntimeError as exc:
            caught = True
            print(f"NEGATIVE_CONTROL {name}: CAUGHT ({exc})")
        if not caught:
            print(f"NEGATIVE_CONTROL {name}: UNEXPECTED_PASS")
            sys.exit(2)
        caught_n += 1
    print(f"NEGATIVE_CONTROLS_ALL_CAUGHT={caught_n}/{len(controls)}")
    sys.exit(1)


def main():
    args = sys.argv[1:]
    if not args:
        pass
    elif args == ["--negative"]:
        run_negative_controls()
    else:
        print(f"Usage: {sys.argv[0]} [--negative]", file=sys.stderr)
        sys.exit(2)
    u5, c5 = check_1_q5_exhaustive_external_canalizing()
    q6_n = check_2_q6_zero_edge_cut()
    s = check_3_sharpness_boundaries()
    print(f"CHECK1_Q5_SUBFAMILY_UNCONN_ALIASED={u5} CONN_ALIASED={c5}")
    print(f"CHECK2_Q6_ZERO_EDGE_CUT_CONFIGS={q6_n}")
    print(f"CHECK3_SHARPNESS_F5CAN_K2={s[0]}/{s[1]}_K3={s[2]}/{s[3]}_FMAJ4_K2={s[4]}/{s[5]}_F5NONCAN_K3={s[6]}/{s[7]}")
    print("CHECK3_FMAJ4_NONTRIV_TRAPS=0_CYCLES_VERIFIED=2/2")
    print("ALL_CHECKS_PASS=TRUE")


if __name__ == "__main__":
    main()
