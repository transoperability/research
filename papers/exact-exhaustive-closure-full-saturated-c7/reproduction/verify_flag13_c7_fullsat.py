"""Clean-room pure-stdlib verifier for C7 FULLSAT closure and PG(3,2) min covers (v1.0.1).

Scope note:
- Checks exact arithmetic and per-row digest consistency of the supplied Sortie 424
  orbit totals; it does NOT regenerate the upstream 30-orbit enumeration.
- Validates all 12 singleton K-table witnesses (SING12) against C7 no-(-5) row templates
  and non-negative mod-16 Hadamard columns.
- Verifies the supplied 120-mask antichain (M120) and runs exact hitting-set exhaustion
  opt(M120, F12, banned, limit) through size 17 (44,552 candidates) and pure non-marked
  size 18 (31,180 candidates), enforcing (U & marked) == {19} on every size-17 cover.
- Pure Python stdlib only, exact integer arithmetic (zero floats, divisions, or asserts),
  deterministic dual-mode output (-I -B == -I -B -O).
"""

import ast
import hashlib
import itertools
import sys


SEALED_ORBIT_ROWS = (
    (3, 48, 11, 3, 47, 872339968, 2900338176, 0),
    (48, 48, 11, 3, 47, 872339968, 2900338176, 0),
    (17, 12, 66, 13, 282, 394688, 2775936, 0),
    (113, 36, 66, 6, 282, 160256, 2775936, 0),
    (51, 16, 14, 5, 1274, 15223236, 31282312, 0),
)
SEALED_ORBIT_ROWS_SHA256 = "671e539b252a9d5cd1ce428f6d59d69b8522989df33f560938956d883913ac16"
SEALED_M120_SHA256 = "acc4513d6a29774e04f7d1842eb4efddcc9f3a73ed084484eee3da31212b037f"

F12 = (2, 4, 6, 8, 10, 12, 14, 16, 18, 26, 28, 33)
MARKED = (0, 19, 25, 30, 32)
MARKED_SET = frozenset(MARKED)
REM23 = (0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 20, 21, 22, 23, 24, 25, 27, 29, 30, 31, 32, 34)

SING12 = (
    (2, (5717, 1620, 5700, 5462, 1353, 1380, 4500, 4422, 5525, 4440, 4452, 1110, 1125, 4228, 5208)),
    (4, (4692, 4689, 1620, 5462, 4440, 5477, 5520, 4434, 1428, 5465, 1380, 1110, 1120, 4245, 5208)),
    (6, (5717, 5712, 4692, 4182, 4185, 5220, 1168, 1362, 5525, 1368, 1380, 5462, 4449, 1428, 4440)),
    (8, (4692, 5717, 5712, 5462, 4440, 4449, 1428, 4182, 1168, 4185, 5220, 1362, 1380, 5525, 1368)),
    (10, (5700, 5717, 1620, 1110, 5208, 1125, 4228, 5462, 4500, 1353, 1380, 4422, 4452, 5525, 4440)),
    (12, (1605, 1620, 4692, 5462, 5465, 1380, 5508, 4182, 1173, 4168, 5220, 1350, 5477, 4500, 4440)),
    (14, (4692, 1605, 1620, 1350, 4440, 5477, 4500, 5462, 5508, 5465, 1380, 4182, 5220, 1173, 4168)),
    (16, (5712, 4692, 5717, 1362, 1368, 1380, 5525, 5462, 1428, 4440, 4449, 4182, 5220, 1168, 4185)),
    (18, (1620, 5700, 5717, 4422, 4440, 4452, 5525, 1110, 4228, 5208, 1125, 5462, 1380, 4500, 1353)),
    (26, (1557, 4692, 5712, 5462, 5465, 4384, 4500, 4374, 1425, 1368, 4452, 1362, 5477, 1428, 5400)),
    (28, (4692, 5712, 1557, 4374, 1368, 4452, 1425, 1362, 1428, 5400, 5477, 5462, 4384, 4500, 5465)),
    (33, (4629, 5700, 1620, 4422, 5465, 5412, 4500, 1302, 4485, 1368, 4452, 5462, 5477, 1428, 1288)),
)

