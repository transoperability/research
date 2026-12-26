"""Exact F2 verification of Theorem 6' (m=2 Kunneth classification) and
the v1.0.0 full-space equality counterexample for k=2, m=2, j=2,3, r=1.

Pure Python stdlib only (no external packages, Python 3.9+ compatible).
"""
import itertools
from math import comb


def basis_masks(n, j):
    return [sum(1 << i for i in c) for c in itertools.combinations(range(n), j)]


def wedge_mul(m1, m2):
    if m1 & m2:
        return 0
    return m1 | m2


def rank_gf2(rows):
    rank = 0
    piv = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            if b in piv:
                x ^= piv[b]
            else:
                piv[b] = x
                rank += 1
                break
    return rank


def kernel_dim(ncols, image_rows):
    return ncols - rank_gf2(image_rows)


def a_s_bruteforce(r, s):
    n = 2 * r
    omega_terms = [(1 << (2 * a)) | (1 << (2 * a + 1)) for a in range(r)]
    dom = basis_masks(n, s)
    cod = basis_masks(n, s + 2)
    cod_index = {m: i for i, m in enumerate(cod)}
    rows = []
    for b in dom:
        row = 0
        for t in omega_terms:
            w = wedge_mul(b, t)
            if w:
                row |= 1 << cod_index[w]
        rows.append(row)
    return kernel_dim(len(dom), rows)


def a_s_recurrence(r, s):
    a = {}
    for t in range(-2, s + 1):
        if t < 0:
            a[t] = 0
        else:
            term = comb(2 * r, t - 2) if t - 2 >= 0 else 0
            a[t] = term - a[t - 2] + (2 ** r if t == r else 0)
    return a[s]


def excess_m2_formula(k, j, r, side):
    N = comb(2 * k - 1, k)
    a = [a_s_recurrence(r, s) for s in range(0, 2 * r + 1)]
    if side == "pi":
        dim_ann = sum(
            a[s] * comb(N - r, j - s)
            for s in range(0, 2 * r + 1)
            if 0 <= j - s <= N - r
        )
        dim_J = comb(N, j - r) if j >= r else 0
    else:
        E = 2 * N
        dim_ann = sum(
            a[s] * comb(E - 2 * r, j - s)
            for s in range(0, 2 * r + 1)
            if 0 <= j - s <= E - 2 * r
        )
        dim_J = comb(E - r, j - r) if j >= r else 0
    return dim_ann, dim_J, dim_ann - dim_J


def m2_bruteforce(k, j, S):
    r = len(S)
    V = list(range(2 * k))
    E = [frozenset(c) for c in itertools.combinations(V, k)]
    E0 = [e for e in E if 0 in e]
    En0 = [e for e in E if 0 not in e]
    N = len(En0)
    comp = {e: frozenset(set(V) - set(e)) for e in E}

    en0_index = {e: r + i for i, e in enumerate(En0)}
    G_pi = r + N
    mbar_pi_terms = [
        (1 << a) | (1 << en0_index[comp[e]])
        for a, Sa in enumerate(S)
        for e in Sa
    ]
    dom_pi = basis_masks(G_pi, j)
    cod_pi = basis_masks(G_pi, j + 2)
    cod_index = {m: i for i, m in enumerate(cod_pi)}
    rows = []
    for b in dom_pi:
        row = 0
        for t in mbar_pi_terms:
            w = wedge_mul(b, t)
            if w:
                row |= 1 << cod_index[w]
        rows.append(row)
    dim_ann_pi = kernel_dim(len(dom_pi), rows)
    dim_J_pi = comb(N, j - r) if j >= r else 0

    def comp_ind(e):
        c = set(V) - set(e)
        return tuple(1 if v in c else 0 for v in range(1, 2 * k))

    E0_sorted = sorted(E0, key=comp_ind, reverse=True)
    cols = len(E0_sorted)
    mat = []
    for a in range(r):
        row = 0
        for ci, e in enumerate(E0_sorted):
            if e in S[a]:
                row |= 1 << ci
        mat.append(row)
    pivots = []
    rr = 0
    for ci in range(cols):
        piv = None
        for i in range(rr, r):
            if (mat[i] >> ci) & 1:
                piv = i
                break
        if piv is None:
            continue
        mat[rr], mat[piv] = mat[piv], mat[rr]
        for i in range(r):
            if i != rr and ((mat[i] >> ci) & 1):
                mat[i] ^= mat[rr]
        pivots.append(ci)
        rr += 1
        if rr == r:
            break
    Hstar = [E0_sorted[ci] for ci in pivots]

    e_index = {e: i for i, e in enumerate(E)}
    G_st = len(E)
    mbar_st_terms = [(1 << e_index[e]) | (1 << e_index[comp[e]]) for e in Hstar]
    dom_st = basis_masks(G_st, j)
    cod_st = basis_masks(G_st, j + 2)
    cod_index_st = {m: i for i, m in enumerate(cod_st)}
    rows_st = []
    for b in dom_st:
        row = 0
        for t in mbar_st_terms:
            w = wedge_mul(b, t)
            if w:
                row |= 1 << cod_index_st[w]
        rows_st.append(row)
    dim_ann_st = kernel_dim(len(dom_st), rows_st)
    dim_J_st = comb(len(E) - r, j - r) if j >= r else 0
    return (
        dim_ann_pi, dim_J_pi, dim_ann_pi - dim_J_pi,
        dim_ann_st, dim_J_st, dim_ann_st - dim_J_st,
    )


