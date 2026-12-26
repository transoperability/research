"""Pure stdlib exact cyclotomic integer verifier (v2) for 3pq Perfectly Balanced Tilings.

Runs under /usr/bin/python3 -I -B and -O -I -B with ZERO floats, ZERO asserts,
ZERO ast.Div, ZERO math, and ZERO random.
"""

from collections import Counter
from itertools import combinations
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from verify_perfect_balance_3pq_20261202 import (
    build_set_from_mat,
    comps,
    cyclotomic_poly,
    int_gcd,
    mod_c3,
    poly_div_exact_monic,
    poly_from_set_mod,
    poly_sub,
    rotate_poly,
)


def is_aperiodic(part, n):
    s = set(part)
    for g in range(1, n):
        if {(x + g) % n for x in s} == s:
            return False
    return True


def main():
    here = pathlib.Path(__file__).resolve().parent
    wpath = here.parent / "witnesses" / "perfect_balance_3pq_witnesses_20261202.json"
    wdata = json.loads(wpath.read_text(encoding="utf-8"))

    checks = 0
    fails = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Reconstruct 180 filtered matrices & 24 tiling triples
    allowed = {mod_c3(m): m for m in range(7)}
    vecs = list(allowed.keys())
    minimal = set()
    for u1 in vecs:
        for u2 in vecs:
            for v0 in vecs:
                for v1 in vecs:
                    for v2 in vecs:
                        us = [(0, 0), u1, u2]
                        vs = [v0, v1, v2]
                        mat = [[(us[i][0] + vs[j][0], us[i][1] + vs[j][1]) for j in range(3)] for i in range(3)]
                        if not all(mat[i][j] in allowed for i in range(3) for j in range(3)):
                            continue
                        m_mat = tuple(tuple(allowed[mat[i][j]] for j in range(3)) for i in range(3))
                        if any((m_mat[i][0] & m_mat[i][1] & m_mat[i][2]) != 0 for i in range(3)):
                            continue
                        if any((m_mat[0][j] & m_mat[1][j] & m_mat[2][j]) != 0 for j in range(3)):
                            continue
                        if len(set(m_mat)) > 1 and len(set(zip(*m_mat))) > 1:
                            minimal.add(m_mat)
    mlist = sorted(minimal)

    triples = []
    for i, a_m in enumerate(mlist):
        for j in range(i + 1, len(mlist)):
            b_m = mlist[j]
            if any((a_m[r][c] & b_m[r][c]) != 0 for r in range(3) for c in range(3)):
                continue
            c_m = tuple(tuple(7 ^ a_m[r][c] ^ b_m[r][c] for c in range(3)) for r in range(3))
            if c_m in minimal and b_m < c_m:
                triples.append((a_m, b_m, c_m))

    rec(len(mlist) == 180)
    rec(len(triples) == 24)

    # 2. Exact cardinality spectrum over all 180 matrices vs 72 triple matrices
    p_comps = list(comps(5, 3))
    q_comps = list(comps(7, 3))
    sizes_180 = set()
    for m_mat in mlist:
        for ps in p_comps:
            for qs in q_comps:
                sizes_180.add(sum(bin(m_mat[r][c]).count("1") * ps[r] * qs[c] for r in range(3) for c in range(3)))

    triple_mats = {m for tr in triples for m in tr}
    sizes_72 = set()
    for m_mat in triple_mats:
        for ps in p_comps:
            for qs in q_comps:
                sizes_72.add(sum(bin(m_mat[r][c]).count("1") * ps[r] * qs[c] for r in range(3) for c in range(3)))

    rec(len(triple_mats) == 72)
    rec(len(sizes_180) == 27 and min(sizes_180) == 14 and max(sizes_180) == 49)
    rec(len(sizes_72) == 13 and min(sizes_72) == 27 and max(sizes_72) == 43)

    # 3. Full 1..104 frequency sweep (3∤k and 35∤k) across ALL 24 tiling triples
    phis_105 = {d: cyclotomic_poly(d) for d in (3, 5, 7, 15, 21, 35, 105)}
    w105 = wdata["z105_29_37_39_witness"]
    x3 = (1, 2, 4)
    p_ex = w105["P_partition"]
    q_ex = w105["Q_partition"]

    all_24_full_freq_ok = True
    phase_freq_count = 0
    for a_m, b_m, c_m in triples:
        a_set = build_set_from_mat(a_m, x3, p_ex, q_ex, 3, 5, 7)
        b_set = build_set_from_mat(b_m, x3, p_ex, q_ex, 3, 5, 7)
        c_set = build_set_from_mat(c_m, x3, p_ex, q_ex, 3, 5, 7)
        for k in range(1, 105):
            if k % 3 != 0 and k % 35 != 0:
                phase_freq_count += 1
                d = 105 // int_gcd(k, 105)
                phi = phis_105[d]
                ka = poly_from_set_mod(a_set, k, 105)
                kb = poly_from_set_mod(b_set, k, 105)
                kc = poly_from_set_mod(c_set, k, 105)
                ok_pair = False
                for s in (1, 2):
                    rot1 = rotate_poly(ka, s * 35, 105)
                    rot2 = rotate_poly(ka, (3 - s) * 35, 105)
                    if (
                        poly_div_exact_monic(poly_sub(kb, rot1), phi) == []
                        and poly_div_exact_monic(poly_sub(kc, rot2), phi) == []
                    ):
                        ok_pair = True
                if not ok_pair:
                    all_24_full_freq_ok = False
    rec(all_24_full_freq_ok and phase_freq_count == 24 * 68)

    # 4. Non-filtered rank-1 counterexample (A', B', C') from Appendix "Limits of the Fourier phase tests"
    ap_mat = [[1, 1, 1], [2, 2, 2], [2, 2, 2]]
    bp_mat = [[4, 4, 4], [4, 4, 4], [4, 4, 4]]
    cp_mat = [[2, 2, 2], [1, 1, 1], [1, 1, 1]]
    ap = build_set_from_mat(ap_mat, x3, p_ex, q_ex, 3, 5, 7)
    bp = build_set_from_mat(bp_mat, x3, p_ex, q_ex, 3, 5, 7)
    cp = build_set_from_mat(cp_mat, x3, p_ex, q_ex, 3, 5, 7)
    ok_cex_partition = set(ap) | set(bp) | set(cp) == set(range(105)) and len(ap) + len(bp) + len(cp) == 105
    # At k=7 (d=15): B'(7) == 0 mod Phi_15, A'(7) != 0 mod Phi_15, and A'(7) == 7*(1 - X^10) mod Phi_15?
    # Note: X^(7*x % 105) at x = 7*a + ... -> k=7 maps zeta_105 to zeta_15^1; 10 mod 15 -> X^(7*10)? Wait:
    # zeta_105^70 = zeta_15^10, and in poly_from_set_mod(S, 7, 105) exponents are multiples of 7, so 7*10=70!
    k7_ap = poly_from_set_mod(ap, 7, 105)
    k7_bp = poly_from_set_mod(bp, 7, 105)
    target_7_1_m_w2 = [0] * 105
    target_7_1_m_w2[0] = 7
    target_7_1_m_w2[70] = -7
    ok_cex_k7 = (
        poly_div_exact_monic(k7_bp, phis_105[15]) == []
        and poly_div_exact_monic(k7_ap, phis_105[15]) != []
        and poly_div_exact_monic(poly_sub(k7_ap, target_7_1_m_w2), phis_105[15]) == []
    )
    ok_cex_k3 = all(
        poly_div_exact_monic(poly_from_set_mod(part, 3, 105), phis_105[35]) == []
        for part in (ap, bp, cp)
    )
    rec(ok_cex_partition and ok_cex_k7 and ok_cex_k3)

    # 5. Seed incidence & minimality for A, B, C at order 105
    phi15 = phis_105[15]
    seed_min_ok = True
    seed_slice_lens = []
    for name in ("A_mat", "B_mat", "C_mat"):
        part = build_set_from_mat(w105[name], x3, p_ex, q_ex, 3, 5, 7)
        slices = [[x % 15 for x in part if x % 7 == blk[0]] for blk in q_ex]
        seed_slice_lens.append(len(slices[0]))
        counts = [
            Counter(
                tuple(poly_div_exact_monic(poly_from_set_mod(pts, 1, 15), phi15))
                for sz in range(len(sl) + 1)
                for pts in combinations(sl, sz)
            )
            for sl in slices
        ]
        full_rem = tuple(poly_div_exact_monic(poly_from_set_mod(slices[0], 1, 15), phi15))
        common = set(counts[0]).intersection(counts[1], counts[2])
        if (
            not full_rem
            or any(tuple(poly_div_exact_monic(poly_from_set_mod(sl, 1, 15), phi15)) != full_rem for sl in slices)
            or common != {(), full_rem}
            or any(cnt[()] != 1 or cnt[full_rem] != 1 for cnt in counts)
        ):
            seed_min_ok = False
    rec(seed_min_ok and seed_slice_lens == [7, 3, 5])

    # 6. Aperiodicity at orders 105, 385, 30, and additional lifted order 165 = 3*5*11
    a105 = build_set_from_mat(w105["A_mat"], x3, p_ex, q_ex, 3, 5, 7)
    b105 = build_set_from_mat(w105["B_mat"], x3, p_ex, q_ex, 3, 5, 7)
    c105 = build_set_from_mat(w105["C_mat"], x3, p_ex, q_ex, 3, 5, 7)
    aper_105 = all(is_aperiodic(s, 105) for s in (a105, b105, c105))

    w385 = wdata["z385_lifted_witness"]
    x385 = tuple(sum(1 << e for e in blk) for blk in w385["X_partition"])
    a385 = build_set_from_mat(w105["A_mat"], x385, w385["P_partition"], w385["Q_partition"], 5, 7, 11)
    b385 = build_set_from_mat(w105["B_mat"], x385, w385["P_partition"], w385["Q_partition"], 5, 7, 11)
    c385 = build_set_from_mat(w105["C_mat"], x385, w385["P_partition"], w385["Q_partition"], 5, 7, 11)
    aper_385 = all(is_aperiodic(s, 385) for s in (a385, b385, c385))

    def make_30(p1, q1):
        p2 = [x for x in range(3) if x not in p1]
        q2 = [x for x in range(5) if x not in q1]
        return sorted(x for x in range(30) if (x % 2 == 0 and x % 3 in p1 and x % 5 in q1) or (x % 2 == 1 and x % 3 in p2 and x % 5 in q2))

    z30_parts = [
        make_30([0], [0]),
        make_30([0], [1, 2, 3, 4]),
        sorted((x + 15) % 30 for x in make_30([0], [0, 1])),
        sorted((x + 15) % 30 for x in make_30([0], [2, 3, 4])),
    ]
    aper_30 = all(is_aperiodic(s, 30) for s in z30_parts)

    # Additional lifted order 165 = 3*5*11
    q11_part = [[0, 1], [2, 3, 4], [5, 6, 7, 8, 9, 10]]
    a165 = build_set_from_mat(w105["A_mat"], x3, p_ex, q11_part, 3, 5, 11)
    b165 = build_set_from_mat(w105["B_mat"], x3, p_ex, q11_part, 3, 5, 11)
    c165 = build_set_from_mat(w105["C_mat"], x3, p_ex, q11_part, 3, 5, 11)
    phi165 = cyclotomic_poly(165)
    ok_165 = (
        set(a165) | set(b165) | set(c165) == set(range(165))
        and len(a165) + len(b165) + len(c165) == 165
        and all(poly_div_exact_monic(poly_from_set_mod(s, 1, 165), phi165) == [] for s in (a165, b165, c165))
        and all(is_aperiodic(s, 165) for s in (a165, b165, c165))
    )
    rec(aper_105 and aper_385 and aper_30 and ok_165)

    status = "PB3PQ_V2_PASS" if fails == 0 else "PB3PQ_V2_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " sizes180=" + str(len(sizes_180))
        + " sizes72=" + str(len(sizes_72))
        + " phase_freqs=" + str(phase_freq_count)
        + " seed_slices=" + "/".join(str(x) for x in seed_slice_lens)
        + " z165=" + str(len(a165)) + "/" + str(len(b165)) + "/" + str(len(c165))
    )
    if fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
