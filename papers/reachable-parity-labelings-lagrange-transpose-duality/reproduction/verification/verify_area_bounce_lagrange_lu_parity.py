#!/usr/bin/env python3
"""
Exact pure-Python verifier (no floats, standard library only)
Target: Einar Steingrimsson, arXiv:2612.37690v1 (2026-12-22)
Zero floating-point arithmetic, zero external libraries, deterministic FNV-1a 64-bit transcript.
Bit-for-bit cross-language synchronized with verify_area_bounce_lagrange_lu_parity.c.
"""

import sys

# Normal-path certified constants (changed by the --negative checks)
GL3_RIGID_COUNT = 48
GL4_MAX_B_COUNT = 16
INV_N6_EXACT = 196608


def fnv1a_update(h, s):
    for ch in s:
        h ^= ord(ch)
        h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def emit(state, line):
    print(line)
    state[0] = fnv1a_update(state[0], line + "\n")


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def ctz(x):
    c = 0
    while (x & 1) == 0:
        x >>= 1
        c += 1
    return c


def det_f2(rows, k):
    a = list(rows)
    for col in range(k):
        piv = -1
        for r in range(col, k):
            if (a[r] >> col) & 1:
                piv = r
                break
        if piv < 0:
            return 0
        if piv != col:
            tmp = a[col]
            a[col] = a[piv]
            a[piv] = tmp
        for r in range(col + 1, k):
            if (a[r] >> col) & 1:
                a[r] ^= a[col]
    return 1


def lu_count_and_supp(C, m):
    memo_b = [-1] * (1 << m)
    memo_s = [0] * (1 << m)
    memo_b[0] = 1
    memo_s[0] = 1

    def dp(mask):
        if memo_b[mask] >= 0:
            return memo_b[mask], memo_s[mask]
        j = popcount(mask)
        col_mask = (1 << (j - 1)) - 1
        rows = []
        for i in range(m):
            if (mask >> i) & 1:
                rows.append(i)
        tb = 0
        ts = 0
        for idx_r in range(j):
            r = rows[idx_r]
            ok = 1
            if j > 1:
                sub = []
                for idx_i in range(j):
                    if idx_i != idx_r:
                        sub.append(C[rows[idx_i]] & col_mask)
                ok = det_f2(sub, j - 1)
            if ok:
                b, s = dp(mask ^ (1 << r))
                tb += b
                if (C[r] >> (j - 1)) & 1:
                    ts += s
        memo_b[mask] = tb
        memo_s[mask] = ts
        return tb, ts

    return dp((1 << m) - 1)


def enum_lu_invsigs(C, m):
    out = []

    def bt(mask, j, buf):
        if j == 0:
            out.append(tuple(buf))
            return
        rows = []
        for i in range(m):
            if (mask >> i) & 1:
                rows.append(i)
        col_mask = (1 << (j - 1)) - 1
        for idx_r in range(j):
            r = rows[idx_r]
            ok = 1
            if j > 1:
                sub = []
                for idx_i in range(j):
                    if idx_i != idx_r:
                        sub.append(C[rows[idx_i]] & col_mask)
                ok = det_f2(sub, j - 1)
            if ok:
                buf[j - 1] = r
                bt(mask ^ (1 << r), j - 1, buf)

    bt((1 << m) - 1, m, [0] * m)
    return out


# Generate partitions of d in descending lex order
def gen_partitions(d):
    res = []

    def bt(rem, max_p, cur):
        if rem == 0:
            res.append(tuple(cur))
            return
        hi = rem if rem < max_p else max_p
        for p in range(hi, 0, -1):
            cur.append(p)
            bt(rem - p, p, cur)
            cur.pop()

    bt(d, d, [])
    return res


def poly_mul_f2(p1, p2):
    out = set()
    for m1 in p1:
        for m2 in p2:
            arr = list(m1) + list(m2)
            arr.sort(reverse=True)
            t = tuple(arr)
            if t in out:
                out.remove(t)
            else:
                out.add(t)
    return out


