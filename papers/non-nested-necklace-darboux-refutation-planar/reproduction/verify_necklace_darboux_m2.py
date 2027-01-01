#!/usr/bin/env python3
"""Exact Integer Verifier for Non-Nested Necklace Darboux and m=2 Dual-Tree Flips.
Target: Noga Alon, Zuzanna Grabarz, Jaroslaw Grytczuk, Marta Wieclawska (arXiv:2612.09956v1 [math.CO])
Non-Nested 2(t-1)-Cut Linear Darboux Refutation (all t>=3, m>=4), circular non-refutation check,
Sharp m*=3 Failure at t=3 (LIN4 & CIRC5), and m=2 Planar Dual-Tree Flip Theorem (all t>=1).
"""
import sys


def build_W(t, m):
    M = m - 1
    out = [1] * (m - 2) + [0] * (m + t - 3) + [M]
    for _ in range(t - 3):
        out.append(M)
        out.extend([1] * (m - 2))
    out.append(M)
    out.extend([1] * m)
    return out


def bundle_stats(C, b):
    su = 0
    mx = -1
    for idx in b:
        v = C[idx]
        su += v
        if v > mx:
            mx = v
    return su - mx, su


def gen_lin_3part(m, max_cuts):
    n = 3 * m
    parts = set()

    def rec_cuts(k, start, cur_cuts):
        if len(cur_cuts) == k:
            pts = [0] + cur_cuts + [n]
            segs = [list(range(pts[i], pts[i + 1])) for i in range(k + 1)]

            def rec_col(idx, used, cols, sz):
                if idx == k + 1:
                    if sz[0] == m and sz[1] == m and sz[2] == m:
                        bs = [[], [], []]
                        for s, c in zip(segs, cols):
                            bs[c].extend(s)
                        parts.add(tuple(sorted(tuple(sorted(x)) for x in bs)))
                    return
                sl = len(segs[idx])
                lim = used + 1 if used + 1 < 3 else 3
                for col in range(lim):
                    if idx > 0 and cols[-1] == col:
                        continue
                    if sz[col] + sl <= m:
                        sz[col] += sl
                        cols.append(col)
                        nu = col + 1 if col + 1 > used else used
                        rec_col(idx + 1, nu, cols, sz)
                        cols.pop()
                        sz[col] -= sl

            rec_col(0, 0, [], [0, 0, 0])
            return
        for pos in range(start, n - (k - len(cur_cuts)) + 1):
            cur_cuts.append(pos)
            rec_cuts(k, pos + 1, cur_cuts)
            cur_cuts.pop()

    for k in range(2, max_cuts + 1):
        rec_cuts(k, 1, [])
    return sorted(parts)


def gen_circ_3part(m, max_cuts):
    n = 3 * m
    parts = set()

    def rec_cuts(k, start, cur_cuts):
        if len(cur_cuts) == k:
            segs = []
            for i in range(k):
                a = cur_cuts[i]
                b = cur_cuts[(i + 1) % k]
                if a < b:
                    segs.append(list(range(a, b)))
                else:
                    segs.append(list(range(a, n)) + list(range(0, b)))

            def rec_col(idx, used, cols, sz):
                if idx == k:
                    if sz[0] == m and sz[1] == m and sz[2] == m:
                        bs = [[], [], []]
                        for s, c in zip(segs, cols):
                            bs[c].extend(s)
                        parts.add(tuple(sorted(tuple(sorted(x)) for x in bs)))
                    return
                sl = len(segs[idx])
                lim = used + 1 if used + 1 < 3 else 3
                for col in range(lim):
                    if idx > 0 and cols[-1] == col:
                        continue
                    if sz[col] + sl <= m:
                        sz[col] += sl
                        cols.append(col)
                        nu = col + 1 if col + 1 > used else used
                        rec_col(idx + 1, nu, cols, sz)
                        cols.pop()
                        sz[col] -= sl

            rec_col(0, 0, [], [0, 0, 0])
            return
        for pos in range(start, n - (k - len(cur_cuts)) + 1):
            cur_cuts.append(pos)
            rec_cuts(k, pos + 1, cur_cuts)
            cur_cuts.pop()

    for k in range(3, max_cuts + 1):
        rec_cuts(k, 0, [])
    return sorted(parts)


def check_gap(C, parts, q_lo, q_hi):
    L = 10 ** 9
    H = -1
    hits = 0
    for P in parts:
        lo = 0
        hi = 10 ** 9
        for b in P:
            el, su = bundle_stats(C, b)
            if el > lo:
                lo = el
            if su < hi:
                hi = su
        if lo < L:
            L = lo
        if hi > H:
            H = hi
        if lo <= q_lo and hi >= q_hi:
            hits += 1
    return L, H, hits


