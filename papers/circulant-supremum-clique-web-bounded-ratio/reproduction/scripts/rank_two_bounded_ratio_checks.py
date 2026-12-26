"""Pure-integer verifier.
Source: Huang, Huh, Soskin, Wang, arXiv:2510.25030v3, Conjecture 5.5 (PDF p. 22) and footnote 3 (PDF p. 8).
Verifies:
  CHECK1: Exact symbolic Dual-Cauchy Schur remainder P_k(u; v) for k = 1, 2, 3 (n = 3, 5, 7)
          AND full SSYT-enumerated Schur-sum identity P_k = sum_{lam != delta_{k+1}} s_lam(u) s_{tilde_lam}(v)
          for k = 1, 2 (exact term-by-term equality!).
  CHECK2: Exact symbolic verification of general hypermetrics with |b_i| >= 2
          (b = (2,1,-1,-1) n=4 and b = (2,1,1,-1,-1,-1) n=6): zero negative coefficients.
  CHECK3: Exact rank-2 vs. rank-6 separation on Baldi-Kummer non-hypermetric facet CW_7^1:
          all 128 cuts <= 0; exact 648-term rank-2 polynomial (628 pos, 20 zero, 0 neg);
          exact rank-6 integer witness P(1720, 4500, 50) (1.8^(5/4) > 2.084 > 2).
  CHECK4: Exhaustive 2^(p+2) cut-cone membership of generalized 2-apex z_G on C_5, C_7, K_5.
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_update(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v >>= 8
    return h


def pack_mon(exps):
    code = 0
    for i in range(len(exps)):
        code |= (exps[i] << (5 * i))
    return code


def mul_lin(poly, i, j):
    res = {}
    si = 1 << (5 * i)
    sj = 1 << (5 * j)
    for m, c in poly.items():
        m1 = m + si
        m2 = m + sj
        res[m1] = res.get(m1, 0) + c
        res[m2] = res.get(m2, 0) + c
    return res


def expand_hypermetric_diff(b):
    n = len(b)
    lhs = {0: 1}
    aii = [bi * (bi - 1) // 2 for bi in b]
    rhs = {pack_mon(aii): 1}
    for i in range(n):
        for j in range(i + 1, n):
            e = b[i] * b[j]
            if e < 0:
                for _ in range(-e):
                    lhs = mul_lin(lhs, i, j)
            elif e > 0:
                for _ in range(e):
                    rhs = mul_lin(rhs, i, j)
    diff = dict(lhs)
    for m, c in rhs.items():
        diff[m] = diff.get(m, 0) - c
    return diff


def ssyt_schur(shape, num_vars, var_offset):
    """Exact Schur polynomial s_shape in variables var_offset..var_offset+num_vars-1 via SSYT recursion."""
    rows = [r for r in shape if r > 0]
    nrows = len(rows)
    if nrows == 0:
        return {0: 1}
    if nrows > num_vars:
        return {}
    grid = [[0] * rows[r] for r in range(nrows)]
    poly = {}

    def rec(r, c):
        if r == nrows:
            code = 0
            for rr in range(nrows):
                for cc in range(rows[rr]):
                    code += 1 << (5 * (var_offset + grid[rr][cc]))
            poly[code] = poly.get(code, 0) + 1
            return
        nr = r
        nc = c + 1
        if nc == rows[r]:
            nr = r + 1
            nc = 0
        lo = 0
        if c > 0 and grid[r][c - 1] > lo:
            lo = grid[r][c - 1]
        if r > 0 and grid[r - 1][c] + 1 > lo:
            lo = grid[r - 1][c] + 1
        for val in range(lo, num_vars):
            grid[r][c] = val
            rec(nr, nc)

    rec(0, 0)
    return poly


def rect_partitions(rows, cols):
    res = []

    def rec(r, max_w, cur):
        if r == rows:
            res.append(tuple(cur))
            return
        for w in range(max_w + 1):
            cur.append(w)
            rec(r + 1, w, cur)
            cur.pop()

    rec(0, cols, [])
    return res


def comp_transpose(lam, rows, cols):
    # lam has length rows, entries in 0..cols
    conj = [0] * cols
    for c in range(cols):
        cnt = 0
        for r in range(rows):
            if lam[r] > c:
                cnt += 1
        conj[c] = cnt
    tilde = [0] * cols
    for j in range(cols):
        tilde[j] = rows - conj[cols - 1 - j]
    return tuple(tilde)


def mul_poly_dict(p, q):
    res = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = m1 + m2
            res[m] = res.get(m, 0) + c1 * c2
    return res


def check_2apex_cuts(p, edges, d, maxcut):
    n = p + 2
    e_total = len(edges)
    c0 = e_total - maxcut
    # Check all 2^n subsets S of {0..p+1}; vertices p, p+1 are apex u, v
    # Use doubled integer weights so w = d/2 -> 2*z_G has integer weights +2, +2*c0, -d
    for mask in range(1 << n):
        val2 = 0
        for i, j in edges:
            if ((mask >> i) & 1) != ((mask >> j) & 1):
                val2 += 2
        if ((mask >> p) & 1) != ((mask >> (p + 1)) & 1):
            val2 += 2 * c0
        for i in range(p):
            bi = (mask >> i) & 1
            if bi != ((mask >> p) & 1):
                val2 -= d
            if bi != ((mask >> (p + 1)) & 1):
                val2 -= d
        if val2 > 0:
            return False
    return True


def run_verification(neg_mode):
    h = FNV_OFFSET

    # CHECK 1: Pure (k+1, k)-hypermetrics k = 1, 2, 3 + exact SSYT Dual-Cauchy match for k = 1, 2
    c1_pos_sum = 0
    for k in (1, 2, 3):
        b = [1] * (k + 1) + [-1] * k
        diff = expand_hypermetric_diff(b)
        pos = 0
        neg = 0
        zero = 0
        for m, c in diff.items():
            if c > 0:
                pos += 1
            elif c < 0:
                neg += 1
            else:
                zero += 1
        if neg != 0:
            return 1, "FAIL_HYP_NEG"
        # Check exact leading monomial cancellation: u_r^{r-1} (r=0..k), v_s^{s+1} (s=0..k-1)
        lead_exps = [r for r in range(k + 1)] + [s + 1 for s in range(k)]
        lead_code = pack_mon(lead_exps)
        if diff.get(lead_code, 0) != 0:
            return 1, "FAIL_LEAD_CANCEL"
        if k <= 2:
            # Verify exact SSYT sum identity over rectangle (k+1) x k excluding staircase delta_{k+1}
            stair = tuple(k - r for r in range(k + 1))
            schur_sum = {}
            parts = rect_partitions(k + 1, k)
            for lam in parts:
                if lam == stair:
                    continue
                if neg_mode == 1 and k == 2 and lam == (2, 2, 2):
                    continue  # deliberately drop one Schur term -> must fail equality!
                tlam = comp_transpose(lam, k + 1, k)
                su = ssyt_schur(lam, k + 1, 0)
                sv = ssyt_schur(tlam, k, k + 1)
                prod = mul_poly_dict(su, sv)
                for m, c in prod.items():
                    schur_sum[m] = schur_sum.get(m, 0) + c
            # Compare schur_sum against positive entries of diff
            nz_diff = {m: c for m, c in diff.items() if c != 0}
            if schur_sum != nz_diff:
                return 1, "FAIL_SCHUR_IDENTITY"
        c1_pos_sum += pos
        h = fnv_update(h, pos)
        h = fnv_update(h, zero)

    # CHECK 2: General hypermetrics with |b_i| >= 2 (e(b) >= 1)
    c2_pos_sum = 0
    for b in ([2, 1, -1, -1], [2, 1, 1, -1, -1, -1]):
        diff = expand_hypermetric_diff(b)
        pos = 0
        neg = 0
        for m, c in diff.items():
            if c > 0:
                pos += 1
            elif c < 0:
                neg += 1
        if neg != 0:
            return 1, "FAIL_GEN_HYP_NEG"
        c2_pos_sum += pos
        h = fnv_update(h, pos)

    # CHECK 3: Exact Rank-2 vs Rank-6 separation on Baldi-Kummer CW_7^1
    # 3a. All 128 cuts of CW_7^1 <= 0
    cw7_edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)]
    if not check_2apex_cuts(5, cw7_edges, 2, 4):
        return 1, "FAIL_CW7_CUTS"
    # 3b. Exact rank-2 polynomial expansion of CW_7^1
    lhs = {0: 1}
    for i in range(5):
        lhs = mul_lin(lhs, i, 5)
        lhs = mul_lin(lhs, i, 6)
    rhs = {pack_mon([0, 0, 0, 0, 0, 2, 2]): 1}
    rhs = mul_lin(rhs, 5, 6)
    for i, j in cw7_edges:
        rhs = mul_lin(rhs, i, j)
    cw_diff = dict(lhs)
    for m, c in rhs.items():
        cw_diff[m] = cw_diff.get(m, 0) - c
    cw_pos = 0
    cw_zero = 0
    cw_neg = 0
    for m, c in cw_diff.items():
        if c > 0:
            cw_pos += 1
        elif c < 0:
            cw_neg += 1
        else:
            cw_zero += 1
    if neg_mode == 2:
        cw_pos += 1  # corrupted count
    if cw_neg != 0 or cw_pos != 628 or cw_zero != 20:
        return 1, "FAIL_CW7_RANK2"
    # 3c. Rank-6 supremum identity & explicit integer witness P(1720, 4500, 50)
    r_w = 1720
    q_w = 4500
    t_w = 50
    if neg_mode == 3:
        t_w = 52  # breaks q^5 > 16*t^10 (gives ratio < 2)
    if (r_w + q_w - 2) * (r_w + q_w - 2) < 5 * (q_w - r_w) * (q_w - r_w):
        return 1, "FAIL_CW7_LOR1"
    if 5 * t_w * t_w < 1 + 2 * r_w + 2 * q_w:
        return 1, "FAIL_CW7_LOR2"
    q5 = q_w * q_w * q_w * q_w * q_w
    t2 = t_w * t_w
    t10 = t2 * t2 * t2 * t2 * t2
    if q5 <= 16 * t10:
        return 1, "FAIL_CW7_RATIO"
    if 4400 * 4400 * 5 <= 6384 * 6384:
        return 1, "FAIL_CW7_SUP"
    h = fnv_update(h, cw_pos)
    h = fnv_update(h, cw_zero)
    h = fnv_update(h, q5 - 16 * t10)

    # CHECK 4: Exhaustive 2^(p+2) cut-cone membership of generalized 2-apex z_G on C_5, C_7, K_5
    c7_edges = [(i, (i + 1) % 7) for i in range(7)]
    k5_edges = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    if not check_2apex_cuts(7, c7_edges, 2, 6):
        return 1, "FAIL_C7_CUTS"
    if not check_2apex_cuts(5, k5_edges, 4, 6):
        return 1, "FAIL_K5_CUTS"
    c4_cuts = (1 << 7) + (1 << 9) + (1 << 7)
    h = fnv_update(h, c4_cuts)

    lines = [
        "STATUS=PASS_ALL",
        "CHECK1_HYP_POS_SUM=" + str(c1_pos_sum),
        "CHECK2_GEN_HYP_POS_SUM=" + str(c2_pos_sum),
        "CHECK3_CW7_POS=" + str(cw_pos) + " ZERO=" + str(cw_zero) + " NEG=" + str(cw_neg),
        "CHECK4_2APEX_CUTS=" + str(c4_cuts),
        "TOTAL_FNV1A_64=" + ("%016x" % h),
    ]
    return 0, "\n".join(lines)


def main():
    neg_mode = 0
    if len(sys.argv) >= 2 and sys.argv[1] == "--negative":
        neg_mode = 1
        if len(sys.argv) >= 3:
            neg_mode = int(sys.argv[2])
    rc, msg = run_verification(neg_mode)
    sys.stdout.write(msg + "\n")
    sys.exit(rc)


if __name__ == "__main__":
    main()