def compute_lagrange_inv(max_k):
    U = [set() for _ in range(max_k + 2)]
    U[1] = set([()])
    tz = {}
    for m in range(1, max_k + 1):
        acc = set()
        P = [set() for _ in range(m + 2)]
        P[0] = set([()])
        for r in range(1, m + 2):
            Pn = [set() for _ in range(m + 2)]
            for a in range(m + 2):
                if not P[a]:
                    continue
                for b in range(1, m + 2 - a):
                    if not U[b]:
                        continue
                    prod = poly_mul_f2(P[a], U[b])
                    for mon in prod:
                        if mon in Pn[a + b]:
                            Pn[a + b].remove(mon)
                        else:
                            Pn[a + b].add(mon)
            P = Pn
            if r >= 2:
                k = r - 1
                if k <= m and P[m + 1]:
                    prod = poly_mul_f2(set([(k,)]), P[m + 1])
                    for mon in prod:
                        if mon in acc:
                            acc.remove(mon)
                        else:
                            acc.add(mon)
        U[m + 1] = acc
        tz[m] = acc
    return tz


def phi_monomial(part, tz):
    res = set([()])
    for k in part:
        res = poly_mul_f2(res, tz[k])
    return res


def phi_poly(S, tz):
    out = set()
    for p in S:
        pm = phi_monomial(p, tz)
        for mon in pm:
            if mon in out:
                out.remove(mon)
            else:
                out.add(mon)
    return out


def gen_dyck_heights(n):
    res = []

    def bt(idx, prev, cur):
        if idx == n:
            res.append(tuple(cur))
            return
        if idx == n - 1:
            start = n
        else:
            start = prev if prev >= idx + 1 else idx + 1
        for v in range(start, n + 1):
            cur.append(v)
            bt(idx + 1, v, cur)
            cur.pop()

    bt(0, 1, [])
    return res


def trailing_ne_count(e):
    word = []
    y = 0
    for h in e:
        while y < h:
            word.append(1)
            y += 1
        word.append(0)
    c = 0
    L = len(word)
    while L >= 2 and word[L - 2] == 1 and word[L - 1] == 0:
        c += 1
        L -= 2
    return c


def area_bounce_points(e):
    n = len(e)
    A = 0
    for j in range(n):
        A += e[j] - (j + 1)
    qs = [n]
    while qs[-1] > 0:
        q = qs[-1]
        cnt = 0
        for v in e:
            if v < q:
                cnt += 1
        qs.append(cnt)
    B = 0
    for i in range(1, len(qs) - 1):
        B += qs[i]
    pts = []
    for i in range(len(qs) - 1):
        qi = qs[i]
        qn = qs[i + 1]
        hi = qi - qn
        for r in range(1, hi + 1):
            pts.append((e[qn + r - 1] - qi + r - 1, i))
    return A, B, pts


def build_local_odd_cache(max_y, max_t):
    cache = {}
    for y in range(max_y + 1):
        for t in range(max_t + 1):
            if y == 0:
                cache[(y, t)] = [()] if t == 0 else []
            else:
                odd = set()

                def bt(ry, rt, cur):
                    if ry == 1:
                        arr = list(cur)
                        if rt > 0:
                            arr.append(rt)
                        arr.sort(reverse=True)
                        tp = tuple(arr)
                        if tp in odd:
                            odd.remove(tp)
                        else:
                            odd.add(tp)
                        return
                    for v in range(rt + 1):
                        if v > 0:
                            cur.append(v)
                        bt(ry - 1, rt - v, cur)
                        if v > 0:
                            cur.pop()

                bt(y, t, [])
                cache[(y, t)] = sorted(odd, reverse=True)
    return cache


def J_of_points(pts, n, loc_cache):
    row0_mask = 0
    pos_pts = []
    for x, y in pts:
        if y == 0:
            if x >= n or ((row0_mask >> x) & 1):
                return set()
            row0_mask |= 1 << x
        else:
            pos_pts.append((x, y, x + y))
    avail = []
    for s in range(n):
        if ((row0_mask >> s) & 1) == 0:
            avail.append(s)
    m = len(pos_pts)
    if m != len(avail):
        return set()
    J = set()

    def bt(i, used, cur):
        if i == m:
            arr = list(cur)
            arr.sort(reverse=True)
            tp = tuple(arr)
            if tp in J:
                J.remove(tp)
            else:
                J.add(tp)
            return
        x, y, start = pos_pts[i]
        for j in range(m):
            if (used >> j) & 1:
                continue
            s = avail[j]
            if s < start:
                continue
            for p_tup in loc_cache[(y, s - start)]:
                old_len = len(cur)
                for val in p_tup:
                    cur.append(val)
                bt(i + 1, used | (1 << j), cur)
                del cur[old_len:]

    bt(0, 0, [])
    return J