def check_W_closed_form_witnesses(t, m):
    W = build_W(t, m)
    n = t * m
    if len(W) != n:
        return False
    p1 = (m - 2) + (m + t - 3)
    # H witness (2t - 3 linear cuts, 2t - 2 circular cuts)
    colH = [-1] * n
    for i in range(n - m, n):
        colH[i] = 0
    for i in range(p1 - (m - 1), p1 + 1):
        colH[i] = 1
    for i in range(0, m - 1):
        colH[i] = 2
    colH[n - m - 1] = 2
    for j in range(t - 3):
        colH[m - 1 + j] = 3 + j
        st = p1 + 1 + j * (m - 1)
        for i in range(st, st + m - 1):
            colH[i] = 3 + j
    cutsH = 0
    for i in range(n - 1):
        if colH[i] != colH[i + 1]:
            cutsH += 1
    circ_cutsH = cutsH + (1 if colH[n - 1] != colH[0] else 0)
    if cutsH != 2 * t - 3 or circ_cutsH != 2 * t - 2:
        return False
    for k in range(t):
        idxs = [i for i in range(n) if colH[i] == k]
        if len(idxs) != m:
            return False
        _, su = bundle_stats(W, idxs)
        if su < m - 1:
            return False

    # L witness (2t - 2 linear cuts, 2t - 1 circular cuts)
    colL = [-1] * n
    for i in range(0, m):
        colL[i] = 0
    for j in range(t - 3):
        colL[m + j] = 3 + j
        st = p1 + 1 + j * (m - 1)
        for i in range(st, st + m - 1):
            colL[i] = 3 + j
    colL[m + t - 3] = 2
    for i in range(n - m - 1, n - 2):
        colL[i] = 2
    for i in range(m + t - 2, p1 + 1):
        colL[i] = 1
    for i in range(n - 2, n):
        colL[i] = 1
    cutsL = 0
    for i in range(n - 1):
        if colL[i] != colL[i + 1]:
            cutsL += 1
    circ_cutsL = cutsL + (1 if colL[n - 1] != colL[0] else 0)
    if cutsL != 2 * (t - 1) or circ_cutsL != 2 * t - 1:
        return False
    for k in range(t):
        idxs = [i for i in range(n) if colL[i] == k]
        if len(idxs) != m:
            return False
        el, _ = bundle_stats(W, idxs)
        if el > m - 2:
            return False
    return True


def is_noncrossing(M):
    k = len(M)
    for i in range(k):
        a, b = M[i]
        for j in range(i + 1, k):
            c, d = M[j]
            if (a < c and c < b and b < d) or (c < a and a < d and d < b):
                return False
    return True


def separates(e, a, b):
    x, y = e
    sa = 0 if (x < a[0] and a[0] < y) else 1
    sb = 0 if (x < b[0] and b[0] < y) else 1
    return sa != sb


def count_lin_cuts_m2(M, n):
    col = [0] * n
    for idx, (u, v) in enumerate(M):
        col[u] = idx
        col[v] = idx
    cuts = 0
    for i in range(n - 1):
        if col[i] != col[i + 1]:
            cuts += 1
    return cuts


def dual_tree_flip_m2(C, q, M_init):
    n = len(C)
    t = n // 2
    light_cnt = 0
    for x in C:
        if x <= q:
            light_cnt += 1
    if light_cnt < t:
        return False, -1
    M = [(u, v) if u < v else (v, u) for (u, v) in M_init]
    flips = 0
    while True:
        plus = []
        minus = []
        for i, (u, v) in enumerate(M):
            ch = (1 if C[u] > q else 0) + (1 if C[v] > q else 0) - 1
            if ch == 1:
                plus.append(i)
            elif ch == -1:
                minus.append(i)
        if not plus:
            if not is_noncrossing(M):
                return False, -1
            for u, v in M:
                if C[u] + C[v] < q:
                    return False, -1
                mn = C[u] if C[u] < C[v] else C[v]
                if mn > q:
                    return False, -1
            if count_lin_cuts_m2(M, n) > 2 * (t - 1):
                return False, -1
            return True, flips
        if not minus:
            return False, -1
        best_dist = 10 ** 9
        best_ip = -1
        best_im = -1
        best_seps = []
        for ip in plus:
            for im in minus:
                seps = []
                for k in range(t):
                    if k != ip and k != im and separates(M[k], M[ip], M[im]):
                        seps.append(k)
                if len(seps) < best_dist:
                    best_dist = len(seps)
                    best_ip = ip
                    best_im = im
                    best_seps = seps
        if best_dist == 0:
            target = best_im
        else:
            target = -1
            for k in best_seps:
                ok = True
                for j in best_seps:
                    if j != k and separates(M[j], M[best_ip], M[k]):
                        ok = False
                        break
                if ok:
                    target = k
                    break
            if target < 0:
                return False, -1
        pts = sorted([M[best_ip][0], M[best_ip][1], M[target][0], M[target][1]])
        c1a = (pts[0], pts[1])
        c1b = (pts[2], pts[3])
        c2a = (pts[0], pts[3])
        c2b = (pts[1], pts[2])
        if (M[best_ip] == c1a and M[target] == c1b) or (M[best_ip] == c1b and M[target] == c1a):
            M[best_ip] = c2a
            M[target] = c2b
        else:
            M[best_ip] = c1a
            M[target] = c1b
        flips += 1
        if flips > 500:
            return False, -1