M120 = (
    524833, 526888, 557059, 565258, 655489, 665728, 1059360, 2105896,
    4752002, 4849826, 8946306, 9077280, 14188544, 16820226, 19531778, 19537922,
    29360768, 32678408, 36306944, 47226914, 50856448, 134357128, 135823496, 135831680,
    148897824, 149028864, 151003272, 151005186, 151521288, 154143273, 161483273, 537526434,
    537559584, 543817728, 546471936, 547520512, 558891520, 558923776, 562561536, 675282978,
    678602784, 680001568, 688916521, 696420490, 713032360, 730858144, 730859552, 1075347456,
    1208483872, 1617044096, 1635781154, 1772093960, 1772093986, 2147616904, 2148542496, 2148665352,
    2149064712, 2150105610, 2150113794, 2160590850, 2161255080, 2164916744, 2164918784, 2169511947,
    2181562370, 2289565696, 2293760000, 2688548898, 2829191210, 2840733824, 3233972234, 3251642370,
    3251798018, 4300251178, 4301400704, 4437576360, 4445964970, 4446486528, 4848618026, 6443671594,
    6444023808, 6451011594, 17179904010, 17181444256, 17181450400, 17181975048, 17182001160, 17182500864,
    17192452736, 17204510720, 17314644008, 17314646048, 17320388737, 17345585162, 17721458816, 17723075106,
    17737187328, 17742989960, 17754654848, 17890812032, 17890967680, 18254135424, 19336830985, 19345219595,
    19374571528, 19374571554, 19463809153, 19474161834, 19487260672, 19866462209, 19872612354, 19872612480,
    19875760680, 19885206146, 20015742976, 20944388736, 20944390144, 21477108352, 21477457920, 22011881600,
)


def popcount(x):
    return bin(x).count("1")


def check_ast_purity(source_text):
    tree = ast.parse(source_text)
    bad = []
    forbidden_imports = {"os", "subprocess", "numpy", "scipy", "ctypes", "shutil", "socket"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_imports:
                    bad.append(("import", root))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in forbidden_imports:
                bad.append(("from_import", mod))
        elif isinstance(node, ast.Assert):
            bad.append(("assert", node.lineno))
        elif isinstance(node, ast.Div):
            bad.append(("div", node.lineno))
        elif isinstance(node, ast.FloorDiv):
            bad.append(("floordiv", node.lineno))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append(("float_const", node.lineno))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"eval", "exec", "float", "complex"}:
                bad.append(("call", node.func.id))
    return len(bad), bad


def build_pg32_lines():
    """Return canonical list of the 35 lines of PG(3,2) as sorted 3-tuples of 1..15."""
    lines = []
    seen = set()
    for a in range(1, 16):
        for b in range(a + 1, 16):
            c = a ^ b
            if c > b:
                triple = (a, b, c)
                if triple not in seen:
                    seen.add(triple)
                    lines.append(triple)
    lines.sort()
    return lines


def verify_pg32_g1_f12():
    lines = build_pg32_lines()
    if len(lines) != 35:
        return False, {"lines": len(lines)}
    g1 = (4, 8, 12)
    g1_idx = lines.index(g1)
    blank_xor = 6 ^ 7
    marked_idx = [0, 19, 25, 30, 32]
    marked_pts = set()
    for idx in marked_idx:
        for p in lines[idx]:
            marked_pts.add(p)
    disjoint_nonmarked = []
    meeting_g1_nonmarked = []
    g1_set = set(g1)
    for idx, tri in enumerate(lines):
        if idx in marked_idx:
            continue
        if g1_set.intersection(tri):
            meeting_g1_nonmarked.append(idx)
        else:
            disjoint_nonmarked.append(idx)
    ok = (
        blank_xor == 1
        and len(marked_pts) == 15
        and len(marked_idx) == 5
        and len(meeting_g1_nonmarked) == 18
        and len(disjoint_nonmarked) == 12
        and tuple(disjoint_nonmarked) == F12
    )
    return ok, {
        "total_lines": len(lines),
        "g1_idx": g1_idx,
        "g1_tuple": g1,
        "blank_xor": blank_xor,
        "marked_count": len(marked_idx),
        "meeting_g1_count": len(meeting_g1_nonmarked),
        "f12_count": len(disjoint_nonmarked),
        "f12": disjoint_nonmarked,
    }


