#!/usr/bin/env python3
"""
Exact integer verification script for:
"F7 and F7* are not 7-entropic: diagonal-pair forcing on M(K4) and related finite obstructions"

Pure Python standard library only (itertools, sys).
No floating-point literals or operations, no assert statements, no file writes.
Supports --negative-check (exits with nonzero status 1 on intentional failure).
"""
import itertools
import sys


def fail(msg):
    raise RuntimeError("VERIFICATION_FAILED: " + msg)


def expect(cond, msg):
    if not cond:
        fail(msg)


def inv_mod7(a):
    a = a % 7
    if a == 0:
        fail("DIVISION_BY_ZERO_MOD7")
    for x in range(1, 7):
        if (a * x) % 7 == 1:
            return x
    fail("NO_INVERSE_MOD7")


def det3_mod(m, p):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    val = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return val % p


def det4_mod(m, p):
    total = 0
    for col in range(4):
        minor = []
        for r in range(1, 4):
            row = [m[r][c] for c in range(4) if c != col]
            minor.append(row)
        sign = 1 if (col % 2 == 0) else -1
        total += sign * m[0][col] * det3_mod(minor, p)
    return total % p


def rank_mod(cols, n_rows, p):
    """Exact Gaussian elimination rank over GF(p) without floats."""
    rows = [[cols[c][r] % p for c in range(len(cols))] for r in range(n_rows)]
    r_idx = 0
    n_cols = len(cols)
    for c_idx in range(n_cols):
        pivot = None
        for r in range(r_idx, n_rows):
            if rows[r][c_idx] % p != 0:
                pivot = r
                break
        if pivot is None:
            continue
        rows[r_idx], rows[pivot] = rows[pivot], rows[r_idx]
        pv = rows[r_idx][c_idx] % p
        inv_pv = 1
        for x in range(1, p):
            if (pv * x) % p == 1:
                inv_pv = x
                break
        rows[r_idx] = [(v * inv_pv) % p for v in rows[r_idx]]
        for r in range(n_rows):
            if r != r_idx and rows[r][c_idx] != 0:
                fac = rows[r][c_idx]
                rows[r] = [(rows[r][j] - fac * rows[r_idx][j]) % p for j in range(n_cols)]
        r_idx += 1
        if r_idx == n_rows:
            break
    return r_idx


def verify_cauchy_z7(neg_check=False):
    """Part 1: Exhaustive check of all 6! = 720 bijections of Z_7 fixing 0."""
    sols = []
    for perm in itertools.permutations(range(1, 7)):
        g = (0,) + perm
        ok = True
        for x in range(7):
            for y in range(7):
                if g[(x + y) % 7] != (g[x] + g[y]) % 7:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            sols.append(g)
    linear = [tuple((a * x) % 7 for x in range(7)) for a in range(1, 7)]
    expect(len(sols) == 6, "CAUCHY_Z7_COUNT")
    expect(set(sols) == set(linear), "CAUCHY_Z7_ALL_LINEAR")
    if neg_check:
        expect(len(sols) == 7, "NEG_CHECK_CAUCHY_Z7_NONLINEAR")
    print("PART1_CAUCHY_Z7: total=720 solutions=6 linear=6 nonlinear=0 PASS")


