# Exact integer verifier for q = 6 minimum permutation-block LCS, row m = 14:
# checks audited 13 x 18 table (rows 0..13), all 5 targets L(6; 14, 14..18) = 25..29
# via lossless 3-way split exhaustion (sublen=2 for M=14..17; sublen=2 + sublen=3 + left8/right8 for M=18),
# full closure of row m = 14 (M = 1..96, open = 0, sat at M = 84),
# 5 finite shifted-diagonal rays (M0 = 14..18, k = 0..8),
# and collapse of row m = 15 (M = 1..96) to 4 open entries (M = 15..18).
# Python standard library only; read and print only; no floating point; assert-free.

from itertools import permutations

PERMS6 = list(permutations((0, 1, 2, 3, 4, 5)))
PERM6_IDX = {p: i for i, p in enumerate(PERMS6)}
REV6_IDX = [PERM6_IDX[tuple(reversed(p))] for p in PERMS6]

POP16 = [0] * 65536
for _i in range(1, 65536):
    POP16[_i] = POP16[_i >> 1] + (_i & 1)
POP6 = [POP16[_i] for _i in range(64)]

SUB_ORDER = sorted(range(63), key=lambda m: POP16[m])
SUB_TRANS = [
    (m, c, m | (1 << c))
    for m in SUB_ORDER
    for c in range(6)
    if not (m & (1 << c))
]

# Fully audited exact L(6; m, M) table for 0 <= m <= 13, 0 <= M <= 18
# (Rows 1..12 via verify_q6_12_18.py; Row 13 via verify_q6_row13.py.)
L6_CORR = (
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (0, 1, 2, 3, 4, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6),
    (0, 2, 3, 4, 5, 6, 6, 7, 8, 9, 10, 11, 12, 12, 12, 12, 12, 12, 12),
    (0, 3, 4, 5, 6, 6, 7, 8, 9, 10, 11, 12, 12, 13, 14, 15, 16, 17, 18),
    (0, 4, 5, 6, 6, 7, 8, 9, 10, 11, 12, 13, 13, 14, 15, 16, 17, 18, 19),
    (0, 5, 6, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14, 15, 16, 17, 18, 19, 20),
    (0, 6, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 15, 16, 17, 18, 19, 20, 21),
    (0, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 16, 17, 18, 19, 20, 21, 22),
    (0, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 17, 18, 19, 20, 21, 22, 23),
    (0, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 18, 19, 20, 21, 22, 23, 24),
    (0, 6, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 19, 20, 21, 22, 23, 24, 25),
    (0, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 20, 21, 22, 23, 24, 25, 26),
    (0, 6, 12, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27),
    (0, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28),
)


def mod_q(x, q):
    r = x
    while r < 0:
        r += q
    while r >= q:
        r -= q
    return r


def compose6(p, q):
    return tuple(p[x] for x in q)


def inv6(p):
    r = [0, 0, 0, 0, 0, 0]
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def norm_blocks6(block_indices):
    p0_inv = inv6(PERMS6[block_indices[0]])
    return tuple(PERM6_IDX[compose6(p0_inv, PERMS6[b])] for b in block_indices)


def rev_norm_blocks6(block_indices):
    rev_blocks = tuple(REV6_IDX[b] for b in reversed(block_indices))
    return norm_blocks6(rev_blocks)


def dp_row(seq_a, seq_b):
    n = len(seq_a)
    dp = [0] * (n + 1)
    for y in seq_b:
        nxt = [0] * (n + 1)
        for i in range(n):
            if seq_a[i] == y:
                nxt[i + 1] = dp[i] + 1
            else:
                up = dp[i + 1]
                left = nxt[i]
                nxt[i + 1] = up if up >= left else left
        dp = nxt
    return dp


def lcs_dp(seq_a, seq_b):
    return dp_row(seq_a, seq_b)[len(seq_a)]


def make_masks6(seq_u):
    masks = [0, 0, 0, 0, 0, 0]
    for i, c in enumerate(seq_u):
        masks[c] |= (1 << i)
    return masks


