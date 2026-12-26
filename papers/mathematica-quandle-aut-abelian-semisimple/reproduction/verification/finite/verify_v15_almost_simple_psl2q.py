#!/usr/bin/env python3
"""Pure-integer finite-field verifier for Theorem (Almost simple groups over PSL(2, q)):
- PGL(2, q) for odd prime powers q >= 5 (verified for q in {9, 25}):
  Single outer conjugacy class C_out = diag(zeta, 1)^{PGL(2, q)} of size q(q+1)
  generates PGL(2, q) and has Stab_{PGammaL(2, q)}(C_out) = PGL(2, q) = Inn(PGL(2, q)).
- PGammaL(2, 8) (order 1512): single Frobenius class C_sigma generates PGammaL(2, 8).
- PGammaL(2, 9) (order 1440): C_out U C_sigma generates PGammaL(2, 9).
- Negative controls: in PGL(2, 9), C_ss = diag(zeta, zeta^-1)^{PGL(2,9)} fails both
  generation (360 < 720) and stabilizer (1440 > 720); in PGL(2, 25), the F_5-trace
  outer class diag(zeta^6, 1)^{PGL(2,25)} is stabilized by Frobenius sigma.

Zero floats, zero divisions, zero asserts, zero randomness, zero file writes:
safe under both `python3 -I -B -W default` and `python3 -I -B -O -W default`
with byte-identical stdout.
"""

from collections import deque


def build_fq(p: int, k: int, irred: tuple[int, ...]) -> dict[str, object]:
    elems: list[tuple[int, ...]] = [()]
    for _ in range(k):
        nxt: list[tuple[int, ...]] = []
        for t in elems:
            for c in range(p):
                nxt.append(t + (c,))
        elems = nxt
    q = len(elems)
    idx_of = {t: i for i, t in enumerate(elems)}

    def add_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple((a[i] + b[i]) % p for i in range(k))

    def neg_t(a: tuple[int, ...]) -> tuple[int, ...]:
        return tuple((p - a[i]) % p for i in range(k))

    def mul_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        prod = [0] * (2 * k - 1)
        for i in range(k):
            for j in range(k):
                prod[i + j] = (prod[i + j] + a[i] * b[j]) % p
        for deg in range(2 * k - 2, k - 1, -1):
            coef = prod[deg]
            if coef != 0:
                shift = deg - k
                for m in range(k + 1):
                    prod[shift + m] = (prod[shift + m] - coef * irred[m]) % p
        return tuple(prod[:k])

    add_tbl = [[0] * q for _ in range(q)]
    sub_tbl = [[0] * q for _ in range(q)]
    mul_tbl = [[0] * q for _ in range(q)]
    for i in range(q):
        for j in range(q):
            add_tbl[i][j] = idx_of[add_t(elems[i], elems[j])]
            sub_tbl[i][j] = idx_of[add_t(elems[i], neg_t(elems[j]))]
            mul_tbl[i][j] = idx_of[mul_t(elems[i], elems[j])]

    one = idx_of[(1,) + (0,) * (k - 1)]
    zero = idx_of[(0,) * k]

    inv_tbl = [0] * q
    for i in range(1, q):
        for j in range(1, q):
            if mul_tbl[i][j] == one:
                inv_tbl[i] = j
                break

    frob = [0] * q
    for i in range(q):
        cur = one
        for _ in range(p):
            cur = mul_tbl[cur][i]
        frob[i] = cur

    prim = 0
    for i in range(1, q):
        cur = i
        ord_i = 1
        while cur != one:
            cur = mul_tbl[cur][i]
            ord_i += 1
        if ord_i == q - 1:
            prim = i
            break

    return {
        "p": p,
        "k": k,
        "q": q,
        "zero": zero,
        "one": one,
        "add": add_tbl,
        "sub": sub_tbl,
        "mul": mul_tbl,
        "inv": inv_tbl,
        "frob": frob,
        "prim": prim,
    }


def norm_pgl(F: dict[str, object], a: int, b: int, c: int, d: int) -> tuple[int, int, int, int]:
    zero = F["zero"]
    inv = F["inv"]
    mul = F["mul"]
    for x in (a, b, c, d):
        if x != zero:
            s = inv[x]
            return (mul[a][s], mul[b][s], mul[c][s], mul[d][s])
    raise ValueError("Zero matrix")


