"""Pure-integer exact verifier for 2-regular graphs, isolated-player stabilization,
and single-chord extensions of C_9 and C_10 under avg-EQ.
"""


def fail(msg):
    raise RuntimeError(msg)


def frac_cmp(n1, d1, n2, d2):
    lhs = n1 * d2
    rhs = n2 * d1
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def val_score(total_n, deg_in_c, size_c):
    return total_n * deg_in_c - (size_c - 1 - deg_in_c)


def coalition_payoffs_exact(total_n, adj, coalition):
    cset = set(coalition)
    sz = len(coalition)
    vals = {}
    for i in coalition:
        deg = 0
        for j in adj[i]:
            if j in cset:
                deg += 1
        vals[i] = val_score(total_n, deg, sz)
    res = {}
    for i in coalition:
        fplus = [i]
        for j in adj[i]:
            if j in cset:
                fplus.append(j)
        s = 0
        for j in fplus:
            s += vals[j]
        res[i] = (s, len(fplus))
    return res


def partition_payoffs_exact(total_n, adj, blocks):
    u = {}
    for b in blocks:
        ub = coalition_payoffs_exact(total_n, adj, b)
        u.update(ub)
    return u


def all_nonempty_coalitions(n_verts):
    res = []
    for mask in range(1, 1 << n_verts):
        nodes = []
        for i in range(n_verts):
            if (mask >> i) & 1:
                nodes.append(i)
        res.append(tuple(nodes))
    return res


def all_connected_coalitions(n_verts, adj):
    res = []
    for mask in range(1, 1 << n_verts):
        nodes = []
        for i in range(n_verts):
            if (mask >> i) & 1:
                nodes.append(i)
        seen = {nodes[0]}
        stack = [nodes[0]]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if ((mask >> y) & 1) and y not in seen:
                    seen.add(y)
                    stack.append(y)
        if len(seen) == len(nodes):
            res.append(tuple(nodes))
    return res


def check_weak_and_strong_block(u_gamma, coalitions, u_cache):
    weak_blocked = False
    strong_blocked = False
    for c in coalitions:
        uc = u_cache[c]
        all_ge = True
        any_gt = False
        all_gt = True
        for i in c:
            cmp_val = frac_cmp(uc[i][0], uc[i][1], u_gamma[i][0], u_gamma[i][1])
            if cmp_val < 0:
                all_ge = False
                all_gt = False
                break
            if cmp_val > 0:
                any_gt = True
            else:
                all_gt = False
        if all_ge and any_gt:
            weak_blocked = True
        if all_gt:
            strong_blocked = True
            break
    return weak_blocked, strong_blocked


def pk_payoffs_frac(total_n, k, m):
    if k == 1:
        return [(0, 1)]
    if k == 2:
        return [(total_n, 1), (total_n, 1)]
    if k < m:
        end = (3 * total_n + 5 - 2 * k, 2)
        nxt = (5 * total_n + 8 - 3 * k, 3)
        mid = (2 * total_n + 3 - k, 1)
        if k == 3:
            return [end, (4 * total_n - 2, 3), end]
        if k == 4:
            return [end, nxt, nxt, end]
        return [end, nxt] + [mid] * (k - 4) + [nxt, end]
    return [(2 * total_n - m + 3, 1)] * m


def gamma_m_blocks(m):
    rem = m % 4
    if rem == 0:
        return [4] * divmod(m, 4)[0]
    if rem == 1:
        return [4] * divmod(m - 5, 4)[0] + [5]
    if rem == 2:
        return [4] * divmod(m - 10, 4)[0] + [5, 5]
    return [4] * divmod(m - 3, 4)[0] + [3]


def gamma_m_payoffs_frac(total_n, m):
    blocks = gamma_m_blocks(m)
    res = []
    for b in blocks:
        res.extend(pk_payoffs_frac(total_n, b, m))
    return res


