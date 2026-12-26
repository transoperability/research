"""Exact rational verifier for K4 and K4\\e (diamond) hub clusters under avg-EQ."""

from fractions import Fraction
from itertools import combinations


def fail(msg):
    raise RuntimeError(msg)


def build_graph(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        if a == b:
            fail("self-loop not allowed")
        adj[a].add(b)
        adj[b].add(a)
    return n, adj


def coalition_payoffs(n, adj, s_nodes):
    s_set = set(s_nodes)
    s_len = len(s_set)
    val = {}
    for i in s_set:
        deg = len(adj[i] & s_set)
        enemies = s_len - 1 - deg
        val[i] = Fraction(n * deg - enemies, 1)
    pay = {}
    for i in s_set:
        nbrs = adj[i] & s_set
        deg = len(nbrs)
        total = val[i] + sum(val[j] for j in nbrs)
        pay[i] = total * Fraction(1, deg + 1)
    return pay


def is_connected(adj, s_nodes):
    s_set = set(s_nodes)
    start = s_nodes[0]
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for nb in adj[cur] & s_set:
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    return len(seen) == len(s_set)


def check_strict_core_connected(n, adj, part):
    covered = []
    for block in part:
        covered.extend(block)
    if sorted(covered) != list(range(n)):
        fail("partition does not cover V")
    u_pi = {}
    for block in part:
        u_pi.update(coalition_payoffs(n, adj, block))
    for r in range(1, n + 1):
        for subset in combinations(range(n), r):
            if not is_connected(adj, subset):
                continue
            u_s = coalition_payoffs(n, adj, subset)
            ge_all = True
            gt_one = False
            for i in subset:
                if u_s[i] < u_pi[i]:
                    ge_all = False
                    break
                if u_s[i] > u_pi[i]:
                    gt_one = True
            if ge_all and gt_one:
                return False, subset
    return True, None


def verify_algebraic_identities():
    checked = 0
    for p0 in range(1, 5):
        for p1 in range(1, 5):
            for p2 in range(1, 5):
                for p3 in range(1, 5):
                    base_n = p0 + p1 + p2 + p3 + 4
                    for extra in range(0, 10):
                        n = base_n + extra
                        # K4: M_K4 payoff at w0 external neighbor x
                        v_w0_k4 = Fraction((p0 + 3) * n - (p1 + p2 + p3), 1)
                        v_x_k4 = Fraction(n - (p0 + p1 + p2 + p3 + 2), 1)
                        ux_k4 = (v_w0_k4 + v_x_k4) * Fraction(1, 2)
                        ux_k4_formula = Fraction(
                            (p0 + 4) * n - (p0 + 2 * (p1 + p2 + p3) + 2), 2
                        )
                        if ux_k4 != ux_k4_formula:
                            fail("K4 formula mismatch")
                        p3_val = Fraction(3 * n - 1, 2)
                        lhs_k4 = (p0 + 1) * n
                        rhs_k4 = p0 + 2 * (p1 + p2 + p3) + 1
                        if ux_k4 <= p3_val or lhs_k4 <= rhs_k4:
                            fail("K4 must unconditionally dominate P3")

                        # Symmetric K4 clique-blocking threshold: u_w(M_K4) >= 3N iff N >= 2p + 7
                        if p0 == p1 == p2 == p3:
                            p = p0
                            u_hub_sym = Fraction(
                                (5 * p + 12) * n - (4 * p * p + 14 * p), p + 4
                            )
                            if (u_hub_sym >= Fraction(3 * n, 1)) != (n >= 2 * p + 7):
                                fail("Symmetric K4 clique threshold mismatch")

                        # D4 = K4 \ {w0 w3}: tip hub w0 (internal deg 2)
                        v_w0_d4 = Fraction((p0 + 2) * n - (p1 + p2 + p3 + 1), 1)
                        v_x_d4 = Fraction(n - (p0 + p1 + p2 + p3 + 2), 1)
                        ux_d4 = (v_w0_d4 + v_x_d4) * Fraction(1, 2)
                        ux_d4_formula = Fraction(
                            (p0 + 3) * n - (p0 + 2 * (p1 + p2 + p3) + 3), 2
                        )
                        if ux_d4 != ux_d4_formula:
                            fail("D4 tip formula mismatch")
                        lhs_d4_tip = p0 * n
                        rhs_d4_tip = p0 + 2 * (p1 + p2 + p3) + 2
                        if (ux_d4 > p3_val) != (lhs_d4_tip > rhs_d4_tip):
                            fail("D4 tip threshold equivalence failed")
                        if p0 >= 2 and ux_d4 <= p3_val:
                            fail("D4 tip p0 >= 2 must dominate P3")

                        # D4 spine hub w1 (internal deg 3)
                        v_w1_d4 = Fraction((p1 + 3) * n - (p0 + p2 + p3), 1)
                        vy_d4 = (v_w1_d4 + v_x_d4) * Fraction(1, 2)
                        vy_d4_formula = Fraction(
                            (p1 + 4) * n - (p1 + 2 * (p0 + p2 + p3) + 2), 2
                        )
                        if vy_d4 != vy_d4_formula:
                            fail("D4 spine formula mismatch")
                        if vy_d4 <= p3_val:
                            fail("D4 spine must unconditionally dominate P3")

                        # Standalone D4 dominance over stars K_{1, deg}
                        u_tip_d4 = Fraction(8 * n - 1, 3)
                        u_spine_d4 = Fraction(5 * n - 1, 2)
                        deg_star = p0 + 2
                        u_star = Fraction(
                            2 * deg_star * n - deg_star * deg_star, deg_star + 1
                        )
                        if u_tip_d4 <= u_star or u_spine_d4 <= u_star:
                            fail("D4 must dominate star K_{1, p0+2}")
                        checked += 1
    return checked


def build_k4_instance(p0, p1, p2, p3, tail_len_on_w0):
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    nxt = 4
    w0_first = None
    for idx in range(p0):
        if idx == 0 and tail_len_on_w0 >= 2:
            prev = 0
            for step in range(tail_len_on_w0):
                edges.append((prev, nxt))
                if step == 0:
                    w0_first = nxt
                prev = nxt
                nxt += 1
        else:
            edges.append((0, nxt))
            if w0_first is None:
                w0_first = nxt
            nxt += 1
    for hub, cnt in [(1, p1), (2, p2), (3, p3)]:
        for _ in range(cnt):
            edges.append((hub, nxt))
            nxt += 1
    return nxt, edges, w0_first


def build_d4_instance(p0, p1, p2, p3, tail0, tail3):
    edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
    nxt = 4
    w0_first = None
    w3_first = None
    for idx in range(p0):
        if idx == 0 and tail0 >= 2:
            prev = 0
            for step in range(tail0):
                edges.append((prev, nxt))
                if step == 0:
                    w0_first = nxt
                prev = nxt
                nxt += 1
        else:
            edges.append((0, nxt))
            if w0_first is None:
                w0_first = nxt
            nxt += 1
    for hub, cnt in [(1, p1), (2, p2)]:
        for _ in range(cnt):
            edges.append((hub, nxt))
            nxt += 1
    for idx in range(p3):
        if idx == 0 and tail3 >= 2:
            prev = 3
            for step in range(tail3):
                edges.append((prev, nxt))
                if step == 0:
                    w3_first = nxt
                prev = nxt
                nxt += 1
        else:
            edges.append((3, nxt))
            if w3_first is None:
                w3_first = nxt
            nxt += 1
    return nxt, edges, w0_first, w3_first


def verify_exhaustive_instances():
    exhaustive = 0
    neg_controls = 0

    # 1a. K4 (1,1,1,1,1) N = 8 < 9: M_K4 blocked by K4 = (0,1,2,3); isolated K4 is in SC(G)
    n8, edges8, _ = build_k4_instance(1, 1, 1, 1, 1)
    _, adj8 = build_graph(n8, edges8)
    ok_m8, blk_m8 = check_strict_core_connected(n8, adj8, [list(range(n8))])
    if ok_m8 or blk_m8 != (0, 1, 2, 3):
        fail("expected K4 (0,1,2,3) to block M_K4 at (1,1,1,1) N=8")
    neg_controls += 1
    ok_k8, blk_k8 = check_strict_core_connected(
        n8, adj8, [[0, 1, 2, 3], [4], [5], [6], [7]]
    )
    if not ok_k8:
        fail(f"isolated K4 at N=8 blocked by {blk_k8}")
    exhaustive += 1

    # 1b. K4 passing instances (N >= 9 for (1,1,1,1) and all p_max >= 2)
    k4_pass_cases = [
        (1, 1, 1, 1, 2),
        (1, 1, 1, 1, 3),
        (1, 2, 1, 1, 3),
        (1, 2, 2, 2, 3),
        (2, 2, 1, 1, 3),
        (2, 3, 2, 1, 1),
    ]
    for p0, p1, p2, p3, t0 in k4_pass_cases:
        n, edges, _ = build_k4_instance(p0, p1, p2, p3, t0)
        _, adj = build_graph(n, edges)
        if t0 == 1:
            part = [list(range(n))]
        else:
            tail_nodes = list(range(5, 4 + t0))
            m_k4 = [i for i in range(n) if i not in tail_nodes]
            part = [m_k4, tail_nodes]
        ok, blk = check_strict_core_connected(n, adj, part)
        if not ok:
            fail(f"K4 instance {(p0, p1, p2, p3, t0)} blocked by {blk}")
        exhaustive += 1

    # 2. D4 passing instances (merge partition in SC(G))
    d4_pass_cases = [
        (1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 3, 1),
        (2, 2, 2, 2, 3, 1),
        (1, 2, 2, 1, 3, 3),
    ]
    for p0, p1, p2, p3, t0, t3 in d4_pass_cases:
        n, edges, _, _ = build_d4_instance(p0, p1, p2, p3, t0, t3)
        _, adj = build_graph(n, edges)
        tail0_nodes = list(range(5, 4 + t0)) if t0 >= 2 else []
        t3_start = 4 + (t0 if t0 >= 2 else 1) + (p0 - 1) + p1 + p2 + 1
        tail3_nodes = list(range(t3_start, t3_start + t3 - 1)) if t3 >= 2 else []
        m_d4 = [i for i in range(n) if i not in tail0_nodes and i not in tail3_nodes]
        part = [m_d4]
        if tail0_nodes:
            part.append(tail0_nodes)
        if tail3_nodes:
            part.append(tail3_nodes)
        ok, blk = check_strict_core_connected(n, adj, part)
        if not ok:
            fail(f"D4 pass case {(p0, p1, p2, p3, t0, t3)} blocked by {blk}")
        exhaustive += 1

    # 3. D4 failing tip cases: negative control on M_D4, repaired by P3-peeling
    n11, edges11, _, _ = build_d4_instance(1, 2, 1, 1, 3, 1)
    _, adj11 = build_graph(n11, edges11)
    m_d4_11 = [i for i in range(n11) if i not in (5, 6)]
    ok_m11, blk_m11 = check_strict_core_connected(n11, adj11, [m_d4_11, [5, 6]])
    if ok_m11 or blk_m11 != (4, 5, 6):
        fail("expected P3 blocker (4,5,6) on D4 (1,2,1,1)")
    neg_controls += 1
    peel_11 = [[i for i in range(n11) if i not in (4, 5, 6)], [4, 5, 6]]
    ok_p11, blk_p11 = check_strict_core_connected(n11, adj11, peel_11)
    if not ok_p11:
        fail(f"D4 (1,2,1,1) peel failed: {blk_p11}")
    exhaustive += 1

    n13, edges13, _, _ = build_d4_instance(1, 2, 2, 2, 3, 1)
    _, adj13 = build_graph(n13, edges13)
    m_d4_13 = [i for i in range(n13) if i not in (5, 6)]
    ok_m13, blk_m13 = check_strict_core_connected(n13, adj13, [m_d4_13, [5, 6]])
    if ok_m13 or blk_m13 != (4, 5, 6):
        fail("expected P3 blocker (4,5,6) on D4 (1,2,2,2)")
    neg_controls += 1
    peel_13 = [[i for i in range(n13) if i not in (4, 5, 6)], [4, 5, 6]]
    ok_p13, blk_p13 = check_strict_core_connected(n13, adj13, peel_13)
    if not ok_p13:
        fail(f"D4 (1,2,2,2) peel failed: {blk_p13}")
    exhaustive += 1

    # Standalone D4 negative control at (1, 2, 2, 2) N = 13
    standalone_13 = [[0, 1, 2, 3], [4, 5, 6], [7], [8], [9], [10], [11], [12]]
    ok_s13, blk_s13 = check_strict_core_connected(n13, adj13, standalone_13)
    if ok_s13 or blk_s13 is None:
        fail("expected standalone D4 to be blocked by leaf absorption")
    neg_controls += 1

    # 4. Double-tip failing D4: (1, 3, 2, 1) with P3 on both w0 and w3 -> N = 15 <= 15
    n15, edges15, _, _ = build_d4_instance(1, 3, 2, 1, 3, 3)
    _, adj15 = build_graph(n15, edges15)
    m_d4_15 = [0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 12]
    ok_m15, blk_m15 = check_strict_core_connected(n15, adj15, [m_d4_15, [5, 6], [13, 14]])
    if ok_m15 or blk_m15 != (4, 5, 6):
        fail("expected P3 blocker (4,5,6) on double-tip D4 (1,3,2,1)")
    neg_controls += 1
    peel_one_15 = [[0, 1, 2, 3, 7, 8, 9, 10, 11, 12], [4, 5, 6], [13, 14]]
    ok_po15, blk_po15 = check_strict_core_connected(n15, adj15, peel_one_15)
    if not ok_po15:
        fail(f"D4 (1,3,2,1) single-peel failed: {blk_po15}")
    exhaustive += 1
    peel_two_15 = [[0, 1, 2, 3, 7, 8, 9, 10, 11], [4, 5, 6], [12, 13, 14]]
    ok_pt15, blk_pt15 = check_strict_core_connected(n15, adj15, peel_two_15)
    if not ok_pt15:
        fail(f"D4 (1,3,2,1) double-peel failed: {blk_pt15}")
    exhaustive += 1

    return exhaustive, neg_controls


def main():
    alg_checks = verify_algebraic_identities()
    exhaustive, neg_controls = verify_exhaustive_instances()
    print(
        f"K4_D4_HUB_AVG_EQ_PASS exhaustive={exhaustive} "
        f"alg_checks={alg_checks} negative_controls={neg_controls}/5"
    )


if __name__ == "__main__":
    main()