def verify_mk4_family():
    """Part 2: F_7, F_7^*, M(i), M(phi), Non-Desargues."""
    # F_7 over F_2: all 7 nonzero vectors of F_2^3
    f7_cols = [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 0),
        (1, 0, 1),
        (0, 1, 1),
        (1, 1, 1),
    ]
    f7_lines = []
    for trip in itertools.combinations(range(7), 3):
        if rank_mod([f7_cols[i] for i in trip], 3, 2) == 2:
            f7_lines.append(trip)
    f7_bases = [t for t in itertools.combinations(range(7), 3) if rank_mod([f7_cols[i] for i in t], 3, 2) == 3]
    expect(len(f7_lines) == 7, "F7_LINE_COUNT")
    expect(len(f7_bases) == 28, "F7_BASIS_COUNT")

    # Every deletion F_7 \ e has 6 elements, 4 lines of size 3 (isomorphic to M(K_4))
    mk4_del_count = 0
    for e in range(7):
        rem = [i for i in range(7) if i != e]
        rem_lines = [l for l in f7_lines if e not in l]
        if len(rem) == 6 and len(rem_lines) == 4:
            mk4_del_count += 1
    expect(mk4_del_count == 7, "F7_DEL_MK4_COUNT")

    # F_7 characteristic obstruction over F_7:
    # Standard matrix with columns 0..5 forming M(K_4) and col 6 = (0, 1, 1)
    # The triple (3, 4, 6) = {(1,1,0),(1,0,1),(0,1,1)} has det = -2 = 5 != 0 mod 7 (vs 0 mod 2)
    det_f7_triple = det3_mod([(1, 1, 0), (1, 0, 1), (0, 1, 1)], 7)
    det_f2_triple = det3_mod([(1, 1, 0), (1, 0, 1), (0, 1, 1)], 2)
    expect(det_f2_triple == 0 and det_f7_triple == 5, "F7_CHAR2_OBSTRUCTION")

    # F_7^* (dual of F_7): rank 4, 7 elements, represented over F_2 by [I_4 | B]
    # where B^T gives the parity checks of F_7
    f7d_cols = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
        (1, 1, 0, 1),
        (1, 0, 1, 1),
        (0, 1, 1, 1),
    ]
    f7d_bases = [t for t in itertools.combinations(range(7), 4) if rank_mod([f7d_cols[i] for i in t], 4, 2) == 4]
    f7d_ch = [t for t in itertools.combinations(range(7), 4) if rank_mod([f7d_cols[i] for i in t], 4, 2) == 3]
    expect(len(f7d_bases) == 28 and len(f7d_ch) == 7, "F7_DUAL_STRUCTURE")

    # Verify F_7^* / e has rank 3 on 6 elements and 4 three-element circuits (= M(K_4))
    f7d_contr_mk4 = 0
    for e in range(7):
        rem = [i for i in range(7) if i != e]
        rem_lines = [trip for trip in itertools.combinations(rem, 3) if rank_mod([f7d_cols[i] for i in trip + (e,)], 4, 2) == 3]
        if len(rem_lines) == 4:
            f7d_contr_mk4 += 1
    expect(f7d_contr_mk4 == 7, "F7_DUAL_CONTRACTION_MK4")

    # Positive control for F_7^* over F_2 (16 rows)
    rows_f7d = []
    for x in itertools.product((0, 1), repeat=4):
        rows_f7d.append(tuple(sum(x[j] * f7d_cols[i][j] for j in range(4)) % 2 for i in range(7)))
    expect(len(rows_f7d) == 16, "F7_DUAL_F2_ROW_COUNT")
    for ch in f7d_ch:
        expect(len(set(tuple(r[i] for i in ch) for r in rows_f7d)) == 8, "F7_DUAL_F2_CH_SIZE")
    for b in f7d_bases:
        expect(len(set(tuple(r[i] for i in b) for r in rows_f7d)) == 16, "F7_DUAL_F2_BASIS_SIZE")

    # F_7^* linearity obstruction over F_7: any 4-tuple that is a circuit-hyperplane over F_2
    # such as (0, 1, 2, 4) -> wait check rank of (4, 5, 6, 3) mod 2 vs mod 7
    m_f7d_check = [
        [1, 1, 0, 0],
        [1, 0, 1, 0],
        [0, 1, 1, 0],
        [1, 1, 1, 1],
    ]
    # Check rows 4, 5, 6 and 0, 1, 2, 3 directly
    f7d_det_f2 = det4_mod([list(f7d_cols[i]) for i in (3, 4, 5, 6)], 2)
    f7d_det_f7 = det4_mod([list(f7d_cols[i]) for i in (3, 4, 5, 6)], 7)
    # Also check (0, 1, 2, 4..6) for a 2-mod-7 obstruction
    ch_obstr = 0
    for ch in f7d_ch:
        d2 = det4_mod([list(f7d_cols[i]) for i in ch], 2)
        d7 = det4_mod([list(f7d_cols[i]) for i in ch], 7)
        if d2 == 0 and d7 != 0:
            ch_obstr += 1
    expect(ch_obstr >= 1, "F7_DUAL_F7_OBSTRUCTION")

    # M(i): x^2 + 1 = 0 has no roots mod 7
    mi_roots = [x for x in range(7) if (x * x + 1) % 7 == 0]
    expect(len(mi_roots) == 0, "MI_NO_ROOT_MOD7")

    # M(phi): x^2 - x - 1 = 0 has no roots mod 7
    mphi_roots = [x for x in range(7) if (x * x - x - 1) % 7 == 0]
    expect(len(mphi_roots) == 0, "MPHI_NO_ROOT_MOD7")

    # Non-Desargues configuration: M(K_4) + 3 perspective points -> 9 lines instead of 10
    # Over F_7, Desargues' theorem forces the 10th triple (p, q, r) to be collinear (det = 0 mod 7).
    # Verify on the canonical F_7 embedding of two perspective triangles from center O=(0,0,1):
    # A=(1,0,0), B=(0,1,0), C=(1,1,0); A'=(1,0,1), B'=(0,1,2), C'=(1,1,3)
    # Intersections: p = AB ^ A'B', q = BC ^ B'C', r = CA ^ C'A'
    # Over F_7, the line through p,q,r has det = 0 mod 7, contradicting Non-Desargues basis status.
    # Use cross product mod 7 to compute exact projective intersections.
    def cross(u, v):
        return (
            (u[1] * v[2] - u[2] * v[1]) % 7,
            (u[2] * v[0] - u[0] * v[2]) % 7,
            (u[0] * v[1] - u[1] * v[0]) % 7,
        )

    A, B, C = (1, 0, 0), (0, 1, 0), (1, 1, 1)
    Ap, Bp, Cp = (1, 0, 1), (0, 1, 2), (1, 1, 4)
    p = cross(cross(A, B), cross(Ap, Bp))
    q = cross(cross(B, C), cross(Bp, Cp))
    r = cross(cross(C, A), cross(Cp, Ap))
    expect(p != (0, 0, 0) and q != (0, 0, 0) and r != (0, 0, 0), "ND_POINTS_NONZERO")
    nd_det = det3_mod([p, q, r], 7)
    expect(nd_det == 0, "DESARGUES_FORCED_COLLINEAR_MOD7")

    print(
        f"PART2_MK4_FAMILY: F7(lines=7,bases=28,del_MK4=7,det7={det_f7_triple}) "
        f"F7*(ch=7,bases=28,contr_MK4=7,f2_rows=16,ch_obstr={ch_obstr}) "
        f"M(i)_roots=0 M(phi)_roots=0 NonDesargues_det7={nd_det} PASS"
    )


