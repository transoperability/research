#!/usr/bin/env python3
"""
Standalone exact integer verifier for c_7 <= 285 in AG(7, 3).

Proves that no 286-point capset exists in AG(7, 3), assuming:
  (A1) c_5 = 45 (Edel 2004),
  (A2) c_6 = 112 and uniqueness of the 112-cap in AG(6, 3) up to affine equivalence
       (Potechin 2008, Des. Codes Cryptogr. 46, Thm 1.1), so every 112-cap in AG(6, 3)
       has hyperplane slice triples exclusively in {(22,45,45), (36,36,40)},
  (A3) every 111-cap in AG(6, 3) is contained in a 112-cap (Edel-Bierbrauer / Thackeray 2022),
  (A4) every 110-cap in AG(6, 3) is contained in a 112-cap (Thackeray 2022, arXiv:2206.09804 Thm 3.9;
       used ONLY for (110, 110, 66) and (110, 109, 67)).

Zero floats in any pass/fail gate; zero assert statements; pure Python 3 stdlib.
"""

import itertools
import sys
import time
from collections import Counter

CAP56 = (
    (0, 0, 0, 1, 1, 1), (0, 0, 0, 1, 1, 2), (0, 0, 0, 1, 2, 1), (0, 0, 0, 1, 2, 2),
    (0, 0, 1, 0, 1, 1), (0, 0, 1, 0, 1, 2), (0, 0, 1, 0, 2, 1), (0, 0, 1, 0, 2, 2),
    (0, 1, 0, 1, 0, 1), (0, 1, 0, 1, 0, 2), (0, 1, 0, 2, 0, 1), (0, 1, 0, 2, 0, 2),
    (0, 1, 1, 0, 1, 0), (0, 1, 1, 0, 2, 0), (0, 1, 1, 1, 0, 0), (0, 1, 1, 2, 0, 0),
    (0, 1, 2, 0, 1, 0), (0, 1, 2, 0, 2, 0), (0, 1, 2, 1, 0, 0), (0, 1, 2, 2, 0, 0),
    (1, 0, 0, 1, 1, 0), (1, 0, 0, 1, 2, 0), (1, 0, 0, 2, 1, 0), (1, 0, 0, 2, 2, 0),
    (1, 0, 1, 0, 0, 1), (1, 0, 1, 0, 0, 2), (1, 0, 1, 1, 0, 0), (1, 0, 1, 2, 0, 0),
    (1, 0, 2, 0, 0, 1), (1, 0, 2, 0, 0, 2), (1, 0, 2, 1, 0, 0), (1, 0, 2, 2, 0, 0),
    (1, 1, 0, 0, 0, 1), (1, 1, 0, 0, 0, 2), (1, 1, 0, 0, 1, 0), (1, 1, 0, 0, 2, 0),
    (1, 1, 1, 1, 1, 2), (1, 1, 1, 1, 2, 1), (1, 1, 1, 2, 1, 1), (1, 1, 1, 2, 2, 2),
    (1, 1, 2, 1, 1, 1), (1, 1, 2, 1, 2, 2), (1, 1, 2, 2, 1, 2), (1, 1, 2, 2, 2, 1),
    (1, 2, 0, 0, 0, 1), (1, 2, 0, 0, 0, 2), (1, 2, 0, 0, 1, 0), (1, 2, 0, 0, 2, 0),
    (1, 2, 1, 1, 1, 1), (1, 2, 1, 1, 2, 2), (1, 2, 1, 2, 1, 2), (1, 2, 1, 2, 2, 1),
    (1, 2, 2, 1, 1, 2), (1, 2, 2, 1, 2, 1), (1, 2, 2, 2, 1, 1), (1, 2, 2, 2, 2, 2),
)

CERT_D = 1000
CERT_LAM = (-918, -17, -75, -1)
VALID_112_SLICES = {(22, 45, 45), (36, 36, 40)}


def f2_int(t):
    x0, x1, x2 = t
    return x0 * x0 + x1 * x1 + x2 * x2 - x0 * x1 - x1 * x2 - x2 * x0


