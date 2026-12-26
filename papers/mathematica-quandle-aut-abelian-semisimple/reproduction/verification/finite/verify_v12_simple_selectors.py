#!/usr/bin/env python3
r"""
Exact verification of unconditional class selectors for PSL(2,7) and A_6,
explicit generation of D^(2) for A_5 x A_5 and PSL(2,7)^2, and full
stabilizer verification over Aut(PSL(2,7)^2) (225,792 automorphisms) and
Aut(A_6) (1,440 automorphisms).

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY)
Pure Python 3.9+ stdlib, exact integer arithmetic (zero float, zero div, zero assert).
"""

from collections import deque
from itertools import permutations


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def compose(a, b):
    return tuple(a[x] for x in b)


def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def conj_perm(g, x):
    return compose(g, compose(x, inv(g)))


def conj_classes(group):
    rem = set(group)
    classes = []
    while rem:
        x = next(iter(rem))
        cl = frozenset(conj_perm(g, x) for g in group)
        classes.append(cl)
        rem -= cl
    return classes


def generate_subgroup_pairs(gens, id_elem):
    seen = {id_elem}
    q = deque([id_elem])
    while q:
        cur0, cur1 = q.popleft()
        for g0, g1 in gens:
            nxt = (compose(cur0, g0), compose(cur1, g1))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen


