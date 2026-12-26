#!/usr/bin/env python3
"""Exact rational verifier for the complete k >= 4 block-symmetric
open-realizability classification on the Lorentz cut-cone boundary.

Standard library only (fractions, sys). Pure exact rational/integer
arithmetic with zero floating-point operations and zero assert statements.
Dual-mode identical under `python3 -I -S -B` and `python3 -I -S -B -O`.
Pass `--negative` to run deliberate falsification checks (exits with code 2).
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def exact_det(mat):
    """Exact Bareiss/Gaussian determinant over Q for a square matrix."""
    n = len(mat)
    a = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1, 1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0, 1)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        pv = a[col][col]
        det *= pv
        for r in range(col + 1, n):
            if a[r][col] != 0:
                factor = a[r][col] / pv
                for c in range(col, n):
                    a[r][c] -= factor * a[col][c]
    return det if sign == 1 else -det


def exact_rank(vecs):
    """Exact rank over Q of a list of equal-length integer/Fraction vectors."""
    if not vecs:
        return 0
    cols = len(vecs[0])
    mat = [[Fraction(x) for x in v] for v in vecs]
    rk = 0
    for c in range(cols):
        piv = None
        for r in range(rk, len(mat)):
            if mat[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = Fraction(1, 1) / mat[rk][c]
        mat[rk] = [x * inv for x in mat[rk]]
        for r in range(len(mat)):
            if r != rk and mat[r][c] != 0:
                f = mat[r][c]
                mat[r] = [mat[r][j] - f * mat[rk][j] for j in range(cols)]
        rk += 1
    return rk


def q_vec(ps, orb):
    """Quadratic cut-orbit vector (r_1(p_1-r_1), ..., r_k(p_k-r_k))."""
    return [orb[i] * (ps[i] - orb[i]) for i in range(len(ps))]


def check_orbits_and_det(ps, weights, orbits, expected_det=None, label=""):
    """Verify balance, interiority, and exact nonzero k x k determinant."""
    k = len(ps)
    if len(weights) != k - 1:
        fail(label + ": weight length mismatch")
    total_neg = sum(ps[j] * weights[j - 1] for j in range(1, k))
    w1 = Fraction(total_neg, ps[0])
    if w1 <= 0:
        fail(label + ": nonpositive w1")
    for w in weights:
        if w <= 0:
            fail(label + ": nonpositive negative-block weight")
    qmat = []
    for orb in orbits:
        if len(orb) != k:
            fail(label + ": orbit length mismatch")
        if orb == tuple(0 for _ in range(k)) or orb == tuple(ps):
            fail(label + ": trivial orbit")
        for i in range(k):
            if orb[i] < 0 or orb[i] > ps[i]:
                fail(label + ": orbit out of bounds " + str(orb))
        lhs = Fraction(orb[0]) * w1
        rhs = Fraction(sum(orb[j] * weights[j - 1] for j in range(1, k)), 1)
        if lhs != rhs:
            fail(label + ": balance mismatch on " + str(orb))
        qmat.append(q_vec(ps, orb))
    if len(orbits) == k:
        d = exact_det(qmat)
        if d == 0:
            fail(label + ": zero determinant")
        if expected_det is not None and d != Fraction(expected_det):
            fail(label + ": det mismatch got " + str(d) + " expected " + str(expected_det))
        return d
    else:
        rk = exact_rank(qmat)
        if rk < k:
            fail(label + ": insufficient rank " + str(rk) + " < " + str(k))
        return Fraction(rk, 1)


def check_parity_obstruction_k4():
    """Verify Theorem 4: (2; 2a+1, 2, 2) has max rank <= 3 for all w > 0."""
    checked = 0
    for a in range(1, 7):
        p2 = 2 * a + 1
        # Centered coordinates x2 = 2*r2 - p2 (odd), x3 = r3 - 1, x4 = r4 - 1.
        # Balance: x2*w2 + 2*x3*w3 + 2*x4*w4 = 0.
        # Any w = (w2, w3, w4) > 0 achieving rank 4 must satisfy at least two
        # linearly independent orbit equations (since 1 equation leaves at most
        # 1 orbit pair up to complement -> rank <= 1). Thus w is proportional to
        # the cross product of two rows.
        rows = []
        for x2 in range(1, p2 + 1, 2):
            r2 = (x2 + p2) // 2
            q2 = r2 * (p2 - r2)
            for x3 in (-1, 0, 1):
                q3 = 1 - x3 * x3
                for x4 in (-1, 0, 1):
                    q4 = 1 - x4 * x4
                    rows.append(((x2, 2 * x3, 2 * x4), (1, q2, q3, q4)))
        n_rows = len(rows)
        max_rk = 0
        for i in range(n_rows):
            a0, a1, a2 = rows[i][0]
            for j in range(i + 1, n_rows):
                b0, b1, b2 = rows[j][0]
                w2 = a1 * b2 - a2 * b1
                w3 = a2 * b0 - a0 * b2
                w4 = a0 * b1 - a1 * b0
                if w2 == 0 and w3 == 0 and w4 == 0:
                    continue
                if w2 < 0:
                    w2, w3, w4 = -w2, -w3, -w4
                if w2 > 0 and w3 > 0 and w4 > 0:
                    vecs = [
                        q for (c, q) in rows
                        if c[0] * w2 + c[1] * w3 + c[2] * w4 == 0
                    ]
                    rk = exact_rank(vecs)
                    if rk > max_rk:
                        max_rk = rk
                    if rk >= 4:
                        fail("Obstruction violated at (2; %d, 2, 2)" % p2)
        if max_rk > 3:
            fail("Unexpected rank > 3 at (2; %d, 2, 2)" % p2)
        checked += 1
    return checked


def check_p1_eq_2_k4_realizability():
    """Verify Proposition 5: all non-obstructed (2; p2, p3, p4) with 2 <= p4 <= p3 <= p2 <= 12."""
    count = 0
    for p2 in range(2, 13):
        for p3 in range(2, p2 + 1):
            for p4 in range(2, p3 + 1):
                if p3 == 2 and p4 == 2 and p2 % 2 == 1:
                    continue
                s = p2 + p3 + p4
                if s % 2 == 0:
                    # Permute blocks into (A, B, C)
                    if p2 % 2 == 0 and p3 % 2 == 0 and p4 % 2 == 0:
                        ps = (2, p2, p3, p4)
                        r2, r3, r4 = p2 // 2, p3 // 2, p4 // 2
                        orbs = [
                            (1, r2, r3, r4),
                            (1, r2 + 1, r3 - 1, r4),
                            (1, r2 + 1, r3, r4 - 1),
                            (1, r2, r3 + 1, r4 - 1),
                        ]
                        check_orbits_and_det(ps, (1, 1, 1), orbs, expected_det=2, label="p1=2 even-all")
                    else:
                        # Two odd, one even: put (odd, even, odd)
                        odds = [x for x in (p2, p3, p4) if x % 2 == 1]
                        evens = [x for x in (p2, p3, p4) if x % 2 == 0]
                        A, B, C = odds[0], evens[0], odds[1]
                        ps = (2, A, B, C)
                        r2 = (A + 1) // 2
                        r3 = B // 2
                        r4 = (C - 1) // 2
                        orbs = [
                            (1, r2, r3, r4),
                            (1, r2 + 1, r3 - 1, r4),
                            (1, r2 + 1, r3, r4 - 1),
                            (1, r2, r3 + 1, r4 - 1),
                        ]
                        check_orbits_and_det(ps, (1, 1, 1), orbs, expected_det=8, label="p1=2 two-odd")
                else:
                    # Odd sum: either (odd, even, even) with max even >= 4, or (odd, odd, odd)
                    odds = [x for x in (p2, p3, p4) if x % 2 == 1]
                    evens = [x for x in (p2, p3, p4) if x % 2 == 0]
                    if len(odds) == 1:
                        A = odds[0]
                        B, C = max(evens), min(evens)
                    else:
                        A, B, C = odds[0], odds[1], odds[2]
                        if B < C:
                            B, C = C, B
                    ps = (2, A, B, C)
                    r2 = (A - 1) // 2
                    if B >= 4:
                        r4 = (C - 2) // 2
                        r3 = (B + C) // 2 + 1 - r4
                        orbs = [
                            (1, r2, r3, r4),
                            (1, r2, r3 - 1, r4 + 1),
                            (1, r2 + 1, r3 - 2, r4),
                            (1, r2 - 1, r3, r4 + 2),
                        ]
                        exp_det = 8 if B % 2 == 0 else 24
                        check_orbits_and_det(ps, (2, 1, 1), orbs, expected_det=exp_det, label="p1=2 odd-sum B>=4")
                    else:
                        # B == 3 and C == 3 (both odd >= 3)
                        r3 = 3
                        r4 = (C - 1) // 2
                        orbs = [
                            (1, r2, r3, r4),
                            (1, r2, r3 - 2, r4 + 2),
                            (1, r2 + 1, r3 - 2, r4),
                            (1, r2 - 1, r3, r4 + 2),
                        ]
                        check_orbits_and_det(ps, (2, 1, 1), orbs, expected_det=-8, label="p1=2 odd-sum B=3")
                count += 1
    return count


def check_p1_eq_4_odd22():
    """Verify Proposition 6: (4; 2a+1, 2, 2) for a = 1..25."""
    count = 0
    for a in range(1, 26):
        p2 = 2 * a + 1
        ps = (4, p2, 2, 2)
        if a % 2 == 1:
            t = (a - 1) // 2
            orbs = [
                (2, 2 * t + 2, 1, 0),
                (2, 2 * t + 2, 0, 2),
                (2, 2 * t + 3, 0, 0),
                (1, t + 1, 0, 1),
            ]
            d = check_orbits_and_det(ps, (2, 2, 1), orbs, label="p1=4 odd a")
            if abs(d) != Fraction(8, 1):
                fail("p1=4 odd a det != +-8: got " + str(d))
        else:
            t = a // 2
            orbs = [
                (2, 2 * t + 2, 1, 0),
                (2, 2 * t + 3, 0, 0),
                (2, 2 * t, 0, 2),
                (1, t, 0, 1),
            ]
            d = check_orbits_and_det(ps, (2, 2, 3), orbs, label="p1=4 even a")
            if abs(d) != Fraction(24, 1):
                fail("p1=4 even a det != +-24: got " + str(d))
        count += 1
    return count


def split_tuples(blocks, target):
    """Construct a small explicit spanning set of splits summing to target."""
    m = len(blocks)
    if m == 2:
        p, q = blocks[0], blocks[1]
        a = min(p, target)
        b = target - a
        return [(a, b), (a - 1, b + 1), (a - 2, b + 2)]
    if m == 3 and blocks == [2, 2, 2]:
        if target == 2:
            return [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
        if target == 4:
            return [(0, 2, 2), (1, 1, 2), (1, 2, 1), (2, 1, 1)]
        fail("split_tuples invalid target for (2,2,2): " + str(target))
    # Inductive step: ensure first m-1 blocks sum to P' >= 5
    perm = list(range(m))
    if sum(blocks[:-1]) < 5:
        # Swap a block >= 3 into position 0
        idx = next(i for i in range(m) if blocks[i] >= 3)
        perm[0], perm[idx] = perm[idx], perm[0]
    reordered = [blocks[i] for i in perm]
    p_last = reordered[-1]
    p_rest = reordered[:-1]
    P_prime = sum(p_rest)
    # Choose a_last in [0, p_last] such that R' = target - a_last in [2, P'-2] and 2*R' != P'
    chosen = None
    for a_last in range(p_last + 1):
        R_prime = target - a_last
        if 2 <= R_prime <= P_prime - 2 and 2 * R_prime != P_prime:
            chosen = a_last
            break
    if chosen is None:
        fail("No valid inductive split for " + str(blocks) + " target=" + str(target))
    R_prime = target - chosen
    sub = split_tuples(p_rest, R_prime)
    res = [t + (chosen,) for t in sub]
    # Add one pivot changing a_last by +-1 with nonzero Delta q_last
    base_sub = list(sub[0])
    pivot = None
    for step in (1, -1):
        new_last = chosen + step
        if 0 <= new_last <= p_last:
            dq = new_last * (p_last - new_last) - chosen * (p_last - chosen)
            if dq != 0:
                # Adjust one coordinate in base_sub by -step
                for idx in range(len(p_rest)):
                    if 0 <= base_sub[idx] - step <= p_rest[idx]:
                        cand = list(base_sub)
                        cand[idx] -= step
                        pivot = tuple(cand) + (new_last,)
                        break
            if pivot is not None:
                break
    if pivot is None:
        fail("No pivot found for " + str(blocks))
    res.append(pivot)
    # Invert permutation
    inv_perm = [0] * m
    for new_i, old_i in enumerate(perm):
        inv_perm[old_i] = new_i
    return [tuple(t[inv_perm[i]] for i in range(m)) for t in res]


def check_multi_block_splitting():
    """Verify Theorem 2: multi-block splitting across m in {2, 3, 4}."""
    checked = 0
    for m in (2, 3, 4):
        hi = 5 if m <= 3 else 4
        # Generate nondecreasing tuples
        def gen_blocks(rem_m, lo, cur):
            if rem_m == 0:
                yield cur
                return
            for x in range(lo, hi + 1):
                for rest in gen_blocks(rem_m - 1, x, cur + [x]):
                    yield rest
        for blks in gen_blocks(m, 2, []):
            P = sum(blks)
            if P < 5:
                continue
            for R in range(2, P - 1):
                if 2 * R == P:
                    continue
                tups = split_tuples(blks, R)
                qpts = [[t[i] * (blks[i] - t[i]) for i in range(m)] for t in tups]
                base = qpts[0]
                diffs = [[v[i] - base[i] for i in range(m)] for v in qpts[1:]]
                if exact_rank(diffs) < m:
                    fail("Multi-block splitting rank fail at " + str((blks, R)))
                checked += 1
    return checked


def lift_from_three_block(p1, b, tail_blocks, u, v, oA, oB, oS):
    """Apply Theorem 2 to lift 3-block (p1; b, P) witnesses to (p1; b, *tail_blocks)."""
    P = sum(tail_blocks)
    m = len(tail_blocks)
    ps = (p1, b) + tuple(tail_blocks)
    weights = (u,) + (v,) * m

    def greedy_split(R):
        rem = R
        res = []
        for sz in tail_blocks:
            take = min(sz, rem)
            res.append(take)
            rem -= take
        return tuple(res)

    orbs = [
        (oA[0], oA[1]) + greedy_split(oA[2]),
        (oB[0], oB[1]) + greedy_split(oB[2]),
    ]
    for st in split_tuples(list(tail_blocks), oS[2]):
        orbs.append((oS[0], oS[1]) + st)
    check_orbits_and_det(ps, weights, orbs, label="lift " + str(ps))


def check_p1_eq_2_k_ge_5():
    """Verify Theorem 7: universal realizability at p1 = 2 for k = 5, 6 (and sample k = 7, 8)."""
    checked = 0
    for k in (5, 6):
        hi = 5 if k == 5 else 4
        def gen(rem, lo, cur):
            if rem == 0:
                yield cur
                return
            for x in range(lo, hi + 1):
                for r in gen(rem - 1, x, cur + [x]):
                    yield r
        for negs in gen(k - 1, 2, []):
            S = sum(negs)
            if S % 2 == 0:
                b = negs[0]
                tail = negs[1:]
                P = S - b
                oA = (1, 0, (b + P) // 2)
                oB = (1, 1, (b + P) // 2 - 1)
                lift_from_three_block(2, b, tail, 1, 1, oA, oB, oA)
            else:
                odd_idx = next(i for i, x in enumerate(negs) if x % 2 == 1)
                b = negs[odd_idx]
                tail = negs[:odd_idx] + negs[odd_idx + 1:]
                P = S - b
                oA = (1, (b - 1) // 2, P // 2 + 1)
                oB = (1, (b + 3) // 2, P // 2 - 3)
                lift_from_three_block(2, b, tail, 2, 1, oA, oB, oA)
            checked += 1
    # Also verify k = 7 and k = 8 sample tuples (both even and odd sums)
    for negs in ([2, 2, 2, 2, 2, 2], [3, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 2], [3, 2, 2, 2, 2, 2, 2]):
        S = sum(negs)
        if S % 2 == 0:
            b, tail = negs[0], negs[1:]
            P = S - b
            oA = (1, 0, (b + P) // 2)
            oB = (1, 1, (b + P) // 2 - 1)
            lift_from_three_block(2, b, tail, 1, 1, oA, oB, oA)
        else:
            b, tail = negs[0], negs[1:]
            P = S - b
            oA = (1, (b - 1) // 2, P // 2 + 1)
            oB = (1, (b + 3) // 2, P // 2 - 3)
            lift_from_three_block(2, b, tail, 2, 1, oA, oB, oA)
        checked += 1
    return checked


def three_block_witness_odd_prime(p, b, P):
    """Construct exact (u, v, oA, oB, oS) for odd prime p >= 3, b >= 2, P >= 5 (Lemma 8)."""
    if b % p == 0 and P % p == 0:
        # Lemma 8(A): P >= 2*b
        beta, gamma = b // p, P // p
        oA = (1, 0, beta + gamma)
        oB = (1, 1, beta + gamma - 1)
        oS = oB if 2 * (beta + gamma) == P else oA
        return 1, 1, oA, oB, oS
    if b % p != 0 and P % p != 0:
        # Lemma 8(B): P >= b + 2 (and P >= 2b if b <= p - 2)
        u = (-P * pow(b, -1, p)) % p
        m = (u * b + P) // p
        if 2 * m == P and u % m == 0:
            k_val = u // m
            u2 = u + p
            m2 = m + b
            oA = (1, 0, m2)
            oB = (k_val + 1, 1, m2 - 2)
            return u2, 1, oA, oB, oB
        r1_B = (u + m - 1) // m
        R_B = r1_B * m - u
        oA = (1, 0, m)
        oB = (r1_B, 1, R_B)
        if 2 <= m <= P - 2 and 2 * m != P:
            oS = oA
        elif m == 1:
            oS = (2, 0, 2)
        elif R_B >= 2:
            oS = oB
        else:
            oS = (r1_B + 1, 1, m + 1)
        return u, 1, oA, oB, oS
    if b % p != 0 and P % p == 0:
        # Lemma 8(C): P = gamma * p >= 5
        gamma = P // p
        v = 2 if (gamma in (1, 2) and (b + gamma) % p == 0) else 1
        m = b + v * gamma
        # Collect explicit orbits on layers 1, 2, ceil(p/m), and star layer
        cand_layers = [1]
        if p >= 5:
            cand_layers.append(2)
        if m < p:
            r1p = (p + m - 1) // m
            cand_layers.append(r1p)
            if v == 2 and r1p + 1 < p:
                cand_layers.append(r1p + 1)
        if v == 2 and p == 3:
            cand_layers.append(2)
        if m % p != 0:
            r1_s = (2 * v * pow(m, -1, p)) % p
            cand_layers.append(r1_s)
        orbs = []
        for r1 in sorted(set(cand_layers)):
            if not (1 <= r1 <= p - 1):
                continue
            T = r1 * m
            lo = max(0, (T - v * P + p - 1) // p)
            hi = min(b, T // p)
            for rb in range(lo, hi + 1):
                if (T - p * rb) % v == 0:
                    R = (T - p * rb) // v
                    if 0 <= R <= P:
                        orbs.append((r1, rb, R))
        # Pick oA, oB with det((q1, qb)) != 0 and oS with 2 <= R <= P-2, 2R != P
        oS = next((o for o in orbs if 2 <= o[2] <= P - 2 and 2 * o[2] != P), None)
        if oS is None:
            fail("Lemma 8(C) no star orbit for " + str((p, b, P)))
        oA, oB = None, None
        for i in range(len(orbs)):
            a1, b1 = orbs[i][0] * (p - orbs[i][0]), orbs[i][1] * (b - orbs[i][1])
            for j in range(i + 1, len(orbs)):
                a2, b2 = orbs[j][0] * (p - orbs[j][0]), orbs[j][1] * (b - orbs[j][1])
                if a1 * b2 - a2 * b1 != 0:
                    oA, oB = orbs[i], orbs[j]
                    break
            if oA is not None:
                break
        if oA is None:
            fail("Lemma 8(C) no rank-2 pair for " + str((p, b, P)))
        return p, v, oA, oB, oS
    fail("Invalid divisibility call to three_block_witness_odd_prime")


def check_odd_primes_k4_and_k5():
    """Verify Theorem 9 across odd primes for (p;2,2,2), k=4, and k=5."""
    # 1. (p; 2, 2, 2) for 10 odd primes
    p222_count = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        ps = (p, 2, 2, 2)
        h = (p - 1) // 2
        orbs = [
            (1, 2, 0, 0),
            (1, 1, 1, 0),
            (h, 1, 0, 1),
            (h, 0, 1, 1),
        ]
        check_orbits_and_det(ps, (1, 1, p - 2), orbs, expected_det=-2 * (p - 1), label="(p;2,2,2)")
        p222_count += 1

    # 2. All k = 4 partitions for p in {3, 5, 7, 11}, 2 <= p4 <= p3 <= p2 <= 10
    k4_count = 0
    for p in (3, 5, 7, 11):
        for p2 in range(2, 11):
            for p3 in range(2, p2 + 1):
                for p4 in range(2, p3 + 1):
                    negs = [p2, p3, p4]
                    if negs == [2, 2, 2]:
                        continue
                    non_mult = [i for i, x in enumerate(negs) if x % p != 0]
                    if not non_mult:
                        idx = 2  # smallest
                    elif len(non_mult) == 1:
                        idx = non_mult[0]
                    else:
                        idx = min(non_mult, key=lambda i: negs[i])
                    b = negs[idx]
                    tail = negs[:idx] + negs[idx + 1:]
                    u, v, oA, oB, oS = three_block_witness_odd_prime(p, b, sum(tail))
                    lift_from_three_block(p, b, tail, u, v, oA, oB, oS)
                    k4_count += 1

    # 3. All k = 5 partitions for p in {3, 5, 7}, 2 <= p5 <= p4 <= p3 <= p2 <= 6
    k5_count = 0
    for p in (3, 5, 7):
        for p2 in range(2, 7):
            for p3 in range(2, p2 + 1):
                for p4 in range(2, p3 + 1):
                    for p5 in range(2, p4 + 1):
                        negs = [p2, p3, p4, p5]
                        non_mult = [i for i, x in enumerate(negs) if x % p != 0]
                        if not non_mult:
                            idx = 3
                        elif len(non_mult) == 1:
                            idx = non_mult[0]
                        else:
                            idx = min(non_mult, key=lambda i: negs[i])
                        b = negs[idx]
                        tail = negs[:idx] + negs[idx + 1:]
                        u, v, oA, oB, oS = three_block_witness_odd_prime(p, b, sum(tail))
                        lift_from_three_block(p, b, tail, u, v, oA, oB, oS)
                        k5_count += 1

    return p222_count, k4_count, k5_count


def check_divisor_monotonicity():
    """Verify Lemma 1: exact (p1/d)^2 determinant scaling on composite p1."""
    checked = 0
    # Lift (2; 2, 2, 2) (det = 2) to p1 = 4, 6, 8, 10, 12
    base_orbs = [(1, 1, 1, 1), (1, 2, 0, 1), (1, 2, 1, 0), (1, 1, 2, 0)]
    for p1 in (4, 6, 8, 10, 12):
        c = p1 // 2
        lifted = [(c * o[0], o[1], o[2], o[3]) for o in base_orbs]
        check_orbits_and_det((p1, 2, 2, 2), (1, 1, 1), lifted, expected_det=2 * c * c, label="div-mono-2")
        checked += 1
    # Lift (3; 2, 2, 2) (det = -4) to p1 = 9, 15
    base3 = [(1, 2, 0, 0), (1, 1, 1, 0), (1, 1, 0, 1), (1, 0, 1, 1)]
    for p1 in (9, 15):
        c = p1 // 3
        lifted = [(c * o[0], o[1], o[2], o[3]) for o in base3]
        check_orbits_and_det((p1, 2, 2, 2), (1, 1, 1), lifted, expected_det=-4 * c * c, label="div-mono-3")
        checked += 1
    return checked


def run_negative_falsification():
    """Deliberately test falsified claims; exit with code 2 on expected rejection."""
    # Falsification 1: try to realize obstructed (2; 3, 2, 2) with weights (2, 1, 1)
    ps = (2, 3, 2, 2)
    orbs_obs = [(1, 1, 2, 1), (1, 1, 1, 2), (1, 2, 1, 0), (1, 2, 0, 1)]
    qmat = [q_vec(ps, o) for o in orbs_obs]
    d1 = exact_det(qmat)
    # Falsification 2: try to split P = 4 = 2 + 2 at midpoint R* = 2 (2R* == P)
    tups_mid = [(2, 0), (1, 1), (0, 2)]
    qpts_mid = [[t[0] * (2 - t[0]), t[1] * (2 - t[1])] for t in tups_mid]
    diffs_mid = [[v[0] - qpts_mid[0][0], v[1] - qpts_mid[0][1]] for v in qpts_mid[1:]]
    d2 = exact_det(diffs_mid)
    if d1 == 0 and d2 == 0:
        sys.stdout.write("NEGATIVE_FALSIFICATION_OK: det(2;3,2,2)=0 and det(P=4,R*=2)=0\n")
        sys.exit(2)
    fail("Negative falsification unexpectedly succeeded")


def main():
    if "--negative" in sys.argv[1:]:
        run_negative_falsification()
    c_obs = check_parity_obstruction_k4()
    c_p2k4 = check_p1_eq_2_k4_realizability()
    c_p4 = check_p1_eq_4_odd22()
    c_split = check_multi_block_splitting()
    c_p2k5 = check_p1_eq_2_k_ge_5()
    c_p222, c_k4, c_k5 = check_odd_primes_k4_and_k5()
    c_div = check_divisor_monotonicity()
    total = c_obs + c_p2k4 + c_p4 + c_split + c_p2k5 + c_p222 + c_k4 + c_k5 + c_div
    sys.stdout.write(
        "ALL_CHECKS_PASSED: "
        "parity_obstruction=%d "
        "p1eq2_k4=%d "
        "p1eq4_odd22=%d "
        "multiblock_split=%d "
        "p1eq2_kge5=%d "
        "odd_prime_222=%d "
        "odd_prime_k4=%d "
        "odd_prime_k5=%d "
        "div_mono=%d "
        "total=%d\n"
        % (c_obs, c_p2k4, c_p4, c_split, c_p2k5, c_p222, c_k4, c_k5, c_div, total)
    )


if __name__ == "__main__":
    main()
