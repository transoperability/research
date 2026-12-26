#!/usr/bin/env python3
r"""
Exact verification of unconditional class selectors for PSL(2,8) (order 504,
|Aut| = |PGammaL(2,8)| = 1,512) and the prime-field family PSL(2,p) for
p in {5, 7, 11, 13}, including positive selectors (9A, 7A in PSL(2,8); pA in
PSL(2,p)), full generation checks, and negative controls (2A, 3A, 9A u 9B u 9C
in PSL(2,8); 2A and pA u pB in PSL(2,p)).

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY)
Pure Python 3.9+ stdlib, exact integer arithmetic (zero float, zero div, zero assert).
"""

from collections import deque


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


def conj_perm_with_inv(g, ig, x):
    return compose(g, compose(x, ig))


def conj_classes(group):
    rem = set(group)
    classes = []
    while rem:
        x = next(iter(rem))
        cl = frozenset(conj_perm(g, x) for g in group)
        classes.append(cl)
        rem -= cl
    return sorted(classes, key=lambda c: len(c))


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


def elem_order(x, id_elem):
    cur = x
    k = 1
    while cur != id_elem:
        cur = compose(cur, x)
        k += 1
    return k


def f8_add(x, y):
    return x ^ y


def f8_mul(x, y):
    res = 0
    for i in range(3):
        if (y >> i) & 1:
            res ^= x << i
    for bit in (4, 3):
        if (res >> bit) & 1:
            res ^= 11 << (bit - 3)
    return res


def verify_psl28():
    f8_inv = [0] * 8
    for x in range(1, 8):
        for y in range(1, 8):
            if f8_mul(x, y) == 1:
                f8_inv[x] = y
                break
        require(f8_inv[x] != 0, "F_8 inverse must exist")

    id9 = tuple(range(9))
    frob = tuple([f8_mul(x, x) for x in range(8)] + [8])
    frob2 = compose(frob, frob)
    require(compose(frob, frob2) == id9, "Frobenius on F_8 must have order 3")

    psl28 = set()
    for a in range(8):
        for b in range(8):
            for c in range(8):
                for d in range(8):
                    det = f8_add(f8_mul(a, d), f8_mul(b, c))
                    if det != 0:
                        res = [0] * 9
                        for x in range(9):
                            if x == 8:
                                num, den = a, c
                            else:
                                num = f8_add(f8_mul(a, x), b)
                                den = f8_add(f8_mul(c, x), d)
                            if den == 0:
                                res[x] = 8
                            else:
                                res[x] = f8_mul(num, f8_inv[den])
                        psl28.add(tuple(res))
    require(len(psl28) == 504, "|PSL(2,8)| must be 504")

    pgammal28 = set()
    for g in psl28:
        pgammal28.add(g)
        pgammal28.add(compose(g, frob))
        pgammal28.add(compose(g, frob2))
    require(len(pgammal28) == 1512, "|PGammaL(2,8)| must be 1512")

    pg_invs = [(g, inv(g)) for g in pgammal28]
    classes = conj_classes(psl28)
    sizes = sorted(len(c) for c in classes)
    require(sizes == [1, 56, 56, 56, 56, 63, 72, 72, 72], "PSL(2,8) class sizes mismatch")

    c9_list = []
    c7_list = []
    c3 = None
    c2 = None
    for cl in classes:
        ord_r = elem_order(next(iter(cl)), id9)
        if ord_r == 9:
            c9_list.append(cl)
        elif ord_r == 7:
            c7_list.append(cl)
        elif ord_r == 3:
            c3 = cl
        elif ord_r == 2:
            c2 = cl

    require(len(c9_list) == 3 and all(len(c) == 56 for c in c9_list), "Three 9-classes of size 56")
    require(len(c7_list) == 3 and all(len(c) == 72 for c in c7_list), "Three 7-classes of size 72")
    require(c3 is not None and len(c3) == 56, "Class 3A of size 56")
    require(c2 is not None and len(c2) == 63, "Class 2A of size 63")

    def stab_size(subset):
        cnt = 0
        for g, ig in pg_invs:
            if frozenset(conj_perm_with_inv(g, ig, x) for x in subset) == subset:
                cnt += 1
        return cnt

    # Positive controls: 9A (size 56) and 7A (size 72)
    c9a = c9_list[0]
    c7a = c7_list[0]
    stab_9a = stab_size(c9a)
    stab_7a = stab_size(c7a)
    require(stab_9a == 504, "Stab_PGammaL(2,8)(9A) must be 504")
    require(stab_7a == 504, "Stab_PGammaL(2,8)(7A) must be 504")
    require(len(generate_subgroup_single(list(c9a), id9)) == 504, "<9A> must be PSL(2,8)")
    require(len(generate_subgroup_single(list(c7a), id9)) == 504, "<7A> must be PSL(2,8)")

    # Negative controls: 2A (size 63), 3A (size 56), and 9A u 9B u 9C (size 168)
    stab_2a = stab_size(c2)
    stab_3a = stab_size(c3)
    c9_all = c9_list[0] | c9_list[1] | c9_list[2]
    stab_9all = stab_size(c9_all)
    require(stab_2a == 1512, "Negative control 2A must have stab 1512")
    require(stab_3a == 1512, "Negative control 3A must have stab 1512")
    require(stab_9all == 1512, "Negative control 9A u 9B u 9C must have stab 1512")

    return (504, 1512, len(c9a), stab_9a, len(c7a), stab_7a, stab_2a, stab_3a, stab_9all)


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
            res[x] = (num * pow(den, exp_inv, p)) % p
    return tuple(res)