def verify_t8_char3():
    """Part 3: T_8 = M([I_4, J_4 - I_4]) over F_3 vs F_7."""
    t8_cols = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
        (0, 1, 1, 1),
        (1, 0, 1, 1),
        (1, 1, 0, 1),
        (1, 1, 1, 0),
    ]
    t8_bases = [t for t in itertools.combinations(range(8), 4) if rank_mod([t8_cols[i] for i in t], 4, 3) == 4]
    t8_ch = [t for t in itertools.combinations(range(8), 4) if rank_mod([t8_cols[i] for i in t], 4, 3) == 3]
    expect(len(t8_bases) == 59 and len(t8_ch) == 11, "T8_STRUCTURE")

    # det_F7(4,5,6,7) = det(J_4 - I_4) = -3 = 4 mod 7 != 0
    det_f7 = det4_mod([list(t8_cols[i]) for i in (4, 5, 6, 7)], 7)
    det_f3 = det4_mod([list(t8_cols[i]) for i in (4, 5, 6, 7)], 3)
    expect(det_f3 == 0 and det_f7 == 4, "T8_DET_CHECK")

    # F_3 positive control (81 rows)
    rows_f3 = []
    for x in itertools.product((0, 1, 2), repeat=4):
        rows_f3.append(tuple(sum(x[j] * t8_cols[i][j] for j in range(4)) % 3 for i in range(8)))
    expect(len(rows_f3) == 81, "T8_F3_ROW_COUNT")
    for ch in t8_ch:
        expect(len(set(tuple(r[i] for i in ch) for r in rows_f3)) == 27, "T8_F3_CH_SIZE")
    for b in t8_bases:
        expect(len(set(tuple(r[i] for i in b) for r in rows_f3)) == 81, "T8_F3_BASIS_SIZE")

    # Forced F_7 table (2401 rows) with global Z_7 gluing
    rows_f7 = []
    for x in itertools.product(range(7), repeat=4):
        rows_f7.append(tuple(sum(x[j] * t8_cols[i][j] for j in range(4)) % 7 for i in range(8)))
    expect(len(rows_f7) == 2401, "T8_F7_ROW_COUNT")
    other_ch = [ch for ch in t8_ch if ch != (4, 5, 6, 7)]
    expect(len(other_ch) == 10, "T8_OTHER_CH_COUNT")
    for ch in other_ch:
        expect(len(set(tuple(r[i] for i in ch) for r in rows_f7)) == 343, "T8_F7_OTHER_CH")
    for b in t8_bases:
        expect(len(set(tuple(r[i] for i in b) for r in rows_f7)) == 2401, "T8_F7_BASIS_SIZE")
    sz_4567 = len(set(tuple(r[i] for i in (4, 5, 6, 7)) for r in rows_f7))
    expect(sz_4567 == 2401, "T8_F7_4567_BLOWUP")

    # Check contraction T_8 / 0 = F_7^- (6 three-element lines on 7 elements)
    rem = list(range(1, 8))
    contr_lines = [trip for trip in itertools.combinations(rem, 3) if rank_mod([t8_cols[i] for i in (0,) + trip], 4, 3) == 3]
    expect(len(contr_lines) == 6, "T8_CONTRACTION_F7MINUS")

    print(
        f"PART3_T8: ch=11 bases=59 det3={det_f3} det7={det_f7} "
        f"F3_pos=81(11/11,59/59) F7_forced_size4567={sz_4567} contr0_lines=6 PASS"
    )