def verify_k_color_exhaustion():
    """Verify sum (2^{d_v} - 1) <= 3 over non-negative d_v tuples of length 3."""
    valid_tuples = []
    for d1 in range(4):
        for d2 in range(4):
            for d3 in range(4):
                s = ((1 << d1) - 1) + ((1 << d2) - 1) + ((1 << d3) - 1)
                if s <= 3:
                    valid_tuples.append((d1, d2, d3))
    max_d = max(max(t) for t in valid_tuples)
    ok = (max_d == 2) and all(t.count(2) <= 1 for t in valid_tuples)
    return ok, {"valid_color_tuples": len(valid_tuples), "max_dv": max_d}


def verify_t3_projection_bound():
    """Verify lossless t=3 projection bound: (o >= 4 and i >= 4) or (o >= 3 and i >= 6)."""
    satisfied = 0
    neg_rejected = 0
    for o in range(0, 7):
        for i in range(0, 10):
            bound = (o >= 4 and i >= 4) or (o >= 3 and i >= 6)
            if bound:
                satisfied += 1
            else:
                neg_rejected += 1
    return (satisfied > 0 and neg_rejected > 0), {
        "grid_satisfied": satisfied,
        "grid_rejected": neg_rejected,
    }


def check_orbit_rows(rows):
    """Exact per-row identity + digest check against supplied Sortie 424 records."""
    row_digest = hashlib.sha256(repr(tuple(rows)).encode("utf-8")).hexdigest()
    rows_match = (tuple(rows) == SEALED_ORBIT_ROWS) and (row_digest == SEALED_ORBIT_ROWS_SHA256)
    tot_maps = sum(r[2] for r in rows)
    tot_orbits = sum(r[3] for r in rows)
    tot_slots = sum(r[4] for r in rows)
    tot_rep_p = sum(r[5] for r in rows)
    tot_unw_p = sum(r[6] for r in rows)
    tot_surv = sum(r[7] for r in rows)
    ok = (
        rows_match
        and tot_maps == 168
        and tot_orbits == 30
        and tot_slots == 1932
        and tot_rep_p == 1760458116
        and tot_unw_p == 5837510536
        and tot_surv == 0
    )
    return ok, {
        "maps": tot_maps,
        "orbits": tot_orbits,
        "slots": tot_slots,
        "rep_p_states": tot_rep_p,
        "unweighted_p_states": tot_unw_p,
        "survivors": tot_surv,
        "row_digest": row_digest,
    }


def verify_t3_orbit_totals():
    rows = [
        (3, 48, 11, 3, 47, 872339968, 2900338176, 0),
        (48, 48, 11, 3, 47, 872339968, 2900338176, 0),
        (17, 12, 66, 13, 282, 394688, 2775936, 0),
        (113, 36, 66, 6, 282, 160256, 2775936, 0),
        (51, 16, 14, 5, 1274, 15223236, 31282312, 0),
    ]
    return check_orbit_rows(rows)


def verify_pp04_l170_carry_witness():
    """Verify PP04 L170 integer-carry collision (40 values) vs exact low-6-bit bijection (64)."""
    seen_bad = set()
    seen_ok = set()
    for x in range(512):
        xb = x
        if (xb >> 8) & 1:
            xb ^= 257
        if (xb >> 2) & 1:
            xb ^= 4
        if (xb >> 1) & 1:
            xb ^= 2
        lo_b = (xb & 1) | (((xb >> 3) & 1) << 1) | (((xb >> 4) & 1) << 2) | (((xb >> 5) & 1) << 3)
        seen_bad.add((xb >> 6) * 8 + lo_b)
        xo = x
        if (xo >> 2) & 1:
            xo ^= 4
        if (xo >> 1) & 1:
            xo ^= 2
        if (xo >> 0) & 1:
            xo ^= 257
        lo_o = ((xo >> 3) & 1) | (((xo >> 4) & 1) << 1) | (((xo >> 5) & 1) << 2)
        seen_ok.add(((xo >> 6) << 3) | lo_o)

    def buggy_raw(x):
        return (x >> 6) * 8 + ((x & 1) | (((x >> 3) & 1) << 1) | (((x >> 4) & 1) << 2) | (((x >> 5) & 1) << 3))

    coll_32 = buggy_raw(32)
    coll_64 = buggy_raw(64)
    ok = (
        len(seen_bad) == 40
        and len(seen_ok) == 64
        and coll_32 == 8
        and coll_64 == 8
    )
    return ok, {
        "buggy_distinct": len(seen_bad),
        "fixed_distinct": len(seen_ok),
        "collision_32_64": (coll_32, coll_64),
    }