def verify_psl2p(p):
    squares = {pow(x, 2, p) for x in range(1, p)}
    pgl = set()
    psl = set()
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    det = (a * d - b * c) % p
                    if det != 0:
                        m = mobius_mod_p(a, b, c, d, p, p - 2)
                        pgl.add(m)
                        if det in squares:
                            psl.add(m)

    expected_psl = (p * (p * p - 1)) // 2
    expected_pgl = p * (p * p - 1)
    require(len(psl) == expected_psl, f"|PSL(2,{p})| mismatch")
    require(len(pgl) == expected_pgl, f"|PGL(2,{p})| mismatch")

    id_p = tuple(range(p + 1))
    # Unipotent representative u_1: x -> x + 1 mod p, inf -> inf
    u1 = tuple([(x + 1) % p for x in range(p)] + [p])
    require(u1 in psl, "u_1 must lie in PSL(2,p)")

    # Involution representative: x -> -1/x mod p (det = 1)
    inv_rep = mobius_mod_p(0, p - 1, 1, 0, p, p - 2)
    require(inv_rep in psl, "involution representative must lie in PSL(2,p)")

    psl_invs = [(g, inv(g)) for g in psl]
    c_pa = frozenset(conj_perm_with_inv(g, ig, u1) for g, ig in psl_invs)
    expected_pa = (p * p - 1) // 2
    require(len(c_pa) == expected_pa, f"|{p}A| must be (p^2-1)//2")

    # Find non-square s and form u_s in pB
    non_sq = None
    for s in range(2, p):
        if s not in squares:
            non_sq = s
            break
    require(non_sq is not None, "Non-square must exist mod p")
    us = tuple([(x + non_sq) % p for x in range(p)] + [p])
    c_pb = frozenset(conj_perm_with_inv(g, ig, us) for g, ig in psl_invs)
    require(len(c_pb) == expected_pa and c_pa.isdisjoint(c_pb), "pA and pB must be disjoint")

    c_2a = frozenset(conj_perm_with_inv(g, ig, inv_rep) for g, ig in psl_invs)

    pgl_invs = [(g, inv(g)) for g in pgl]

    def stab_pgl(subset):
        cnt = 0
        for g, ig in pgl_invs:
            if frozenset(conj_perm_with_inv(g, ig, x) for x in subset) == subset:
                cnt += 1
        return cnt

    stab_pa = stab_pgl(c_pa)
    require(stab_pa == expected_psl, f"Stab_PGL(2,{p})({p}A) must equal |PSL(2,{p})|")
    require(len(generate_subgroup_single(list(c_pa), id_p)) == expected_psl, f"<{p}A> must be PSL(2,{p})")

    # Negative controls: pA u pB and 2A both have stabilizer PGL(2,p)
    stab_pab = stab_pgl(c_pa | c_pb)
    stab_2a = stab_pgl(c_2a)
    require(stab_pab == expected_pgl, f"Negative control {p}A u {p}B must have stab |PGL(2,{p})|")
    require(stab_2a == expected_pgl, f"Negative control 2A in PSL(2,{p}) must have stab |PGL(2,{p})|")

    return (p, expected_psl, expected_pgl, len(c_pa), stab_pa, stab_pab, stab_2a)


def main():
    r28 = verify_psl28()
    primes = (5, 7, 11, 13)
    rps = [verify_psl2p(p) for p in primes]
    p_summary = " ".join(
        f"psl2_{p}=({ord_s},{ord_a},C={sz},stab={st},neg_pab={npab},neg_2a={n2a})"
        for (p, ord_s, ord_a, sz, st, npab, n2a) in rps
    )
    print(
        f"V13_PSL_FAMILY_PASS "
        f"psl28=({r28[0]},{r28[1]},9A={r28[2]}:stab={r28[3]},7A={r28[4]}:stab={r28[5]},neg=({r28[6]},{r28[7]},{r28[8]})) "
        f"{p_summary}"
    )


if __name__ == "__main__":
    main()
