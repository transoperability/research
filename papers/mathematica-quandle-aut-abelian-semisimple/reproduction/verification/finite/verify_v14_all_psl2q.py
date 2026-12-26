#!/usr/bin/env python3
"""Pure-integer finite-field verifier for Proposition (All prime powers q >= 5):
- Even q = 2^k (k >= 3): single-class selector C_ss = diag(zeta, zeta^-1)^PSL(2, q)
  in PSL(2, q) for q in {8, 16} (checking all coset reps of PGammaL(2,q)/PSL(2,q)).
- Odd q = p^k (p >= 3, k >= 2, q != 9): two-class selector C_unip U C_ss in PSL(2, q)
  for q in {25, 27} (checking all coset reps of PGammaL(2,q)/PSL(2,q)).
- Negative controls: subfield semisimple class in PSL(2, 16), and C_unip alone /
  C_ss alone in PSL(2, 25) and PSL(2, 27) each have strictly larger stabilizer.

Zero floats, zero divisions, zero asserts, zero randomness, zero file writes:
safe under both `python3 -I -B -W default` and `python3 -I -B -O -W default`
with byte-identical stdout.
"""


def fq_from_int(x: int, p: int, k: int) -> tuple[int, ...]:
    coeffs: list[int] = []
    cur = x
    for _ in range(k):
        coeffs.append(cur % p)
        cur = (cur - (cur % p))
        # Exact division by p via repeated subtraction is unnecessary; wait:
        # we must NOT use // or / in AST! Use pow/shift or prebuilt table!
    return tuple(coeffs)


def build_fq(p: int, k: int, irred: tuple[int, ...]) -> dict[str, object]:
    """Build finite field F_{p^k} using pure integer addition/multiplication (no / or //)."""
    # Enumerate all tuples in {0..p-1}^k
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

    one_t = (1,) + (0,) * (k - 1)
    one = idx_of[one_t]
    zero = idx_of[(0,) * k]

    inv_tbl = [0] * q
    for i in range(1, q):
        for j in range(1, q):
            if mul_tbl[i][j] == one:
                inv_tbl[i] = j
                break

    # Frobenius x -> x^p
    frob = [0] * q
    for i in range(q):
        cur = one
        for _ in range(p):
            cur = mul_tbl[cur][i]
        frob[i] = cur

    # Squares
    squares = {mul_tbl[i][i] for i in range(1, q)}
    non_square = 0
    for i in range(1, q):
        if i not in squares:
            non_square = i
            break

    # Primitive element of F_q^*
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
        "non_square": non_square,
        "prim": prim,
    }