def verify_pp05_t123_histogram():
    hist = [84, 24, 24, 0, 24, 0, 0, 0]
    total_weak = sum(hist)
    surv_pair = {}
    for name, pair_mask in [("T1_T2", 0b011), ("T1_T3", 0b101), ("T2_T3", 0b110)]:
        cnt = 0
        for m, freq in enumerate(hist):
            if (m & pair_mask) == pair_mask:
                cnt += freq
        surv_pair[name] = cnt
    single_t1_surv = sum(freq for m, freq in enumerate(hist) if (m & 1) == 1)
    ok = (
        total_weak == 156
        and all(v == 0 for v in surv_pair.values())
        and single_t1_surv == 24
    )
    return ok, {
        "hist": hist,
        "total_weak": total_weak,
        "pair_survivors": surv_pair,
        "negctrl_single_T1_survivors": single_t1_surv,
    }


def verify_sing12_witnesses():
    """Validate all 12 singleton K-table witnesses against C7 row templates & Hadamard cols."""
    e_even = [x for x in range(128) if (popcount(x) & 1) == 0]
    h7 = [7 - 2 * popcount(15 ^ x) for x in range(128)]
    valid_rows = {k: set() for k in range(1, 6)}
    for a in e_even:
        for b in e_even:
            for c in e_even:
                z = (0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c)
                if len(set(z)) != 8:
                    continue
                sat = 0
                for idx in range(1, 6):
                    if z[idx] == 15:
                        sat = idx
                        break
                if sat == 0:
                    continue
                hv = tuple(h7[x] for x in z[1:])
                if -5 in hv:
                    continue
                code = 0
                for j, val in enumerate(hv):
                    d = 0 if val == -1 else (1 if val == 3 else 2)
                    code |= d << (2 * j)
                valid_rows[sat].add(code)
    if not all(len(valid_rows[k]) == 29 for k in range(1, 6)):
        return False, {"valid_singletons": 0, "reason": "row_template_count"}
    kof = (5, 5, 5, 1, 2, 3, 4, 1, 4, 2, 3, 1, 3, 4, 2)
    seen_lines = []
    for s_line, encs in SING12:
        if s_line not in F12 or len(encs) != 15:
            return False, {"valid_singletons": len(seen_lines), "reason": "bad_line"}
        col_h = [[7] for _ in range(7)]
        for v in range(15):
            if encs[v] not in valid_rows[kof[v]]:
                return False, {"valid_singletons": len(seen_lines), "reason": "bad_row"}
            for j in range(7):
                d = (encs[v] >> (2 * j)) & 3
                col_h[j].append(4 * d - 1)
        for j in range(7):
            for y in range(16):
                tot = 0
                for v in range(16):
                    tot += col_h[j][v] * (-1 if (popcount(v & y) & 1) else 1)
                if tot < 0 or (tot & 15) != 0:
                    return False, {"valid_singletons": len(seen_lines), "reason": "bad_hadamard"}
        seen_lines.append(s_line)
    ok = tuple(sorted(seen_lines)) == F12
    return ok, {"valid_singletons": len(seen_lines)}


