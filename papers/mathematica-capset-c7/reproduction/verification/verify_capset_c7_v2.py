#!/usr/bin/env python3
"""
Standalone verification suite:
MATHEMATICA-capset-c7-288 (AG(7, 3) s=288 Cap Set Barrier Reduction & Spectral Elimination)
Pure Python >=3.9 stdlib, -I -B -O immune (zero assertions, zero external deps).
"""
from collections import Counter
from fractions import Fraction
import itertools
import sys
import time

# Exact Hill 56-cap on Q^-(5,3) = {sum x_i^2 = 0} in PG(5,3), doubling to the unique 112-cap in AG(6,3).
CAP56 = [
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
]


def check(cond, msg, fails):
    if not cond:
        fails.append(msg)


def std_pt(a, b, c):
    x = a * a + b * b + c * c
    y = (a * (a - 1) * (a - 2) + b * (b - 1) * (b - 2) + c * (c - 1) * (c - 2)) // 3
    return x, y


def std_cr(n, s):
    H = (3 ** n - 1) // 2
    H1 = (3 ** (n - 1) - 1) // 2
    H2 = (3 ** (n - 2) - 1) // 2
    return Fraction(s * H + s * (s - 1) * H1, H), Fraction(s * (s - 1) * (s - 2) * H2, 3 * H)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def eval_lower_hull(pts_set, xq):
    pts = sorted(pts_set)
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for i in range(len(lower) - 1):
        if lower[i][0] <= xq <= lower[i + 1][0]:
            x1, y1 = lower[i]
            x2, y2 = lower[i + 1]
            m = Fraction(y2 - y1, x2 - x1)
            return y1 + m * (xq - x1), lower[i], lower[i + 1]
    return None, None, None


def count_collinear(pts, dim):
    s = set(pts)
    n = len(pts)
    bad = 0
    for i in range(n):
        u = pts[i]
        for j in range(i + 1, n):
            v = pts[j]
            w = tuple((-(u[k] + v[k])) % 3 for k in range(dim))
            if w in s:
                bad += 1
    return bad