def run_all(neg_mode):
    # T1: Exhaustive 4-cut linear Darboux gap on W_{3,4}, W_{3,5}, W_{3,6} + closed-form witnesses t=3..8, m=4..8
    p4_4 = gen_lin_3part(4, 4)
    p4_5 = gen_lin_3part(5, 4)
    p4_6 = gen_lin_3part(6, 4)
    W34 = build_W(3, 4)
    if neg_mode == 1:
        W34[2] = 1  # mutant breaks strict gap
    L4, H4, hit4 = check_gap(W34, p4_4, 2, 3)
    if not (L4 <= 2 and H4 >= 3 and hit4 == 0):
        sys.stderr.write("FAIL_T1_W34\n")
        return 1
    L5, H5, hit5 = check_gap(build_W(3, 5), p4_5, 3, 4)
    if not (L5 <= 3 and H5 >= 4 and hit5 == 0):
        sys.stderr.write("FAIL_T1_W35\n")
        return 1
    L6, H6, hit6 = check_gap(build_W(3, 6), p4_6, 4, 5)
    if not (L6 <= 4 and H6 >= 5 and hit6 == 0):
        sys.stderr.write("FAIL_T1_W36\n")
        return 1
    wit_checks = 0
    for t in range(3, 9):
        for m in range(4, 9):
            if not check_W_closed_form_witnesses(t, m):
                sys.stderr.write("FAIL_T1_CLOSED_FORM\n")
                return 1
            wit_checks += 1

    # T1b: Exhaustive circular <=4-cut check on W_{3,4}, W_{3,5}, W_{3,6} (no gap: L^circ = H^circ = m-1)
    pc4_4 = gen_circ_3part(4, 4)
    pc4_5 = gen_circ_3part(5, 4)
    pc4_6 = gen_circ_3part(6, 4)
    Lc4_4, Hc4_4, _ = check_gap(build_W(3, 4), pc4_4, 3, 3)
    Lc4_5, Hc4_5, _ = check_gap(build_W(3, 5), pc4_5, 4, 4)
    Lc4_6, Hc4_6, _ = check_gap(build_W(3, 6), pc4_6, 5, 5)
    if not (Lc4_4 == 3 and Hc4_4 == 3 and Lc4_5 == 4 and Hc4_5 == 4 and Lc4_6 == 5 and Hc4_6 == 5):
        sys.stderr.write("FAIL_T1_CIRC4\n")
        return 1

    # T2: Sharp m*=3 failure at t=3 (LIN4(3,3) and CIRC5(3,3), CIRC5(3,4))
    p4_3 = gen_lin_3part(3, 4)
    C_lin33 = [3, 3, 3, 1, 2, 0, 0, 1, 2]
    if neg_mode == 2:
        C_lin33[0] = 2
    Ll33, Hl33, hit_l33 = check_gap(C_lin33, p4_3, 3, 4)
    if not (Ll33 <= 3 and Hl33 >= 4 and hit_l33 == 0):
        sys.stderr.write("FAIL_T2_LIN4_33\n")
        return 1

    pc5_3 = gen_circ_3part(3, 5)
    C_c53 = [0, 2, 3, 5, 6, 4, 1, 0, 2]
    if neg_mode == 3:
        C_c53[4] = 0
    Lc53, Hc53, hit_c53 = check_gap(C_c53, pc5_3, 4, 5)
    if not (Lc53 <= 4 and Hc53 >= 5 and hit_c53 == 0):
        sys.stderr.write("FAIL_T2_CIRC5_33\n")
        return 1

    pc5_4 = gen_circ_3part(4, 5)
    C_c54 = [2, 0, 1, 4, 6, 6, 6, 6, 3, 2, 6, 0]
    Lc54, Hc54, hit_c54 = check_gap(C_c54, pc5_4, 10, 11)
    if not (Lc54 <= 10 and Hc54 >= 11 and hit_c54 == 0):
        sys.stderr.write("FAIL_T2_CIRC5_34\n")
        return 1

    # T3: Planar Dual-Tree Flip Theorem for m=2 across t=2..10 (20 deterministic LCG instances each = 180 total)
    state = 20261228

    def next_u32():
        nonlocal state
        state = (1103515245 * state + 12345) % 2147483648
        return state

    m2_instances = 0
    m2_total_flips = 0
    for t in range(2, 11):
        n = 2 * t
        for trial in range(20):
            ring = list(range(n))
            M_init = []
            while ring:
                L_r = len(ring)
                p = next_u32() % L_r
                u = ring[p]
                v = ring[(p + 1) % L_r]
                M_init.append((u, v) if u < v else (v, u))
                if p + 1 < L_r:
                    ring = ring[:p] + ring[p + 2:]
                else:
                    ring = ring[1:-1]
            C_val = [next_u32() % 41 for _ in range(n)]
            min_s = 10 ** 9
            for u, v in M_init:
                if C_val[u] + C_val[v] < min_s:
                    min_s = C_val[u] + C_val[v]
            sorted_C = sorted(C_val)
            lo_q = sorted_C[t - 1]
            if lo_q > min_s:
                q_val = lo_q
                for u, v in M_init:
                    if C_val[u] + C_val[v] < q_val:
                        C_val[v] += q_val - (C_val[u] + C_val[v])
            else:
                q_val = (lo_q + min_s) // 2
            if neg_mode == 4 and t == 3 and trial == 0:
                C_val = [q_val + 10] * n
            ok, fl = dual_tree_flip_m2(C_val, q_val, M_init)
            if not ok:
                sys.stderr.write("FAIL_T3_M2_FLIP\n")
                return 1
            m2_instances += 1
            m2_total_flips += fl

    # T4: Exact 5-cut linear repair and 10 single-bead boundary mutant collapses on W_{3,4}
    W34_clean = build_W(3, 4)
    p5_4 = gen_lin_3part(4, 5)
    L5r, H5r, hit5r = check_gap(W34_clean, p5_4, 2, 3)
    if not (L5r <= 2 and H5r >= 3 and hit5r > 0):
        sys.stderr.write("FAIL_T4_5CUT_REPAIR\n")
        return 1
    mutant_specs = [
        (0, 0), (1, 0), (2, 1), (3, 1), (6, 0),
        (7, 0), (8, 0), (9, 0), (10, 0), (11, 0),
    ]
    mutant_pass = 0
    for idx, nv in mutant_specs:
        M = list(W34_clean)
        M[idx] = nv
        Lm, Hm, hm = check_gap(M, p4_4, 2, 3)
        if not (Lm <= 2 and Hm >= 3 and hm > 0):
            sys.stderr.write("FAIL_T4_MUTANT\n")
            return 1
        mutant_pass += 1

    print("ALL_CHECKS_PASSED")
    print(f"T1_LIN4_PARTS={len(p4_4)},{len(p4_5)},{len(p4_6)}")
    print(f"T1_W_CLOSED_FORM_PAIRS={wit_checks}")
    print(f"T1_CIRC4_W={len(pc4_4)}:{Lc4_4}:{Hc4_4},{len(pc4_5)}:{Lc4_5}:{Hc4_5},{len(pc4_6)}:{Lc4_6}:{Hc4_6}")
    print(f"T2_LIN4_33={len(p4_3)}:{Ll33}:{Hl33}:{hit_l33}")
    print(f"T2_CIRC5_33={len(pc5_3)}:{Lc53}:{Hc53}:{hit_c53}")
    print(f"T2_CIRC5_34={len(pc5_4)}:{Lc54}:{Hc54}:{hit_c54}")
    print(f"T3_M2_INSTANCES={m2_instances}")
    print(f"T3_M2_TOTAL_FLIPS={m2_total_flips}")
    print(f"T4_W34_5CUT_HITS={hit5r}")
    print(f"T4_W34_MUTANT_COLLAPSES={mutant_pass}")
    return 0


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative" and args[1] in ("1", "2", "3", "4"):
        neg_mode = int(args[1])
    elif len(args) != 0:
        sys.stderr.write("BAD_ARGS\n")
        sys.exit(2)
    sys.exit(run_all(neg_mode))


if __name__ == "__main__":
    main()