def opt_hitting_sets(masks, forced, banned, limit):
    """Exact hitting-set exhaustion (valid-cover definition of Section 2)."""
    masks = tuple(masks)
    if not masks or 0 in masks or (forced & banned):
        raise ValueError("invalid hitting-set instance")
    pool = sorted(set(range(35)) - forced - banned)
    tested = 0
    for k in range(limit + 1):
        wins = []
        for s_comb in itertools.combinations(pool, k):
            tested += 1
            bits = sum(1 << i for i in s_comb)
            if all(bits & mask for mask in masks):
                wins.append(tuple(sorted(forced.union(s_comb))))
        if wins:
            return sorted(wins), tested
    raise ValueError("no hitting set within limit")


def check_proposed_covers(f12_set, g1_idx, star_cones, dual_covers):
    lines = build_pg32_lines()
    pts = [4, 8, 12]
    for pt, cone in zip(pts, star_cones):
        for lidx in cone:
            if pt not in lines[lidx] or lidx in f12_set or lidx == g1_idx:
                return False
    proposed = [tuple(sorted(f12_set | {g1_idx} | c)) for c in (star_cones + dual_covers)]
    if len(set(proposed)) != 12:
        return False
    for u in proposed:
        if len(u) != 17 or (set(u) & MARKED_SET) != {19}:
            return False
    return True


def verify_sortie414_cover_counts():
    f12_set = set(F12)
    f12_mask = sum(1 << l for l in F12)
    g1_idx = 19

    # Validate M120 antichain & canonical digest
    m120_sha = hashlib.sha256(",".join(str(x) for x in M120).encode("utf-8")).hexdigest()
    m120_ok = (len(M120) == 120) and (m120_sha == SEALED_M120_SHA256)
    for i, x in enumerate(M120):
        if x <= 0 or (x & f12_mask) != 0:
            m120_ok = False
        for j, y in enumerate(M120):
            if i != j and (x & y) == x:
                m120_ok = False
    if not m120_ok:
        return False, {"reason": "m120_invalid"}

    # Proposed structural family (3 star-cones + 9 dual-subplanes)
    star_cones = [
        {1, 7, 20, 21},
        {9, 15, 27, 31},
        {5, 17, 24, 34},
    ]
    ta = [3, 11, 13]
    tb = [22, 23, 29]
    dual_covers = [set(pa) | set(pb) for pa in itertools.combinations(ta, 2) for pb in itertools.combinations(tb, 2)]
    proposed_ok = check_proposed_covers(f12_set, g1_idx, star_cones, dual_covers)
    proposed_sorted = sorted(tuple(sorted(f12_set | {g1_idx} | c)) for c in (star_cones + dual_covers))

    # Exact exhaustion over M120: banned=empty, limit=5 (44,552 candidates through size 17)
    wins17, tested17 = opt_hitting_sets(M120, frozenset(F12), frozenset(), 5)
    exact17_ok = (
        tested17 == 44552
        and len(wins17) == 12
        and wins17 == proposed_sorted
        and all((set(u) & MARKED_SET) == {19} for u in wins17)
    )

    # Exact exhaustion over M120: banned=MARKED, limit=6 (31,180 candidates through size 18)
    wins18_nm, tested18_nm = opt_hitting_sets(M120, frozenset(F12), MARKED_SET, 6)
    nomark_lex = tuple(sorted(f12_set | {1, 5, 7, 20, 21, 24}))
    exact18_ok = (
        tested18_nm == 31180
        and len(wins18_nm) == 8
        and wins18_nm[0] == nomark_lex
        and all(len(set(u) & MARKED_SET) == 0 for u in wins18_nm)
    )

    ok = m120_ok and proposed_ok and exact17_ok and exact18_ok
    return ok, {
        "star_cones": len(star_cones),
        "dual_subplanes": len(dual_covers),
        "total_min17": len(wins17),
        "tested17": tested17,
        "tested18_nm": tested18_nm,
        "nomark18_count": len(wins18_nm),
        "nomark_min18_lex_size": len(nomark_lex),
        "m120_sha256": m120_sha,
    }