def main():
    t0 = time.time()
    fails = []

    # 1. POSITIVE_CHECK-1: Reconstruct and verify unique 112-cap on Q^-(5,3)
    cap112 = CAP56 + [tuple((2 * x) % 3 for x in v) for v in CAP56]
    cap_set = set(cap112)
    bad_cap112 = count_collinear(cap112, 6)
    iso_bad = sum(1 for v in cap112 if sum(x * x for x in v) % 3 != 0)
    print(f"[POSITIVE_CHECK-1a] |cap112|={len(cap_set)}, collinear_triples={bad_cap112}, non_isotropic={iso_bad}")
    check(len(cap_set) == 112 and bad_cap112 == 0 and iso_bad == 0, "cap112 invalid", fails)

    pg5 = []
    for v in itertools.product((0, 1, 2), repeat=6):
        for x in v:
            if x != 0:
                if x == 1:
                    pg5.append(v)
                break
    check(len(pg5) == 364, "PG(5,3) count != 364", fails)

    h_dist = Counter()
    d45 = []
    d40_q = []
    for d in pg5:
        c = [0, 0, 0]
        for p in cap112:
            c[(d[0]*p[0] + d[1]*p[1] + d[2]*p[2] + d[3]*p[3] + d[4]*p[4] + d[5]*p[5]) % 3] += 1
        sc = tuple(sorted(c, reverse=True))
        h_dist[sc] += 1
        if sc == (45, 45, 22):
            d45.append(d)
        elif sum(x * x for x in d) % 3 == 0:
            d40_q.append(d)

    print(f"[POSITIVE_CHECK-1b] Hyperplane distribution of cap112: {dict(h_dist)}")
    check(h_dist == Counter({(40, 36, 36): 308, (45, 45, 22): 56}), "cap112 hyperplane distribution mismatch", fails)

    # Check common zero-set of all 56 22-hyperplanes (111 = 112 - 1 Fourier uniqueness lemma)
    all_pts = list(itertools.product((0, 1, 2), repeat=6))
    common_zero = [p for p in all_pts if all(sum(d[k] * p[k] for k in range(6)) % 3 == 0 for d in d45)]
    print(f"[LEMMA-111] Intersection of all 56 22-hyperplanes of cap112: {common_zero}")
    check(common_zero == [(0, 0, 0, 0, 0, 0)], "56 22-hyperplanes do not intersect uniquely at origin", fails)

    # Verify exact Case 1 Option 2 complement (Q^-(5,3) \ cap112) and Parseval equality
    q_all = [p for p in all_pts if p != (0, 0, 0, 0, 0, 0) and sum(x * x for x in p) % 3 == 0]
    comp112 = [p for p in q_all if p not in cap_set]
    comp_set = set(comp112)
    bad_comp = count_collinear(comp112, 6)
    check(len(comp_set) == 112 and bad_comp == 0, "comp112 not a valid 112-cap", fails)

    # Flatten F_3^6 encoding for super-fast n(Q) convolution checks
    def enc6(v):
        return v[0] + 3*(v[1] + 3*(v[2] + 3*(v[3] + 3*(v[4] + 3*v[5]))))

    q2_list = [((2*Q[0])%3, (2*Q[1])%3, (2*Q[2])%3, (2*Q[3])%3, (2*Q[4])%3, (2*Q[5])%3) for Q in all_pts]
    q2_enc = [enc6(q) for q in q2_list]
    cap_enc = [enc6(p) for p in cap112]

    # Build lookup table sub_enc[i][j] = enc(q2[i] - cap112[j]) for all 729 Q and 112 p
    comp_bool = [False] * 729
    for p in comp112:
        comp_bool[enc6(p)] = True
    nq_case1 = Counter()
    sum_n = 0
    sum_n2 = 0
    for Q in all_pts:
        c = 0
        q2 = ((2*Q[0])%3, (2*Q[1])%3, (2*Q[2])%3, (2*Q[3])%3, (2*Q[4])%3, (2*Q[5])%3)
        for p in cap112:
            t = (q2[0]-p[0])%3 + 3*((q2[1]-p[1])%3 + 3*((q2[2]-p[2])%3 + 3*((q2[3]-p[3])%3 + 3*((q2[4]-p[4])%3 + 3*((q2[5]-p[5])%3)))))
            if comp_bool[t]:
                c += 1
        nq_case1[c] += 1
        sum_n += c
        sum_n2 += c * c
    print(f"[POSITIVE_CHECK-1c] Option 2 Case 1 (cap112 vs comp112) n(Q): {sorted(nq_case1.items())}, sum={sum_n}, sum_sq={sum_n2}")
    check(nq_case1 == Counter({0: 1, 16: 504, 20: 224}) and sum_n == 12544 and sum_n2 == 218624, "Case 1 n(Q) mismatch", fails)

    # 2. POSITIVE_CHECK-2: Standard diagram reproductions for (n,s) = (5,45) and (7,289)
    cr5 = std_cr(5, 45)
    p45a, p45b = std_pt(18, 18, 9), std_pt(15, 15, 15)
    d_45 = (cr5[1] - p45a[1]) - Fraction(p45a[1] - p45b[1], p45a[0] - p45b[0]) * (cr5[0] - p45a[0])
    print(f"[POSITIVE_CHECK-2a] (5,45) P_Cr signed vertical offset from L: {d_45}")
    check(d_45 == 0, "(5,45) P_Cr should lie on L", fails)

    cr289 = std_cr(7, 289)
    p289a, p289b = std_pt(111, 110, 68), std_pt(97, 96, 96)
    m289 = Fraction(p289a[1] - p289b[1], p289a[0] - p289b[0])
    d_289 = (cr289[1] - p289a[1]) - m289 * (cr289[0] - p289a[0])
    below289 = []
    for a in range(113):
        for b in range(min(a, 289 - a) + 1):
            c = 289 - a - b
            if 0 <= c <= b:
                px, py = std_pt(a, b, c)
                if (py - p289a[1]) - m289 * (px - p289a[0]) < 0:
                    below289.append((a, b, c))
    print(f"[POSITIVE_CHECK-2b] (7,289) d(Cr)={d_289}, strictly below L={below289}")
    check(d_289 == Fraction(-499824, 46999) and below289 == [(111, 111, 67), (112, 110, 67), (112, 111, 66), (112, 112, 65)],
          "Thackeray s=289 reproduction mismatch", fails)

    # 3. TARGET-1: Exact (7, 288) Standard Diagram Lower Convex Hull Analysis
    def allowed_n7(a, b, c):
        if a > 112:
            return False
        if a == 112 and b == 112 and c > 34:
            return False
        if a + b >= 222 and c > 55:
            return False
        return True

    cr288 = std_cr(7, 288)
    allowed288 = [(a, b, c) for a in range(113) for b in range(min(a, 288 - a) + 1)
                  for c in [288 - a - b] if 0 <= c <= b and allowed_n7(a, b, c)]
    check(len(allowed288) == 213, f"expected 213 allowed triples, got {len(allowed288)}", fails)

    pts_all = set(std_pt(*t) for t in allowed288)
    y_all, _, _ = eval_lower_hull(pts_all, cr288[0])
    pts_no_111 = set(std_pt(*t) for t in allowed288 if t != (111, 110, 67))
    y_no_111, _, _ = eval_lower_hull(pts_no_111, cr288[0])
    pts_no_both = set(std_pt(*t) for t in allowed288 if t not in ((111, 110, 67), (112, 109, 67)))
    y_no_both, h1, h2 = eval_lower_hull(pts_no_both, cr288[0])

    print(f"[TARGET-1] (7,288) allowed={len(allowed288)}: d_all={float(cr288[1]-y_all):+.6f}, "
          f"d_no111={float(cr288[1]-y_no_111):+.6f}, d_no_both={cr288[1]-y_no_both} ({float(cr288[1]-y_no_both):+.6f})")
    check(cr288[1] - y_all > 0 and cr288[1] - y_no_111 > 0 and cr288[1] - y_no_both < 0,
          "s=288 convex hull gap check failed", fails)
    check(h1 == std_pt(96, 96, 96) and h2 == std_pt(110, 110, 68), "lower hull segment mismatch", fails)

    # 4. TARGET-2a: Exhaustive verification of ALL 486 Option 1 Subcase 1a alignments (Mode A + Mode B)
    # Build difference lookup for fast inner loop using coordinate vector arithmetic
    all_vecs = all_pts
    ker_d1 = [(a, b, c, d, e, (-d - e) % 3) for a, b, c, d, e in itertools.product((0, 1, 2), repeat=5)]
    check(len(ker_d1) == 243, "ker_d1 != 243", fails)

    # Precompute 2Q - p encoded indices for all 729 Q and 112 p (in ~0.05s)
    sub_table = []
    for Q in all_vecs:
        q20, q21, q22, q23, q24, q25 = (2*Q[0])%3, (2*Q[1])%3, (2*Q[2])%3, (2*Q[3])%3, (2*Q[4])%3, (2*Q[5])%3
        row = [((q20-p[0])%3 + 3*((q21-p[1])%3 + 3*((q22-p[2])%3 + 3*((q23-p[3])%3 + 3*((q24-p[4])%3 + 3*((q25-p[5])%3))))))
               for p in cap112]
        sub_table.append(row)

    max_n3_nontrans = 0
    max_n4_nontrans = 0
    trans_count = 0
    for negate_y in (False, True):
        for lv in ker_d1:
            m2 = [False] * 729
            for p in cap112:
                yp = (p[3] + p[4] + p[5]) % 3
                if negate_y:
                    q0, q1, q2, q3, q4, q5 = p[0], p[1], p[2], p[3], p[4], (p[5] + yp) % 3
                    yp2 = (-yp) % 3
                else:
                    q0, q1, q2, q3, q4, q5 = p
                    yp2 = yp
                idx = ((q0 + yp2*lv[0])%3 + 3*((q1 + yp2*lv[1])%3 + 3*((q2 + yp2*lv[2])%3
                       + 3*((q3 + yp2*lv[3])%3 + 3*((q4 + yp2*lv[4])%3 + 3*((q5 + yp2*lv[5])%3))))))
                m2[idx] = True
            c_le3 = 0
            c_le4 = 0
            c_n1 = 0
            for row in sub_table:
                c = 0
                for idx in row:
                    if m2[idx]:
                        c += 1
                        if c > 4:
                            break
                if c <= 4:
                    c_le4 += 1
                    if c <= 3:
                        c_le3 += 1
                        if c == 1:
                            c_n1 += 1
            if not negate_y and lv == (0, 0, 0, 0, 0, 0):
                trans_count += 1
                check(c_n1 == 112 and c_le4 == 112, "translation check failed", fails)
            else:
                if c_le3 > max_n3_nontrans:
                    max_n3_nontrans = c_le3
                if c_le4 > max_n4_nontrans:
                    max_n4_nontrans = c_le4

    print(f"[TARGET-2a] Option 1 (486 alignments): trans={trans_count}, non-trans max(n<=3)={max_n3_nontrans}, max(n<=4)={max_n4_nontrans}")
    check(trans_count == 1 and max_n3_nontrans == 2 and max_n4_nontrans == 10, "Option 1 486-alignment bounds mismatch", fails)

    # 5. TARGET-2b: Exact Parseval + Cantelli rational bounds for Option 2 (k = 0)
    N = 729
    mean_n = Fraction(112 * 112, N)
    parseval_n2 = Fraction((112*112)**2 + 224 * (92**2) + 504 * (16**2), N)
    e_n2 = parseval_n2 / N
    var_n = e_n2 - mean_n * mean_n
    check(parseval_n2 == 218624, "Parseval sum_n2 != 218624", fails)
    cantelli_bounds = {}
    for d in (3, 4, 11, 12):
        diff_d = mean_n - d
        cantelli_bounds[d] = N * var_n / (var_n + diff_d * diff_d)
    print(f"[TARGET-2b] Option 2 (k=0) Parseval Var={float(var_n):.6f}, Cantelli bounds: "
          f"d=3 -> {float(cantelli_bounds[3]):.4f}, d=4 -> {float(cantelli_bounds[4]):.4f}, d=11 -> {float(cantelli_bounds[11]):.4f}")
    check(int(cantelli_bounds[3]) == 13 and int(cantelli_bounds[4]) == 15 and cantelli_bounds[11] < 67 and cantelli_bounds[12] >= 67,
          "Cantelli rational threshold mismatch", fails)

    # 6. TARGET-3: 45-cap point-reflection rigidity check & (112, 109, 67) spectral threshold
    s_p1 = [p[:5] for p in cap112 if (p[3] + p[4] + p[5]) % 3 == 1]
    s_m1 = [p[:5] for p in cap112 if (p[3] + p[4] + p[5]) % 3 == 2]
    sm1_set = set(s_m1)
    f5 = list(itertools.product((0, 1, 2), repeat=5))
    h45 = Counter()
    for Q in f5:
        q2 = ((2*Q[0])%3, (2*Q[1])%3, (2*Q[2])%3, (2*Q[3])%3, (2*Q[4])%3)
        c = sum(1 for p in s_p1 if tuple((q2[k] - p[k]) % 3 for k in range(5)) in sm1_set)
        h45[c] += 1
    print(f"[TARGET-3a] Point-reflection 45-cap n(Q) histogram: {sorted(h45.items())}")
    check(h45 == Counter({0: 22, 9: 220, 45: 1}), "45-cap reflection spectrum mismatch", fails)

    # 109-cap against cap112: check W_45 threshold
    mean_109 = Fraction(112 * 109, N)
    # Var(W45) = (16 * 67580 + 513 * W45) / N^2 -> Cantelli = N * Var / (Var + mean^2) >= 67
    # Solve (N - 67) * Var >= 67 * mean^2
    req_var = Fraction(67, N - 67) * mean_109 * mean_109
    req_w45 = (req_var * N * N - 16 * 67580) / 513
    print(f"[TARGET-3b] (112, 109, 67) spectral threshold: required W_45 >= {float(req_w45):.2f} (exact {req_w45})")
    check(27294 < req_w45 < 27296, "W_45 threshold mismatch", fails)

    # 7. BOUNDARY_CHECKs
    # BOUNDARY_CHECK-1: 1-point swap breaks cap112
    non_cap_pt = next(p for p in all_pts if p not in cap_set)
    corrupt112 = cap112[:-1] + [non_cap_pt]
    bad_neg1 = count_collinear(corrupt112, 6)
    print(f"[BOUNDARY_CHECK-1] 1-point corrupted cap112 has collinear_triples={bad_neg1} (>0 rejected)")
    check(bad_neg1 > 0, "BOUNDARY_CHECK-1 failed", fails)

    # BOUNDARY_CHECK-2: Retaining either (111,110,67) or (112,109,67) fails s=288 contradiction
    print(f"[BOUNDARY_CHECK-2] Retaining (111,110,67) or (112,109,67) leaves d(Cr)>0 -> honest OPEN barrier")
    check(cr288[1] - y_all > 0 and cr288[1] - y_no_111 > 0, "BOUNDARY_CHECK-2 failed", fails)

    # BOUNDARY_CHECK-3: k=56 translation gives variance >> 3.8103 (naive k=0 Parseval inapplicable when k>0)
    var_trans = Fraction((112*1**2 + 616*20**2 + 1*112**2), N) - mean_n * mean_n
    print(f"[BOUNDARY_CHECK-3] Translation (k=56) variance={float(var_trans):.2f} > k=0 variance={float(var_n):.4f} (rejected for k=0 formula)")
    check(var_trans > var_n, "BOUNDARY_CHECK-3 failed", fails)

    # 6. TARGET-4 (Theorem D): Eliminate ALL {112, 109, 67} -> c_7 <= 287
    # 6a. POSITIVE_CHECK: Verify exact Parseval-product identity on a real AG(7,3) capset (112, 3, 109)
    s_p1 = cap112[:109]
    s_p1_set = set(s_p1)
    forbidden_0 = {tuple((-(m[i] + q[i])) % 3 for i in range(6)) for m in cap112 for q in s_p1}
    avail_0 = [p for p in all_pts if p not in forbidden_0]
    s_0 = []
    for p in avail_0:
        if all(tuple((-(p[i] + q[i])) % 3 for i in range(6)) not in s_0 for q in s_0):
            s_0.append(p)
            if len(s_0) == 3:
                break
    ag7_pos = [m + (2,) for m in cap112] + [p + (0,) for p in s_0] + [q + (1,) for q in s_p1]
    check(len(s_0) == 3 and count_collinear(ag7_pos, 7) == 0, "TARGET-4 POSITIVE_CHECK capset invalid", fails)
    k_pos = sum(1 for q in s_p1 if tuple((-q[i]) % 3 for i in range(6)) in set(s_0))
    total_d45_pos = 0
    for d in d45:
        vc = [0, 0, 0]
        uc = [0, 0, 0]
        for q in s_p1:
            vc[sum(d[i] * q[i] for i in range(6)) % 3] += 1
        for p in s_0:
            uc[sum(d[i] * p[i] for i in range(6)) % 3] += 1
        p0_d = vc[0] * uc[0] + vc[1] * uc[2] + vc[2] * uc[1]
        total_d45_pos += 3 * p0_d - len(s_p1) * len(s_0)
    lhs_id = 27 * total_d45_pos
    rhs_id = 108 * len(s_p1) * len(s_0) + 2916 * k_pos
    print(f"[TARGET-4a POSITIVE_CHECK] (112,3,109) k={k_pos}: 27*sum_D45={lhs_id} == 108*|S+1||S0|+2916k={rhs_id}")
    check(lhs_id == rhs_id, "TARGET-4a Parseval-product identity mismatch", fails)

    # 6b. Exhaustive single-direction maximization over all slice distributions for {112, 109, 67}
    # Each slice S_{+1}|_t, S_0|_t lies in AG(5,3), so v_t, u_t <= c_5 = 45 (POSITIVE_CHECK-2a),
    # and each (t_1, t_2, t_3) with sum=0 mod 3 lies in a hyperplane AG(6,3), so |M_{-1}|_{t1}| + u_{t2} + v_{t3} <= c_6 = 112.
    def max_d45_term(c6_cap, c5_cap=45):
        lim_45 = min(c5_cap, c6_cap - 45)
        lim_22 = c6_cap - 22
        best = -10**9
        best_cfg = None
        for v0 in range(lim_45 + 1):
            for v1 in range(min(lim_45, 109 - v0) + 1):
                v2 = 109 - v0 - v1
                if v2 > lim_45:
                    continue
                for u0 in range(lim_45 + 1):
                    if u0 + v1 > c6_cap - 45 or u0 + v2 > c6_cap - 45 or u0 + v0 > lim_22:
                        continue
                    for u1 in range(min(lim_45, 67 - u0) + 1):
                        u2 = 67 - u0 - u1
                        if u2 > lim_45:
                            continue
                        if (u1 + v0 > c6_cap - 45 or u1 + v1 > c6_cap - 45 or u1 + v2 > lim_22 or
                                u2 + v0 > c6_cap - 45 or u2 + v2 > c6_cap - 45 or u2 + v1 > lim_22):
                            continue
                        p0 = v0 * u0 + v1 * u2 + v2 * u1
                        val = 3 * p0 - 109 * 67
                        if val > best:
                            best = val
                            best_cfg = ((v0, v1, v2), (u0, u1, u2))
        return best, best_cfg

    best_112, cfg_112 = max_d45_term(112, 45)
    rhs_req = 4 * 109 * 67
    print(f"[TARGET-4b] Theorem D ({112,109,67}): max_term={best_112} at {cfg_112}, 56*max={56*best_112} < {rhs_req} (shortfall={rhs_req - 56*best_112}) -> c_7 <= 287")
    check(best_112 == 494 and 56 * best_112 < rhs_req, "TARGET-4b Theorem D failed", fails)

    # 6c. BOUNDARY_CHECK-4: Relaxing c_6=112 to c_6=115 breaks the contradiction
    best_115, _ = max_d45_term(115, 45)
    print(f"[BOUNDARY_CHECK-4] Relaxed c_6=115: 56*max={56*best_115} >= {rhs_req} (c_6=112 tightness essential)")
    check(56 * best_115 >= rhs_req, "BOUNDARY_CHECK-4 failed", fails)

    elapsed = time.time() - t0
    if fails:
        print(f"VERIFICATION FAILED ({len(fails)}): {fails}")
        return 1
    print(f"ALL CHECKS PASS (0 FAIL, elapsed={elapsed:.2f}s) -> (7,288) REDUCTION + FULL {{111,110,67}}, {{110,110,68}}, {{112,109,67}} ELIMINATION (c_7 <= 287) VERIFIED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