def main():
    ok = True
    # 1. a_s recurrence vs brute force for r=1,2,3
    for r in (1, 2, 3):
        for s in range(0, 2 * r + 1):
            bf = a_s_bruteforce(r, s)
            rc = a_s_recurrence(r, s)
            if bf != rc:
                ok = False
                print(f"FAIL a_s r={r} s={s}: bf={bf} rc={rc}")
    # 2. Counterexample k=2, m=2, j=2,3, r=1, pi=1
    E0_k2 = [frozenset(c) for c in itertools.combinations(range(4), 2) if 0 in c]
    ce2 = m2_bruteforce(2, 2, [set(E0_k2)])
    ce3 = m2_bruteforce(2, 3, [set(E0_k2)])
    if ce2[2] != 2 or ce2[5] != 4:
        ok = False
    if ce3[2] != 1 or ce3[5] != 6:
        ok = False
    # 3. Formula match on 7 test cases
    S_split = [{frozenset({0, 1})}, {frozenset({0, 2}), frozenset({0, 3})}]
    cases = [
        (2, 1, [set(E0_k2)]),
        (2, 2, [set(E0_k2)]),
        (2, 3, [set(E0_k2)]),
        (2, 1, S_split),
        (2, 2, S_split),
        (2, 3, S_split),
    ]
    for k, j, S in cases:
        res = m2_bruteforce(k, j, S)
        f_pi = excess_m2_formula(k, j, len(S), "pi")
        f_st = excess_m2_formula(k, j, len(S), "st")
        if res[:3] != f_pi or res[3:] != f_st:
            ok = False
            print(f"FAIL case k={k} j={j} r={len(S)}: {res} vs {f_pi}/{f_st}")
    # 4. Vandermonde identity & inequality across valid grid
    violations = 0
    for k in (2, 3, 4):
        N = comb(2 * k - 1, k)
        E0_size = comb(2 * k - 1, k - 1)
        for j in range(1, 7):
            for r in range(1, min(5, E0_size + 1)):
                ep = excess_m2_formula(k, j, r, "pi")[2]
                eh = excess_m2_formula(k, j, r, "st")[2]
                vand = sum(
                    comb(N - r, t) * excess_m2_formula(k, j - t, r, "pi")[2]
                    for t in range(1, min(j, N - r) + 1)
                )
                if eh - ep != vand or ep > eh:
                    violations += 1
                    ok = False
    print(
        f"THM6_PRIME_STATUS={'PASS' if ok else 'FAIL'} "
        f"ce_j2=({ce2[2]},{ce2[5]}) ce_j3=({ce3[2]},{ce3[5]}) "
        f"cases={len(cases)} grid_violations={violations}"
    )


if __name__ == "__main__":
    main()
