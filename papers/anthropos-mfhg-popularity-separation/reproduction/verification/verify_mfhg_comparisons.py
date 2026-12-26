"""Exact rational verification of denominator-flip comparisons and n=3 signed/directed bounds."""
from fractions import Fraction
import sys


def util(w, block, agent, modified):
    if len(block) == 1:
        return Fraction(0)
    total = sum(w[agent][j] for j in block if j != agent)
    denom = len(block) - 1 if modified else len(block)
    return Fraction(total, denom)


def margin(w, p1, p2, modified):
    n = len(w)
    u1 = [Fraction(0)] * n
    u2 = [Fraction(0)] * n
    for b in p1:
        for i in b:
            u1[i] = util(w, b, i, modified)
    for b in p2:
        for i in b:
            u2[i] = util(w, b, i, modified)
    m = 0
    for i in range(n):
        if u1[i] > u2[i]:
            m += 1
        elif u1[i] < u2[i]:
            m -= 1
    return u1, u2, m


def all_partitions_3():
    return [
        ((0, 1, 2),),
        ((0, 1), (2,)),
        ((0, 2), (1,)),
        ((1, 2), (0,)),
        ((0,), (1,), (2,)),
    ]


def find_sp_winner_3(w, modified):
    parts = all_partitions_3()
    for p in parts:
        ok = True
        for q in parts:
            if p == q:
                continue
            _, _, m = margin(w, p, q, modified)
            if m <= 0:
                ok = False
                break
        if ok:
            return p
    return None


def main():
    checks = 0

    # 1. Three-vertex path: 02, 12
    w_path = [[0, 0, 1], [0, 0, 1], [1, 1, 0]]
    u1f, u2f, mf = margin(w_path, ((0, 1, 2),), ((0, 2), (1,)), False)
    u1m, u2m, mm = margin(w_path, ((0, 1, 2),), ((0, 2), (1,)), True)
    if (u1f, u2f, mf) != ([Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 2), Fraction(0), Fraction(1, 2)], 1):
        sys.exit(1)
    if (u1m, u2m, mm) != ([Fraction(1, 2), Fraction(1, 2), Fraction(1)], [Fraction(1), Fraction(0), Fraction(1)], 0):
        sys.exit(1)
    checks += 1

    # 2. Four-vertex paw: 03, 12, 13, 23
    w_paw = [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1], [1, 1, 1, 0]]
    m_part = ((0, 3), (1, 2))
    t_part = ((0,), (1, 2, 3))
    g_part = ((0, 1, 2, 3),)
    u_mf, u_tf, mf_mt = margin(w_paw, m_part, t_part, False)
    u_mm, u_tm, mm_mt = margin(w_paw, m_part, t_part, True)
    u_tf2, _, mf_tg = margin(w_paw, t_part, g_part, False)
    if (u_mf, u_tf, mf_mt) != (
        [Fraction(1, 2)] * 4,
        [Fraction(0), Fraction(2, 3), Fraction(2, 3), Fraction(2, 3)],
        -2,
    ):
        sys.exit(1)
    if (u_mm, u_tm, mm_mt) != ([Fraction(1)] * 4, [Fraction(0), Fraction(1), Fraction(1), Fraction(1)], 1):
        sys.exit(1)
    if mf_tg != 0 or u_tf2[0] != 0:
        sys.exit(1)
    checks += 1

    # 3. Directed out-star: 2->0, 2->1
    w_out = [[0, 0, 0], [0, 0, 0], [1, 1, 0]]
    u1f, u2f, mf = margin(w_out, ((0, 1, 2),), ((0, 2), (1,)), False)
    u1m, u2m, mm = margin(w_out, ((0, 1, 2),), ((0, 2), (1,)), True)
    if (u1f, u2f, mf) != ([Fraction(0), Fraction(0), Fraction(2, 3)], [Fraction(0), Fraction(0), Fraction(1, 2)], 1):
        sys.exit(1)
    if (u1m, u2m, mm) != ([Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(0), Fraction(1)], 0):
        sys.exit(1)
    if find_sp_winner_3(w_out, False) != ((0, 1, 2),) or find_sp_winner_3(w_out, True) is not None:
        sys.exit(1)
    checks += 1

    # 4. Directed triple: 1->2, 2->1, 2->0
    w_tri = [[0, 0, 0], [0, 0, 1], [1, 1, 0]]
    u1f, u2f, mf = margin(w_tri, ((0,), (1, 2)), ((0, 1, 2),), False)
    u1m, u2m, mm = margin(w_tri, ((0,), (1, 2)), ((0, 1, 2),), True)
    if (u1f, u2f, mf) != ([Fraction(0), Fraction(1, 2), Fraction(1, 2)], [Fraction(0), Fraction(1, 3), Fraction(2, 3)], 0):
        sys.exit(1)
    if (u1m, u2m, mm) != ([Fraction(0), Fraction(1), Fraction(1)], [Fraction(0), Fraction(1, 2), Fraction(1)], 1):
        sys.exit(1)
    if find_sp_winner_3(w_tri, False) is not None or find_sp_winner_3(w_tri, True) != ((1, 2), (0,)):
        sys.exit(1)
    checks += 1

    # 5. Symmetric signed n=3 witness (-3, 3, 4) -> MFHG-only
    w_sym3 = [[0, -3, 3], [-3, 0, 4], [3, 4, 0]]
    if find_sp_winner_3(w_sym3, False) is not None or find_sp_winner_3(w_sym3, True) != ((1, 2), (0,)):
        sys.exit(1)
    checks += 1

    # 6. Exhaustive n=2 check over {-1, 0, 1}^2: FHG and MFHG always agree
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            w2 = [[0, a], [b, 0]]
            _, _, mf2 = margin(w2, ((0, 1),), ((0,), (1,)), False)
            _, _, mm2 = margin(w2, ((0, 1),), ((0,), (1,)), True)
            if mf2 != mm2:
                sys.exit(1)
    checks += 1

    print(f"PASS: verify_mfhg_comparisons ({checks}/6 exact checks, 0 floats, 0 asserts)")


if __name__ == "__main__":
    main()
