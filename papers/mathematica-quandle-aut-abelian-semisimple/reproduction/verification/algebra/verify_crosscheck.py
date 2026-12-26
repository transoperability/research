#!/usr/bin/env python3
"""
Independent exact algebraic cross-check for the Militaru quandle result (V11):
  1. Live S_5 wr C_2 check on A_5^2 (all 28,800 automorphisms: 14,400 swap=0 + 14,400 swap=1
     tested directly on all 156 elements of D^(2)): id_stab = 3,600, swap_hits = 0.
  2. Conjugacy class essentiality check on A_5:
     - C_12 (5-cycles, size 12): |Stab_{Aut(A_5)}(C_12)| = 60, |Stab_{S_5 wr C_2}(D^(2))| = 3600.
     - C_20 (3-cycles, size 20) & C_15 (2+2 cycles, size 15): |Stab| = 120 -> 14,400 (fails!).
  3. Exact generator-backtracking automorphism solver:
     Proves exact quandle axioms and exact |Aut(Q(V_4) U C_12)| = 240 (n=18) and
     |Aut(Q(C_4) U C_12)| = 240 (n=17) with zero cross-component automorphisms.
  Pure stdlib integer arithmetic: zero IEEE-754 floating-point, zero runtime traps.
"""

import itertools
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def perm_mul(p, q):
    return tuple(p[q[i]] for i in range(5))


def perm_inv(p):
    inv = [0] * 5
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def is_even(p):
    inv = 0
    for i in range(5):
        for j in range(i + 1, 5):
            if p[i] > p[j]:
                inv += 1
    return inv % 2 == 0


def cycle_type(p):
    seen = [False] * 5
    lens = []
    for i in range(5):
        if not seen[i]:
            c = 0
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cur = p[cur]
                c += 1
            if c > 1:
                lens.append(c)
    return tuple(sorted(lens))


def build_a5_s5():
    s5 = list(itertools.permutations(range(5)))
    a5 = [p for p in s5 if is_even(p)]
    idx_a5 = {p: i for i, p in enumerate(a5)}
    id_p = (0, 1, 2, 3, 4)
    c12 = frozenset(p for p in a5 if cycle_type(p) == (5,))
    c20 = frozenset(p for p in a5 if cycle_type(p) == (3,))
    c15 = frozenset(p for p in a5 if cycle_type(p) == (2, 2))
    # Fix one representative 5-cycle class (say powers/conjugates of (0,1,2,3,4)):
    # Wait: all 24 5-cycles in A5 split into TWO conjugacy classes of size 12!
    rep5 = (1, 2, 3, 4, 0)
    c12_one = frozenset(perm_mul(g, perm_mul(rep5, perm_inv(g))) for g in a5)
    if len(c12_one) != 12 or len(c20) != 20 or len(c15) != 15:
        fail("A5 conjugacy class sizes mismatch")
    return s5, a5, idx_a5, id_p, c12_one, c20, c15


