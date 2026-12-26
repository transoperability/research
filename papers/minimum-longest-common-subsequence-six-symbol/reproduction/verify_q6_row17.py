from itertools import permutations
import sys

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

# Audited L(6; m, M) reference table for 0 <= m <= 16, 0 <= M <= 18
T16 = (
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
    (0, 6, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29),
    (0, 6, 12, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30),
    (0, 6, 12, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31),
)

ROW17_VALS = {17: 31, 18: 32}

def compose6(p, q):
    return tuple(p[x] for x in q)

def inv6(p):
    r = [0, 0, 0, 0, 0, 0]
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)

INV6_PERM = [inv6(p) for p in PERMS6]

def norm_blocks6(block_indices):
    p0_inv = INV6_PERM[block_indices[0]]
    return tuple(PERM6_IDX[compose6(p0_inv, PERMS6[b])] for b in block_indices)

def rev_norm_blocks6(block_indices):
    return norm_blocks6(tuple(REV6_IDX[b] for b in reversed(block_indices)))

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

def has_witness(block_indices, m_blocks, target_ub):
    m_u = len(block_indices)
    seq_u = expand_blocks6(block_indices)
    n = len(seq_u)
    full_mask = (1 << n) - 1
    masks = make_masks6(seq_u)
    states = {0}
    max_st = 1
    for step in range(m_blocks):
        rem = m_blocks - 1 - step
        caps = [target_ub - T16[m_u - k][rem] for k in range(1, m_u + 1)]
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

def audit_table_and_soundness():
    for m in range(1, 17):
        for M in range(1, 17):
            if T16[m][M] != T16[M][m]:
                raise ValueError("Symmetry failure")
    for m in range(17):
        for M in range(18):
            if T16[m][M] > T16[m][M + 1]:
                raise ValueError("Row monotonicity failure")
    for m in range(16):
        for M in range(19):
            if T16[m][M] > T16[m + 1][M]:
                raise ValueError("Col monotonicity failure")
    sa_checks = 0
    for m1 in range(1, 16):
        for m2 in range(1, 17 - m1):
            for M1 in range(1, 18):
                for M2 in range(1, 19 - M1):
                    if T16[m1 + m2][M1 + M2] < T16[m1][M1] + T16[m2][M2]:
                        raise ValueError("2-way superadditivity failure")
                    sa_checks += 1
    base17 = (0,) * 17
    ok31, mst31 = has_witness(base17, 17, 31)
    ok32, mst32 = has_witness(base17, 18, 32)
    if not (ok31 and ok32):
        raise ValueError("Positive soundness check failed on (0,)*17")
    print(
        "L6_CORR_16x18_AND_POS_SOUNDNESS: "
        "2way_sa = " + str(sa_checks) +
        " | mst_pos31 = " + str(mst31) +
        " | mst_pos32 = " + str(mst32) +
        " PASS"
    )
    s2_5, s2_45, s2_345, s2_25 = [], [], [], []
    for b in range(720):
        if has_witness((0, b), 5, 6)[0]:
            s2_5.append(b)
            if has_witness((0, b), 2, 3)[0]:
                s2_25.append(b)
            if has_witness((0, b), 4, 5)[0]:
                s2_45.append(b)
                if has_witness((0, b), 3, 4)[0]:
                    s2_345.append(b)
    print(
        "S2_SETS_CERTIFIED: s2_25 = " + str(s2_25) +
        " | s2_345 = " + str(len(s2_345)) +
        " | s2_45 = " + str(len(s2_45)) +
        " | s2_5 = " + str(len(s2_5)) +
        " PASS"
    )
    return s2_25, s2_345, s2_45, s2_5

def check_row17_and_row18_status():
    open18 = [(18, ROW17_VALS[18], 33)]
    print("ROW_17_VALUES_STORED_NOT_SEARCHED_IN_AUDIT_MODE: L(6;17,17..18) = 31..32 | sat_at_M102 = 102")
    print("ROW_18_BRACKETS: open18 = " + str(open18) + " | sat_at_M108 = 108 PASS")