def expand_blocks6(block_indices):
    out = []
    for b in block_indices:
        out.extend(PERMS6[b])
    return tuple(out)


def has_witness_subset_q6(block_indices, m_blocks, target_ub):
    """Exact 64-subset bit-parallel DP (up to 84 bits) with unconditional block-boundary
    superadditivity prefix-cap pruning using L6_CORR (13 x 18).
    """
    m_u = len(block_indices)
    seq_u = expand_blocks6(block_indices)
    n = len(seq_u)
    full_mask = (1 << n) - 1
    masks = make_masks6(seq_u)
    states = {0}
    max_st = 1
    for step in range(m_blocks):
        rem = m_blocks - 1 - step
        caps = [target_ub - L6_CORR[m_u - k][rem] for k in range(1, m_u + 1)]
        for cap in caps:
            if cap < 0:
                return False, max_st
        sub = [set() for _ in range(64)]
        sub[0] = states
        for m, c, nm in SUB_TRANS:
            src = sub[m]
            if not src:
                continue
            dst = sub[nm]
            mc = masks[c]
            for s in src:
                u = s | mc
                v = (s << 1) | 1
                s2 = u & (u ^ (u - v)) & full_mask
                acc = 0
                x = s2
                ok = True
                for cap in caps:
                    acc += POP6[x & 63]
                    if acc > cap:
                        ok = False
                        break
                    x >>= 6
                if ok:
                    dst.add(s2)
        states = sub[63]
        if len(states) > max_st:
            max_st = len(states)
        if not states:
            return False, max_st
    return True, max_st


def build_base_U(q, m_blocks):
    return tuple(j for _ in range(m_blocks) for j in range(q))


def build_cyc_plus(q, m_blocks):
    return tuple(mod_q(q - 1 + b - j, q) for b in range(m_blocks) for j in range(q))


def verify_3way_bound_14(M_tot, target, sublen, pos, M_mid, expected_ub):
    lm = pos
    rm = 14 - (pos + sublen)
    for M_l in range(0, M_tot - M_mid + 1):
        M_r = M_tot - M_mid - M_l
        if target - L6_CORR[lm][M_l] - L6_CORR[rm][M_r] == expected_ub:
            return True
    return False


