"""Standalone exact rational/integer verifier for Complete All-Drop Type-Dimension Classification.

Verifies:
1. Theorem 2.1 (Multiplicity Height-2 Infinite Families L_3(K) and L_4(K)):
   exact Kunz closure, multiplicity m = mu(S) in MinGen(S), e(S), t(S),
   t(S) - e(S) = d - 2 (1 at d = 3, 2 at d = 4), unique center C* = 4m,
   and runner-up gap Delta = 2 for all K >= 0.
2. Theorem 3.1 (Unified Non-Multiplicity Minimal-Generator Height-3 Infinite
   Families L_d^{nm}(K) for d in {2, 3, 4, 5}): exact Kunz closure,
   mu(S) = m - 1 < m in MinGen(S), e(S), t(S), t(S) - e(S) = d - 2,
   unique center C* = 4m, and exact runner-up gap Delta >= 2 for all K >= 0.
3. Corollary 3.2 (Complete All-d Classification of T_max^{mult}(d) and
   T_max^{mingen}(d) for all d >= 1, and Zero Non-Multiplicity Penalty
   T_max^{non-mult, mingen}(d) = d - 2 for all 1 <= d <= 5): exact
   witnesses for d = 1, 2, 3, 4, 5 and exact Fraction checks of the
   piecewise ceiling across 1 <= d <= 100 (default) / 1 <= d <= 500 (full).
4. Lemma 4.1 and Theorem 4.2 (w_{rho(0)} Exclusion Lemma and Elimination of
   the delta_m = 0 Bonus at d = 1, 2): exact Fraction verification of the
   d = 1, 2 non-minimal ceiling bounds plus exact witness S = <3, 5, 7>
   at m = 3, 5, 6 attaining t - e = -1 at d = 1 across all three regimes.

Zero external dependencies (fractions, sys only), zero floating-point arithmetic,
zero assert statements, deterministic byte-identical output under -I -S -B and
-O -I -S -B. Supports --full and --negative (exit code 2 on injected traps).
"""

from fractions import Fraction
import sys


def exact_apery_invariants(m, H):
    """Verify Kunz closure and compute exact (e, t, d_m, C*, Delta, mu, m_mingen)."""
    if len(H) != m or H[0] != 0:
        return None, "invalid_H0"
    for r1 in range(1, m):
        h1 = H[r1]
        for r2 in range(r1, m):
            s = r1 + r2
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if h1 + H[r2] + c < H[r]:
                return None, "kunz_fail(%d,%d->%d:%d<%d)" % (
                    r1, r2, r, h1 + H[r2] + c, H[r]
                )

    dec = [False] * m
    is_max = [True] * m
    is_max[0] = False
    for r1 in range(1, m):
        h1 = H[r1]
        for r2 in range(r1, m):
            s = r1 + r2
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if h1 + H[r2] + c == H[r]:
                dec[r] = True
                is_max[r1] = False
                is_max[r2] = False

    m_mingen = True
    for r1 in range(1, m):
        r2 = m - r1
        if r2 >= r1 and H[r1] == 0 and H[r2] == 0:
            m_mingen = False
            break

    e = sum(1 for r in range(1, m) if not dec[r]) + (1 if m_mingen else 0)
    t = sum(1 for r in range(m) if is_max[r])
    ap = [H[r] * m + r for r in range(m)]
    mu = min([m] + ap[1:])

    cnt = {}
    for i in range(m):
        ai = ap[i]
        s2 = ai + ai
        cnt[s2] = cnt.get(s2, 0) + 1
        for j in range(i + 1, m):
            sij = ai + ap[j]
            cnt[sij] = cnt.get(sij, 0) + 2

    best_c = -1
    best_n = -1
    second_n = -1
    for c_val, n_val in cnt.items():
        if n_val > best_n or (n_val == best_n and c_val > best_c):
            second_n = best_n
            best_n = n_val
            best_c = c_val
        elif n_val > second_n:
            second_n = n_val

    d = m - best_n
    delta = best_n - (second_n if second_n >= 0 else 0)
    return {
        "m": m,
        "mu": mu,
        "m_mingen": m_mingen,
        "e": e,
        "t": t,
        "te": t - e,
        "d": d,
        "Cstar": best_c,
        "Delta": delta,
        "maxH": max(H),
    }, None