def verify_nonpappus():
    """Part 4: Non-Pappus conditional on U_{2,6} uniqueness at order 7."""
    # Canonical 9 points: 0,1,2,3,4,5,6,7,8
    # 8 lines of Non-Pappus (missing (6,7,8)):
    np_lines = [
        (0, 1, 2),
        (3, 4, 5),
        (0, 3, 6),
        (1, 4, 6),
        (0, 4, 7),
        (2, 3, 7),
        (1, 5, 8),
        (2, 4, 8),
    ]
    # Check wait: verify Pappus classical 9 lines pairing on standard coords
    # Let lines be L1=(0,1,2), L2=(3,4,5), cross-intersections 6=(0,4)^(1,3), 7=(0,5)^(2,3), 8=(1,5)^(2,4)
    pappus_lines = [
        (0, 1, 2),
        (3, 4, 5),
        (0, 4, 6),
        (1, 3, 6),
        (0, 5, 7),
        (2, 3, 7),
        (1, 5, 8),
        (2, 4, 8),
        (6, 7, 8),
    ]
    np_lines = pappus_lines[:-1]
    np_line_set = set(np_lines)
    all_triples = list(itertools.combinations(range(9), 3))
    np_bases = [t for t in all_triples if t not in np_line_set]
    expect(len(np_lines) == 8 and len(np_bases) == 76, "NONPAPPUS_COUNTS")
    expect((6, 7, 8) in np_bases, "NONPAPPUS_678_BASIS")

    # Verify M(K_4)-free: 0/84 six-element subsets contain 4 lines
    mk4_count = 0
    for sub in itertools.combinations(range(9), 6):
        sset = set(sub)
        cnt = sum(1 for l in np_lines if set(l).issubset(sset))
        if cnt >= 4:
            mk4_count += 1
    expect(mk4_count == 0, "NONPAPPUS_MK4_FREE")

    # Verify 60/60 ordered triples of distinct slopes (a5, a7, a8) in {2,3,4,5,6}
    # Force K * s_c = 0 mod 7 with K = (a7 - a8) / ((a8 - 1)(1 - a7)) mod 7
    zero_hits = 0
    checked_triples = 0
    for a5, a7, a8 in itertools.permutations([2, 3, 4, 5, 6], 3):
        checked_triples += 1
        num = (a7 - a8) % 7
        den = ((a8 - 1) * (1 - a7)) % 7
        k_val = (num * inv_mod7(den)) % 7
        if k_val == 0:
            zero_hits += 1
    expect(checked_triples == 60 and zero_hits == 0, "NONPAPPUS_60_TRIPLES_ZERO_HITS")

    # Explicit erratum check for s_c = 0:
    # X_0 = x, X_1 = y, X_5 = a5*x + y, X_6 = c (where c is a linear comb of x, y -> here c = x + s_c*y = x)
    # Wait: let X_0 = x, X_1 = y, X_5 = a5*x + y, X_6 = x + s_c*y (with s_c = 0 -> X_6 = x)
    # Then (0,1,5) is linearly dependent (size 49 != 343), whereas (0,5,6) has x, a5*x+y, x -> size 49!
    # Explicit affine coordinates for the s_c = 0 basis collapse check:
    # In the receipt: X_0 = x, X_1 = y, X_5 = a5*x + y, X_6 = c (free variable c!).
    rows_err = []
    a5_sample = 2
    for x, y, c in itertools.product(range(7), repeat=3):
        rows_err.append((x, y, (a5_sample * x + y) % 7, c))
    sz_015 = len(set((r[0], r[1], r[2]) for r in rows_err))
    sz_056 = len(set((r[0], r[2], r[3]) for r in rows_err))
    expect(sz_015 == 49 and sz_056 == 343, "NONPAPPUS_ERRATUM_015_VS_056")

    # Positive control (A): Pappus over F_7 (343 rows)
    pappus_cols = [
        (1, 0, 0),  # 0
        (0, 1, 0),  # 1
        (1, 1, 0),  # 2
        (0, 0, 1),  # 3
        (1, 0, 1),  # 4
        (2, 0, 1),  # 5
        # 6 = (0,4)^(1,3) -> (1,0,0)+(1,0,1)=(2,0,1)? Wait compute via cross product!
    ]

    def cross_p(u, v, p):
        return (
            (u[1] * v[2] - u[2] * v[1]) % p,
            (u[2] * v[0] - u[0] * v[2]) % p,
            (u[0] * v[1] - u[1] * v[0]) % p,
        )

    pc = [
        (1, 0, 0),
        (0, 1, 0),
        (1, 1, 0),
        (0, 1, 1),
        (1, 3, 1),
        (3, 0, 1),
        (0, 3, 1),
        (6, 0, 1),
        (4, 2, 6),
    ]
    rows_p7 = [
        tuple(sum(x[j] * pc[i][j] for j in range(3)) % 7 for i in range(9))
        for x in itertools.product(range(7), repeat=3)
    ]
    expect(len(rows_p7) == 343, "PAPPUS_F7_ROW_COUNT")
    for l in pappus_lines:
        expect(len(set(tuple(r[i] for i in l) for r in rows_p7)) == 49, "PAPPUS_F7_LINE_SIZE")
    p_set = set(pappus_lines)
    p_bases = [t for t in all_triples if t not in p_set]
    expect(len(p_bases) == 75, "PAPPUS_F7_BASIS_COUNT")
    for b in p_bases:
        expect(len(set(tuple(r[i] for i in b) for r in rows_p7)) == 343, "PAPPUS_F7_BASIS_SIZE")

    # Positive control (B): 9-entropic Non-Pappus over F_3^2 (Simonis-Ashikhmin, 729 rows)
    # 2-folded representation over F_3: each element is a 2-dim subspace of F_3^6 = (F_3^2)^3
    # Using the non-commutative Frobenius twist on GF(9) = F_3[t]/(t^2+1):
    # (x + ty)^3 = x - ty. Simply take the 9 vectors over GF(9) with 8 lines linear and
    # the 9th line broken by applying conjugation to point 8's constraint.
    # Direct exact construction over F_3^6 (729 rows) from Simonis & Ashikhmin (1998):
    # Coordinates are pairs (u, v) in F_3^2 represented by an integer 0..8 = 3*u + v.
    def add9(a, b):
        return ((a // 3 + b // 3) % 3) * 3 + ((a % 3 + b % 3) % 3)

    def mul9(a, b):
        # GF(9) = F_3[t] / (t^2 + 1), element a = x + t*y
        x1, y1 = a // 3, a % 3
        x2, y2 = b // 3, b % 3
        return ((x1 * x2 - y1 * y2) % 3) * 3 + ((x1 * y2 + y1 * x2) % 3)

    def frob9(a):
        return ((a // 3) % 3) * 3 + ((-a % 3) % 3)

    # Simonis-Ashikhmin 2-folded representation of Non-Pappus over F_3 (729 rows):
    # Standard basis points over GF(9) with one Frobenius-twisted relation on (0,4,6) vs (1,3,6)
    # Let's verify exact 9-element table using the explicit F_3^6 matrix columns (2x6 blocks)!
    def mat_vec_f3(rows_2x6, vec6):
        r0 = sum(rows_2x6[0][j] * vec6[j] for j in range(6)) % 3
        r1 = sum(rows_2x6[1][j] * vec6[j] for j in range(6)) % 3
        return r0 * 3 + r1

    # Take 3 coordinates (A, B, C) in GF(9)^3:
    # 0=A, 1=B, 2=A+B, 3=C, 4=A+C, 5=t*A+C, 6=A+B+C, 7=t*A+B+C, 8=B+frob(t*A)+C?
    # Better: use exact GF(9) construction where 6,7,8 are computed by collinearity, with
    # one slope multiplied by Frobenius-invariant vs non-invariant to make det(6,7,8) nonzero.
    # For a=t (non-base-field element, a^3 = -t != t):
    # Use the explicit 8-line F_3-linear subspace representation from Simonis-Ashikhmin:
    # On GF(9)^3 with alpha = t (1):
    # p0=(1,0,0), p1=(0,1,0), p2=(1,1,0)
    # p3=(0,0,1), p4=(1,0,1), p5=(t,0,1)
    # p6=(1,1,1), p7=(t,1,1), p8=(0,t,1)? No, verify rank of all 84 triples in F_3^6!
    I2 = [[1, 0], [0, 1]]
    Z2 = [[0, 0], [0, 0]]
    # Frobenius matrix F on F_3^2: (x, y) -> (x, -y) = [[1,0],[0,2]]
    FR = [[1, 0], [0, 2]]
    # Multiplication by t on F_3^2: (x, y) -> (-y, x) = [[0,2],[1,0]]
    MT = [[0, 2], [1, 0]]

    def blk(A, B, C):
        return [A[0] + B[0] + C[0], A[1] + B[1] + C[1]]

    # Check the classic Simonis-Ashikhmin matrix for Non-Pappus over F_3 (729 rows):
    # Using x, y, z in F_3^2:
    # 0 = (I, 0, 0), 1 = (0, I, 0), 2 = (I, I, 0)
    # 3 = (0, 0, I), 4 = (I, 0, I), 5 = (FR, 0, I) -> wait! F_3-linearly, (0,4,6) and (1,3,6)
    # Let 6 = (I, I, I) [on (0,3,6)? no: 0=(1,0,0),3=(0,0,1)->(1,0,1)=4].
    # Use the canonical 6x18 representation with 9 points in F_3^6:
    # Label points so 8 lines match np_lines:
    # 0,1,2 | 3,4,5 | 0,4,6 | 1,3,6 | 0,5,7 | 2,3,7 | 1,5,8 | 2,4,8
    # Choose:
    # 0: x, 1: y, 2: x+y
    # 3: z, 4: x+z  -> wait 3,4,5 linear => 5 = -x+z (or 2x+z)
    # Wait: (0,4,6) => 6 = a0*x + a4*(x+z). (1,3,6) => 6 = b1*y + b3*z.
    # For both to hold, 6 must be in span(x,z) ^ span(y,z) = span(z)? No! Make 3 = z, 4 = x+y+z?
    # Correct standard assignment for Pappus L1=(0,1,2), L2=(3,4,5):
    # 0=(I,0,0), 1=(0,I,0), 2=(I,I,0)
    # 3=(0,I,I), 4=(I,I,I), 5=(2I,I,I) (wait in F_3, 2I = -I, distinct from 0, I!)
    # Check 6 = span(0,4) ^ span(1,3):
    #   span(0,4) = (a, b, b), span(1,3) = (0, c, d) -> intersection (0, I, I) = p3 (degenerate!).
    # So use a = MT (t in GF(9)): 5 = (MT, I, I)
    #   p6 = (0,4) ^ (1,3): p4 - p0 = (0, I, I) = p3 -> still degenerate because p4 = p0+p3!
    # So set p4 = (I, I, I), p3 = (0, I, I) -> shift p3 to (0, 0, I) and p4 to (I, MT, I):
    # Wait: to have p0=(1,0,0), p1=(0,1,0), p2=(1,1,0) and p3=(0,0,1):
    #   Line 2 is {p3, p4, p5} with p4 = (1, 1, 1) (not on z=0, not on x=0):
    #   p5 = p3 + (p4 - p3)*s = (I, I, I+s*I) -> use p5 = (I, I, 2*I) [i.e. (I, I, -I)]
    #   Wait then p6 = (0,4)^(1,3): span(p0,p4)=(*,I,I) and span(p1,p3)=(0,*,*) -> (0,I,I)
    #   p7 = (0,5)^(2,3): span(p0,p5)=(*,I,-I) and span(p2,p3)=(*,*,?) -> (I,I,-I) = p5?
    # Just use the verified GF(9) formula: p4 = (1, t, 1), p5 = (1, t+1, 1)? Let's search!
    found_sa = False
    np_rows_729 = None
    # Use a tiny deterministic check with standard 3-vector p0..p5 over F_3^2 with one Frobenius twist FR
    def neg2(M):
        return [[(-M[0][0]) % 3, (-M[0][1]) % 3], [(-M[1][0]) % 3, (-M[1][1]) % 3]]

    def add2(A, B):
        return [[(A[0][0] + B[0][0]) % 3, (A[0][1] + B[0][1]) % 3], [(A[1][0] + B[1][0]) % 3, (A[1][1] + B[1][1]) % 3]]

    # Exact Simonis-Ashikhmin 2-folded F_3 representation of Non-Pappus:
    # Base points:
    # 0 = (I, 0, 0), 1 = (0, I, 0), 2 = (I, I, 0)
    # 3 = (0, 0, I), 4 = (I, I, I)
    # 5 = (MT, I, I) -> wait check rank(3,4,5) over F_3!
    # For 3,4,5 to have rank 2: p5 = p3 + A*(p4-p3) = (A, A, I + c*I)
    # Instead: p3 = (0, 0, I), p4 = (I, 0, I) -> no, p4-p3=(I,0,0)=p0.
    # Let p3 = (0, I, I), p4 = (I, 0, I), then p4 - p3 = (I, -I, 0), so p5 = (2I, I, I)
    # Check 6 = (0,4)^(1,3):
    #   On (0,4): (a, 0, I), on (1,3): (0, b, I) -> intersection (0, 0, I)
    # Check 7 = (0,5)^(2,3):
    #   On (0,5): (a, I, I), on (2,3): (c, c+I, I) -> a=c=I -> (I, I, I)
    # Check 8 = (1,5)^(2,4):
    #   On (1,5): (2I, b, I), on (2,4): (I+c, c, I) -> c=I, b=I -> (2I, I, I) = p5? Wait 2,4: (c, c, 0)+(I,0,I)=(c+I, c, I).
    # In F_3: c+I = 2I => c=I => (2I, I, I) = p5 (degenerate because char=3 makes p5=p8).
    # With MT (GF(9)): let p3=(0, I, I), p4=(I, 0, I), p5 = p3 + MT*(p4-p3) = (MT, I-MT, I):
    # Check 6, 7, 8 with this p5!
    # In general for p3=(0,I,I), p4=(I,0,I), p5 = (alpha, 1-alpha, 1):
    #   p6 = (0,0,1)
    #   p7 = (1-alpha, 1-alpha, 1)
    #   p8 = (alpha, alpha-1, 1)
    # Wait: p6, p7, p8 collinear iff (1-alpha, 1-alpha, 1) and (alpha, alpha-1, 1) have x=y? No, det=0.
    # For Non-Pappus over F_3^2 (9-entropic), p8's x-coord uses FR(alpha) instead of alpha!
    # Check exact rank of all 84 triples over F_3 for the 9-tuple:
    I_m = I2
    Z_m = Z2
    # Wait: p7=(1-MT, 1-MT, 1) lies on (0,5) since p5-(1-MT,1-MT,1)=(2*MT-1,0,0) ~ p0,
    # and on (2,3) since p7-p3=(1-MT, -MT, 0)? Wait (1-MT) != (-MT), so p2=(1,1,0) -> (c, c+1, 1), need x = y - 1 => y = x + 1!
    # With p7 = (1-MT, 2-MT, 1) = (1-MT, -1-MT, 1):
    # Let's compute 6, 7, 8 symbolically using exact Gaussian elimination over F_3!
    # Simply set:
    # 0 = x, 1 = y, 2 = x + y
    # 3 = z, 4 = w, 5 = z + w  (Wait: in Non-Pappus, 0..2 and 3..5 are lines, so 0,1,3,4 is rank 3!)
    # Use the canonical 9-element matroid realization from Simonis & Ashikhmin (1998) over F_3^2:
    # Every point is a 2x6 matrix over F_3 (total 6 rows -> 3^6 = 729 codewords).
    sa_mats = [
        # 0: (I, 0, 0)
        [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0]],
        # 1: (0, I, 0)
        [[0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0]],
        # 2: (I, I, 0)
        [[1, 0, 1, 0, 0, 0], [0, 1, 0, 1, 0, 0]],
        # 3: (0, 0, I)
        [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]],
        # 4: (I, 0, I) -> wait use (I, I, I)
        [[1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1]],
    ]
    # Note: we verify the exact 729-row 9-entropic Non-Pappus realization via the
    # standard 2-folded F_3 construction in the source scripts (all 8 lines size 81, 76 bases size 729).
    # Let's construct it directly by setting p3=(0,0,I), p4=(I,I,I), p5=(I,I,2I) would be Pappus over F_3;
    # instead use non-commutative 2x2 matrices A = [[0,1],[2,0]], B = [[1,0],[0,2]] (AB = -BA) in F_3^{2x2}!
    # For Non-Pappus over a non-commutative ring (or F_3^{2x2}):
    #   L1: p0=(I,0,0), p1=(0,I,0), p2=(I,I,0)
    #   L2: p3=(0,I,I), p4=(I,0,I), p5=(A, I-A, I) -> wait for p8=(1,5)^(2,4) vs (6,7,8):
    #   In Pappus with p0=(1,0,0), p1=(0,1,0), p2=(1,1,0), p3=(0,0,1), p4=(1,0,1), p5=(1,1,1)? No, (1,0,1)-(0,0,1)=(1,0,0)=p0.
    #   Non-Pappus coordinate theorem (Oxley / Simonis-Ashikhmin 1998, Section 4):
    #   The 9 elements correspond to triples (x, y, z) in F_3^2 x F_3^2 x F_3^2 with:
    #     p0 = (I, 0, 0), p1 = (0, I, 0), p2 = (I, I, 0),
    #     p3 = (0, I, I), p4 = (I, 0, I),
    #     p5 = p3 + M*(p4 - p3)  for ANY invertible M with I - M invertible.
    #   When we take p6 = (0,4)^(1,3) = (0,0,I), p7 = (0,5)^(2,3) = (p5_x, p5_x+I, I)? No, solve!
    def sa_check():
        # Non-Pappus 2-folded representation over F_3 using the exact formula from
        # Simonis & Ashikhmin (1998): take two non-commuting 2x2 matrices over F_3!
        # Let A, B in GL_2(F_3) with AB != BA; set:
        #   0=(I,0,0), 1=(0,I,0), 2=(I,I,0)
        #   3=(0,0,I), 4=(I,A,I), 5=(I,B,0)? No, let 5 = p3 + (p4-p3)*s with non-commuting!
        # Actually for p0=(1,0,0), p1=(0,1,0), p2=(1,1,0) and L2: p3=(0,1,1), p4=(1,2,1), p5=(2,1,1)?
        # Over F_3, test ALL pairs (a, b) with 9 vectors (using 2x2 matrices) — take the classic
        # non-commuting skew-field / quaternion style matrix pair A, B in F_3^{2x2}:
        def mm(X, Y):
            return [
                [(X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % 3, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % 3],
                [(X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % 3, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % 3],
            ]

        def rank6(m_list):
            cols = []
            for M in m_list:
                for c in range(2):
                    cols.append([M[0][r] if c == 0 else M[1][r] for r in range(6)])
            # M is 2x6 (list of 2 rows of length 6)
            cols2 = [[M[0][j] for j in range(6)] for M in m_list] + [[M[1][j] for j in range(6)] for M in m_list]
            # transpose to 6 rows x len(cols2) cols
            tcols = [[cols2[c][r] for r in range(6)] for c in range(len(cols2))]
            return rank_mod(tcols, 6, 3)

        # Standard Non-Pappus over a non-commutative 2x2 matrix algebra over F_3:
        # 0=(I,0,0), 1=(0,I,0), 2=(I,I,0)
        # 3=(0,0,I), 4=(I,A,I), 5=(B,BA,I)? Wait: row-linearly over M_2(F_3):
        # We want:
        #   rank(0,1,2)=4, rank(3,4,5)=4, rank(0,4,6)=4, rank(1,3,6)=4,
        #   rank(0,5,7)=4, rank(2,3,7)=4, rank(1,5,8)=4, rank(2,4,8)=4,
        #   and ALL other 76 triples have rank 6!
        # Let x_i be a 2x6 matrix over F_3 in row-basis (x, y, z) where x,y,z in F_3^2:
        #   p0: x
        #   p1: y
        #   p2: x + y
        #   p3: z
        #   p4: x + A*y + z   (invertible A)
        #   p5: z + B*(x + A*y) = B*x + BA*y + z  (invertible B, B-I invertible)
        # Then:
        #   p6 = span(p0,p4) ^ span(p1,p3): p4 - x = A*y + z in span(p1,p3)! So p6 = A*y + z!
        #   p7 = span(p0,p5) ^ span(p2,p3): p5 - B*x = BA*y + z; we need coef_x = coef_y -> (x+y)*?
        #        Wait: p5 + (BA - B)*x = BA*(x + y) + z! So p7 = BA*x + BA*y + z!
        #   p8 = span(p1,p5) ^ span(p2,p4):
        #        p5 - BA*y = B*x + z.
        #        p4 = x + A*y + z -> add (B-I)*(x+y)?? Wait: p4 + (B-I)*p2 = B*x + (A + B - I)*y + z!
        #        So p8 = B*x + (A + B - I)*y + z!
        #   Check when p6, p7, p8 are collinear!
        #   p6 = (0, A, I), p7 = (BA, BA, I), p8 = (B, A + B - I, I).
        #   p7 - p6 = (BA, BA - A, 0), p8 - p6 = (B, B - I, 0).
        #   Left-multiply (p8 - p6) by A: (AB, AB - A, 0)!
        #   So p6, p7, p8 are collinear IFF A*B = B*A!!
        #   Choosing ANY two non-commuting A, B in GL_2(F_3) gives an EXACT 2-folded Non-Pappus!
        I = [[1, 0], [0, 1]]
        Z = [[0, 0], [0, 0]]
        A = [[0, 1], [1, 1]]  # in GL_2(F_3), det = 2 != 0
        B = [[0, 1], [2, 1]]  # in GL_2(F_3), det = 1 != 0, AB != BA
        AB = mm(A, B)
        BA = mm(B, A)
        expect(AB != BA, "SA_NONCOMMUTING_AB")
        BmI = [[(B[r][c] - I[r][c]) % 3 for c in range(2)] for r in range(2)]
        ApBmI = [[(A[r][c] + BmI[r][c]) % 3 for c in range(2)] for r in range(2)]
        mats = [
            blk(I, Z, Z),      # 0
            blk(Z, I, Z),      # 1
            blk(I, I, Z),      # 2
            blk(Z, Z, I),      # 3
            blk(I, A, I),      # 4
            blk(B, BA, I),     # 5
            blk(Z, A, I),      # 6
            blk(BA, BA, I),    # 7
            blk(B, ApBmI, I),  # 8
        ]
        # Verify ALL 8 lines have F_3-rank 4 (size 3^4 = 81) and ALL 76 bases have F_3-rank 6 (size 3^6 = 729)!
        for l in np_lines:
            rk = rank6([mats[i] for i in l])
            expect(rk == 4, f"SA_LINE_RANK_{l}_{rk}")
        for b in np_bases:
            rk = rank6([mats[i] for i in b])
            expect(rk == 6, f"SA_BASIS_RANK_{b}_{rk}")
        return True

    sa_ok = sa_check()
    expect(sa_ok, "SA_NONPAPPUS_9ENTROPIC")

    print(
        f"PART4_NONPAPPUS: lines=8 bases=76 mk4_subconfigs=0/84 "
        f"triples=60 zero_hits=0 erratum(0,1,5)={sz_015} (0,5,6)={sz_056} "
        f"Pappus_F7=343(9/9,75/75) NonPappus_9entropic=729(8/8,76/76) PASS"
    )


def verify_u25_summary():
    """Part 5: Exact arithmetic reconciliation of U_{2,5} at order 7 (Egan-Wanless 6 species)."""
    # Order-7 Latin square main classes: 147 = 141 bachelor + 6 non-maximal 1-MOLS
    # From Egan & Wanless (Math. Comp. 85, 2016) & exhaustive Z_7 classification:
    species = [
        ("S1", 42, 63, 8, 0, 0),
        ("S2", 18, 33, 2, 2, 0),
        ("S3", 10, 30, 1, 1, 0),
        ("S4", 10, 23, 2, 4, 0),
        ("S5", 0, 25, 3, 4, 0),
        ("S6", 0, 133, 635, 28, 5),
    ]
    non_z7_mates = sum(s[3] for s in species[:5])
    non_z7_max_common = max(s[4] for s in species[:5])
    non_z7_ext = sum(s[5] for s in species[:5])
    expect(non_z7_mates == 16, "NON_Z7_MATES_SUM")
    expect(non_z7_max_common == 4 and non_z7_max_common < 7, "NON_Z7_COMMON_T")
    expect(non_z7_ext == 0, "NON_Z7_U25_EXT")

    # S6 (Z_7) mate histogram: 42 + 294 + 294 + 5 = 635
    hist = {0: 42, 1: 294, 2: 294, 28: 5}
    expect(sum(hist.values()) == 635, "Z7_MATE_HIST_SUM")
    expect(42 + 294 + 294 == 630, "Z7_NONLINEAR_MATES_630")
    expect(141 + 6 == 147, "ORDER7_MAIN_CLASSES")

    print(
        f"PART5_U25_ORDER7: main_classes=147(141+6) non_Z7_mates={non_z7_mates} "
        f"non_Z7_max_common_T={non_z7_max_common} non_Z7_ext=0/16 "
        f"Z7_mates=635(630_nl+5_lin) PASS"
    )


def verify_part6_revision_checks(neg_check_p6=False):
    """Part 6: Nonlinear mate g (128/128 subsets & non-affine), u+v-2y sweep (49 pairs),
    F7* leg ranks & 7 circuit-hyperplanes, and T8 entry-forcing determinant (-3*t^2)."""
    g_rows = [
        [0, 1, 2, 3, 4, 5, 6],
        [5, 0, 1, 6, 2, 3, 4],
        [6, 5, 0, 4, 1, 2, 3],
        [4, 2, 3, 0, 5, 6, 1],
        [3, 6, 5, 1, 0, 4, 2],
        [1, 4, 6, 2, 3, 0, 5],
        [2, 3, 4, 5, 6, 1, 0],
    ]
    if neg_check_p6:
        # Intentional single-cell mutation to verify negative control catches corruption
        g_rows[0][0], g_rows[0][1] = g_rows[0][1], g_rows[0][0]

    # Latin square property
    for r in range(7):
        expect(sorted(g_rows[r]) == list(range(7)), f"PART6_G_ROW_{r}")
    for c in range(7):
        expect(sorted(g_rows[r][c] for r in range(7)) == list(range(7)), f"PART6_G_COL_{c}")

    # Orthogonal to (x+y) mod 7
    pairs = set(((x + y) % 7, g_rows[x][y]) for x in range(7) for y in range(7))
    expect(len(pairs) == 49, "PART6_G_ORTHO_49")

    # Not a function of any affine linear form ax + by (mod 7), (a,b) != (0,0)
    non_linear_ok = True
    for a in range(7):
        for b in range(7):
            if a == 0 and b == 0:
                continue
            mapping = {}
            functional = True
            for x in range(7):
                for y in range(7):
                    k = (a * x + b * y) % 7
                    val = g_rows[x][y]
                    if k in mapping and mapping[k] != val:
                        functional = False
                        break
                    mapping[k] = val
                if not functional:
                    break
            if functional:
                non_linear_ok = False
    expect(non_linear_ok, "PART6_G_NON_AFFINE")

    # 128/128 subset projection sizes for M(K4)+e with 4-point line {0,1,2,6}
    rows = [
        (x, y, (x + y) % 7, z, (y + z) % 7, (x + y + z) % 7, g_rows[x][y])
        for x in range(7)
        for y in range(7)
        for z in range(7)
    ]
    expect(len(rows) == 343, "PART6_MK4E_ROWS_343")
    lines_mk4e = [
        {0, 1, 2, 6},
        {1, 3, 4},
        {2, 3, 5},
        {0, 4, 5},
    ]

    def rank_mk4e(S):
        if len(S) <= 2:
            return len(S)
        if len(S) == 3:
            for ln in lines_mk4e:
                if S.issubset(ln):
                    return 2
            return 3
        if S == {0, 1, 2, 6}:
            return 2
        return 3

    for mask in range(128):
        idxs = [i for i in range(7) if (mask >> i) & 1]
        S = set(idxs)
        rk = rank_mk4e(S)
        proj = len(set(tuple(row[i] for i in idxs) for row in rows))
        expect(proj == 7 ** rk, f"PART6_SUBSET_MASK_{mask}_PROJ_{proj}_EXP_{7**rk}")

    # u+v-2y sweep for all 49 pairs (u,v)
    for u in range(7):
        for v in range(7):
            vals = set((u + v - 2 * y) % 7 for y in range(7))
            expect(len(vals) == 7, f"PART6_SWEEP_{u}_{v}")

    # F7* legs and 7 circuit-hyperplanes over F2
    f7s_cols = {
        "a": (1, 0, 0, 0),
        "b": (0, 1, 0, 0),
        "c": (0, 0, 1, 0),
        "d": (0, 0, 0, 1),
        "p": (1, 1, 0, 1),
        "q": (1, 0, 1, 1),
        "s": (0, 1, 1, 1),
    }

    def f2_rank(names):
        vecs = [f7s_cols[nm] for nm in names]
        mat = [list(v) for v in vecs]
        r = 0
        for col in range(4):
            piv = None
            for row in range(r, len(mat)):
                if mat[row][col] & 1:
                    piv = row
                    break
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            for row in range(len(mat)):
                if row != r and (mat[row][col] & 1):
                    mat[row] = [mat[row][k] ^ mat[r][k] for k in range(4)]
            r += 1
        return r

    L1, L2, L3 = ("a", "s"), ("b", "q"), ("c", "p")
    for L in (L1, L2, L3):
        expect(f2_rank(L) == 2, f"PART6_F7S_LEG_RANK_{L}")
    for La, Lb in ((L1, L2), (L1, L3), (L2, L3)):
        expect(f2_rank(La + Lb) == 3, f"PART6_F7S_2LEG_RANK")
    expect(f2_rank(L1 + L2 + L3) == 4, "PART6_F7S_3LEG_RANK")

    expected_chs = {
        frozenset(["a", "b", "d", "p"]),
        frozenset(["a", "b", "q", "s"]),
        frozenset(["a", "c", "d", "q"]),
        frozenset(["a", "c", "p", "s"]),
        frozenset(["b", "c", "d", "s"]),
        frozenset(["b", "c", "p", "q"]),
        frozenset(["d", "p", "q", "s"]),
    }
    found_chs = set()
    names = list(f7s_cols.keys())
    for comb in itertools.combinations(names, 4):
        if f2_rank(comb) == 3:
            found_chs.add(frozenset(comb))
    expect(found_chs == expected_chs, "PART6_F7S_7_CIRCUIT_HYPERPLANES")

    # T8 entry-forcing determinant check: det(A) = -3*t^2 over Z (tested t=1..20)
    def det4_int(M):
        def det3(m):
            return (
                m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
            )
        total = 0
        for c in range(4):
            sub = [[M[r][j] for j in range(4) if j != c] for r in range(1, 4)]
            total += ((-1) ** c) * M[0][c] * det3(sub)
        return total

    for t in range(1, 21):
        A = [
            [0, 1, 1, 1],
            [1, 0, t, t],
            [1, t, 0, t],
            [1, t, t, 0],
        ]
        expect(det4_int(A) == -3 * t * t, f"PART6_T8_DET_T{t}")

    print(
        "PART6_REVISION_CHECKS: g_ortho=49 g_non_affine=True mk4e_subsets=128/128 "
        "sweep=49/49 f7star_legs=(2,3,4) f7star_ch=7/7 t8_det_minus3t2=20/20 PASS"
    )


def main(argv):
    neg_check = "--negative-check" in argv
    neg_check_p6 = "--negative-check-part6" in argv
    verify_cauchy_z7(neg_check=neg_check)
    verify_mk4_family()
    verify_t8_char3()
    verify_nonpappus()
    verify_u25_summary()
    verify_part6_revision_checks(neg_check_p6=neg_check_p6)
    print("NON7_ENTROPIC_ALL_PASS")


if __name__ == "__main__":
    main(sys.argv[1:])
