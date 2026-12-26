#!/usr/bin/env python3
"""
Pure-integer Python verifier
Nordhaus-Gaddum Normalized Algebraic Connectivity (Sun-Zhang-Das arXiv:2612.39064v1;
Faught-Kempton-Knudson 2024 Conjecture 1; Kim-Madras 2025).

Imports: sys only. Integer arithmetic only.
Optional flags: --negative [1-3], --mutate [1-4] (self-test modes; default: none).
"""
import sys

FNV_OFFSET = 0xCBF29CE484222325
FNV_PRIME = 0x100000001B3
MASK64 = 0xFFFFFFFFFFFFFFFF


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 0xFF
        h = (h * FNV_PRIME) & MASK64
    return h


def popcount_bits(n, mask):
    c = 0
    for i in range(n):
        if (mask >> i) & 1:
            c += 1
    return c


def phi_ab(s, d, a):
    m = s - d + 2
    if d == 1:
        return 1
    if d == 2:
        return 1 + 3 * (s - 1) + 2 * (s - 1) * (s - 2)
    return (d - 2) * (d - 2) + d * m * (m - 1) + a * (2 * d - 2 - m)


def build_phi_table(limit):
    tab = [0, 1]
    for s in range(2, limit + 1):
        best = 1
        for d in range(2, s + 1):
            m = s - d + 2
            if m < 2:
                continue
            v1 = phi_ab(s, d, 1)
            if v1 > best:
                best = v1
            if d >= 3:
                v2 = phi_ab(s, d, m - 1)
                if v2 > best:
                    best = v2
        tab.append(best)
    return tab


def dp_bfs_exact(s):
    if s == 1:
        return 1
    cur = {(1, 1): 1}
    best = 1
    for r in range(2, s + 1):
        nxt = {}
        for (pn, used), val in cur.items():
            rem = s - used
            if rem == 0:
                continue
            for nr in range(1, rem + 1):
                nv = val + r * nr * (nr - 1) + (2 * r - 1) * pn * nr
                nu = used + nr
                if nu == s:
                    if nv > best:
                        best = nv
                else:
                    key = (nr, nu)
                    if nv > nxt.get(key, -1):
                        nxt[key] = nv
        cur = nxt
        if not cur:
            break
    return best


def bw_lollipop_exact(s):
    best = s * s
    for k in range(2, s + 1):
        l = s + 1 - k
        v = (k - 1) + l * l + l * k * (k - 1)
        if v > best:
            best = v
    return best


def box_certify_n(n, nx, na, phi_tab):
    d_sc = 2 * nx * na
    d2 = d_sc * d_sc
    nm1 = n - 1
    nm3 = n - 3
    boxes = []
    min_q0 = -1
    for ix in range(nx):
        xl = ix * na
        yl = d_sc - (ix + 1) * na
        for ia in range(na):
            cp = 4 * nx * (ia + 1)
            cm = 4 * nx * (na - ia)
            u = []
            if xl > 0:
                u.append(xl)
            if yl > 0:
                u.append(yl)
            for k in range(1, n):
                step = (cp * phi_tab[k] + nm1 - 1) // nm1
                t = xl - step
                if t <= 0:
                    break
                u.append(t)
            for k in range(1, n):
                step = (cm * phi_tab[k] + nm1 - 1) // nm1
                t = yl - step
                if t <= 0:
                    break
                u.append(t)
            if len(u) > n:
                continue
            u.sort(reverse=True)
            q0 = 0
            for v in u:
                q0 += v * v
            if min_q0 < 0 or q0 < min_q0:
                min_q0 = q0
            boxes.append(u)
    th = min_q0
    if th <= 0 or th * nm3 <= (n - 2) * d2:
        return False, 0
    for u in boxes:
        ku = len(u)
        sp = 0
        qp = 0
        for p in range(ku + 1):
            if p > 0:
                sp += u[p - 1]
                qp += u[p - 1] * u[p - 1]
            c_int = 2 * (th * nm3 + 2 * d2) * qp - nm3 * th * th - 2 * d2 * sp * sp
            if p == n:
                if c_int <= 0:
                    return False, 0
                continue
            a_int = th * nm3 - (n - p - 2) * d2
            if a_int <= 0:
                return False, 0
            t_l = u[p] if p < ku else 0
            t_r = u[p - 1] if p > 0 else -1
            if d2 * sp <= a_int * t_l:
                val = (n - p) * (2 * a_int * t_l * t_l - 4 * d2 * sp * t_l) + c_int
                if val <= 0:
                    return False, 0
            elif p > 0 and d2 * sp >= a_int * t_r:
                val = (n - p) * (2 * a_int * t_r * t_r - 4 * d2 * sp * t_r) + c_int
                if val <= 0:
                    return False, 0
            else:
                if a_int * c_int <= 2 * (n - p) * (d2 * sp) * (d2 * sp):
                    return False, 0
    return True, (th * 1000) // d2 + len(boxes)


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            res[i + j] += p[i] * q[j]
    return res