def f3_int(t):
    x0, x1, x2 = t
    return 2 * (x0 ** 3 + x1 ** 3 + x2 ** 3 + 6 * x0 * x1 * x2) - 3 * (
        x0 * x0 * (x1 + x2) + x1 * x1 * (x0 + x2) + x2 * x2 * (x0 + x1)
    )


def re2_int(b, c):
    return 3 * (b[0] * c[0] + b[1] * c[2] + b[2] * c[1]) - sum(b) * sum(c)


def eval_coupled_cert(pattern_counts, b_size, c_size, c6_bound, d_scale, lam, km_max, enforce_112_uniq=True):
    """
    Exact integer evaluation of the Moment-Coupled Theorem-D upper bound.
    Returns (rhs_exact_tb, rhs_zero_tb, lhs_min, tmax_list, tb, tc).
    """
    l_b2, l_b3, l_c2, l_c3 = lam
    bs = [
        (b0, b1, b_size - b0 - b1)
        for b0 in range(46)
        for b1 in range(46)
        if 0 <= b_size - b0 - b1 <= 45
    ]
    cs = [
        (c0, c1, c_size - c0 - c1)
        for c0 in range(46)
        for c1 in range(46)
        if 0 <= c_size - c0 - c1 <= 45
    ]
    vb = [l_b2 * f2_int(b) + l_b3 * f3_int(b) for b in bs]
    vc = [l_c2 * f2_int(c) + l_c3 * f3_int(c) for c in cs]
    tb = max(vb)
    tc = max(vc)

    moment_offset = (
        l_b2 * ((729 * b_size - b_size * b_size) // 2)
        + l_b3 * (729 * b_size - b_size ** 3)
        + l_c2 * ((729 * c_size - c_size * c_size) // 2)
        + l_c3 * (729 * c_size - c_size ** 3)
    )

    d45_sum = 0
    tmax_list = []
    for a, cnt in pattern_counts:
        tmax = None
        for bi, b in enumerate(bs):
            for ci, c in enumerate(cs):
                ok = True
                for i in range(3):
                    for j in range(3):
                        x = a[i]
                        y = b[j]
                        z = c[(-i - j) % 3]
                        s3 = x + y + z
                        if s3 > c6_bound:
                            ok = False
                            break
                        if enforce_112_uniq and s3 == 112:
                            if tuple(sorted((x, y, z))) not in VALID_112_SLICES:
                                ok = False
                                break
                    if not ok:
                        break
                if ok:
                    val = d_scale * re2_int(b, c) + vb[bi] + vc[ci]
                    if tmax is None or val > tmax:
                        tmax = val
        if tmax is None:
            return None, None, None, [], tb, tc
        d45_sum += cnt * tmax
        tmax_list.append((a, cnt, tmax))

    rhs_exact = d45_sum + 308 * tb + 308 * tc - moment_offset
    rhs_zero = d45_sum - moment_offset
    lhs_min = d_scale * (4 * b_size * c_size - 27 * km_max)
    return rhs_exact, rhs_zero, lhs_min, tmax_list, tb, tc


def main():
    t0 = time.time()
    fails = 0

    def check(cond, msg):
        nonlocal fails
        if not cond:
            fails += 1
            print(f"[FAIL] {msg}")

    # --- CHECK-1: CAP56 -> cap112 finite geometry & unique slice spectra ---
    cap112 = list(CAP56) + [tuple((2 * x) % 3 for x in p) for p in CAP56]
    cap112_set = set(cap112)
    check(len(cap112) == 112 and len(cap112_set) == 112, "cap112 has 112 distinct pts")
    check((0, 0, 0, 0, 0, 0) not in cap112_set, "0 not in cap112")

    cap_ap_count = 0
    for i in range(112):
        pi = cap112[i]
        for j in range(i + 1, 112):
            pj = cap112[j]
            if tuple((-pi[k] - pj[k]) % 3 for k in range(6)) in cap112_set:
                cap_ap_count += 1
    check(cap_ap_count == 0, f"cap112 3-AP count == 0 (got {cap_ap_count})")

    F36 = list(itertools.product((0, 1, 2), repeat=6))
    dirs = []
    for p in F36:
        for c in p:
            if c != 0:
                if c == 1:
                    dirs.append(p)
                break
    check(len(dirs) == 364, f"364 projective directions (got {len(dirs)})")

    D45 = []
    D40 = []
    for d in dirs:
        cnt = [0, 0, 0]
        for p in cap112:
            cnt[sum(d[k] * p[k] for k in range(6)) % 3] += 1
        if cnt == [22, 45, 45]:
            D45.append(d)
        elif cnt == [40, 36, 36]:
            D40.append(d)
        else:
            check(False, f"unexpected cap112 slice counts {cnt}")
    check(len(D45) == 56 and len(D40) == 308, f"D45=56, D40=308 (got {len(D45)}, {len(D40)})")

    dots_D45 = [[sum(d[k] * p[k] for k in range(6)) % 3 for d in D45] for p in cap112]
    for idx_m in range(112):
        c0 = sum(1 for v in dots_D45[idx_m] if v == 0)
        check(c0 == 11, f"m* index {idx_m} D45 zero-count == 11")

    pair_hists = Counter()
    for i in range(112):
        di = dots_D45[i]
        for j in range(i + 1, 112):
            dj = dots_D45[j]
            n20 = sum(1 for k in range(56) if di[k] == 0 and dj[k] == 0)
            n21 = sum(1 for k in range(56) if (di[k] == 0) != (dj[k] == 0))
            n22s = sum(1 for k in range(56) if di[k] != 0 and dj[k] != 0 and di[k] == dj[k])
            n22o = sum(1 for k in range(56) if di[k] != 0 and dj[k] != 0 and di[k] != dj[k])
            pair_hists[(n20, n21, n22s, n22o)] += 1
    check(
        dict(pair_hists) == {(2, 18, 18, 18): 6160, (11, 0, 0, 45): 56},
        f"6216 pairs D45 histograms unexpected: {pair_hists}",
    )
    print("[CHECK-1] CAP56->cap112 only {(22,45,45):56, (36,36,40):308}, 112 singletons (11,45), 6216 pairs PASS")

    # --- CHECK-2: Exact 2nd/3rd moment & Theorem-D algebraic identities ---
    for S_test in (cap112, cap112[:109], cap112[:67]):
        s2 = 0
        s3 = 0
        for d in dirs:
            cnt = [0, 0, 0]
            for p in S_test:
                cnt[sum(d[k] * p[k] for k in range(6)) % 3] += 1
            s2 += f2_int(cnt)
            s3 += f3_int(cnt)
        n = len(S_test)
        check(2 * s2 == 729 * n - n * n, f"2nd moment failed for n={n}")
        check(s3 == 729 * n - n ** 3, f"3rd moment failed for n={n}")

    m_star = cap112[0]
    M_rem_set = set(cap112[1:])
    B_ex = F36[1:110]
    C_ex = F36[200:267]
    C_ex_set = set(C_ex)
    n3ap = 0
    km = 0
    for q in B_ex:
        for r in C_ex:
            m = tuple((-q[k] - r[k]) % 3 for k in range(6))
            if m in M_rem_set:
                n3ap += 1
            if m == m_star:
                km += 1
    inter = sum(1 for q in B_ex if tuple((-q[k]) % 3 for k in range(6)) in C_ex_set)
    sum_D45 = 0
    for d in D45:
        bc = [0, 0, 0]
        cc = [0, 0, 0]
        for p in B_ex:
            bc[sum(d[k] * p[k] for k in range(6)) % 3] += 1
        for p in C_ex:
            cc[sum(d[k] * p[k] for k in range(6)) % 3] += 1
        sum_D45 += re2_int(bc, cc)
    rhs_id = 4 * len(B_ex) * len(C_ex) + 108 * inter - 27 * (km + n3ap)
    check(sum_D45 == rhs_id, f"Theorem-D identity mismatch: {sum_D45} != {rhs_id}")
    print(f"[CHECK-2] Exact Parseval 2nd/3rd moment & Theorem-D identity ({sum_D45} == {rhs_id}) PASS")

    # --- CHECK-3: Exact AG(7,3) s=286 integer separating hyperplane ---
    s = 286
    triples_286 = []
    for a in range(112, 95, -1):
        for b in range(min(a, s - a), (s - a + 1) // 2 - 1, -1):
            c = s - a - b
            if 0 <= c <= b:
                triples_286.append((a, b, c))
    check(len(triples_286) == 234, f"expected 234 triples, got {len(triples_286)}")

    t1 = (96, 95, 95)
    t2 = (111, 108, 67)
    x1, y1 = f2_int(t1), f3_int(t1)
    x2, y2 = f2_int(t2), f3_int(t2)

    def L_scaled(x, y):
        return (y2 - y1) * (x - x1) - (x2 - x1) * (y - y1)

    num_f2 = (2187 * s - s * s) // 2
    num_f3 = 2187 * s - s ** 3
    L_PCr_1093 = (y2 - y1) * (num_f2 - 1093 * x1) - (x2 - x1) * (num_f3 - 1093 * y1)
    check(L_PCr_1093 == 156793320 and L_PCr_1093 > 0, f"L(P_Cr)*1093 = {L_PCr_1093}")

    S_10 = {
        (112, 112, 62), (112, 111, 63), (112, 110, 64), (111, 111, 64),
        (112, 109, 65), (111, 110, 65), (110, 110, 66), (111, 109, 66),
        (112, 108, 66), (110, 109, 67),
    }
    rem_max_L = max(L_scaled(f2_int(t), f3_int(t)) for t in triples_286 if t not in S_10)
    s10_min_L = min(L_scaled(f2_int(t), f3_int(t)) for t in S_10)
    check(rem_max_L == 0, f"expected rem_max_L == 0, got {rem_max_L}")
    check(s10_min_L == 3683232 and s10_min_L > 0, f"expected s10_min_L == 3683232, got {s10_min_L}")
    print(f"[CHECK-3] AG(7,3) s=286 hull: 234 triples -> 224 with L<=0, 1093*L(P_Cr)={L_PCr_1093}>0 -> forces S_10 PASS")

    # --- CHECK-4: Universal Integer Moment-Coupled Certificate across ALL 10 triples ---
    cases_a_ge_111 = [
        ((112, 112, 62), [((22, 45, 45), 56)], 0),
        ((112, 111, 63), [((22, 45, 45), 56)], 0),
        ((112, 110, 64), [((22, 45, 45), 56)], 0),
        ((111, 111, 64), [((21, 45, 45), 11), ((22, 44, 45), 45)], 64),
        ((112, 109, 65), [((22, 45, 45), 56)], 0),
        ((111, 110, 65), [((21, 45, 45), 11), ((22, 44, 45), 45)], 65),
        ((111, 109, 66), [((21, 45, 45), 11), ((22, 44, 45), 45)], 66),
        ((112, 108, 66), [((22, 45, 45), 56)], 0),
    ]
    min_margin_zero = None
    for (a_sz, b_sz, c_sz), pats, km_max in cases_a_ge_111:
        rhs_e, rhs_z, lhs_min, tlist, tb, tc = eval_coupled_cert(
            pats, b_sz, c_sz, 112, CERT_D, CERT_LAM, km_max, enforce_112_uniq=True
        )
        check(tb <= 0 and tc <= 0, f"{(a_sz,b_sz,c_sz)} tb={tb}, tc={tc} expected <= 0")
        check(rhs_z < lhs_min, f"{(a_sz,b_sz,c_sz)} rhs_zero={rhs_z} >= lhs_min={lhs_min}")
        margin_z = lhs_min - rhs_z
        if min_margin_zero is None or margin_z < min_margin_zero:
            min_margin_zero = margin_z
        tmax_str = ", ".join(f"{a}x{cnt}:{tmax}" for a, cnt, tmax in tlist)
        print(f"  [KILL] {(a_sz, b_sz, c_sz)}: rhs_z={rhs_z} < lhs_min={lhs_min} (margin_z=+{margin_z}, tb={tb}, tc={tc}) [{tmax_str}]")

    pats_110_h1 = [((20, 45, 45), 2), ((21, 44, 45), 18), ((22, 43, 45), 18), ((22, 44, 44), 18)]
    pats_110_h2 = [((20, 45, 45), 11), ((22, 44, 44), 45)]
    for b_sz, c_sz in ((110, 66), (109, 67)):
        for h_idx, pats in enumerate((pats_110_h1, pats_110_h2), start=1):
            rhs_e, rhs_z, lhs_min, tlist, tb, tc = eval_coupled_cert(
                pats, b_sz, c_sz, 112, CERT_D, CERT_LAM, 2 * c_sz, enforce_112_uniq=True
            )
            check(tb <= 0 and tc <= 0, f"(110,{b_sz},{c_sz}) h#{h_idx} tb={tb}, tc={tc}")
            check(rhs_z < lhs_min, f"(110,{b_sz},{c_sz}) h#{h_idx} rhs_z={rhs_z} >= lhs_min={lhs_min}")
            margin_z = lhs_min - rhs_z
            if margin_z < min_margin_zero:
                min_margin_zero = margin_z
            tmax_str = ", ".join(f"{a}x{cnt}:{tmax}" for a, cnt, tmax in tlist)
            print(f"  [KILL] (110, {b_sz}, {c_sz}) h#{h_idx}: rhs_z={rhs_z} < lhs_min={lhs_min} (margin_z=+{margin_z}, tb={tb}, tc={tc}) [{tmax_str}]")
    print(f"[CHECK-4] Universal integer cert D={CERT_D}, lam={CERT_LAM} eliminates ALL 10 triples (min margin_z=+{min_margin_zero}) PASS")

    # --- CHECK-5: POSCTRL & NEGCTRL ---
    # POSCTRL: At s = 285, (95, 95, 95) has f2=0, f3=0 and P_Cr(285) lies strictly on <=0 side of line through (95,95,95)--(109,109,67)
    s_ok = 285
    num_f2_285 = (2187 * s_ok - s_ok * s_ok) // 2
    num_f3_285 = 2187 * s_ok - s_ok ** 3
    xa, ya = f2_int((95, 95, 95)), f3_int((95, 95, 95))
    xb, yb = f2_int((109, 109, 67)), f3_int((109, 109, 67))
    L_285_1093 = (yb - ya) * (num_f2_285 - 1093 * xa) - (xb - xa) * (num_f3_285 - 1093 * ya)
    check(L_285_1093 < 0, f"POSCTRL s=285 expected L<0, got {L_285_1093}")

    # NEGCTRL-1: Disabling 112-cap uniqueness breaks elimination of (110, 109, 67)
    _, rhs_n1, lhs_n1, _, _, _ = eval_coupled_cert(
        pats_110_h1, 109, 67, 112, CERT_D, CERT_LAM, 2 * 67, enforce_112_uniq=False
    )
    check(rhs_n1 >= lhs_n1, f"NEGCTRL-1 expected failure without 112-uniqueness, got {rhs_n1} < {lhs_n1}")

    # NEGCTRL-2: Relaxing c_6 bound from 112 to 113 breaks elimination of (110, 109, 67)
    _, rhs_n2, lhs_n2, _, _, _ = eval_coupled_cert(
        pats_110_h1, 109, 67, 113, CERT_D, CERT_LAM, 2 * 67, enforce_112_uniq=True
    )
    check(rhs_n2 >= lhs_n2, f"NEGCTRL-2 expected failure when c6=113, got {rhs_n2} < {lhs_n2}")

    # NEGCTRL-3: Suboptimal certificate (-980, -19, -53, -1) fails on (110, 109, 67) using exact (tb, tc)
    rhs_n3, _, lhs_n3, _, _, _ = eval_coupled_cert(
        pats_110_h1, 109, 67, 112, CERT_D, (-980, -19, -53, -1), 2 * 67, enforce_112_uniq=True
    )
    check(rhs_n3 >= lhs_n3, f"NEGCTRL-3 expected failure for suboptimal cert, got {rhs_n3} < {lhs_n3}")
    print(f"[CHECK-5] POSCTRL (s=285 L*1093={L_285_1093}<0) & 3 NEGCTRLs (no-112u, c6=113, bad-cert) PASS")

    elapsed = time.time() - t0
    if fails == 0:
        print(f"ALL CHECKS PASS (0 FAIL, elapsed={elapsed:.2f}s) -> AG(7,3) s=286 ELIMINATED (c_7 <= 285) VERIFIED")
        return 0
    print(f"VERIFICATION FAILED ({fails} FAIL, elapsed={elapsed:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