def rref_basis(polys):
    all_set = set()
    for S in polys:
        for p in S:
            all_set.add(p)
    all_p = sorted(all_set, reverse=True)
    p_idx = {}
    for i, p in enumerate(all_p):
        p_idx[p] = i
    pivs = {}
    for S in polys:
        cur = 0
        for p in S:
            cur |= 1 << p_idx[p]
        while cur:
            c = ctz(cur)
            if c not in pivs:
                pivs[c] = cur
                break
            cur ^= pivs[c]
    cols = sorted(pivs.keys())
    for c in reversed(cols):
        for c2 in cols:
            if c2 < c and ((pivs[c2] >> c) & 1):
                pivs[c2] ^= pivs[c]
    basis = set()
    for c in cols:
        mask = pivs[c]
        vec = []
        for i in range(len(all_p)):
            if (mask >> i) & 1:
                vec.append(all_p[i])
        basis.add(tuple(vec))
    return basis, cols, all_p


def run_all(neg_mode):
    h_state = [14695981039346656037]
    emit(h_state, "TARGET=arXiv:2612.37690v1")

    # ------------------------------------------------------------------
    # GATE 1: Lagrange-Inversion Ring Involution Phi up to degree 8
    # ------------------------------------------------------------------
    tz = compute_lagrange_inv(8)
    inv_checks = 0
    for d in range(1, 9):
        for part in gen_partitions(d):
            im = phi_monomial(part, tz)
            if neg_mode == 1 and d == 3 and part == (3,):
                im = set([(2, 1)])  # tamper: breaks unitriangularity & involutivity
            if not im or max(im) != part:
                fail("Phi unitriangularity failed")
            im2 = phi_poly(im, tz)
            if im2 != set([part]):
                fail("Phi^2 != id")
            inv_checks += 1
    # Check Section 2.1 exact duality: Phi(J(P)) == J(P'), Phi(J(Q)) == J(Q')
    JP = set([(4, 1), (3, 2), (3, 1, 1), (2, 2, 1)])
    JQ = set([(3, 1, 1)])
    JPp = set([(4, 1), (3, 2), (3, 1, 1), (2, 2, 1), (2, 1, 1, 1), (1, 1, 1, 1, 1)])
    JQp = set([(3, 1, 1), (2, 1, 1, 1), (1, 1, 1, 1, 1)])
    if phi_poly(JP, tz) != JPp or phi_poly(JQ, tz) != JQp:
        fail("Section 2.1 Phi exact duality failed")
    emit(
        h_state,
        "GATE1_LAGRANGE_INVOLUTION checks=%d tz7_terms=%d tz8_terms=%d sec21_exact=1 status=PASS"
        % (inv_checks, len(tz[7]), len(tz[8])),
    )

    # ------------------------------------------------------------------
    # GATE 2: Exhaustive GL_3(F_2) (168) + GL_4(F_2) (20,160) LU-Rigidity & Parity
    # ------------------------------------------------------------------
    gl3_cnt = 0
    gl3_c1 = 0
    gl3_c2 = 0
    gl3_c4 = 0
    for r0 in range(1, 8):
        for r1 in range(1, 8):
            if r1 == r0:
                continue
            for r2 in range(1, 8):
                if det_f2([r0, r1, r2], 3) == 0:
                    continue
                gl3_cnt += 1
                b, s = lu_count_and_supp([r0, r1, r2], 3)
                l0, l1, l2 = ctz(r0), ctz(r1), ctz(r2)
                distinct = 1 if (l0 != l1 and l0 != l2 and l1 != l2) else 0
                if (1 if b == 1 else 0) != distinct:
                    fail("GL3 rigidity failed")
                if not (b == 1 or (b >= 2 and (b & 1) == 0)):
                    fail("GL3 even/1 parity failed")
                if (s & 1) != 1:
                    fail("GL3 odd support parity failed")
                if b == 1:
                    gl3_c1 += 1
                elif b == 2:
                    gl3_c2 += 1
                elif b == 4:
                    gl3_c4 += 1
                else:
                    fail("GL3 unexpected |B|")
    exp_gl3_rigid = GL3_RIGID_COUNT
    if neg_mode == 2:
        exp_gl3_rigid = 49
    if not (gl3_cnt == 168 and gl3_c1 == exp_gl3_rigid and gl3_c2 == 72 and gl3_c4 == 48):
        fail("GL3 distribution mismatch")

    gl4_cnt = 0
    gl4_hist = {}
    max_b4 = 0
    for r0 in range(1, 16):
        for r1 in range(1, 16):
            if r1 == r0:
                continue
            s01 = (0, r0, r1, r0 ^ r1)
            for r2 in range(1, 16):
                if r2 in s01:
                    continue
                s012 = (
                    0, r0, r1, r0 ^ r1,
                    r2, r2 ^ r0, r2 ^ r1, r2 ^ r0 ^ r1,
                )
                for r3 in range(1, 16):
                    if r3 in s012:
                        continue
                    gl4_cnt += 1
                    b, s = lu_count_and_supp([r0, r1, r2, r3], 4)
                    ls = (ctz(r0), ctz(r1), ctz(r2), ctz(r3))
                    distinct = 1 if len(set(ls)) == 4 else 0
                    if (1 if b == 1 else 0) != distinct:
                        fail("GL4 rigidity failed")
                    if not (b == 1 or (b >= 2 and (b & 1) == 0)):
                        fail("GL4 even/1 parity failed")
                    if (s & 1) != 1:
                        fail("GL4 odd support parity failed")
                    if b > max_b4:
                        max_b4 = b
                    gl4_hist[b] = gl4_hist.get(b, 0) + 1
    if not (
        gl4_cnt == 20160
        and max_b4 == GL4_MAX_B_COUNT
        and gl4_hist.get(1) == 1536
        and gl4_hist.get(2) == 4608
        and gl4_hist.get(4) == 7296
        and gl4_hist.get(8) == 4992
        and gl4_hist.get(10) == 1536
        and gl4_hist.get(16) == 192
    ):
        fail("GL4 exhaustive audit mismatch")
    emit(
        h_state,
        "GATE2_GL3_GL4_EXHAUSTIVE gl3=%d gl4=%d gl3_c1=%d gl4_c10=%d max_b4=%d status=PASS"
        % (gl3_cnt, gl4_cnt, gl3_c1, gl4_hist[10], max_b4),
    )

    # ------------------------------------------------------------------
    # GATE 3: Steingrimsson Dyck Classes n = 1..6 (Phi duality, #Inv, alien labels)
    # ------------------------------------------------------------------
    loc_cache = build_local_odd_cache(6, 15)
    inv_counts = []
    alien_counts = []
    coll_counts = []
    phi_pairs_ok = 0
    dyck_n5_V = {}
    for n in range(1, 7):
        classes = {}
        for e in gen_dyck_heights(n):
            A, B, pts = area_bounce_points(e)
            J = J_of_points(pts, n, loc_cache)
            key = (A, B)
            if key not in classes:
                classes[key] = []
            classes[key].append((e, J))
        if n == 5:
            for key, items in classes.items():
                dyck_n5_V[key] = [J for _, J in items]
        alien_c = 0
        coll_c = 0
        for key in sorted(classes.keys()):
            items = classes[key]
            items.sort(key=lambda it: (-trailing_ne_count(it[0]), it[0]))
            m = len(items)
            maxes = set()
            for _, J in items:
                maxes.add(max(J))
            if len(maxes) < m:
                coll_c += 1
            _, cols, all_p = rref_basis([J for _, J in items])
            if len(cols) != m:
                fail("Linear independence failed")
            p_idx = {}
            for i, p in enumerate(all_p):
                p_idx[p] = i
            saved = {}
            for _, J in items:
                cur = 0
                for p in J:
                    cur |= 1 << p_idx[p]
                while cur:
                    c = ctz(cur)
                    if c not in saved:
                        saved[c] = cur
                        if all_p[c] not in J:
                            alien_c += 1
                        break
                    cur ^= saved[c]
            # Verify support-respecting ordering exists for every class!
            C_mat = []
            for _, J in items:
                mask = 0
                for k_c, c in enumerate(cols):
                    if all_p[c] in J:
                        mask |= 1 << k_c
                C_mat.append(mask)
            b_cnt, s_cnt = lu_count_and_supp(C_mat, m)
            if (s_cnt & 1) != 1 or s_cnt < 1:
                fail("Class odd-support failed")
        tot_inv = 1
        for (A, B) in sorted(classes.keys()):
            if A >= B:
                continue
            it1 = classes[(A, B)]
            it2 = classes[(B, A)]
            b1, cols1, all_p1 = rref_basis([J for _, J in it1])
            b2, cols2, all_p2 = rref_basis([J for _, J in it2])
            b1_phi, _, _ = rref_basis([phi_poly(J, tz) for _, J in it1])
            if b1_phi != b2:
                fail("Phi(V(A,B)) != V(B,A)")
            phi_pairs_ok += 1
            lam1 = [all_p1[c] for c in cols1]
            lam2 = [all_p2[c] for c in cols2]
            if lam1 != lam2:
                fail("Leading partition sets differ")
            m = len(it1)
            C1 = []
            for _, J in it1:
                mask = 0
                for k_c, c in enumerate(cols1):
                    if all_p1[c] in J:
                        mask |= 1 << k_c
                C1.append(mask)
            C2 = []
            for _, J in it2:
                mask = 0
                for k_c, c in enumerate(cols2):
                    if all_p2[c] in J:
                        mask |= 1 << k_c
                C2.append(mask)
            B1 = enum_lu_invsigs(C1, m)
            B2 = enum_lu_invsigs(C2, m)
            pairings = set()
            for inv1 in B1:
                for inv2 in B2:
                    arr = [0] * m
                    for c in range(m):
                        arr[inv1[c]] = inv2[c]
                    pairings.add(tuple(arr))
            tot_inv *= len(pairings)
        inv_counts.append(tot_inv)
        alien_counts.append(alien_c)
        coll_counts.append(coll_c)
    exp_inv6 = INV_N6_EXACT
    if neg_mode == 3:
        exp_inv6 = 196607
    if not (
        inv_counts == [1, 1, 1, 1, 8, exp_inv6]
        and alien_counts == [0, 0, 0, 0, 2, 10]
        and coll_counts == [0, 0, 0, 0, 4, 21]
        and phi_pairs_ok == 61
    ):
        fail("n=1..6 Steingrimsson audit mismatch")
    emit(
        h_state,
        "GATE3_DYCK_N1_TO_6 phi_pairs=%d inv5=%d inv6=%d alien5=%d alien6=%d coll5=%d coll6=%d status=PASS"
        % (phi_pairs_ok, inv_counts[4], inv_counts[5], alien_counts[4], alien_counts[5], coll_counts[4], coll_counts[5]),
    )

    # ------------------------------------------------------------------
    # GATE 4: Span(ALL n-point diagrams) == V(A, B) for n = 2, 3, 4, 5
    # ------------------------------------------------------------------
    all_diag_classes = 0
    for n in range(2, 6):
        dyck_V = {}
        for e in gen_dyck_heights(n):
            A, B, pts = area_bounce_points(e)
            J = J_of_points(pts, n, loc_cache)
            if (A, B) not in dyck_V:
                dyck_V[(A, B)] = []
            dyck_V[(A, B)].append(J)
        grid = []
        for x in range(n):
            for y in range(n):
                if x + y < n:
                    grid.append((x, y))
        G = len(grid)
        all_V = {}

        def gen_sub(start, chosen):
            if len(chosen) == n:
                A = 0
                B = 0
                for x, y in chosen:
                    A += x
                    B += y
                J = J_of_points(chosen, n, loc_cache)
                if J:
                    if (A, B) not in all_V:
                        all_V[(A, B)] = []
                    all_V[(A, B)].append(J)
                return
            rem = n - len(chosen)
            for idx in range(start, G - rem + 1):
                chosen.append(grid[idx])
                gen_sub(idx + 1, chosen)
                chosen.pop()

        gen_sub(0, [])
        keys = sorted(set(list(dyck_V.keys()) + list(all_V.keys())))
        for key in keys:
            d_list = dyck_V.get(key, [])
            a_list = all_V.get(key, [])
            b_d, _, _ = rref_basis(d_list)
            b_a, _, _ = rref_basis(a_list)
            if b_d != b_a:
                fail("All-diagrams span mismatch")
            all_diag_classes += 1
    emit(h_state, "GATE4_ALL_DIAGRAMS_SPAN_N2_TO_5 classes=%d status=PASS" % all_diag_classes)

    emit(h_state, "STATUS=PASS_ALL")
    print("TOTAL_FNV1A_64=%016x" % h_state[0])


def main():
    neg_mode = 0
    if len(sys.argv) >= 2 and sys.argv[1] == "--negative":
        if len(sys.argv) >= 3:
            neg_mode = int(sys.argv[2])
        else:
            neg_mode = 1
    run_all(neg_mode)


if __name__ == "__main__":
    main()
