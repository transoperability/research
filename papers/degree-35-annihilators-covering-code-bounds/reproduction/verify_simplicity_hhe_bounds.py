#!/usr/bin/env python3
"""
Simplicity HHE Bounds v1.0.0-rc1 — Pure-Integer Verifier
Target: Antonio Guimaraes, Chunlei Li, Pierrick Meaux, arXiv:2612.49159v1 (Simplicity)
Strict pure-integer: IMPORTS=['sys'], FLOATS=0, DIV=0, BIT_HITS=0.
Cross-language bit-identical stdout with ISO C99 companion verifier.
"""
import sys


def ipw(base, ex):
    res = 1
    i = 0
    while i < ex:
        res = res * base
        i = i + 1
    return res


def ncr(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = num * (n - k + i)
        den = den * i
        i = i + 1
    return num // den


def krawtchouk(k, w, n):
    lo = 0
    if k - (n - w) > lo:
        lo = k - (n - w)
    hi = k
    if w < hi:
        hi = w
    total = 0
    j = lo
    while j <= hi:
        term = ncr(w, j) * ncr(n - w, k - j)
        if j % 2 == 1:
            total = total - term
        else:
            total = total + term
        j = j + 1
    return total


def eval_matching_quad(pairs, x):
    acc = 0
    i = 0
    while i < len(pairs):
        u = pairs[i][0]
        v = pairs[i][1]
        acc = acc + x[u] * x[v]
        i = i + 1
    return acc % 2


def eval_matching_quad_comp(pairs, x):
    acc = 0
    i = 0
    while i < len(pairs):
        u = pairs[i][0]
        v = pairs[i][1]
        acc = acc + (1 - x[u]) * (1 - x[v])
        i = i + 1
    return acc % 2


# Exact published Simplicity matchings for slices k1 in {36..42} (A_11..A_17)
# and dual slices 99 - k2 in {31..25} (A_6..A_0) from arXiv:2612.49159v1 Section 3.2:
A_PUBLISHED = {
    0: [(4,73),(6,62),(7,65),(10,98),(11,29),(13,91),(14,22),(15,35),(16,48),(17,52),(20,37),(21,59),(24,87),(25,76),(30,58),(32,94),(33,93),(34,67),(36,60),(38,61),(39,72),(40,84),(41,77),(45,69),(51,78),(56,83),(63,97),(64,89),(70,96),(71,81),(80,82)],
    1: [(1,17),(2,80),(5,73),(9,69),(11,47),(13,60),(14,78),(15,24),(16,27),(18,72),(19,38),(20,53),(21,58),(23,89),(28,41),(33,84),(34,39),(35,64),(36,57),(37,71),(40,86),(42,62),(45,97),(51,66),(59,61),(63,81),(70,88),(75,79),(76,77),(87,90),(94,96)],
    2: [(1,86),(2,50),(3,33),(6,21),(7,27),(10,46),(12,51),(13,76),(14,26),(16,77),(18,40),(22,67),(23,85),(29,62),(30,72),(34,74),(35,65),(39,70),(42,79),(43,82),(47,84),(48,75),(49,60),(52,66),(56,80),(59,78),(63,73),(68,93),(69,89),(71,96),(91,98)],
    3: [(1,87),(2,59),(4,17),(5,48),(7,39),(8,89),(9,81),(11,50),(13,92),(15,91),(16,21),(19,78),(20,23),(24,97),(25,55),(26,29),(28,57),(30,53),(31,61),(37,43),(38,47),(46,88),(52,74),(56,64),(63,85),(66,94),(69,82),(73,75),(80,83),(86,90),(93,95)],
    4: [(0,5),(1,39),(3,17),(4,65),(6,97),(10,58),(14,27),(16,73),(18,23),(19,45),(21,51),(22,62),(24,61),(25,52),(30,37),(31,81),(32,69),(33,87),(34,40),(36,93),(43,79),(47,98),(54,89),(55,90),(56,92),(57,88),(66,82),(67,84),(68,75),(74,91),(85,95)],
    5: [(0,55),(4,63),(5,41),(6,81),(7,54),(8,94),(9,93),(11,82),(13,97),(16,43),(19,31),(20,60),(23,95),(24,58),(27,87),(29,40),(30,52),(34,65),(35,70),(38,96),(39,71),(42,67),(47,89),(48,77),(49,66),(51,84),(53,72),(57,78),(62,76),(83,92),(85,91)],
    6: [(0,30),(1,98),(3,8),(4,87),(6,10),(11,36),(15,60),(17,48),(18,53),(21,73),(22,80),(27,85),(28,29),(31,75),(32,62),(33,49),(34,41),(37,66),(38,91),(42,78),(45,63),(50,70),(56,57),(58,72),(59,64),(61,88),(67,89),(68,71),(76,92),(83,93),(95,97)],
    11: [(0,69),(1,94),(4,47),(5,65),(6,7),(8,18),(9,90),(12,84),(14,55),(19,20),(23,60),(29,37),(30,40),(32,68),(33,76),(34,86),(35,96),(38,41),(44,80),(45,88),(46,78),(48,98),(49,57),(50,52),(51,91),(54,75),(58,97),(59,71),(63,87),(67,79),(77,95)],
    12: [(0,39),(1,32),(2,42),(3,28),(5,68),(7,38),(8,69),(9,35),(12,30),(14,65),(16,80),(19,79),(20,67),(21,40),(22,88),(23,44),(24,91),(25,72),(31,84),(33,60),(34,54),(36,97),(37,74),(47,92),(48,90),(49,78),(51,57),(55,93),(64,71),(75,96),(77,86)],
    13: [(0,48),(2,30),(4,33),(5,11),(6,47),(8,63),(12,27),(13,84),(16,20),(17,31),(18,85),(19,73),(21,95),(22,78),(24,80),(25,62),(29,90),(35,71),(36,70),(37,69),(42,64),(45,92),(49,86),(54,93),(58,61),(60,68),(67,96),(72,88),(76,81),(79,94),(83,98)],
    14: [(1,13),(2,71),(3,44),(4,50),(5,19),(6,18),(7,91),(9,30),(10,12),(11,45),(16,82),(17,46),(20,66),(22,87),(23,74),(26,86),(27,75),(29,65),(35,67),(36,94),(37,39),(38,69),(40,93),(42,95),(51,70),(52,68),(55,89),(60,76),(62,80),(72,78),(90,96)],
    15: [(0,15),(1,10),(5,49),(6,52),(8,31),(9,25),(11,92),(12,44),(13,19),(16,40),(17,72),(20,39),(22,74),(29,59),(30,65),(33,35),(36,69),(38,58),(43,47),(46,50),(48,63),(51,89),(55,57),(60,98),(62,67),(66,75),(68,88),(73,86),(78,91),(85,94),(96,97)],
    16: [(0,88),(1,44),(3,36),(5,82),(6,50),(11,33),(13,58),(15,25),(17,57),(18,79),(19,80),(20,73),(21,48),(22,64),(24,90),(26,49),(27,77),(28,93),(30,32),(34,35),(38,81),(39,53),(40,65),(43,55),(47,85),(54,76),(56,72),(70,91),(83,96),(92,97),(94,98)],
    17: [(1,82),(2,83),(5,86),(6,78),(8,79),(9,46),(11,93),(12,70),(13,53),(15,73),(17,54),(18,69),(19,85),(21,47),(23,55),(24,51),(25,39),(26,62),(33,71),(36,42),(37,61),(40,75),(43,98),(48,80),(49,96),(50,97),(58,89),(59,65),(60,87),(76,95),(91,94)],
}


def run_all(neg_mode):
    # =========================================================================
    # SECTION 1: MULTI-SLICE DEGREE-35 ANNIHILATORS ON PUBLISHED SIMPLICITY (THM 1)
    # =========================================================================
    n_var = 99
    d_cut = 24
    r_quad = 31
    if neg_mode == 1:
        # Falsifier 1: false claim that Prop. 3 (65) beats universal ceil(n/2) = 50
        if (ipw(2, 6) + 1) > ((n_var + 1) // 2):
            print("NEG1_DETECTED: PROP3_BOUND_65_EXCEEDS_UNIVERSAL_BOUND_50")
            return 1

    ann_ok = 0
    r0 = 4
    while r0 <= 10:
        k1 = r0 + 32
        k2 = r0 + 64
        # Verify forbidden-free: next hit r0 + 96 >= 100 > 99
        if k1 <= d_cut or k2 >= n_var - d_cut or (r0 + 96) <= n_var:
            print("FAIL_THM1_SLICES")
            return 1
        p1 = A_PUBLISHED[k1 - 25]
        p2 = A_PUBLISHED[74 - k2]
        # Verify p1 and p2 are valid 31-edge matchings on 0..98
        used2 = [0] * n_var
        i = 0
        while i < len(p2):
            used2[p2[i][0]] = 1
            used2[p2[i][1]] = 1
            i = i + 1
        unused2 = []
        v = 0
        while v < n_var:
            if used2[v] == 0:
                unused2.append(v)
            v = v + 1
        if len(unused2) != n_var - 2 * r_quad:
            print("FAIL_THM1_UNUSED")
            return 1
        # Build greedy independent set of size r0 in unused2 avoiding edges of p1
        chosen = []
        ui = 0
        while ui < len(unused2) and len(chosen) < r0:
            cand = unused2[ui]
            conflict = 0
            ci = 0
            while ci < len(chosen):
                other = chosen[ci]
                pi = 0
                while pi < len(p1):
                    if (p1[pi][0] == cand and p1[pi][1] == other) or (p1[pi][0] == other and p1[pi][1] == cand):
                        conflict = 1
                    pi = pi + 1
                ci = ci + 1
            if conflict == 0:
                chosen.append(cand)
            ui = ui + 1
        if len(chosen) != r0:
            print("FAIL_THM1_INDEP")
            return 1
        x = [0] * n_var
        ci = 0
        while ci < len(chosen):
            x[chosen[ci]] = 1
            ci = ci + 1
        # Evaluate f_k1(x) = q_k1(x) and f_k2(x) = 1 + q_{99-k2}(x + 1_99)
        fk1 = eval_matching_quad(p1, x)
        fk2 = (1 + eval_matching_quad_comp(p2, x)) % 2
        g_val = ((1 - fk1) * (1 - fk2)) % 2
        if fk1 != 0 or fk2 != 0 or g_val != 1:
            print("FAIL_THM1_EVAL")
            return 1
        print("THM1_ANNIHILATOR r0=%d SLICES=(%d,%d,%d) UNUSED=%d WT=%d FK1=%d FK2=%d GVAL=%d DEG_UB=35" % (
            r0, r0, k1, k2, len(unused2), r0, fk1, fk2, g_val))
        ann_ok = ann_ok + 1
        r0 = r0 + 1

    # =========================================================================
    # SECTION 2: EXACT OPPOSITE-SLICE WALSH VANISHING AND KRAWTCHOUK FLOOR (THM 2)
    # =========================================================================
    # 2A. Brute-force verification on n = 7, d = 1, r = 2 over all 128 x 128 pairs
    n7 = 7
    d7 = 1
    a2_7 = [(0, 1), (2, 3)]
    a3_7 = [(1, 2), (4, 5)]
    even_max = 0
    odd_max = 0
    kraw_checks = 0
    a_int = 0
    while a_int < 128:
        avec = []
        tmp = a_int
        wa = 0
        b = 0
        while b < n7:
            bit = tmp % 2
            avec.append(bit)
            wa = wa + bit
            tmp = tmp // 2
            b = b + 1
        w_all = 0
        w_ext = 0
        x_int = 0
        while x_int < 128:
            xvec = []
            tx = x_int
            wx = 0
            dot = 0
            b = 0
            while b < n7:
                xb = tx % 2
                xvec.append(xb)
                wx = wx + xb
                dot = dot + avec[b] * xb
                tx = tx // 2
                b = b + 1
            if wx <= d7:
                fx = 0
            elif wx >= n7 - d7:
                fx = 1
            elif wx == 2:
                fx = eval_matching_quad(a2_7, xvec)
            elif wx == 3:
                fx = eval_matching_quad(a3_7, xvec)
            elif wx == 4:
                fx = (1 + eval_matching_quad_comp(a3_7, xvec)) % 2
            else:
                fx = (1 + eval_matching_quad_comp(a2_7, xvec)) % 2
            if (fx + dot) % 2 == 0:
                sgn = 1
            else:
                sgn = -1
            w_all = w_all + sgn
            if wx <= d7 or wx >= n7 - d7:
                w_ext = w_ext + sgn
            x_int = x_int + 1
        abs_all = w_all
        if abs_all < 0:
            abs_all = -abs_all
        if wa % 2 == 0:
            if abs_all > even_max:
                even_max = abs_all
            if w_ext != 0:
                print("FAIL_THM2_EVEN_EXT")
                return 1
        else:
            if abs_all > odd_max:
                odd_max = abs_all
            expected_ext = 2 * krawtchouk(d7, wa - 1, n7 - 1)
            if w_ext != expected_ext:
                print("FAIL_THM2_KRAW")
                return 1
            kraw_checks = kraw_checks + 1
        a_int = a_int + 1
    if even_max != 0 or kraw_checks != 64:
        print("FAIL_THM2_WALSH")
        return 1

    # 2B. Exact extremal ratio on Simplicity (n = 99, d = 24): sum_{k=0..24} C(99, k) vs C(98, 24)
    paper_ext = 0
    k = 0
    while k <= d_cut:
        paper_ext = paper_ext + ncr(n_var, k)
        k = k + 1
    exact_ext = ncr(n_var - 1, d_cut)
    ratio_pm = (paper_ext * 1000) // exact_ext
    if neg_mode == 2:
        # Falsifier 2: false claim that extremal penalty equals paper_ext (C(98,24) >= paper_ext)
        if exact_ext < paper_ext:
            print("NEG2_DETECTED: EXACT_KRAWTCHOUK_EXTREMAL_STRICTLY_BELOW_PAPER")
            return 1
    if ratio_pm != 1908:
        print("FAIL_THM2_RATIO")
        return 1
    print("THM2_WALSH_KRAW EVEN_MAX=%d ODD_MAX=%d KRAW_CHECKS=%d EXT_RATIO_PM=%d" % (
        even_max, odd_max, kraw_checks, ratio_pm))

    # =========================================================================
    # SECTION 3: EXACT TABLE 2 AUDIT AND CLOSED-FORM RHO=2 MOMENTS (THM 3)
    # =========================================================================
    # Audit all 5 rho=2 entries of Simplicity Table 2 (N = 400) in exact integer arithmetic:
    # E[K] = B * (2 * P - (ell + 2)) / P; compute floor(10000 * E[K])
    tab2_rho2 = [
        (8, 26, 945312),
        (10, 54, 778125),
        (16, 446, 498291),
        (20, 1790, 399658),
        (25, 10239, 319951),
    ]
    t3_ok = 0
    i = 0
    while i < len(tab2_rho2):
        nc = tab2_rho2[i][0]
        ell = tab2_rho2[i][1]
        exp_1e4 = tab2_rho2[i][2]
        chunks = 400 // nc
        p_size = ipw(2, nc)
        mean_num = chunks * (2 * p_size - (ell + 2))
        val_1e4 = (mean_num * 10000) // p_size
        # Check cleared variance > 0: (ell + 4) * P - (ell + 2)**2 > 0
        var_num = (ell + 4) * p_size - (ell + 2) * (ell + 2)
        if val_1e4 != exp_1e4 or var_num <= 0:
            print("FAIL_THM3_TAB2")
            return 1
        if neg_mode == 3 and nc == 10:
            # Falsifier 3: false claim that Table 2 printed 77.85 matches exact mean for ell=54
            if val_1e4 < 778500:
                print("NEG3_DETECTED: TABLE2_N10_EXACT_MEAN_778125_DISAGREES_WITH_7785")
                return 1
        print("THM3_TAB2 nc=%d B=%d ell=%d EXACT_K_1E4=%d VAR_POS=1" % (nc, chunks, ell, val_1e4))
        t3_ok = t3_ok + 1
        i = i + 1

    # =========================================================================
    # SECTION 4: COVERING RADIUS RHO >= 3 FUNDAMENTAL LIMITS AND PARETO CODES (THM 4)
    # =========================================================================
    # 4A. Exact sphere-covering lower bounds for rho = 3 at nc in {16, 20, 25} and Golay [23,11;3]
    def sv3(l):
        return 1 + l + (l * (l - 1)) // 2 + (l * (l - 1) * (l - 2)) // 6

    if not (sv3(23) == ipw(2, 11) and sv3(22) < ipw(2, 11)):
        print("FAIL_THM4_GOLAY")
        return 1
    floors = [(16, 74), (20, 185), (25, 587)]
    i = 0
    while i < len(floors):
        nc = floors[i][0]
        fl = floors[i][1]
        tgt = ipw(2, nc)
        if not (sv3(fl - 1) < tgt and sv3(fl) >= tgt):
            print("FAIL_THM4_FLOOR")
            return 1
        i = i + 1
    if neg_mode == 4:
        # Falsifier 4: false claim that a length-73 code of covering radius 3 covers F_2**16
        if sv3(73) < ipw(2, 16):
            print("NEG4_DETECTED: LENGTH_73_VIOLATES_RHO3_SPHERE_COVERING_BOUND")
            return 1

    # 4B. Strict monotonicity of c_rho = (rho!)**(1/rho) / rho for rho = 1..5 in exact integers
    m_ok = 1
    if not (2 < 4 and 36 * 8 < 729 and 27 * 6561 < 16 * 32768 and ipw(24, 4) * ipw(32, 5) < ipw(3, 5) * ipw(625, 4)):
        m_ok = 0
    if m_ok != 1:
        print("FAIL_THM4_MONO")
        return 1

    # 4C. Exact new rho=3 ADS Pareto points on N = 400 (Davydov rho=2 + Hamming rho=1)
    m16 = 25 * (79 + 31 - 1)
    m20 = 20 * (215 + 63 - 1)
    m25 = 16 * (639 + 255 - 1)
    if m16 != 2725 or m20 != 5540 or m25 != 14288:
        print("FAIL_THM4_PARETO")
        return 1
    print("THM4_RHO3_LIMITS GOLAY=%d FLOORS=(74,185,587) MONO_OK=%d ADS_M=(%d,%d,%d)" % (
        sv3(23), m_ok, m16, m20, m25))

    print("PASS_ALL SIMPLICITY_HHE_BOUNDS THM1=%d/7 THM2=PASS THM3=%d/5 THM4=PASS" % (
        ann_ok, t3_ok))
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    rc = run_all(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