def main():
    print("=== Q6 ROW 14 EXACT INTEGER VERIFIER ===")

    # 0. Self-audit of L6_CORR (13x18: symmetry on 1..13, monotonicity, 2-way superadditivity) & UB soundness
    for m in range(1, 14):
        for M in range(1, 14):
            if L6_CORR[m][M] != L6_CORR[M][m]:
                raise SystemExit("FAIL: L6_CORR symmetry mismatch")
        for M in range(1, 19):
            if L6_CORR[m][M] < L6_CORR[m][M - 1] or L6_CORR[m][M] < L6_CORR[m - 1][M]:
                raise SystemExit("FAIL: L6_CORR monotonicity")
    sa_checked = 0
    for m1 in range(1, 13):
        for m2 in range(1, 14 - m1):
            for M1 in range(1, 18):
                for M2 in range(1, 19 - M1):
                    if L6_CORR[m1 + m2][M1 + M2] < L6_CORR[m1][M1] + L6_CORR[m2][M2]:
                        raise SystemExit("FAIL: L6_CORR 2-way superadditivity")
                    sa_checked += 1

    for M in range(14, 19):
        ub = lcs_dp(build_base_U(6, 14), build_cyc_plus(6, M))
        if ub != M + 11:
            raise SystemExit("FAIL: cyc+ upper bound mismatch")
    ok_pos25, mst_pos25 = has_witness_subset_q6((0,) * 14, 14, 25)
    ok_pos29, mst_pos29 = has_witness_subset_q6((0,) * 14, 18, 29)
    if not ok_pos25 or not ok_pos29:
        raise SystemExit("FAIL: positive witness soundness at (14,14)<=25 or (14,18)<=29")
    print(
        "L6_CORR_13x18_AND_POS_SOUNDNESS: 2way_sa =",
        sa_checked,
        "| cyc_ub(14,14..18) = 25..29 | mst_pos25 =",
        mst_pos25,
        "| mst_pos29 =",
        mst_pos29,
        "PASS",
    )

    # 1. Build adjacent 2-block difference sets once from all 720 permutations
    s2_25 = []
    s2_345 = []
    s2_45 = []
    s2_5 = []
    for b in range(720):
        if has_witness_subset_q6((0, b), 5, 6)[0]:
            s2_5.append(b)
            if has_witness_subset_q6((0, b), 2, 3)[0]:
                s2_25.append(b)
            if has_witness_subset_q6((0, b), 4, 5)[0]:
                s2_45.append(b)
                if has_witness_subset_q6((0, b), 3, 4)[0]:
                    s2_345.append(b)
    if s2_25 != [0, 153, 600, 633] or len(s2_345) != 10 or len(s2_45) != 38 or len(s2_5) != 152:
        raise SystemExit("FAIL: s2 sets mismatch")
    print(
        "S2_SETS_CERTIFIED: s2_25 =", s2_25,
        "| s2_345 =", len(s2_345),
        "| s2_45 =", len(s2_45),
        "| s2_5 =", len(s2_5),
        "PASS",
    )

    tag_map = {
        "25": (s2_25, ((2, 3), (5, 6))),
        "345": (s2_345, ((3, 4), (4, 5), (5, 6))),
        "45": (s2_45, ((4, 5), (5, 6))),
        "5": (s2_5, ((5, 6),)),
    }

    # 2. Lossless exhaustion for M = 14..17 (target = M + 10)
    cases_14_17 = (
        (14, 24, ("25", "25", "25", "25", "25", "25"), "25"),
        (15, 25, ("25", "25", "25", "25", "25", "25"), "345"),
        (16, 26, ("25", "25", "25", "25", "25", "345"), "45"),
        (17, 27, ("25", "25", "25", "25", "345", "45"), "5"),
    )
    for M_tot, target, ltags, mid_tag in cases_14_17:
        for pos, tg in enumerate(ltags):
            for M_mid, ub in tag_map[tg][1]:
                if not verify_3way_bound_14(M_tot, target, 2, pos, M_mid, ub):
                    raise SystemExit("FAIL: 3-way sublen=2 bound invalid")
        for M_mid, ub in tag_map[mid_tag][1]:
            if not verify_3way_bound_14(M_tot, target, 2, 6, M_mid, ub):
                raise SystemExit("FAIL: mid 3-way sublen=2 bound invalid")

        cands = [(0, d0) for d0 in tag_map[ltags[0]][0]]
        counts = [len(cands)]
        for idx in range(1, 6):
            k = idx + 2
            dset = tag_map[ltags[idx]][0]
            pbounds = [
                (M1, L6_CORR[k][M1])
                for M1 in range(1, M_tot)
                if target - L6_CORR[14 - k][M_tot - M1] == L6_CORR[k][M1]
            ]
            nxt = []
            for c in cands:
                pk = PERMS6[c[-1]]
                for d in dset:
                    c2 = c + (PERM6_IDX[compose6(pk, PERMS6[d])],)
                    ok = True
                    for M1, ub1 in pbounds:
                        if not has_witness_subset_q6(c2, M1, ub1)[0]:
                            ok = False
                            break
                    if ok:
                        nxt.append(c2)
            cands = nxt
            counts.append(len(cands))

        right7 = sorted({rev_norm_blocks6(x) for x in cands})
        mid_dset = tag_map[mid_tag][0]
        seen = set()
        checked = 0
        wit_cnt = 0
        max_st = 0
        for l7 in cands:
            p6 = PERMS6[l7[6]]
            for d in mid_dset:
                p7 = compose6(p6, PERMS6[d])
                p7i = PERM6_IDX[p7]
                for r7 in right7:
                    u = l7 + (p7i,) + tuple(PERM6_IDX[compose6(p7, PERMS6[b])] for b in r7[1:])
                    ru = rev_norm_blocks6(u)
                    key = u if u <= ru else ru
                    if key in seen:
                        continue
                    seen.add(key)
                    checked += 1
                    ok, mst = has_witness_subset_q6(u, M_tot, target)
                    if mst > max_st:
                        max_st = mst
                    if ok:
                        wit_cnt += 1
        if wit_cnt != 0:
            raise SystemExit("FAIL: unexpected witness found")
        print(
            "LOWER_BOUND_CHECKED_REL_TABLE L(6;14," + str(M_tot) + ")=" + str(target + 1) + ":",
            "left2..7 =", counts,
            "| mid =", mid_tag + "(" + str(len(mid_dset)) + ")",
            "| rev_reps =", checked,
            "| wit =", wit_cnt,
            "| max_st =", max_st,
            "PASS",
        )

    # 3. Lossless exhaustion for (14, 18) <= 28 using sublen=2 + sublen=3 + left8/right8 join
    ltags18 = ("25", "25", "25", "345", "45", "5")
    for pos, tg in enumerate(ltags18):
        for M_mid, ub in tag_map[tg][1]:
            if not verify_3way_bound_14(18, 28, 2, pos, M_mid, ub):
                raise SystemExit("FAIL: 3-way sublen=2 bound invalid for M=18")
    for pos in (5, 6):
        for M_mid, ub in ((5, 7), (6, 8), (7, 9)):
            if not verify_3way_bound_14(18, 28, 3, pos, M_mid, ub):
                raise SystemExit("FAIL: 3-way sublen=3 bound invalid for M=18")

    cands = [(0, d0) for d0 in tag_map[ltags18[0]][0]]
    counts = [len(cands)]
    for idx in range(1, 6):
        k = idx + 2
        dset = tag_map[ltags18[idx]][0]
        pbounds = [
            (M1, L6_CORR[k][M1])
            for M1 in range(1, 18)
            if 28 - L6_CORR[14 - k][18 - M1] == L6_CORR[k][M1]
        ]
        nxt = []
        for c in cands:
            pk = PERMS6[c[-1]]
            for d in dset:
                c2 = c + (PERM6_IDX[compose6(pk, PERMS6[d])],)
                ok = True
                for M1, ub1 in pbounds:
                    if not has_witness_subset_q6(c2, M1, ub1)[0]:
                        ok = False
                        break
                if ok:
                    nxt.append(c2)
        cands = nxt
        counts.append(len(cands))

    last_steps = sorted({PERM6_IDX[compose6(inv6(PERMS6[x[5]]), PERMS6[x[6]])] for x in cands})
    valid_d_left = {}
    for a in last_steps:
        pa = PERMS6[a]
        ds = set()
        for d in range(720):
            u3 = (0, a, PERM6_IDX[compose6(pa, PERMS6[d])])
            if has_witness_subset_q6(u3, 5, 7)[0]:
                if has_witness_subset_q6(u3, 6, 8)[0] and has_witness_subset_q6(u3, 7, 9)[0]:
                    ds.add(d)
        valid_d_left[a] = ds

    pbounds8 = [
        (M1, L6_CORR[8][M1])
        for M1 in range(1, 18)
        if 28 - L6_CORR[6][18 - M1] == L6_CORR[8][M1]
    ]
    left8 = []
    for l7 in cands:
        a = PERM6_IDX[compose6(inv6(PERMS6[l7[5]]), PERMS6[l7[6]])]
        p6 = PERMS6[l7[6]]
        for d in valid_d_left[a]:
            p7 = compose6(p6, PERMS6[d])
            l8 = l7 + (PERM6_IDX[p7],)
            ok = True
            for M1, ub1 in pbounds8:
                if not has_witness_subset_q6(l8, M1, ub1)[0]:
                    ok = False
                    break
            if ok:
                left8.append((l8, d))

    right8 = sorted({rev_norm_blocks6(x[0]) for x in left8})
    by_step = {}
    for r8 in right8:
        by_step.setdefault(r8[1], []).append(r8)

    seen = set()
    checked = 0
    wit_cnt = 0
    max_st = 0
    for l8, d in left8:
        p6 = PERMS6[l8[6]]
        for r8 in by_step.get(d, ()):
            u = l8 + tuple(PERM6_IDX[compose6(p6, PERMS6[b])] for b in r8[2:])
            ru = rev_norm_blocks6(u)
            key = u if u <= ru else ru
            if key in seen:
                continue
            seen.add(key)
            checked += 1
            ok, mst = has_witness_subset_q6(u, 18, 28)
            if mst > max_st:
                max_st = mst
            if ok:
                wit_cnt += 1
    if wit_cnt != 0:
        raise SystemExit("FAIL: unexpected witness at (14,18)<=28")
    print(
        "LOWER_BOUND_CHECKED_REL_TABLE L(6;14,18)=29:",
        "left2..7 =", counts,
        "| left8 =", len(left8),
        "| right8 =", len(right8),
        "| rev_reps =", checked,
        "| wit =", wit_cnt,
        "| max_st =", max_st,
        "PASS",
    )

    # 4. Full Closure of Row m = 14 (M = 1..96), 5 New Finite Rays, Row m = 15 4-Open Collapse
    row12 = [0] * 97
    for M in range(1, 19):
        row12[M] = L6_CORR[12][M]
    for M in range(19, 97):
        row12[M] = lcs_dp(build_base_U(6, 12), build_cyc_plus(6, M))

    row13 = [0] * 97
    for M in range(1, 19):
        row13[M] = L6_CORR[13][M]
    for M in range(19, 97):
        lb = row12[M - 6] + 6
        if row13[M - 1] > lb:
            lb = row13[M - 1]
        row13[M] = lb
        if lb != lcs_dp(build_base_U(6, 13), build_cyc_plus(6, M)):
            raise SystemExit("FAIL: row 13 mismatch")

    row14 = [0] * 97
    known14 = (0, 6, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29)
    open14 = 0
    for M in range(1, 97):
        if M <= 18:
            row14[M] = known14[M]
        else:
            ub = lcs_dp(build_base_U(6, 14), build_cyc_plus(6, M))
            lb = row13[M - 6] + 6
            if row14[M - 1] > lb:
                lb = row14[M - 1]
            row14[M] = lb
            if lb != ub:
                open14 += 1
    if open14 != 0 or row14[84] != 84:
        raise SystemExit("FAIL: row 14 closure mismatch")
    print(
        "ROW_14_FINITE_RANGE_CHECKED_REL_TABLE: M=1..96 OPEN =", open14,
        "| L(6;14,14..18) = 25..29 | sat_at_M84 =", row14[84],
        "PASS",
    )

    for M0 in range(14, 19):
        for k in range(9):
            if lcs_dp(build_base_U(6, 14 + k), build_cyc_plus(6, M0 + 6 * k)) != (M0 + 11) + 6 * k:
                raise SystemExit("FAIL: finite ray mismatch")
    print("FIVE_NEW_FINITE_RAY_SEGMENTS_CHECKED: M0=14..18, k=0..8 exact (M0+11)+6k PASS")

    known15 = (0, 6, 12, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26)
    row15_lb = [0] * 97
    open15 = []
    for M in range(1, 97):
        if M <= 14:
            row15_lb[M] = known15[M]
        else:
            ub = lcs_dp(build_base_U(6, 15), build_cyc_plus(6, M))
            lb = row14[M - 6] + 6
            if row15_lb[M - 1] > lb:
                lb = row15_lb[M - 1]
            row15_lb[M] = lb
            if lb != ub:
                open15.append((M, lb, ub))
    expected_open15 = [(15, 26, 27), (16, 27, 28), (17, 28, 29), (18, 29, 30)]
    if open15 != expected_open15 or row15_lb[90] != 90:
        raise SystemExit("FAIL: row 15 4-open collapse mismatch")
    print(
        "ROW_15_FINITE_BRACKETS_REL_TABLE: open15 =", open15,
        "| sat_at_M90 =", row15_lb[90],
        "PASS",
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