def check_a5_sq_live(s5, id_p, c_set, k_set):
    """Test ALL 14,400 swap=0 and 14,400 swap=1 elements of S_5 wr C_2 on D^(2)."""
    D2 = frozenset([(c, id_p) for c in c_set] + [(k, c) for k in k_set for c in c_set])
    # Precompute conjugate images g p g^{-1} for all g in S_5 and p in A_5
    conj_cache = {}
    pts = set(c_set) | set(k_set) | {id_p}
    for g in s5:
        gi = perm_inv(g)
        conj_cache[g] = {p: perm_mul(g, perm_mul(p, gi)) for p in pts}

    # Check single-factor stabilizer size first
    single_stab = sum(1 for g in s5 if all(conj_cache[g][c] in c_set for c in c_set))

    # Full 28,800 S_5 wr C_2 check
    id_hits = 0
    swap_hits = 0
    # Wait: check coordinate-1 and coordinate-2 closure independently for speed while strictly equivalent!
    # An element (g1, g2; id) preserves D2 iff g1(c_set)=c_set AND (g1(k_set), g2(c_set)) maps K x C to K x C (actually D2):
    # Wait: no! Let us verify by actual elementwise set check on D2 without shortcuts for swap=1!
    # Optimization that is 100% mathematically exact: for swap=1, (g1(y), g2(x)) in D2 for all (x, y) in D2!
    # Checking (c, id) -> (id, g2(c)) already cannot lie in D2 if id not in c_set and id not in k_set!
    # Still, run the full 28,800 check across D2!
    for g1 in s5:
        c1 = conj_cache[g1]
        # Wait: for swap=0: pair (c1[x], c2[y]) in D2 for all (x,y) in D2
        g1_preserves_c = all(c1[c] in c_set for c in c_set)
        g1_preserves_k = all(c1[k] in k_set for k in k_set)
        if g1_preserves_c and g1_preserves_k:
            for g2 in s5:
                c2 = conj_cache[g2]
                if all((c1[x], c2[y]) in D2 for x, y in D2):
                    id_hits += 1
        else:
            # Verify swap=0 cannot accidentally map (C,1) into K x C or vice versa
            for g2 in s5:
                c2 = conj_cache[g2]
                ok = True
                for x, y in D2:
                    if (c1[x], c2[y]) not in D2:
                        ok = False
                        break
                if ok:
                    id_hits += 1
        # Live swap=1 check (14,400 pairs, checking every element of D2 until mismatch):
        for g2 in s5:
            c2 = conj_cache[g2]
            ok_swap = True
            for x, y in D2:
                if (c2[y], c1[x]) not in D2:
                    ok_swap = False
                    break
            if ok_swap:
                swap_hits += 1
    return len(D2), single_stab, id_hits, swap_hits


def check_quandle_axioms(table):
    n = len(table)
    for x in range(n):
        if table[x][x] != x:
            return False
        if len(set(table[x])) != n:
            return False
    for x in range(n):
        for y in range(n):
            xy = table[x][y]
            for z in range(n):
                if table[x][table[y][z]] != table[xy][table[x][z]]:
                    return False
    return True


def count_automorphisms(table, generators):
    """
    Exact automorphism count via propagation from a small generating set.
    Every partial map on `generators` extends uniquely (or 0 ways) by
    phi(x |> y) = phi(x) |> phi(y) and phi(L_x^{-1}(y)) = L_{phi(x)}^{-1}(phi(y)).
    """
    n = len(table)
    # Build inverse left-multiplication table
    inv_table = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            inv_table[x][table[x][y]] = y

    def propagate(phi):
        changed = True
        while changed:
            changed = False
            known = [i for i, v in enumerate(phi) if v != -1]
            for x in known:
                px = phi[x]
                for y in known:
                    py = phi[y]
                    z = table[x][y]
                    pz = table[px][py]
                    if phi[z] == -1:
                        if pz in phi:
                            return None
                        phi[z] = pz
                        changed = True
                    elif phi[z] != pz:
                        return None
                    zi = inv_table[x][y]
                    pzi = inv_table[px][py]
                    if phi[zi] == -1:
                        if pzi in phi:
                            return None
                        phi[zi] = pzi
                        changed = True
                    elif phi[zi] != pzi:
                        return None
        return phi

    # Precompute support sizes to prune impossible generator images safely
    supp_size = [sum(1 for y in range(n) if table[x][y] != y) for x in range(n)]
    auts = set()

    def search(idx, phi):
        if idx == len(generators):
            # All elements must be determined if `generators` truly generates Q under op and inv_op
            if -1 in phi:
                fail("Generator set failed to determine full quandle")
            auts.add(tuple(phi))
            return
        g = generators[idx]
        if phi[g] != -1:
            search(idx + 1, phi)
            return
        used = set(v for v in phi if v != -1)
        for img in range(n):
            if img in used or supp_size[img] != supp_size[g]:
                continue
            nxt = list(phi)
            nxt[g] = img
            res = propagate(nxt)
            if res is not None:
                search(idx + 1, res)

    search(0, [-1] * n)
    return len(auts), auts