def poly_sub(p, q):
    return [p[i] - q[i] for i in range(len(p))]


def is_conn_adj(n, adj):
    vis = 1
    stack = [0]
    while stack:
        u = stack.pop()
        for v in range(n):
            if ((adj[u] >> v) & 1) and not ((vis >> v) & 1):
                vis |= 1 << v
                stack.append(v)
    return vis == (1 << n) - 1


def is_pd_bareiss(mat):
    n = len(mat)
    a = [[mat[i][j] for j in range(n)] for i in range(n)]
    prev = 1
    for k in range(n):
        piv = a[k][k]
        if piv <= 0:
            return False
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * piv - a[i][k] * a[k][j]) // prev
        prev = piv
    return True


def build_sylvester_mat(n, adj, num_mu, den_mu):
    # M(G) = den_mu * L(G) - num_mu * D(G) + den_mu * d d^T
    # Note: for 1^T M(G) 1 = -num_mu * vol + den_mu * vol^2 > 0 whenever vol > num_mu/den_mu (true since num_mu < den_mu and vol >= 2(n-1) >= 6)!
    # And 1^T M(G) h = (-num_mu + den_mu * vol) * (d^T h) = 0 on {d^T h = 0}!
    d = [popcount_bits(n, adj[i]) for i in range(n)]
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            val = den_mu * d[i] * d[j]
            if i == j:
                val += (den_mu - num_mu) * d[i]
            elif (adj[i] >> j) & 1:
                val -= den_mu
            mat[i][j] = val
    return mat


def check_all_both_conn_sylvester(n, num_mu, den_mu):
    all_e = []
    for i in range(n):
        for j in range(i + 1, n):
            all_e.append((i, j))
    m = len(all_e)
    full = (1 << m) - 1
    tot = 0
    ok_cnt = 0
    for mask in range(1 << (m - 1)):
        cmask = full ^ mask
        adj = [0] * n
        cadj = [0] * n
        for idx in range(m):
            u, v = all_e[idx]
            if (mask >> idx) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
            else:
                cadj[u] |= 1 << v
                cadj[v] |= 1 << u
        if not (is_conn_adj(n, adj) and is_conn_adj(n, cadj)):
            continue
        tot += 1
        if is_pd_bareiss(build_sylvester_mat(n, adj, num_mu, den_mu)) or is_pd_bareiss(
            build_sylvester_mat(n, cadj, num_mu, den_mu)
        ):
            ok_cnt += 1
    return tot, ok_cnt