def is_cycle_partition_weakly_blocked(total_n, m, u_gamma):
    uc_full = pk_payoffs_frac(total_n, m, m)
    all_ge = True
    any_gt = False
    for i in range(m):
        c = frac_cmp(uc_full[i][0], uc_full[i][1], u_gamma[i][0], u_gamma[i][1])
        if c < 0:
            all_ge = False
            break
        if c > 0:
            any_gt = True
    if all_ge and any_gt:
        return True
    for k in range(1, m):
        pk = pk_payoffs_frac(total_n, k, m)
        for shift in range(m):
            all_ge = True
            any_gt = False
            for j in range(k):
                idx = (shift + j) % m
                c = frac_cmp(pk[j][0], pk[j][1], u_gamma[idx][0], u_gamma[idx][1])
                if c < 0:
                    all_ge = False
                    break
                if c > 0:
                    any_gt = True
            if all_ge and any_gt:
                return True
    return False


def verify_two_regular_components():
    checks = 0
    for m in range(3, 11):
        for total_n in range(m + 3, 2 * m + 5):
            u = pk_payoffs_frac(total_n, m, m)
            if is_cycle_partition_weakly_blocked(total_n, m, u):
                fail(f"Small cycle C_{m} failed at N={total_n}")
            checks += 1
    for m in range(11, 35):
        for total_n in range(m, 2 * m + 5):
            if total_n >= 2 * m - 8:
                u = pk_payoffs_frac(total_n, m, m)
            else:
                u = gamma_m_payoffs_frac(total_n, m)
            if is_cycle_partition_weakly_blocked(total_n, m, u):
                fail(f"Large cycle C_{m} failed at N={total_n}")
            checks += 1
    return checks


def verify_isolated_player_thresholds():
    adj9 = {i: {(i - 1) % 9, (i + 1) % 9} for i in range(9)}
    conn9 = all_connected_coalitions(9, adj9)
    if len(conn9) != 73:
        fail("Expected 73 connected coalitions on C_9")
    u_cache9_n10 = {c: coalition_payoffs_exact(10, adj9, c) for c in conn9}
    u_grand9_n10 = partition_payoffs_exact(10, adj9, [tuple(range(9))])
    wb9, sb9 = check_weak_and_strong_block(u_grand9_n10, conn9, u_cache9_n10)
    if wb9 or sb9:
        fail("C_9 + K_1 (N=10) grand cycle block should be strictly core-stable")

    adj10 = {i: {(i - 1) % 10, (i + 1) % 10} for i in range(10)}
    conn10 = all_connected_coalitions(10, adj10)
    if len(conn10) != 91:
        fail("Expected 91 connected coalitions on C_10")
    u_cache10_n11 = {c: coalition_payoffs_exact(11, adj10, c) for c in conn10}
    sc_parts = set()
    oc_parts = set()
    oc_masks = 0
    for mask in range(1 << 10):
        adj_sub = {i: set() for i in range(10)}
        for i in range(10):
            if not ((mask >> i) & 1):
                j = (i + 1) % 10
                adj_sub[i].add(j)
                adj_sub[j].add(i)
        seen = set()
        blocks = []
        for i in range(10):
            if i not in seen:
                comp = []
                stack = [i]
                seen.add(i)
                while stack:
                    x = stack.pop()
                    comp.append(x)
                    for y in adj_sub[x]:
                        if y not in seen:
                            seen.add(y)
                            stack.append(y)
                blocks.append(tuple(sorted(comp)))
        part = tuple(sorted(blocks))
        u_gamma = partition_payoffs_exact(11, adj10, blocks)
        wb, sb = check_weak_and_strong_block(u_gamma, conn10, u_cache10_n11)
        if not wb:
            sc_parts.add(part)
        if not sb:
            oc_masks += 1
            oc_parts.add(part)
    expected_oc_parts = {(tuple(range(10)),)}
    for start in range(5):
        a = tuple(sorted((start + t) % 10 for t in range(5)))
        b = tuple(sorted((start + 5 + t) % 10 for t in range(5)))
        expected_oc_parts.add(tuple(sorted((a, b))))
    if len(sc_parts) != 0 or len(oc_parts) != 6 or oc_masks != 16:
        fail(
            f"Expected C_10 + K_1 sc=0 oc=6 oc_masks=16, "
            f"got sc={len(sc_parts)} oc={len(oc_parts)} oc_masks={oc_masks}"
        )
    if oc_parts != expected_oc_parts:
        fail("C_10 + K_1 ordinary-core partition set mismatch")

    u_cache10_n12 = {c: coalition_payoffs_exact(12, adj10, c) for c in conn10}
    u_grand10_n12 = partition_payoffs_exact(12, adj10, [tuple(range(10))])
    wb10, sb10 = check_weak_and_strong_block(u_grand10_n12, conn10, u_cache10_n12)
    if wb10 or sb10:
        fail("C_10 + 2K_1 (N=12) grand cycle block should be strictly core-stable")

    return len(sc_parts), len(oc_parts), oc_masks