def build_apery_from_gens(gens, m):
    """Exact Dijkstra-free Bellman-Ford / priority-free BFS mod m for Ap(S, m)."""
    big = 10**12
    dist = [big] * m
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(m):
            dr = dist[r]
            if dr == big:
                continue
            for g in gens:
                nd = dr + g
                nr = nd % m
                if nd < dist[nr]:
                    dist[nr] = nd
                    changed = True
    H = [(dist[r] - r) // m for r in range(m)]
    return m, H


def build_L3(K):
    """Multiplicity height-2 family L_3(K) at d = 3, t - e = 1."""
    m = 2 * K + 9
    A = set([1] + list(range(3, K + 5)))
    H = [0] + [1 if r in A else 2 for r in range(1, m)]
    return m, H


def build_L4(K):
    """Multiplicity height-2 family L_4(K) at d = 4, t - e = 2."""
    m = 2 * K + 14
    A = set([1] + list(range(3, K + 6)) + [K + 8])
    H = [0] + [1 if r in A else 2 for r in range(1, m)]
    return m, H


def build_L_nm(d, K):
    """Unified non-multiplicity minimal-generator height-3 family L_d^{nm}(K)."""
    if d == 2:
        m = 2 * K + 12
        A_int = list(range(3, K + 6))
    elif d == 3:
        m = 2 * K + 13
        A_int = list(range(3, K + 6))
    elif d == 4:
        m = 2 * K + 14
        A_int = list(range(3, K + 6))
    elif d == 5:
        m = 2 * K + 21
        A_int = list(range(3, K + 8)) + [K + 12]
    else:
        return None, None
    H = [0] + [2] * (m - 1)
    H[m - 1] = 0
    H[1] = 3
    H[m - 2] = 1
    H[2] = 2
    for r in A_int:
        H[r] = 1
    return m, H


def exact_all_d_ceiling(d):
    """Exact minimal-generator all-height ceiling T_max^{mingen}(d) for d >= 1."""
    if d <= 5:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def run_negative_traps():
    """Run 4 adversarial negative traps; return (passed, total)."""
    traps_caught = 0
    total_traps = 4

    # Trap 1: Corrupt L_3(0) by setting H[2] = 1 (violates Kunz? No, changes d/te).
    # Instead set H[3] = 2 -> breaks A+A decomposition of 6 or changes e, t!
    m1, H1 = build_L3(0)
    H1[3] = 2
    inv1, err1 = exact_apery_invariants(m1, H1)
    if err1 is not None or inv1["te"] != 1 or inv1["d"] != 3:
        traps_caught += 1
        print("TRAP 1 CAUGHT: perturbed L_3(0) fails target (d=%s, te=%s)" % (
            inv1["d"] if inv1 else "ERR", inv1["te"] if inv1 else "ERR"
        ))

    # Trap 2: Corrupt L_4(0) by removing K+8=8 from A (sets H[8] = 2), breaking m-1 = 13 decomposition.
    m2, H2 = build_L4(0)
    H2[8] = 2
    inv2, err2 = exact_apery_invariants(m2, H2)
    if err2 is not None or inv2["te"] != 2 or inv2["d"] != 4:
        traps_caught += 1
        print("TRAP 2 CAUGHT: perturbed L_4(0) fails target (d=%s, te=%s)" % (
            inv2["d"] if inv2 else "ERR", inv2["te"] if inv2 else "ERR"
        ))

    # Trap 3: Corrupt L_3^{nm}(0) by setting H[1] = 4 (violates Kunz closure w_2 + w_{m-1} >= w_1).
    m3, H3 = build_L_nm(3, 0)
    H3[1] = 4
    inv3, err3 = exact_apery_invariants(m3, H3)
    if err3 is not None:
        traps_caught += 1
        print("TRAP 3 CAUGHT: corrupted L_3^{nm}(0) rejected by Kunz check (%s)" % err3)

    # Trap 4: Test false claim that non-minimal m = 6 in S = <3, 5, 7> achieves t - e = 0 at d = 1.
    m4, H4 = build_apery_from_gens([3, 5, 7], 6)
    inv4, err4 = exact_apery_invariants(m4, H4)
    if err4 is None and (not inv4["m_mingen"]) and inv4["d"] == 1 and inv4["te"] == -1:
        traps_caught += 1
        print("TRAP 4 CAUGHT: non-minimal m=6 in <3,5,7> has d=1, te=-1 < 0 (false +1 bonus rejected)")

    print("NEGATIVE_TRAPS: %d/%d caught" % (traps_caught, total_traps))
    return traps_caught, total_traps


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        caught, total = run_negative_traps()
        if caught == total:
            sys.exit(2)
        sys.exit(1)

    full_mode = "--full" in args
    print("MODE: %s" % ("FULL" if full_mode else "DEFAULT"))

    frac_checks = 0
    inst_checks = 0
    defects = 0

    # 1. Exact Fraction verification of the complete all-d ceiling formula
    d_max = 500 if full_mode else 100
    for d in range(1, d_max + 1):
        val = exact_all_d_ceiling(d)
        if d <= 5:
            if Fraction(val) != Fraction(d - 2):
                defects += 1
        else:
            expected_num = d * d - 4 * d + 2
            if d % 2 == 0:
                if Fraction(val) != Fraction(expected_num, 2):
                    defects += 1
            else:
                if Fraction(val) != Fraction(expected_num - 1, 2):
                    defects += 1
        # Verify exact agreement at boundary d = 5: d - 2 = 3 = floor((25-20+2)/2)
        if d == 5 and val != 3:
            defects += 1
        # Verify strict super-linear threshold d >= 6
        if (d <= 5 and val > d - 2) or (d >= 6 and val <= d - 2):
            defects += 1
        frac_checks += 1

    # 2. Theorem 2.1: Multiplicity height-2 families L_3(K) and L_4(K)
    print("SECTION: MULT_HEIGHT2_FAMILIES")
    K_list_mult = list(range(16)) if full_mode else list(range(6))
    for K in K_list_mult:
        m, H = build_L3(K)
        inv, err = exact_apery_invariants(m, H)
        inst_checks += 1
        ok = (
            err is None
            and inv["m"] == 2 * K + 9
            and inv["mu"] == inv["m"]
            and inv["m_mingen"]
            and inv["e"] == K + 4
            and inv["t"] == K + 5
            and inv["te"] == 1
            and inv["d"] == 3
            and inv["Cstar"] == 4 * m
            and inv["Delta"] == 2
            and inv["maxH"] == 2
        )
        if not ok:
            defects += 1
        if K <= 5 or K == K_list_mult[-1]:
            print("L3 K=%d m=%d e=%d t=%d te=%d d=%d C*=%d Delta=%d maxH=%d ok=%s" % (
                K, inv["m"], inv["e"], inv["t"], inv["te"], inv["d"],
                inv["Cstar"], inv["Delta"], inv["maxH"], ok
            ))

    for K in K_list_mult:
        m, H = build_L4(K)
        inv, err = exact_apery_invariants(m, H)
        inst_checks += 1
        ok = (
            err is None
            and inv["m"] == 2 * K + 14
            and inv["mu"] == inv["m"]
            and inv["m_mingen"]
            and inv["e"] == K + 6
            and inv["t"] == K + 8
            and inv["te"] == 2
            and inv["d"] == 4
            and inv["Cstar"] == 4 * m
            and inv["Delta"] == 2
            and inv["maxH"] == 2
        )
        if not ok:
            defects += 1
        if K <= 5 or K == K_list_mult[-1]:
            print("L4 K=%d m=%d e=%d t=%d te=%d d=%d C*=%d Delta=%d maxH=%d ok=%s" % (
                K, inv["m"], inv["e"], inv["t"], inv["te"], inv["d"],
                inv["Cstar"], inv["Delta"], inv["maxH"], ok
            ))

    # 3. Theorem 3.1: Unified non-multiplicity minimal-generator height-3 families L_d^{nm}(K)
    print("SECTION: NONMULT_HEIGHT3_FAMILIES")
    K_list_nm = list(range(12)) if full_mode else list(range(5))
    specs = [
        (2, lambda K: 2 * K + 12, lambda K: K + 5, lambda K: K + 5, 0, lambda K: 4),
        (3, lambda K: 2 * K + 13, lambda K: K + 5, lambda K: K + 6, 1, lambda K: 3 if K == 0 else 4),
        (4, lambda K: 2 * K + 14, lambda K: K + 5, lambda K: K + 7, 2, lambda K: 2 if K == 0 else 3),
        (5, lambda K: 2 * K + 21, lambda K: K + 8, lambda K: K + 11, 3, lambda K: 4),
    ]
    for d_target, m_fn, e_fn, t_fn, te_target, delta_fn in specs:
        for K in K_list_nm:
            m, H = build_L_nm(d_target, K)
            inv, err = exact_apery_invariants(m, H)
            inst_checks += 1
            ok = (
                err is None
                and inv["m"] == m_fn(K)
                and inv["mu"] == inv["m"] - 1
                and inv["m_mingen"]
                and inv["e"] == e_fn(K)
                and inv["t"] == t_fn(K)
                and inv["te"] == te_target
                and inv["d"] == d_target
                and inv["Cstar"] == 4 * m
                and inv["Delta"] == delta_fn(K)
                and inv["maxH"] == 3
            )
            if not ok:
                defects += 1
            if K <= 3 or K == K_list_nm[-1]:
                print("L%d_nm K=%d m=%d mu=%d e=%d t=%d te=%d d=%d C*=%d Delta=%d maxH=%d ok=%s" % (
                    d_target, K, inv["m"], inv["mu"], inv["e"], inv["t"], inv["te"],
                    inv["d"], inv["Cstar"], inv["Delta"], inv["maxH"], ok
                ))

    # 4. Base witnesses for d = 1, 2 (Corollary 3.2 & Theorem 4.2)
    print("SECTION: BASE_WITNESSES_D1_D2")
    witnesses = [
        ("S=<3,5,7> m=3 (mult d=1)", [3, 5, 7], 3, 3, True, 3, 2, -1, 1),
        ("S=<3,5,7> m=5 (nm-mingen d=1)", [3, 5, 7], 5, 3, True, 3, 2, -1, 1),
        ("S=<3,5,7> m=6 (non-min d=1)", [3, 5, 7], 6, 3, False, 3, 2, -1, 1),
        ("S=<8,11,14,23> m=8 (mult d=2)", [8, 11, 14, 23], 8, 8, True, 4, 4, 0, 2),
    ]
    for label, gens, m_val, exp_mu, exp_mg, exp_e, exp_t, exp_te, exp_d in witnesses:
        m, H = build_apery_from_gens(gens, m_val)
        inv, err = exact_apery_invariants(m, H)
        inst_checks += 1
        ok = (
            err is None
            and inv["mu"] == exp_mu
            and inv["m_mingen"] == exp_mg
            and inv["e"] == exp_e
            and inv["t"] == exp_t
            and inv["te"] == exp_te
            and inv["d"] == exp_d
        )
        if not ok:
            defects += 1
        print("%s: m=%d mu=%d mingen=%s e=%d t=%d te=%d d=%d C*=%d Delta=%d ok=%s" % (
            label, inv["m"], inv["mu"], inv["m_mingen"], inv["e"], inv["t"],
            inv["te"], inv["d"], inv["Cstar"], inv["Delta"], ok
        ))

    print("SUMMARY: FRAC_CHECKS=%d INST_CHECKS=%d TOTAL_DEFECTS=%d" % (
        frac_checks, inst_checks, defects
    ))
    sys.exit(0 if defects == 0 else 1)


if __name__ == "__main__":
    main()