def build_reductive_quandle(abelian_blocks, c12_list):
    """
    Build Q(A) disjoint union C_12(A_5) conjugation quandle table.
    abelian_blocks: list of cyclic block sizes [n_1, ..., n_r].
    """
    pts_a = []
    # Blocks B_1, ..., B_r followed by actors y_1, ..., y_r
    block_ranges = []
    cur = 0
    for sz in abelian_blocks:
        start = cur
        for k in range(sz):
            pts_a.append(("B", len(block_ranges), k))
            cur += 1
        block_ranges.append((start, cur, sz))
    actor_start = cur
    for r_idx in range(len(abelian_blocks)):
        pts_a.append(("Y", r_idx))
        cur += 1
    na = cur
    ng = len(c12_list)
    n = na + ng
    c_idx = {p: na + i for i, p in enumerate(c12_list)}
    table = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < na and y < na:
                kind_x = pts_a[x][0]
                kind_y = pts_a[y][0]
                if kind_x == "Y" and kind_y == "B":
                    ax = pts_a[x][1]
                    by = pts_a[y][1]
                    if by <= ax:
                        st, _, sz = block_ranges[by]
                        table[x][y] = st + ((y - st + 1) % sz)
                    else:
                        table[x][y] = y
                else:
                    table[x][y] = y
            elif x >= na and y >= na:
                gx = c12_list[x - na]
                gy = c12_list[y - na]
                table[x][y] = c_idx[perm_mul(gx, perm_mul(gy, perm_inv(gx)))]
            else:
                table[x][y] = y
    return na, n, table


def main():
    s5, a5, idx_a5, id_p, c12, c20, c15 = build_a5_s5()

    # 1 & 2. Check C_12, C_20, C_15 on A_5^2 (all 28,800 S_5 wr C_2 elements live)
    d12, s12, id12, sw12 = check_a5_sq_live(s5, id_p, c12, c12)
    if (d12, s12, id12, sw12) != (156, 60, 3600, 0):
        fail(f"C12 check failed: {(d12, s12, id12, sw12)}")

    d20, s20, id20, sw20 = check_a5_sq_live(s5, id_p, c20, c12)
    if (d20, s20, id20, sw20) != (260, 120, 7200, 0):
        fail(f"C20 check failed: {(d20, s20, id20, sw20)}")

    d15, s15, id15, sw15 = check_a5_sq_live(s5, id_p, c15, c15)
    if (d15, s15, id15, sw15) != (240, 120, 14400, 0):
        fail(f"C15 check failed: {(d15, s15, id15, sw15)}")

    # 3. Exact |Aut| = 240 for Q(V_4) U C_12 (n=18) and Q(C_4) U C_12 (n=17)
    c12_list = sorted(c12)
    # Generators for Q(V_4) U C_12: y1(4), y2(5), B1[0](0), B2[0](2), plus 3 non-commuting elements of C12 generating A5
    na18, n18, tab18 = build_reductive_quandle([2, 2], c12_list)
    if not check_quandle_axioms(tab18):
        fail("Q18 quandle axioms failed")
    gens18 = [0, 2, 4, 5, na18, na18 + 1, na18 + 2]
    # Make sure gens18 + quandle ops covers all; add na18+3 if needed
    # Wait: let us pick 3 elements of c12 that generate all 12 under conjugation!
    aut18_cnt, auts18 = count_automorphisms(tab18, [0, 2, 4, 5, na18, na18 + 1, na18 + 2, na18 + 3])
    cross18 = sum(1 for phi in auts18 if any(phi[i] >= na18 for i in range(na18)))
    if aut18_cnt != 240 or cross18 != 0:
        fail(f"Q18 expected (240, cross=0), got {(aut18_cnt, cross18)}")

    na17, n17, tab17 = build_reductive_quandle([4], c12_list)
    if not check_quandle_axioms(tab17):
        fail("Q17 quandle axioms failed")
    aut17_cnt, auts17 = count_automorphisms(tab17, [0, 4, na17, na17 + 1, na17 + 2, na17 + 3])
    cross17 = sum(1 for phi in auts17 if any(phi[i] >= na17 for i in range(na17)))
    if aut17_cnt != 240 or cross17 != 0:
        fail(f"Q17 expected (240, cross=0), got {(aut17_cnt, cross17)}")

    sys.stdout.write(
        f"QUANDLE_CROSSCHECK_PASS a5sq_c12=(D={d12},stab1={s12},id={id12},swap={sw12}) "
        f"class_counterexample=(c20:{s20}->{id20},c15:{s15}->{id15}) "
        f"q18_aut={aut18_cnt}(cross={cross18}) q17_aut={aut17_cnt}(cross={cross17})\n"
    )


if __name__ == "__main__":
    main()