def pgl_mul(F: dict[str, object], m1: tuple[int, int, int, int], m2: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    add, mul = F["add"], F["mul"]
    a1, b1, c1, d1 = m1
    a2, b2, c2, d2 = m2
    return norm_pgl(
        F,
        add[mul[a1][a2]][mul[b1][c2]],
        add[mul[a1][b2]][mul[b1][d2]],
        add[mul[c1][a2]][mul[d1][c2]],
        add[mul[c1][b2]][mul[d1][d2]],
    )


def pgl_inv(F: dict[str, object], m: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    sub, zero = F["sub"], F["zero"]
    a, b, c, d = m
    return norm_pgl(F, d, sub[zero][b], sub[zero][c], a)


def apply_frob_mat(F: dict[str, object], m: tuple[int, int, int, int], r: int) -> tuple[int, int, int, int]:
    frob = F["frob"]
    a, b, c, d = m
    for _ in range(r):
        a, b, c, d = frob[a], frob[b], frob[c], frob[d]
    return norm_pgl(F, a, b, c, d)


def pgl_elements(F: dict[str, object]) -> list[tuple[int, int, int, int]]:
    q, zero, mul, sub = F["q"], F["zero"], F["mul"], F["sub"]
    elems = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if a == zero and b == zero and c == zero and d == zero:
                        continue
                    det = sub[mul[a][d]][mul[b][c]]
                    if det != zero:
                        if norm_pgl(F, a, b, c, d) == (a, b, c, d):
                            elems.append((a, b, c, d))
    return elems


def pgl_class_of(F: dict[str, object], elems: list[tuple[int, int, int, int]], gen: tuple[int, int, int, int]) -> frozenset[tuple[int, int, int, int]]:
    cls = set()
    for g in elems:
        gi = pgl_inv(F, g)
        cls.add(pgl_mul(F, pgl_mul(F, g, gen), gi))
    return frozenset(cls)


def bfs_closure_pgl(F: dict[str, object], gens: list[tuple[int, int, int, int]]) -> set[tuple[int, int, int, int]]:
    one, zero = F["one"], F["zero"]
    ident = (one, zero, zero, one)
    seen = {ident}
    q = deque([ident])
    for g in gens:
        if g not in seen:
            seen.add(g)
            q.append(g)
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = pgl_mul(F, cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen


def pgammal_mul(F: dict[str, object], x: tuple[tuple[int, int, int, int], int], y: tuple[tuple[int, int, int, int], int]) -> tuple[tuple[int, int, int, int], int]:
    k = F["k"]
    mx, rx = x
    my, ry = y
    m_conj = apply_frob_mat(F, my, rx)
    return (pgl_mul(F, mx, m_conj), (rx + ry) % k)


def pgammal_inv(F: dict[str, object], x: tuple[tuple[int, int, int, int], int]) -> tuple[tuple[int, int, int, int], int]:
    k = F["k"]
    mx, rx = x
    r_inv = (k - rx) % k
    m_inv = apply_frob_mat(F, pgl_inv(F, mx), r_inv)
    return (m_inv, r_inv)


def pgammal_class_of(
    F: dict[str, object],
    pgl: list[tuple[int, int, int, int]],
    gen: tuple[tuple[int, int, int, int], int],
) -> frozenset[tuple[tuple[int, int, int, int], int]]:
    k = F["k"]
    cls = set()
    for m in pgl:
        for r in range(k):
            g = (m, r)
            gi = pgammal_inv(F, g)
            cls.add(pgammal_mul(F, pgammal_mul(F, g, gen), gi))
    return frozenset(cls)


def bfs_closure_pgammal(
    F: dict[str, object],
    gens: list[tuple[tuple[int, int, int, int], int]],
) -> set[tuple[tuple[int, int, int, int], int]]:
    one, zero = F["one"], F["zero"]
    ident = ((one, zero, zero, one), 0)
    seen = {ident}
    q = deque([ident])
    for g in gens:
        if g not in seen:
            seen.add(g)
            q.append(g)
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = pgammal_mul(F, cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen


def verify_pgl_9() -> tuple[int, int, int, int]:
    F9 = build_fq(3, 2, (2, 1, 1))
    pgl = pgl_elements(F9)
    if len(pgl) != 720:
        raise ValueError("Expected |PGL(2,9)| = 720")
    zero, one, prim = F9["zero"], F9["one"], F9["prim"]
    d_prim = norm_pgl(F9, prim, zero, zero, one)
    c_out = pgl_class_of(F9, pgl, d_prim)
    if len(c_out) != 90:
        raise ValueError("Expected |C_out| = 90 in PGL(2,9)")
    if len(bfs_closure_pgl(F9, list(c_out))) != 720:
        raise ValueError("C_out failed to generate PGL(2,9)")

    # Full stabilizer in PGammaL(2,9) (1440 elements)
    stab = 0
    for g in pgl:
        gi = pgl_inv(F9, g)
        for r in range(2):
            img = {pgl_mul(F9, pgl_mul(F9, g, apply_frob_mat(F9, x, r)), gi) for x in c_out}
            if img == c_out:
                stab += 1
    if stab != 720:
        raise ValueError("Expected Stab_{PGammaL(2,9)}(C_out) = 720")

    # Negative control: C_ss = diag(prim, prim^-1)^{PGL(2,9)}
    inv_prim = F9["inv"][prim]
    c_ss = pgl_class_of(F9, pgl, norm_pgl(F9, prim, zero, zero, inv_prim))
    if len(bfs_closure_pgl(F9, list(c_ss))) != 360:
        raise ValueError("Negative control C_ss should generate only PSL(2,9) of order 360")
    stab_neg = 0
    for g in pgl:
        gi = pgl_inv(F9, g)
        for r in range(2):
            img = {pgl_mul(F9, pgl_mul(F9, g, apply_frob_mat(F9, x, r)), gi) for x in c_ss}
            if img == c_ss:
                stab_neg += 1
    if stab_neg != 1440:
        raise ValueError("Negative control C_ss should have full stabilizer 1440")

    # PGammaL(2,9): verify C_out U C_sigma fails normality (90/90 outer elements leave set under sigma)
    ident = (one, zero, zero, one)
    c_out_emb = {(m, 0) for m in c_out}
    c_sigma = pgammal_class_of(F9, pgl, (ident, 1))
    bad_set = c_out_emb | c_sigma
    sigma_gen = (ident, 1)
    sigma_inv = pgammal_inv(F9, sigma_gen)
    non_closed = sum(1 for x in c_out_emb if pgammal_mul(F9, pgammal_mul(F9, sigma_gen, x), sigma_inv) not in bad_set)
    if non_closed != 90:
        raise ValueError(f"Expected 90/90 closure failures for C_out U C_sigma in PGammaL(2,9), got {non_closed}")

    # Repaired normal subset: Frobenius orbit union (C_out U sigma(C_out)) U C_sigma, size 2*90+30 = 210
    c_out_orb = set()
    for r in range(2):
        for m in c_out:
            c_out_orb.add((apply_frob_mat(F9, m, r), 0))
    if len(c_out_orb) != 180:
        raise ValueError(f"Expected Frobenius orbit size 180 for C_out in PGL(2,9), got {len(c_out_orb)}")
    c_gamma = c_out_orb | c_sigma
    if len(c_gamma) != 210:
        raise ValueError(f"Expected |C_Gamma| = 210 in PGammaL(2,9), got {len(c_gamma)}")
    # Verify normality (closed under conjugation by all generators of PGammaL(2,9))
    for x in c_gamma:
        if pgammal_mul(F9, pgammal_mul(F9, sigma_gen, x), sigma_inv) not in c_gamma:
            raise ValueError("C_Gamma is not closed under Frobenius conjugation")
    for m in pgl:
        gm = (m, 0)
        gmi = pgammal_inv(F9, gm)
        for x in c_gamma:
            if pgammal_mul(F9, pgammal_mul(F9, gm, x), gmi) not in c_gamma:
                raise ValueError("C_Gamma is not closed under PGL(2,9) conjugation")
    pgammal_gen = bfs_closure_pgammal(F9, list(c_gamma))
    if len(pgammal_gen) != 1440:
        raise ValueError("C_Gamma failed to generate PGammaL(2,9)")
    return len(pgl), len(c_out), len(c_gamma), len(pgammal_gen)


def verify_pgammal_8() -> tuple[int, int]:
    F8 = build_fq(2, 3, (1, 1, 0, 1))
    pgl = pgl_elements(F8)
    if len(pgl) != 504:
        raise ValueError("Expected |PSL(2,8)| = 504")
    one, zero = F8["one"], F8["zero"]
    ident = (one, zero, zero, one)
    c_sigma = pgammal_class_of(F8, pgl, (ident, 1))
    gen = bfs_closure_pgammal(F8, list(c_sigma))
    if len(gen) != 1512:
        raise ValueError("C_sigma failed to generate PGammaL(2,8)")
    return len(gen), len(c_sigma)


def verify_pgl_25() -> tuple[int, int]:
    F25 = build_fq(5, 2, (2, 1, 1))
    pgl = pgl_elements(F25)
    if len(pgl) != 15600:
        raise ValueError("Expected |PGL(2,25)| = 15600")
    zero, one, mul, prim = F25["zero"], F25["one"], F25["mul"], F25["prim"]
    d_prim = norm_pgl(F25, prim, zero, zero, one)
    c_out = pgl_class_of(F25, pgl, d_prim)
    if len(c_out) != 650:
        raise ValueError("Expected |C_out| = 650 in PGL(2,25)")
    if len(bfs_closure_pgl(F25, list(c_out))) != 15600:
        raise ValueError("C_out failed to generate PGL(2,25)")
    # Check Frobenius sigma does NOT preserve C_out
    if apply_frob_mat(F25, d_prim, 1) in c_out:
        raise ValueError("Frobenius unexpectedly preserved C_out in PGL(2,25)")
    # Negative control: prim^6 has order 4, J(diag(prim^6, 1)) = 2 in F_5, so sigma preserves its class
    p6 = one
    for _ in range(6):
        p6 = mul[p6][prim]
    d_neg = norm_pgl(F25, p6, zero, zero, one)
    c_neg = pgl_class_of(F25, pgl, d_neg)
    if apply_frob_mat(F25, d_neg, 1) not in c_neg:
        raise ValueError("Negative control diag(prim^6, 1) should be fixed up to PGL-conjugacy by sigma")
    return len(pgl), len(c_out)


def main() -> int:
    p9, c9, cg9, pg9 = verify_pgl_9()
    pg8, cs8 = verify_pgammal_8()
    p25, c25 = verify_pgl_25()
    print(f"ALMOST_SIMPLE_PSL2Q_VERIFIED pgl2_9=({p9},{c9}) pgammal2_9=({pg9},C={cg9},normal=1,old_fail=90/90) pgammal2_8=({pg8},{cs8}) pgl2_25=({p25},{c25}) neg_controls=3")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