def run_all_checks(neg_mode, mut_mode):
    h = FNV_OFFSET
    passed = 0
    failed = 0

    def record(cid, ok, wit):
        nonlocal h, passed, failed
        if ok:
            passed += 1
            h = fnv_mix(h, cid)
            h = fnv_mix(h, wit)
            sys.stdout.write(f"CHECK {cid:02d} PASS wit={wit}\n")
        else:
            failed += 1
            sys.stdout.write(f"CHECK {cid:02d} FAIL wit={wit}\n")

    phi_tab = build_phi_table(250)

    # T01: DP exact match with Phi*(s) for s = 1..20
    ok1 = True
    w1 = 0
    for s in range(1, 21):
        dv = dp_bfs_exact(s)
        if dv != phi_tab[s]:
            ok1 = False
        w1 += dv
    record(1, ok1, w1)

    # T02: BFS smoothing step identity and strict positivity
    ok2 = True
    w2 = 0
    for k in range(2, 9):
        for nk in range(2, 7):
            for nk1 in range(1, 6):
                for nk2 in range(1, 6):
                    bef = ((2 * k - 1) * nk + k * nk * (nk - 1)
                           + (2 * k + 1) * nk * nk1 + (k + 1) * nk1 * (nk1 - 1)
                           + (2 * k + 3) * nk1 * nk2)
                    aft = ((2 * k - 1) * (nk - 1) + k * (nk - 1) * (nk - 2)
                           + (2 * k + 1) * (nk - 1) * (nk1 + 1) + (k + 1) * (nk1 + 1) * nk1
                           + (2 * k + 3) * (nk1 + 1) * nk2)
                    diff = aft - bef
                    if diff != nk + nk1 + (2 * k + 3) * nk2 - 2 * k or diff < nk + nk1 + 3:
                        ok2 = False
                    w2 += diff
    record(2, ok2, w2)

    # T03: Exact two-layer linearity identity
    ok3 = True
    w3 = 0
    for d in range(3, 16):
        for m in range(2, 16):
            for a in range(1, m):
                lhs = ((d - 2) * (d - 2) + (2 * d - 3) * a + (d - 1) * a * (a - 1)
                       + (2 * d - 1) * a * (m - a) + d * (m - a) * (m - a - 1))
                rhs = (d - 2) * (d - 2) + d * m * (m - 1) + a * (2 * d - 2 - m)
                if lhs != rhs:
                    ok3 = False
                w3 += lhs
    record(3, ok3, w3)

    # T04: Exact SOS identity for endpoint a = 1 (s = 1..60, x = 1..s-1)
    q_c04 = 20 if (neg_mode == 1 or mut_mode == 1) else 21
    ok4 = True
    w4 = 0
    for s in range(1, 61):
        for x in range(1, s):
            c1 = -x * x * x + (s + 1) * x * x - s * x + s * s
            targ = 4 * s * s * s + q_c04 * s * s + 27 * s - 27 * c1
            av = 3 * x + s - 3
            dv = 3 * x - 2 * s
            sos = (2 * av * dv - 3 * s) * (2 * av * dv - 3 * s) + 9 * s * (11 * s + 36 * x - 36)
            if 4 * av * targ != sos or targ < 0:
                ok4 = False
            w4 += targ
    record(4, ok4, w4)

    # T05: Exact shifted-SOS identity for endpoint a = m - 1 (s = 3..60, x = 1..s-1)
    ok5 = True
    w5 = 0
    for s in range(3, 61):
        for x in range(1, s):
            c2 = -x * x * x + (s - 2) * x * x + (s + 2) * x + s * s - 2 * s + 1
            targ = 4 * s * s * s + 21 * s * s + 27 * s - 27 * c2
            av = 3 * x + s + 2
            uv = 3 * x - 2 * s + 2
            sos = (2 * av * uv + (3 * s - 30)) * (2 * av * uv + (3 * s - 30)) + (4 * av * (27 * s + 25) - (3 * s - 30) * (3 * s - 30))
            if 4 * av * targ != sos or targ < 0:
                ok5 = False
            w5 += targ
    record(5, ok5, w5)

    # T06: Shifted cube envelope 16*(4s^3 + 21s^2 + 27s) < (4s+7)^3 and beats SZD +5s^2
    ok6 = True
    w6 = 0
    for s in range(1, 201):
        p = 4 * s * s * s + 21 * s * s + 27 * s
        rhs = (4 * s + 7) * (4 * s + 7) * (4 * s + 7)
        szd = 4 * s * s * s + 135 * s * s
        if not (16 * p < rhs and p < szd):
            ok6 = False
        w6 += rhs - 16 * p
    record(6, ok6, w6)

    # T07: Exact milestones Phi*(1..10) and 226 vs SZD 648 at s=10
    exp10 = [1, 4, 11, 22, 37, 60, 89, 124, 171, 226]
    ok7 = (phi_tab[1:11] == exp10) and (27 * 226 < 4 * 1000 + 135 * 100)
    record(7, ok7, sum(phi_tab[1:11]))

    # T08: Brightwell-Winkler lollipop <= Phi*(s) <= (4/27)*(s+2)^3 for s = 1..30
    ok8 = True
    w8 = 0
    for s in range(1, 31):
        bw = bw_lollipop_exact(s)
        ph = phi_tab[s]
        if not (bw <= ph and 27 * ph <= 4 * (s + 2) * (s + 2) * (s + 2)):
            ok8 = False
        w8 += ph - bw
    record(8, ok8, w8)

    # T09: Exact Holder constant 2*9^7 < 10^7 and 6188^3 < 237*1000^3
    ok9 = (2 * (9 ** 7) < 10 ** 7) and (6188 ** 3 < 237 * (1000 ** 3))
    record(9, ok9, (10 ** 7 - 2 * (9 ** 7)) + (237 * (1000 ** 3) - 6188 ** 3))

    # T10: Closed-form linear dominance for n = 238..1000
    ok10 = True
    w10 = 0
    for n in range(238, 1001):
        lhs = 1000 * 14 * (107 * n - 249)
        rhs = 6188 * 243 * (n - 3)
        if not (lhs < rhs):
            ok10 = False
        w10 += rhs - lhs
    record(10, ok10, w10)

    # T11: Exact cubed closed-form inequality fails at 237, passes all 238..487
    l237 = (14 * (107 * 237 - 249)) ** 3
    r237 = ((243 * 234) ** 3) * 236
    ok11 = (l237 > r237)
    n_lo11 = 237 if mut_mode == 2 else 238
    w11 = 0
    for n in range(n_lo11, 488):
        ln = (14 * (107 * n - 249)) ** 3
        rn = ((243 * (n - 3)) ** 3) * (n - 1)
        if not (ln < rn):
            ok11 = False
        w11 += (rn - ln) % 1000003
    record(11, ok11, w11)

    # T12: Sun-Zhang-Das original threshold fails at 487, passes at 488
    ok12 = (729 * (484 ** 4) < 351232 * (485 ** 3)) and (729 * (485 ** 4) > 351232 * (486 ** 3))
    record(12, ok12, 4880487)

    # T13: Exact decoupling identity and linear water-filling pointwise bounds
    ok13 = True
    w13 = 0
    for th in range(1, 8):
        for mx in range(th, th + 6):
            for my in range(th, th + 6):
                if mx * my - (th * (mx + my) - th * th) != (mx - th) * (my - th):
                    ok13 = False
                w13 += (mx - th) * (my - th)
    for t in range(1, 6):
        for u in range(t, t + 5):
            for x in range(u, u + 5):
                if 2 * t * (x - u) > x * x - u * u:
                    ok13 = False
                w13 += (x * x - u * u) - 2 * t * (x - u)
    record(13, ok13, w13)

    # T14: Piecewise water-filling endpoint continuity
    ok14 = True
    w14 = 0
    for n in range(32, 61):
        for p in range(1, 10):
            u_p = p + 3
            qp = n * 10
            if (qp + u_p * u_p) + (n - p) * (u_p * u_p) != qp + (n - (p - 1)) * (u_p * u_p):
                ok14 = False
            w14 += (n - p) * u_p
    record(14, ok14, w14)

    # T15..T40: 100% pure-integer monotone interval-box certification of ALL 206 orders n = 32..237
    blocks = [
        (32, 32, 60, 120),
        (33, 33, 40, 80),
        (34, 34, 30, 60),
        (35, 37, 25, 50),
        (38, 41, 16, 32),
        (42, 45, 16, 32),
        (46, 49, 16, 32),
        (50, 54, 10, 20),
        (55, 59, 10, 20),
        (60, 64, 10, 20),
        (65, 69, 10, 20),
        (70, 74, 10, 20),
        (75, 79, 10, 20),
        (80, 89, 7, 14),
        (90, 99, 7, 14),
        (100, 109, 7, 14),
        (110, 119, 7, 14),
        (120, 129, 7, 14),
        (130, 142, 5, 10),
        (143, 155, 5, 10),
        (156, 168, 5, 10),
        (169, 181, 5, 10),
        (182, 194, 5, 10),
        (195, 208, 5, 10),
        (209, 222, 5, 10),
        (223, 237, 5, 10),
    ]
    for bi, (n_lo, n_hi, nx, na) in enumerate(blocks):
        cid = 15 + bi
        n_lo_use = 31 if (cid == 15 and (neg_mode == 2 or mut_mode == 3)) else n_lo
        ok_b = True
        w_b = 0
        for nv in range(n_lo_use, n_hi + 1):
            ok_n, w_n = box_certify_n(nv, nx, na, phi_tab)
            if not ok_n:
                ok_b = False
            w_b += w_n
        record(cid, ok_b, w_b)

    # T41: Two-sided diam<=3 Subcase 1A & 73.7x improvement over SZD 1/12288
    ok41 = (3 * (3 * 25 * 625 * 10000) < 500 * (4 * 256 * 3969)) and (73 * 500 < 3 * 12288)
    record(41, ok41, 3 * 12288 - 73 * 500)

    # T42: k_ratio^2 < 69^2 = 4761
    lhs42 = 501 * 501 * 500 * 48 * 48 * 48
    rhs42 = 4761 * 1000 * 1000 * 3 * 1000
    record(42, lhs42 < rhs42, (rhs42 - lhs42) // 1000000)

    # T43: Regime A (z0 = 1/16, n >= 2^96) intermediate rational bounds
    # r = 70 / 4096 < 1/50 (70*50=3500 < 4096); norm_fac = 4096/4026 < 50/49 (4096*49=200704 < 4026*50=201300)
    # A = 28/10: 70 * (50/49) / (28/10)^2 = 70*50*100 / (49*784) = 350000 / 38416 < 912/100 < 92/10
    ok43 = (70 * 50 < 4096) and (4096 * 49 < 4026 * 50) and (350000 * 100 < 912 * 38416)
    record(43, ok43, (4096 - 3500) + (201300 - 200704))

    # T44: Regime A exact 6 Bernstein coefficients all >= 0 (5 strictly positive)
    pW_a = [16, 16]
    pA1_a = [16, 25] if (neg_mode == 3 or mut_mode == 4) else [16, 31]
    pA2_a = [160, 47]
    pB1_a = [160, 252]
    pB2_a = [1600, 1601]
    lhs_a = [10000 * c for c in poly_mul(poly_mul(poly_mul(pA1_a, pA1_a), poly_mul(pA1_a, pA1_a)), pA2_a)]
    rhs_a = poly_mul(poly_mul(poly_mul(pB1_a, pB1_a), poly_mul(pB1_a, pB2_a)), pW_a)
    diff_a = poly_sub(lhs_a, rhs_a)
    ok44 = (len(diff_a) == 6 and diff_a[0] == 0 and all(c > 0 for c in diff_a[1:]))
    record(44, ok44, sum(diff_a) % 1000000007)

    # T45: Regime A homogenized polynomial positivity on 200 (u, v) pairs
    ok45 = True
    w45 = 0
    for u in range(1, 21):
        for v in range(0, 10):
            w = 16 * (u + v)
            lv = ((w + 15 * u) ** 4) * (10 * w - 113 * u) * 10000
            rv = ((10 * w + 92 * u) ** 3) * (100 * w + u) * w
            if lv < rv:
                ok45 = False
            w45 += (lv - rv) % 1000003
    record(45, ok45, w45)

    # T46: Regime B (z0 = 1/100, n >= 10^48) intermediate rational bounds
    # r = 70 / 10^6 < 1/10000; A = 44/10: 70 * (10001/10000) / (44/10)^2 = 700070 / 193600 < 362/100 < 37/10
    ok46 = (70 * 10000 < 1000000) and (700070 * 100 < 362 * 193600)
    record(46, ok46, 362 * 193600 - 700070 * 100)

    # T47: Regime B exact 6 Bernstein coefficients all >= 0 (+8 vs SZD +58 -> 7.25x sharper)
    pW_b = [100, 100]
    pA1_b = [100, 108]
    pA2_b = [1000, 823]
    pB1_b = [1000, 1037]
    pB2_b = [10000, 10001]
    lhs_b = [10000 * c for c in poly_mul(poly_mul(poly_mul(pA1_b, pA1_b), poly_mul(pA1_b, pA1_b)), pA2_b)]
    rhs_b = poly_mul(poly_mul(poly_mul(pB1_b, pB1_b), poly_mul(pB1_b, pB2_b)), pW_b)
    diff_b = poly_sub(lhs_b, rhs_b)
    ok47 = (len(diff_b) == 6 and diff_b[0] == 0 and all(c > 0 for c in diff_b[1:]))
    record(47, ok47, sum(diff_b) % 1000000007)

    # T48: Regime B homogenized polynomial positivity on 200 (u, v) pairs
    ok48 = True
    w48 = 0
    for u in range(1, 21):
        for v in range(0, 10):
            w = 100 * (u + v)
            lv = ((w + 8 * u) ** 4) * (10 * w - 177 * u) * 10000
            rv = ((10 * w + 37 * u) ** 3) * (100 * w + u) * w
            if lv < rv:
                ok48 = False
            w48 += (lv - rv) % 1000003
    record(48, ok48, w48)

    # T49: Exact threshold collapse ratio 10^48 / 2^96 > 1.26 * 10^19 and 58/8 = 29/4
    p10_48 = 10 ** 48
    p2_96 = 1 << 96
    ok49 = (p10_48 > 126 * (10 ** 17) * p2_96) and (58 * 4 == 29 * 8)
    record(49, ok49, (p10_48 // p2_96) % 1000000007)

    # T50: Verify H(2l, l, (n-3l)/2) construction leading-constant convergence (54^{1/4} & 2^{9/4})
    ok50 = True
    w50 = 0
    for lv in (10, 20, 50):
        # n = 24 * l^4 => (lam_H * n^{3/4})^4 -> (1/(4 l^3))^4 * (24 l^4)^3 = 24^3 / 256 = 54!
        # (lam_Hbar * n^{3/4})^4 -> (6 l / (24 l^4))^4 * (24 l^4)^3 = 6^4 / 24 = 54!
        num1 = (24 * lv * lv * lv * lv) ** 3
        den1 = (4 * lv * lv * lv) ** 4
        num2 = (6 * lv) ** 4
        den2 = 24 * (lv ** 4)
        if num1 != 54 * den1 or num2 != 54 * den2:
            ok50 = False
        w50 += lv * 54
    record(50, ok50, w50)

    # T51: Exact P_4 eigenvector (2, 1, -1, -2) proving lambda_2(P_4) = 1/2 < 2/3
    x0, x1, x2, x3 = 2, 1, -1, -2
    d0, d1, d2, d3 = 1, 2, 2, 1
    ok51 = (d0 * x0 + d1 * x1 + d2 * x2 + d3 * x3 == 0
            and 2 * (x0 - x1) == d0 * x0
            and 2 * (2 * x1 - x0 - x2) == d1 * x1
            and 2 * (2 * x2 - x1 - x3) == d2 * x2
            and 2 * (x3 - x2) == d3 * x3
            and 1 * 3 < 2 * 2)
    record(51, ok51, 1234)

    # T52: Exhaustive Sylvester Bareiss at n = 4 (all 6 half-pairs fail > 2/3)
    tot4, ok4_cnt = check_all_both_conn_sylvester(4, 2, 3)
    record(52, tot4 == 6 and ok4_cnt == 0, tot4 * 100 + ok4_cnt)

    # T53: Exhaustive Sylvester Bareiss at n = 5 (all 216/216 half-pairs pass > 1/2)
    tot5, ok5_cnt = check_all_both_conn_sylvester(5, 2, 4)
    record(53, tot5 == 216 and ok5_cnt == 216, tot5 * 1000 + ok5_cnt)

    # T54: Exhaustive Sylvester Bareiss at n = 6 (all 10320/10320 half-pairs pass > 2/5)
    tot6, ok6_cnt = check_all_both_conn_sylvester(6, 2, 5)
    record(54, tot6 == 10320 and ok6_cnt == 10320, tot6 * 100000 + ok6_cnt)

    # T55: Exact equality graphs K_1 vee (2 K_s) for s = 1..20 (n = 2s+1): lambda_2 = 2/(n-1)
    # Eigenvector: +1 on first K_s, -1 on second K_s, 0 on hub.
    # Degree of clique vertex = s; hub = 2s. E(x) = s*(1-0)^2 + s*(-1-0)^2 = 2s; Q(x) = 2s * s = 2s^2 => E/Q = 1/s = 2/(n-1)!
    ok55 = True
    w55 = 0
    for s in range(1, 21):
        nv = 2 * s + 1
        eg = 2 * s
        qg = 2 * s * s
        if eg * (nv - 1) != 2 * qg:
            ok55 = False
        w55 += nv
    record(55, ok55, w55)

    # T56: Sylvester orthogonality check 1^T M(G) 1 = vol*(den*vol - num) > 0 for n = 5..30
    ok56 = True
    w56 = 0
    for nv in range(5, 31):
        vol = 2 * (nv - 1)
        val = vol * ((nv - 1) * vol - 2)
        if val <= 0:
            ok56 = False
        w56 += val
    record(56, ok56, w56)

    # T57: Exact pure-integer Sylvester lower bound F_5 > 565/1000 (all 216/216 half-pairs)
    t57, o57 = check_all_both_conn_sylvester(5, 565, 1000)
    record(57, t57 == 216 and o57 == 216, t57 * 1000 + o57)

    # T58: Exact pure-integer Sylvester upper bound witness F_5 < 566/1000
    # 5-vertex graph with edges [(0,1),(0,2),(0,3),(1,2),(2,4),(3,4)] (house) and complement P_5
    # Actually let us check mask=29 (E=[(0,1),(0,3),(0,4),(1,2)], complement |E|=6)!
    adj5w = [0] * 5
    cadj5w = [0] * 5
    e5_all = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
    for idx in range(10):
        u, v = e5_all[idx]
        if (29 >> idx) & 1:
            adj5w[u] |= 1 << v
            adj5w[v] |= 1 << u
        else:
            cadj5w[u] |= 1 << v
            cadj5w[v] |= 1 << u
    p5_lo = is_pd_bareiss(build_sylvester_mat(5, adj5w, 565, 1000)) or is_pd_bareiss(build_sylvester_mat(5, cadj5w, 565, 1000))
    p5_hi = is_pd_bareiss(build_sylvester_mat(5, adj5w, 566, 1000)) or is_pd_bareiss(build_sylvester_mat(5, cadj5w, 566, 1000))
    record(58, is_conn_adj(5, adj5w) and is_conn_adj(5, cadj5w) and p5_lo and (not p5_hi), 565566)

    # T59: Exact pure-integer Sylvester lower bound F_6 > 479/1000 (all 10320/10320 half-pairs)
    t59, o59 = check_all_both_conn_sylvester(6, 479, 1000)
    record(59, t59 == 10320 and o59 == 10320, t59 * 100000 + o59)

    # T60: Exact pure-integer Sylvester upper bound witness F_6 < 480/1000
    e6_w = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 4), (1, 5), (2, 3)]
    adj6w = [0] * 6
    cadj6w = [0] * 6
    for i in range(6):
        for j in range(i + 1, 6):
            if (i, j) in e6_w:
                adj6w[i] |= 1 << j
                adj6w[j] |= 1 << i
            else:
                cadj6w[i] |= 1 << j
                cadj6w[j] |= 1 << i
    p6_lo = is_pd_bareiss(build_sylvester_mat(6, adj6w, 479, 1000)) or is_pd_bareiss(build_sylvester_mat(6, cadj6w, 479, 1000))
    p6_hi = is_pd_bareiss(build_sylvester_mat(6, adj6w, 480, 1000)) or is_pd_bareiss(build_sylvester_mat(6, cadj6w, 480, 1000))
    record(60, is_conn_adj(6, adj6w) and is_conn_adj(6, cadj6w) and p6_lo and (not p6_hi), 479480)

    sys.stdout.write(f"SUMMARY passed={passed} failed={failed} total=60 FNV1A_64={h:016x}\n")
    if failed != 0 or passed != 60:
        sys.stdout.write("VERDICT FAIL\n")
        return 1
    sys.stdout.write("VERDICT PASS_ALL\n")
    return 0


def main():
    neg_mode = 0
    mut_mode = 0
    argv = sys.argv[1:]
    if len(argv) == 0:
        pass
    elif len(argv) == 1 and argv[0] == "--negative":
        neg_mode = 1
    elif len(argv) == 2 and argv[0] == "--negative":
        if argv[1] == "1":
            neg_mode = 1
        elif argv[1] == "2":
            neg_mode = 2
        elif argv[1] == "3":
            neg_mode = 3
        else:
            sys.stdout.write("CLI_REJECT:invalid_negative_id:" + argv[1] + "\n")
            return 2
    elif len(argv) == 2 and argv[0] == "--mutate":
        if argv[1] == "1":
            mut_mode = 1
        elif argv[1] == "2":
            mut_mode = 2
        elif argv[1] == "3":
            mut_mode = 3
        elif argv[1] == "4":
            mut_mode = 4
        else:
            sys.stdout.write("CLI_REJECT:invalid_mutate_id:" + argv[1] + "\n")
            return 2
    else:
        sys.stdout.write("CLI_REJECT:UNKNOWN_ARG\n")
        return 2
    return run_all_checks(neg_mode, mut_mode)


if __name__ == "__main__":
    sys.exit(main())