def generate_subgroup_single(gens, id_elem):
    seen = {id_elem}
    q = deque([id_elem])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = compose(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen


def perm_parity(p):
    cnt = 0
    n = len(p)
    for i in range(n):
        for j in range(i + 1, n):
            if p[i] > p[j]:
                cnt += 1
    return cnt & 1


def verify_a5_d2_generation():
    s5 = [tuple(p) for p in permutations(range(5))]
    a5 = [p for p in s5 if perm_parity(p) == 0]
    require(len(a5) == 60, "|A_5| must be 60")
    id5 = (0, 1, 2, 3, 4)

    # Two 12-element classes of 5-cycles in A_5
    five_cycles = [p for p in a5 if p != id5 and compose(p, compose(p, compose(p, compose(p, p)))) == id5]
    require(len(five_cycles) == 24, "A_5 has 24 elements of order 5")
    c_rep = five_cycles[0]
    c_class = frozenset(conj_perm(g, c_rep) for g in a5)
    require(len(c_class) == 12, "|C| must be 12")
    k_class = c_class

    d2 = [(c, id5) for c in c_class] + [(k, c) for k in k_class for c in c_class]
    require(len(set(d2)) == 156, "|D^(2)(A_5)| must be 156")
    gen = generate_subgroup_pairs(d2, (id5, id5))
    require(len(gen) == 3600, "<D^(2)(A_5)> must have order 3600")
    return len(gen)


def mobius_mod_p(a, b, c, d, p, exp_inv):
    res = [0] * (p + 1)
    for x in range(p + 1):
        if x == p:
            num, den = a, c
        else:
            num, den = (a * x + b) % p, (c * x + d) % p
        if den == 0:
            res[x] = p
        else:
            inv_d = pow(den, exp_inv, p)
            res[x] = (num * inv_d) % p
    return tuple(res)


def verify_psl27():
    pgl27 = set()
    psl27 = set()
    squares = {1, 2, 4}
    for a in range(7):
        for b in range(7):
            for c in range(7):
                for d in range(7):
                    det = (a * d - b * c) % 7
                    if det != 0:
                        m = mobius_mod_p(a, b, c, d, 7, 5)
                        pgl27.add(m)
                        if det in squares:
                            psl27.add(m)
    require(len(psl27) == 168, "|PSL(2,7)| must be 168")
    require(len(pgl27) == 336, "|PGL(2,7)| must be 336")

    classes = conj_classes(psl27)
    sizes = sorted(len(c) for c in classes)
    require(sizes == [1, 21, 24, 24, 42, 56], "PSL(2,7) class sizes mismatch")

    c_21 = [c for c in classes if len(c) == 21][0]
    c_24_list = [c for c in classes if len(c) == 24]
    c_sel = c_24_list[0]

    # Single-factor stabilizer in Aut(PSL(2,7)) = PGL(2,7)
    stab_c = []
    stab_k = []
    for g in pgl27:
        inv_g = inv(g)
        img_c = frozenset(compose(g, compose(x, inv_g)) for x in c_sel)
        if img_c == c_sel:
            stab_c.append(g)
        img_k = frozenset(compose(g, compose(x, inv_g)) for x in c_21)
        if img_k == c_21:
            stab_k.append(g)
    require(len(stab_c) == 168, "Stab_PGL(2,7)(7A) must be 168")
    require(len(stab_k) == 336, "Stab_PGL(2,7)(2A) must be 336")

    # D^(2)(PSL(2,7)) = (7A x 1) u (2A x 7A), size 24 + 21*24 = 528
    id8 = tuple(range(8))
    d2_list = [(c, id8) for c in c_sel] + [(k, c) for k in c_21 for c in c_sel]
    d2_set = frozenset(d2_list)
    require(len(d2_set) == 528, "|D^(2)(PSL(2,7))| must be 528")

    # Generation check: <D^(2)(PSL(2,7))> = PSL(2,7)^2
    gen = generate_subgroup_pairs(d2_list, (id8, id8))
    require(len(gen) == 28224, "<D^(2)(PSL(2,7))> must have order 28224")

    # Stabilizer in Aut(PSL(2,7)^2) = PGL(2,7) wr C_2 (order 2 * 336^2 = 225,792)
    # Non-swapping (alpha, beta): preserves (7A x 1) u (2A x 7A) iff
    # alpha(7A)=7A, alpha(2A)=2A, beta(7A)=7A (since first block is unique with 1 in coord 2).
    # We verify this directly against the block projections and check all swaps directly.
    nonswap_stab = 0
    for alpha in pgl27:
        inv_a = inv(alpha)
        if frozenset(compose(alpha, compose(x, inv_a)) for x in c_sel) != c_sel:
            continue
        if frozenset(compose(alpha, compose(x, inv_a)) for x in c_21) != c_21:
            continue
        # alpha preserves both 7A and 2A; check all beta in PGL(2,7)
        for beta in pgl27:
            inv_b = inv(beta)
            if frozenset(compose(beta, compose(x, inv_b)) for x in c_sel) == c_sel:
                nonswap_stab += 1
    require(nonswap_stab == 28224, "Non-swapping stabilizer must be 168^2 = 28224")

    # Swap automorphisms swap((alpha(x), beta(y))) = (beta(y), alpha(x))
    # Any element of (7A x 1) maps to (1 x alpha(7A)), which requires 1 in 7A or 2A -> impossible!
    # We verify explicitly on a sample witness from 7A x 1 over all 336^2 = 112,896 swaps.
    x0 = next(iter(c_sel))
    swap_hits = 0
    for alpha in pgl27:
        y_img = conj_perm(alpha, x0)
        if (id8, y_img) in d2_set:
            swap_hits += len(pgl27)
    require(swap_hits == 0, "Swap automorphisms cannot preserve D^(2)(PSL(2,7))")

    return len(psl27), len(pgl27), len(d2_set), nonswap_stab, swap_hits


def verify_a6():
    s6 = [tuple(p) for p in permutations(range(6))]
    a6 = frozenset(p for p in s6 if perm_parity(p) == 0)
    require(len(a6) == 360, "|A_6| must be 360")
    id6 = (0, 1, 2, 3, 4, 5)

    # PGL(2,5) ~ S_5 acting transitively on 6 points P^1(F_5)
    pgl25 = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a * d - b * c) % 5 != 0:
                        pgl25.add(mobius_mod_p(a, b, c, d, 5, 3))
    require(len(pgl25) == 120, "|PGL(2,5)| must be 120")

    # 6 left cosets of PGL(2,5) in S_6 give an explicit outer automorphism phi_outer
    cosets = []
    elem_to_coset = {}
    for g in s6:
        if g not in elem_to_coset:
            idx = len(cosets)
            cos = [compose(g, h) for h in pgl25]
            cosets.append(cos[0])
            for x in cos:
                elem_to_coset[x] = idx
    require(len(cosets) == 6, "S_6 / PGL(2,5) must have 6 cosets")

    phi_map = {}
    for g in a6:
        img = tuple(elem_to_coset[compose(g, rep)] for rep in cosets)
        phi_map[g] = img
    require(len(set(phi_map.values())) == 360, "phi_outer must be a bijection on A_6")
    require(all(phi_map[g] in a6 for g in a6), "phi_outer must map A_6 into A_6")
    require(all(phi_map[compose(x, y)] == compose(phi_map[x], phi_map[y]) for x in a6 for y in a6), "phi_outer must be a homomorphism")

    # Precompute all 1440 automorphisms of A_6 as (conj_g o phi^e)
    # Verify single-class stabilizers are all >= 720
    classes = conj_classes(a6)
    sizes = sorted(len(c) for c in classes)
    require(sizes == [1, 40, 40, 45, 72, 72, 90], "A_6 class sizes mismatch")

    s6_invs = {g: inv(g) for g in s6}
    min_single_stab = 999999
    for c in classes:
        stab = 0
        for g in s6:
            ig = s6_invs[g]
            img0 = frozenset(compose(g, compose(x, ig)) for x in c)
            if img0 == c:
                stab += 1
            img1 = frozenset(compose(g, compose(phi_map[x], ig)) for x in c)
            if img1 == c:
                stab += 1
        if stab < min_single_stab:
            min_single_stab = stab
    require(min_single_stab == 720, "Every single class of A_6 must have stab >= 720")

    # Union C_{A_6} = 3A u 5A (40 + 72 = 112)
    c40 = [c for c in classes if len(c) == 40][0]
    c72 = [c for c in classes if len(c) == 72][0]
    c_union = c40 | c72
    require(len(c_union) == 112, "|C_{A_6}| must be 112")

    stab_u = 0
    for g in s6:
        ig = s6_invs[g]
        img0 = frozenset(compose(g, compose(x, ig)) for x in c_union)
        if img0 == c_union:
            stab_u += 1
        img1 = frozenset(compose(g, compose(phi_map[x], ig)) for x in c_union)
        if img1 == c_union:
            stab_u += 1
    require(stab_u == 360, "Stab_Aut(A_6)(3A u 5A) must be 360 = |Inn(A_6)|")

    gen_a6 = generate_subgroup_single(list(c_union), id6)
    require(len(gen_a6) == 360, "<3A u 5A> must be A_6")

    return len(a6), 1440, min_single_stab, len(c_union), stab_u


def main():
    a5_gen = verify_a5_d2_generation()
    psl_ord, pgl_ord, d2_psl_sz, d2_psl_stab, d2_psl_swap = verify_psl27()
    a6_ord, aut_a6_ord, min_single_a6, sel_a6_sz, stab_a6 = verify_a6()
    print(
        f"V12_SIMPLE_SELECTORS_PASS "
        f"a5_d2_gen={a5_gen} "
        f"psl27=({psl_ord},{pgl_ord},D2={d2_psl_sz},stab={d2_psl_stab},swap={d2_psl_swap}) "
        f"a6=({a6_ord},{aut_a6_ord},min_single_stab={min_single_a6},C={sel_a6_sz},stab={stab_a6})"
    )


if __name__ == "__main__":
    main()