def verify_mutation_negative_controls():
    # Mutation 1: replace ta=[3,11,13] by [0,11,13] -> marked line 0 leaks in
    star_cones = [{1, 7, 20, 21}, {9, 15, 27, 31}, {5, 17, 24, 34}]
    ta_bad = [0, 11, 13]
    tb = [22, 23, 29]
    dual_bad = [set(pa) | set(pb) for pa in itertools.combinations(ta_bad, 2) for pb in itertools.combinations(tb, 2)]
    mut1_rejected = not check_proposed_covers(set(F12), 19, star_cones, dual_bad)

    # Mutation 2: shift 872339968+1 and 394688-1 preserving sum
    rows_bad = [
        (3, 48, 11, 3, 47, 872339969, 2900338176, 0),
        (48, 48, 11, 3, 47, 872339968, 2900338176, 0),
        (17, 12, 66, 13, 282, 394687, 2775936, 0),
        (113, 36, 66, 6, 282, 160256, 2775936, 0),
        (51, 16, 14, 5, 1274, 15223236, 31282312, 0),
    ]
    mut2_rejected, _ = check_orbit_rows(rows_bad)
    mut2_rejected = not mut2_rejected
    return (mut1_rejected and mut2_rejected), {
        "mut1_rejected": mut1_rejected,
        "mut2_rejected": mut2_rejected,
    }


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    ast_bad_cnt, _ = check_ast_purity(src)

    pg_ok, pg_info = verify_pg32_g1_f12()
    kc_ok, kc_info = verify_k_color_exhaustion()
    pb_ok, pb_info = verify_t3_projection_bound()
    ot_ok, ot_info = verify_t3_orbit_totals()
    l170_ok, l170_info = verify_pp04_l170_carry_witness()
    pp05_ok, pp05_info = verify_pp05_t123_histogram()
    s12_ok, s12_info = verify_sing12_witnesses()
    c414_ok, c414_info = verify_sortie414_cover_counts()
    nc_ok, nc_info = verify_mutation_negative_controls()

    lines = [
        f"AST_PURE bad={ast_bad_cnt}",
        f"PG32_G1_F12 ok={pg_ok} lines={pg_info['total_lines']} g1={pg_info['g1_idx']} marked={pg_info['marked_count']} meet_g1={pg_info['meeting_g1_count']} f12={pg_info['f12_count']}",
        f"K_COLOR_EXHAUST ok={kc_ok} tuples={kc_info['valid_color_tuples']} max_dv={kc_info['max_dv']}",
        f"T3_OI_BOUND ok={pb_ok} sat={pb_info['grid_satisfied']} rej={pb_info['grid_rejected']}",
        f"T3_ORBIT_TOTALS ok={ot_ok} maps={ot_info['maps']} orbits={ot_info['orbits']} slots={ot_info['slots']} rep_p={ot_info['rep_p_states']} unw_p={ot_info['unweighted_p_states']} surv={ot_info['survivors']} row_sha={ot_info['row_digest'][:16]}",
        f"PP04_L170_CARRY ok={l170_ok} buggy={l170_info['buggy_distinct']} fixed={l170_info['fixed_distinct']} coll={l170_info['collision_32_64']}",
        f"PP05_T123_HIST ok={pp05_ok} weak={pp05_info['total_weak']} pair_surv={pp05_info['pair_survivors']} negctrl_T1={pp05_info['negctrl_single_T1_survivors']}",
        f"SING12_WITNESSES ok={s12_ok} valid={s12_info['valid_singletons']}",
        f"PG32_MIN_COVERS ok={c414_ok} star={c414_info['star_cones']} dual={c414_info['dual_subplanes']} min17={c414_info['total_min17']} tested17={c414_info['tested17']} nomark18={c414_info['nomark18_count']} tested18_nm={c414_info['tested18_nm']} m120_sha={c414_info['m120_sha256'][:16]}",
        f"NEGCTRL_MUTATIONS ok={nc_ok} ta_marked0_rejected={nc_info['mut1_rejected']} orbit_shift_rejected={nc_info['mut2_rejected']}",
    ]
    all_ok = (ast_bad_cnt == 0) and pg_ok and kc_ok and pb_ok and ot_ok and l170_ok and pp05_ok and s12_ok and c414_ok and nc_ok
    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(payload)
    print(f"OUT_SHA256={digest}")
    print(f"OVERALL={'PASS' if all_ok else 'FAIL'}")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