def verify_chorded_cycles():
    witnesses = [
        (9, 2, [(0, 1, 2, 3), (4, 5, 6, 7, 8)]),
        (9, 3, [(0, 1, 2, 3, 4), (5, 6, 7, 8)]),
        (9, 4, [tuple(range(9))]),
        (10, 2, [(0, 1, 2, 3), (4, 5, 6, 7, 8, 9)]),
        (10, 3, [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)]),
        (10, 4, [tuple(range(10))]),
        (10, 5, [tuple(range(10))]),
    ]
    checked = 0
    for n_verts, k, part in witnesses:
        adj = {i: {(i - 1) % n_verts, (i + 1) % n_verts} for i in range(n_verts)}
        adj[0].add(k)
        adj[k].add(0)
        coalitions = all_nonempty_coalitions(n_verts)
        u_cache = {c: coalition_payoffs_exact(n_verts, adj, c) for c in coalitions}
        u_gamma = partition_payoffs_exact(n_verts, adj, part)
        wb, sb = check_weak_and_strong_block(u_gamma, coalitions, u_cache)
        if wb or sb:
            fail(f"Chorded witness C_{n_verts}+(0,{k}) failed strict-core check")
        checked += 1
    return checked


def verify_negative_controls():
    neg_count = 0
    # 1. C_9 alone (N=9): grand coalition weakly blocked by P_4
    u9 = pk_payoffs_frac(9, 9, 9)
    if not is_cycle_partition_weakly_blocked(9, 9, u9):
        fail("Negative control C_9 grand coalition must be weakly blocked")
    neg_count += 1

    # 2. C_10 alone (N=10): grand coalition strongly blocked by P_4
    adj10 = {i: {(i - 1) % 10, (i + 1) % 10} for i in range(10)}
    p4 = (0, 1, 2, 3)
    u_p4_10 = coalition_payoffs_exact(10, adj10, p4)
    u_grand_10 = partition_payoffs_exact(10, adj10, [tuple(range(10))])
    wb10, sb10 = check_weak_and_strong_block(u_grand_10, [p4], {p4: u_p4_10})
    if not sb10:
        fail("Negative control C_10 grand coalition must be strongly blocked by P_4")
    neg_count += 1

    # 3. C_10 + K_1 (N=11): grand C_10 block weakly blocked by P_4
    u10_n11 = pk_payoffs_frac(11, 10, 10)
    if not is_cycle_partition_weakly_blocked(11, 10, u10_n11):
        fail("Negative control C_10 + K_1 grand block must be weakly blocked")
    neg_count += 1

    return neg_count


def main():
    comp_checks = verify_two_regular_components()
    sc_n11, oc_n11, oc_masks_n11 = verify_isolated_player_thresholds()
    chord_checks = verify_chorded_cycles()
    neg_checks = verify_negative_controls()
    print(
        f"TWO_REGULAR_CHORDED_PASS comp_checks={comp_checks} "
        f"c10_k1_sc={sc_n11} c10_k1_oc={oc_n11} c10_k1_oc_masks={oc_masks_n11} "
        f"chorded_witnesses={chord_checks}/7 negative_controls={neg_checks}/3"
    )


if __name__ == "__main__":
    main()