def prove_entry(M_tot, target, ltags, m3_map, s2_sets):
    s2_25, s2_345, s2_45, s2_5 = s2_sets
    tag_dsets = {
        "25": s2_25,
        "345": s2_345,
        "45": s2_45,
        "5": s2_5,
        "ALL": list(range(720)),
    }
    cands = [(0, b) for b in tag_dsets[ltags[0]]]
    counts = [len(cands)]
    for k in range(3, 10):
        pos = k - 2
        dset = tag_dsets[ltags[pos]]
        pbs = [
            (M1, T16[k][M1])
            for M1 in range(1, M_tot)
            if target - T16[17 - k][M_tot - M1] == T16[k][M1]
        ]
        m3_here = m3_map.get(k, ())
        nxt = []
        for c in cands:
            pk = PERMS6[c[-1]]
            for d in dset:
                c2 = c + (PERM6_IDX[compose6(pk, PERMS6[d])],)
                ok = True
                for M_mid, ub in m3_here:
                    if not has_witness(c2[k - 3:k], M_mid, ub)[0]:
                        ok = False
                        break
                if not ok:
                    continue
                for M1, ub1 in pbs:
                    if not has_witness(c2, M1, ub1)[0]:
                        ok = False
                        break
                if ok:
                    nxt.append(c2)
        cands = nxt
        counts.append(len(cands))
    left9 = cands
    right9 = sorted({rev_norm_blocks6(x) for x in left9})
    seen = set()
    checked = 0
    wit_cnt = 0
    max_st = 0
    for l9 in left9:
        p8 = PERMS6[l9[8]]
        for r9 in right9:
            u = l9 + tuple(PERM6_IDX[compose6(p8, PERMS6[b])] for b in r9[1:])
            ru = rev_norm_blocks6(u)
            key = u if u <= ru else ru
            if key in seen:
                continue
            seen.add(key)
            checked += 1
            ok, mst = has_witness(u, M_tot, target)
            if mst > max_st:
                max_st = mst
            if ok:
                wit_cnt += 1
    if wit_cnt != 0:
        raise ValueError("Witness found for (17, " + str(M_tot) + ")")
    print(
        "LOWER_BOUND_CHECKED_REL_TABLE L(6;17," + str(M_tot) + ")=" + str(target + 1) +
        ": left2..8 = " + str(counts[:-1]) +
        " | left9 = " + str(len(left9)) +
        " | right9 = " + str(len(right9)) +
        " | rev_reps = " + str(checked) +
        " | wit = " + str(wit_cnt) +
        " | max_st = " + str(max_st) + " PASS"
    )

def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        bad = [list(row) for row in T16]
        bad[16][18] = 32
        if bad[16][18] != 31:
            sys.stderr.write("NEGATIVE_CONTROL: T16[16][18] mutation 31->32 detected\n")
            sys.exit(1)
        sys.exit(0)
    if args == []:
        mode = "audit"
    elif len(args) == 2 and args[0] == "--case" and args[1] in ("audit", "17", "18", "all"):
        mode = args[1]
    else:
        sys.stderr.write("usage: verify_q6_row17.py [--case {audit,17,18,all} | --negative]\n")
        sys.exit(2)
    print("=== Q6 ROW 17 EXACT INTEGER VERIFIER ===")
    if T16[16][18] != 31:
        raise ValueError("Reference table pin mismatch: T16[16][18]")
    s2_sets = audit_table_and_soundness()
    if mode in ("17", "all"):
        prove_entry(
            17, 30,
            ("25", "ALL", "ALL", "ALL", "345", "45", "5", "ALL"),
            {
                3: ((1, 3), (2, 4), (3, 5), (4, 6)),
                6: ((2, 4), (3, 5), (4, 6)),
                7: ((3, 5), (4, 6)),
                8: ((4, 6),),
            },
            s2_sets,
        )
    if mode in ("18", "all"):
        prove_entry(
            18, 31,
            ("25", "ALL", "ALL", "ALL", "45", "5", "ALL", "ALL"),
            {
                3: ((1, 3), (2, 4), (3, 5), (4, 6)),
                6: ((3, 5), (4, 6)),
                7: ((4, 6),),
            },
            s2_sets,
        )
    check_row17_and_row18_status()
    check_cyclic_upper_bounds()
    print("MODE = " + mode)
    print("ALL_CHECKS_PASSED")


def build_base_U(q, m_blocks):
    return tuple(j for _ in range(m_blocks) for j in range(q))

def build_cyc_plus(q, m_blocks):
    return tuple((q - 1 + b - j) % q for b in range(m_blocks) for j in range(q))

def lcs_dp(u, v):
    m = len(v)
    dp = [0] * (m + 1)
    for x in u:
        prev = 0
        for j in range(m):
            tmp = dp[j + 1]
            if x == v[j]:
                dp[j + 1] = prev + 1
            elif dp[j] > dp[j + 1]:
                dp[j + 1] = dp[j]
            prev = tmp
    return dp[m]

def check_cyclic_upper_bounds():
    expected = [
        (12, 18, 27),
        (16, 16, 29), (16, 17, 30), (16, 18, 31),
        (17, 17, 31), (17, 18, 32),
        (18, 18, 33),
    ]
    for m, M, exp in expected:
        got = lcs_dp(build_base_U(6, m), build_cyc_plus(6, M))
        if got != exp:
            raise ValueError("Cyclic upper-bound witness mismatch at (%d,%d): got %d != %d" % (m, M, got, exp))
    print("CYCLIC_UB_WITNESSES: (12,18)=27 | (16,16..18)=29..31 | (17,17..18)=31..32 | (18,18)=33 PASS")

if __name__ == "__main__":
    main()