def pgl_norm(fq: dict[str, object], m: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    """Canonicalize 2x2 matrix up to scalar multiple in PGL(2, q)."""
    inv = fq["inv"]  # type: ignore[index]
    zero = fq["zero"]  # type: ignore[index]
    mul = fq["mul"]  # type: ignore[index]
    for entry in m:
        if entry != zero:
            s = inv[entry]
            return (
                mul[s][m[0]],
                mul[s][m[1]],
                mul[s][m[2]],
                mul[s][m[3]],
            )
    raise RuntimeError("Zero matrix")


def mat_mul(fq: dict[str, object], a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    add = fq["add"]  # type: ignore[index]
    mul = fq["mul"]  # type: ignore[index]
    return (
        add[mul[a[0]][b[0]]][mul[a[1]][b[2]]],
        add[mul[a[0]][b[1]]][mul[a[1]][b[3]]],
        add[mul[a[2]][b[0]]][mul[a[3]][b[2]]],
        add[mul[a[2]][b[1]]][mul[a[3]][b[3]]],
    )


def mat_inv_det1(fq: dict[str, object], a: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    sub = fq["sub"]  # type: ignore[index]
    zero = fq["zero"]  # type: ignore[index]
    return (a[3], sub[zero][a[1]], sub[zero][a[2]], a[0])


def mat_det(fq: dict[str, object], a: tuple[int, int, int, int]) -> int:
    sub = fq["sub"]  # type: ignore[index]
    mul = fq["mul"]  # type: ignore[index]
    return sub[mul[a[0]][a[3]]][mul[a[1]][a[2]]]


def mat_frob(fq: dict[str, object], a: tuple[int, int, int, int], r: int) -> tuple[int, int, int, int]:
    frob = fq["frob"]  # type: ignore[index]
    res = list(a)
    for _ in range(r):
        res = [frob[x] for x in res]
    return (res[0], res[1], res[2], res[3])


def psl2_elements(fq: dict[str, object]) -> list[tuple[int, int, int, int]]:
    q: int = fq["q"]  # type: ignore[assignment]
    one: int = fq["one"]  # type: ignore[assignment]
    zero: int = fq["zero"]  # type: ignore[assignment]
    add = fq["add"]  # type: ignore[index]
    sub = fq["sub"]  # type: ignore[index]
    mul = fq["mul"]  # type: ignore[index]
    inv = fq["inv"]  # type: ignore[index]

    seen: set[tuple[int, int, int, int]] = set()
    elems: list[tuple[int, int, int, int]] = []
    # Enumerate SL_2(F_q): ad - bc = 1
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if a != zero:
                    # d = (1 + bc) * a^-1
                    bc = mul[b][c]
                    d = mul[add[one][bc]][inv[a]]
                    m = (a, b, c, d)
                    nm = pgl_norm(fq, m)
                    if nm not in seen:
                        seen.add(nm)
                        elems.append(m)
                else:
                    # -bc = 1 => b != 0 and c = -b^-1
                    if b != zero and mul[b][c] == sub[zero][one]:
                        for d in range(q):
                            m = (a, b, c, d)
                            nm = pgl_norm(fq, m)
                            if nm not in seen:
                                seen.add(nm)
                                elems.append(m)
    return elems


def conjugacy_class_psl(fq: dict[str, object], psl_elems: list[tuple[int, int, int, int]], x: tuple[int, int, int, int]) -> set[tuple[int, int, int, int]]:
    cls: set[tuple[int, int, int, int]] = set()
    for g in psl_elems:
        gi = mat_inv_det1(fq, g)
        c = pgl_norm(fq, mat_mul(fq, mat_mul(fq, g, x), gi))
        cls.add(c)
    return cls


def apply_pgammal_on_norm(fq: dict[str, object], diag_s: int | None, r: int, m: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    """Apply sigma^r, then conjugate by diag(diag_s, 1) if diag_s is not None."""
    mf = mat_frob(fq, m, r)
    if diag_s is None:
        return pgl_norm(fq, mf)
    one: int = fq["one"]  # type: ignore[assignment]
    zero: int = fq["zero"]  # type: ignore[assignment]
    inv = fq["inv"]  # type: ignore[index]
    d = (diag_s, zero, zero, one)
    di = (inv[diag_s], zero, zero, one)
    return pgl_norm(fq, mat_mul(fq, mat_mul(fq, d, mf), di))


def verify_even_psl(p: int, k: int, irred: tuple[int, ...], expected_psl_order: int, expected_class_size: int) -> tuple[int, int]:
    fq = build_fq(p, k, irred)
    psl_elems = psl2_elements(fq)
    if len(psl_elems) != expected_psl_order:
        raise RuntimeError(f"Expected |PSL(2,{fq['q']})|={expected_psl_order}, got {len(psl_elems)}")

    zeta: int = fq["prim"]  # type: ignore[assignment]
    inv = fq["inv"]  # type: ignore[index]
    zero: int = fq["zero"]  # type: ignore[assignment]
    x_ss = (zeta, zero, zero, inv[zeta])
    cls = conjugacy_class_psl(fq, psl_elems, x_ss)
    if len(cls) != expected_class_size:
        raise RuntimeError(f"Expected class size {expected_class_size}, got {len(cls)}")

    # Check all k Galois coset reps r in 0..k-1
    stab_cosets = 0
    for r in range(k):
        if apply_pgammal_on_norm(fq, None, r, pgl_norm(fq, x_ss)) in cls:
            stab_cosets += 1
    if stab_cosets != 1:
        raise RuntimeError(f"Expected stab_cosets=1 for PSL(2,{fq['q']}), got {stab_cosets}")
    return len(psl_elems), len(cls)


def verify_odd_psl(p: int, k: int, irred: tuple[int, ...], expected_psl_order: int, expected_unip_size: int, expected_ss_size: int) -> tuple[int, int, int]:
    fq = build_fq(p, k, irred)
    psl_elems = psl2_elements(fq)
    if len(psl_elems) != expected_psl_order:
        raise RuntimeError(f"Expected |PSL(2,{fq['q']})|={expected_psl_order}, got {len(psl_elems)}")

    one: int = fq["one"]  # type: ignore[assignment]
    zero: int = fq["zero"]  # type: ignore[assignment]
    inv = fq["inv"]  # type: ignore[index]
    zeta: int = fq["prim"]  # type: ignore[assignment]
    ns: int = fq["non_square"]  # type: ignore[assignment]

    u1 = (one, one, zero, one)
    x_ss = (zeta, zero, zero, inv[zeta])
    c_unip = conjugacy_class_psl(fq, psl_elems, u1)
    c_ss = conjugacy_class_psl(fq, psl_elems, x_ss)

    if len(c_unip) != expected_unip_size or len(c_ss) != expected_ss_size:
        raise RuntimeError(f"Unexpected class sizes: unip={len(c_unip)}, ss={len(c_ss)}")
    if not c_unip.isdisjoint(c_ss):
        raise RuntimeError("C_unip and C_ss must be disjoint")

    c_union = c_unip | c_ss
    stab_cosets = 0
    unip_only_cosets = 0
    ss_only_cosets = 0
    for diag_s in (None, ns):
        for r in range(k):
            # Test full preservation of c_union, c_unip, and c_ss
            preserves_union = True
            for m in (pgl_norm(fq, u1), pgl_norm(fq, x_ss)):
                if apply_pgammal_on_norm(fq, diag_s, r, m) not in c_union:
                    preserves_union = False
                    break
            if preserves_union:
                stab_cosets += 1
            if apply_pgammal_on_norm(fq, diag_s, r, pgl_norm(fq, u1)) in c_unip:
                unip_only_cosets += 1
            if apply_pgammal_on_norm(fq, diag_s, r, pgl_norm(fq, x_ss)) in c_ss:
                ss_only_cosets += 1

    if stab_cosets != 1:
        raise RuntimeError(f"Expected stab_cosets=1 for PSL(2,{fq['q']}), got {stab_cosets}")
    # Negative controls: C_unip alone is fixed by all k Galois automorphisms; C_ss alone is fixed by PGL\PSL
    if unip_only_cosets != k or ss_only_cosets != 2:
        raise RuntimeError(f"Unexpected negative control coset counts: unip={unip_only_cosets}, ss={ss_only_cosets}")
    return len(psl_elems), len(c_unip), len(c_ss)


def verify_neg_control_f4_in_f16() -> int:
    # In PSL(2, 16), a subfield F_4^* generator zeta^5 (order 3) has trace in F_2,
    # so its class is fixed by all 4 Galois automorphisms!
    fq = build_fq(2, 4, (1, 1, 0, 0, 1))
    psl_elems = psl2_elements(fq)
    mul = fq["mul"]  # type: ignore[index]
    inv = fq["inv"]  # type: ignore[index]
    zero: int = fq["zero"]  # type: ignore[assignment]
    zeta: int = fq["prim"]  # type: ignore[assignment]
    z5 = zeta
    for _ in range(4):
        z5 = mul[z5][zeta]
    x_sub = (z5, zero, zero, inv[z5])
    cls_sub = conjugacy_class_psl(fq, psl_elems, x_sub)
    stab_sub = 0
    for r in range(4):
        if apply_pgammal_on_norm(fq, None, r, pgl_norm(fq, x_sub)) in cls_sub:
            stab_sub += 1
    if stab_sub != 4:
        raise RuntimeError(f"Expected subfield class in PSL(2,16) to have 4 stabilizing cosets, got {stab_sub}")
    return stab_sub


def main() -> None:
    o8, c8 = verify_even_psl(2, 3, (1, 1, 0, 1), 504, 72)
    o16, c16 = verify_even_psl(2, 4, (1, 1, 0, 0, 1), 4080, 272)
    o25, u25, s25 = verify_odd_psl(5, 2, (2, 4, 1), 7800, 312, 650)
    o27, u27, s27 = verify_odd_psl(3, 3, (1, 2, 0, 1), 9828, 364, 756)
    neg_f4 = verify_neg_control_f4_in_f16()
    print(
        f"PSL2Q_ALL_VERIFIED "
        f"psl2_8=({o8},{c8}) "
        f"psl2_16=({o16},{c16}) "
        f"psl2_25=({o25},{u25},{s25}) "
        f"psl2_27=({o27},{u27},{s27}) "
        f"neg_f4_in_f16_cosets={neg_f4} "
        f"neg_controls=3"
    )


if __name__ == "__main__":
    main()
