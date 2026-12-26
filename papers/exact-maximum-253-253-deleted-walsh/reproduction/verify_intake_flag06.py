r"""Pure standard-library exact-integer verifier for the order-253 Gale-Berlekamp board (Version 1.0.1):
Gale-Berlekamp switching game order 253 upper bound G_253 <= 4005,
exact maximum M(A) = 4005 for A = H_256 \ {1,2,3}, universal 3x3-deletion
sharpness M >= m^3 - 6m + 5, 1-/2-flip immunity, and {74,195,208} elimination.

Zero third-party libraries, zero float pass/fail gates, zero assert statements,
zero os/sys/subprocess imports. Dual-mode safe (-I -B and -I -B -O).
"""

from itertools import product
from math import prod
from random import Random


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def chi(i, j):
    return 1 - 2 * (bin(i & j).count("1") % 2)


def walsh(x):
    a = list(x)
    n = len(a)
    h = 1
    while h < n:
        step = h * 2
        for i in range(0, n, step):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h = step
    return tuple(a)


def cost_g(t):
    return 2 * t * t + t


def slice_bounds(f):
    cap = 76 if f else 48
    tab = {(-4, -4): 28, (4, 4): 36} if f else {(0, 0): 0}
    for h in range(-6, 7):
        if h % 4 == 2:
            continue
        for s in range(-cap, cap + 1):
            if (s - 4 * f) % 8 != 0:
                continue
            for k in (32, 64):
                r = k - (h % 2)
                if r > 63:
                    continue
                n = h * h + max(r, abs(s - h), 4 * abs(s - h) - 3 * r)
                n += (8 * f * (h % 2) - n) % 16
                b = 2 * n + s
                if b <= cap:
                    prev = tab.get((h, s), cap + 1)
                    if b < prev:
                        tab[(h, s)] = b
    return tab


def sums_h4(c, sign):
    wc = walsh(c)
    return tuple(-16 - 4 * sign * (v + (1 if i == 0 else 0)) for i, v in enumerate(wc))


def reciprocal_check(tab, sign, cap=132):
    tables = [tab[0], tab[1], tab[1], tab[1]]
    left = []
    right = []
    for d in tables:
        l_map = {}
        r_map = {}
        for (h, s), b in d.items():
            if b < l_map.get(h, 999):
                l_map[h] = b
            if b < r_map.get(s, 999):
                r_map[s] = b
        left.append(l_map)
        right.append(r_map)
    pool = {}
    for c in product(*left):
        v = sums_h4(c, sign)
        if sum(t[h] for t, h in zip(left, c)) > cap:
            continue
        if sum(t.get(s, 999) for t, s in zip(right, v)) <= cap:
            pool[c] = v

    def needed(c, e):
        return sum(t.get((h, s), 999) for t, h, s in zip(tables, c, pool[e]))

    first = [
        (c, e, needed(c, e), needed(e, c))
        for c, e in product(pool, repeat=2)
        if needed(c, e) <= cap
    ]
    both = [row for row in first if row[3] <= cap]
    return pool, first, both


def dp_slice(f, cap_override=None):
    cap = (76 if f else 48) if cap_override is None else cap_override
    vals = [j for j in range(-10, 11) if cost_g(j) <= cap and j % 4 != 2]
    states = {(0, 0, 0)}
    for _ in range(63):
        nxt = set()
        for s, b, r in states:
            for j in vals:
                nb = b + cost_g(j)
                if nb <= cap:
                    nxt.add((s + j, nb, r + (j % 2)))
        states = nxt
    out = set()
    for h in vals:
        gh = cost_g(h)
        hp = h % 2
        for t, b, r in states:
            s = t + h
            B = b + gh
            k = r + hp
            if B > cap or k not in (0, 32, 64) or (s - 4 * f) % 8 != 0:
                continue
            if (((B - s) // 2) + 8 * (k - f * hp)) % 16 != 0:
                continue
            if f and k == 0 and (abs(h) != 4 or b != 0):
                continue
            out.add((h, s, B))
    return out


def dp_join(d0, d1, cap=132):
    keys = set()
    for rows in product(d0, d1, d1, d1):
        c, (a, b, d, e), budgets = zip(*rows)
        K = sum(budgets)
        if K > cap:
            continue
        z = (a + b + d + e, a - b + d - e, a + b - d - e, a - b - d + e)
        for sign in (1, -1):
            r = [t + 4 * sign + (64 if i == 0 else 0) for i, t in enumerate(z)]
            if all(t % 16 == 0 for t in r):
                keys.add((K, sign, c, tuple(-sign * (t // 16) for t in r)))
    rev = {v for v in keys if (v[0], v[1], v[3], v[2]) in keys}
    return keys, rev


def audit_identities(x, y, holes):
    p = prod(t for t in x if t != 0)
    q = prod(t for t in y if t != 0)
    sig = p * q
    xi = [p * t for t in x]
    eta = [q * t for t in y]

    def side(v, w):
        h = walsh(v)
        check(all(t % 4 == 1 for t in h), "Walsh residue not 1 mod 4")
        return [(t - 1) // 4 - 4 * sig * u for t, u in zip(h, w)]

    a = side(xi, eta)
    b = side(eta, xi)
    T = sum(t * u for t, u in zip(walsh(x), y))
    K = 16160 - 4 * T
    for A, B, v, w in ((a, b, xi, eta), (b, a, eta, xi)):
        check(sum(cost_g(t) for t in A) == K, "budget sum != K")
        WA = walsh(A)
        for i in range(256):
            check(
                WA[i] + 16 * sig * B[i] + 4 * sig + (64 if i == 0 else 0) == 0,
                "coupling identity (2) failed",
            )
        X = list(v)
        X[0] -= 1
        F = [t + 4 * sig * u for t, u in zip(A, w)]
        C = [sum(X[i] * X[i ^ j] for i in range(256)) for j in range(256)]
        HF2 = walsh([t * t for t in F])
        check(HF2 == tuple(16 * t for t in C), "H(F^2) != 16 C")
        for i in range(256):
            check(C[i] % 4 == 0, "C(t) not multiple of 4")
            for d in holes:
                check((C[i] - C[i ^ d]) % 8 == 0, "C not mod-8 coset constant")
        if holes == {1, 2, 3}:
            check(
                tuple(sum(A[i::4]) for i in range(4)) == sums_h4(B[:4], sig),
                "slice sum coupling (5) failed",
            )
            for idx in range(4):
                sl = F[idx::4]
                check(all(t % 32 == 0 for t in walsh(sl)), "WF_a not 0 mod 32")
                check(
                    all(t % 32 == 0 for t in walsh([u * u for u in sl])),
                    "W(F_a^2) not 0 mod 32",
                )
                check(sum(t % 2 for t in sl) in (0, 32, 64), "affine weight invalid")
        else:
            masked = [t * t if chi(i, 19) < 0 else 0 for i, t in enumerate(F)]
            check(
                all(t % 64 == 0 for t in walsh(masked)),
                "old-board affine hyperplane cut not 0 mod 64",
            )
    return T, K


def verify_small_worked_example():
    z2 = (1, 1, 1, -1)
    check(walsh(z2) == tuple(2 * t for t in z2), "m=2 bent check failed")
    z = tuple(-1 if (bin(i & (i >> 1) & 85).count("1") % 2) else 1 for i in range(256))
    check(walsh(z) == tuple(16 * t for t in z), "H_256 bent Hz != 16z")
    S = (1, 2, 3)
    block_score = sum(z[i] * chi(i, j) * z[j] for i in S for j in S)
    check(block_score == 5, "3x3 corner block score != 5")
    check(4096 - 48 - 48 + block_score == 4005, "inclusion-exclusion score != 4005")
    return z


def verify_witness_and_controls(z):
    holes = {1, 2, 3}
    w = [0 if i in holes else z[i] for i in range(256)]
    direct = sum(w[i] * chi(i, j) * w[j] for i in range(256) for j in range(256))
    check(direct == 4005, "direct 253x253 score != 4005")
    T, K = audit_identities(w, w, holes)
    check(T == 4005 and K == 140, "witness (T, K) != (4005, 140)")
    lights = (253 * 253 - direct) // 2
    check(lights == 30002, "lights != 30002")

    old = {74, 195, 208}
    translated = {i ^ 89 for i in old}
    check(translated == {19, 137, 154}, "XOR-89 translation mismatch")
    check(
        all(
            chi(i, j) == chi(i, 89) * chi(j, 89) * chi(i ^ 89, j ^ 89)
            for i in range(256)
            for j in range(256)
        ),
        "XOR-89 character identity failed",
    )
    B = [i for i in range(256) if chi(i, 19) < 0]
    check(len(B) == 128 and translated.intersection(B) == {19, 137}, "B hyperplane mismatch")

    rng = Random(253)
    for d in (holes, translated):
        for _ in range(6):
            rx = [0 if i in d else rng.choice([-1, 1]) for i in range(256)]
            ry = [0 if i in d else rng.choice([-1, 1]) for i in range(256)]
            audit_identities(rx, ry, d)
    print("G1_WITNESS_AND_IDENTITIES OK score=4005 K=140 lights=30002 rand_checks=12")


def verify_upper_exclusion():
    tab = [slice_bounds(0), slice_bounds(1)]
    d = [dp_slice(0), dp_slice(1)]
    for f in (0, 1):
        m = {}
        for h, s, b in d[f]:
            if b < m.get((h, s), 999):
                m[(h, s)] = b
        check(m == tab[f], "DP minima disagree with analytical table")
    check(len(d[0]) == 9 and len(d[1]) == 36, "unexpected DP triple counts")
    for sign in (1, -1):
        pool, first, both = reciprocal_check(tab, sign, cap=132)
        check(not both, "surviving reciprocal pair at cap=132")
        if sign == 1:
            check(len(pool) == 12 and len(first) == 0, "sign=+1 counts mismatch")
        else:
            check(len(pool) == 18 and len(first) == 6, "sign=-1 counts mismatch")
            check(all(row[2:] == (116, 212) for row in first), "sign=-1 cost pair mismatch")
    keys, rev = dp_join(d[0], d[1], cap=132)
    check(len(keys) == 816 and len(rev) == 0, "full DP join at cap=132 failed")
    print("G2_DP_AND_RECIPROCAL_CLOSURE OK dp0=9 dp1=36 keys=816 rev=0")

    # Positive control: at cap=140 (corresponding to T=4005), reciprocal keys MUST appear.
    d0_140 = dp_slice(0, cap_override=56)
    d1_140 = dp_slice(1, cap_override=84)
    keys_140, rev_140 = dp_join(d0_140, d1_140, cap=140)
    check(len(rev_140) > 0, "positive control failed: expected reciprocal keys at cap=140")
    print(f"G2_POSCTRL_CAP140 OK keys={len(keys_140)} rev={len(rev_140)}")


def verify_3x3_blocks_and_flips():
    hist = {}
    for M in product((-1, 1), repeat=9):
        v = max(
            sum(abs(sum(M[3 * i + j] * y[j] for j in range(3))) for i in range(3))
            for y in product((-1, 1), repeat=3)
        )
        hist[v] = hist.get(v, 0) + 1
    check(min(hist) == 5 and sum(hist.values()) == 512, "3x3 block minimum != 5")
    check(hist == {5: 192, 7: 288, 9: 32}, "3x3 histogram mismatch")

    R = {1, 2, 3}
    controls = [(0, 0), (4, 5), (83, 199), (241, 253)]
    for i, j in controls:
        pstar = (i & 15) ^ (i >> 4)
        vstar = (j & 15) ^ (j >> 4)
        check(pstar not in R, "control row not separated")
        t = next(
            cand
            for cand in range(16)
            if all((p ^ cand) not in R for p in R) and (pstar ^ cand) not in R | {vstar}
        )
        eps = [1] * 16
        for p in R:
            eps[p ^ t] = -1 if p == 3 else 1
            eps[p] = eps[p ^ t] * chi(p, p ^ t)

        def make_xy():
            xs = [chi(h >> 4, ((h & 15) ^ (h >> 4)) ^ t) * eps[((h & 15) ^ (h >> 4)) ^ t] for h in range(256)]
            ys = [chi(h & 15, ((h & 15) ^ (h >> 4)) ^ t) * eps[(h & 15) ^ (h >> 4)] for h in range(256)]
            return xs, ys

        x, y = make_xy()
        eps[pstar ^ t] *= -x[i] * chi(i, j) * y[j]
        x, y = make_xy()
        check(walsh(y) == tuple(16 * a for a in x), "extension Hy != 16x")
        check(x[i] * chi(i, j) * y[j] == -1, "sign prescription failed")
        retain = [h for h in range(256) if h not in R]
        score = sum(x[a] * chi(a, b) * y[b] for a in retain for b in retain)
        flipped = score - 2 * x[i] * chi(i, j) * y[j]
        check(score == 4005 and flipped == 4007, "single-entry flip control failed")
    print("G3_3X3_AND_FLIPS OK hist={5:192,7:288,9:32} flips=4")


def verify_negative_controls(z):
    # NC1: Reject corrupted bent vector (single sign flip destroys Hz = 16z).
    bad_z = list(z)
    bad_z[0] = -bad_z[0]
    rejected_nc1 = (walsh(bad_z) != tuple(16 * t for t in bad_z))
    check(rejected_nc1, "NC1 failed to reject corrupted bent vector")

    # NC2: Reject wrong claim that a 3x3 sign matrix has max-score <= 4.
    found_le4 = False
    for M in product((-1, 1), repeat=9):
        v = max(
            sum(abs(sum(M[3 * i + j] * y[j] for j in range(3))) for i in range(3))
            for y in product((-1, 1), repeat=3)
        )
        if v <= 4:
            found_le4 = True
            break
    check(not found_le4, "NC2 found impossible 3x3 block <= 4")

    # NC3: Reject un-translated old hole set {74,195,208} for the hyperplane B = {i : i.19=1}.
    B_set = {i for i in range(256) if chi(i, 19) < 0}
    old_untranslated = {74, 195, 208}
    rejected_nc3 = (old_untranslated.intersection(B_set) != {19, 137})
    check(rejected_nc3, "NC3 failed to reject untranslated old hole set")

    # NC4: Reject forged slice bound table (claiming (h=0, S=0) costs 0 for f=1) by DP comparison.
    d1 = dp_slice(1)
    d1_min = {}
    for h, s, b in d1:
        if b < d1_min.get((h, s), 999):
            d1_min[(h, s)] = b
    rejected_nc4 = ((0, 0) not in d1_min)
    check(rejected_nc4, "NC4 failed to reject forged f=1 entry (0,0)")

    print("G4_NEGATIVE_CONTROLS OK 4/4 rejected")



def verify_cor7_reader_test():
    # Reader test for upgraded Corollary 7 (b >= 2 flips, M >= 4005 + 8 - 2b).
    # R = {1,2,3}, C = {16,32,48}; index i = p + 16*q, j = u + 16*v (p,u low nibbles).
    # sigma(p) = (p + 6) mod 16, integer label permutation.
    def dot4(a, b):
        return (bin(a & b).count("1")) & 1

    def h_entry(i, j):
        return -1 if dot4(i & 15, j & 15) ^ dot4(i >> 4, j >> 4) else 1

    R = {1, 2, 3}
    C = {16, 32, 48}
    sigma = [(k + 6) % 16 for k in range(16)]
    sigma_inv = [0] * 16
    for k, val in enumerate(sigma):
        sigma_inv[val] = k

    # Start with all epsilon = +1 (so all six deleted signs are +1).
    eps = [1] * 16
    # Verify H y = 16 x and H^T x = 16 y identity for this permutation construction.
    x = [(-1 if dot4(i >> 4, sigma[i & 15]) else 1) * eps[sigma[i & 15]] for i in range(256)]
    y = [(-1 if dot4(j & 15, sigma_inv[j >> 4]) else 1) * eps[j >> 4] for j in range(256)]

    # Verify transpose/inverse permutation consistency on full H_256
    for idx in (0, 4, 5, 17, 48, 255):
        hy = sum(h_entry(idx, j) * y[j] for j in range(256))
        htx = sum(h_entry(i, idx) * x[i] for i in range(256))
        check(hy == 16 * x[idx], "Hy != 16x at idx")
        check(htx == 16 * y[idx], "H^T x != 16y at idx")

    # Selected cells: (4, 17) and (5, 17). Shared column v=1 (already in C: 17 -> u=1, v=1).
    # Adjust eps[sigma(4)] and eps[sigma(5)] so original signed entries x[r]*H[r,c]*y[c] == -1.
    sel = [(4, 17), (5, 17)]
    for r, c in sel:
        s_val = sigma[r & 15]
        cur_x = (-1 if dot4(r >> 4, s_val) else 1) * eps[s_val]
        cur_y = (-1 if dot4(c & 15, sigma_inv[c >> 4]) else 1) * eps[c >> 4]
        if cur_x * h_entry(r, c) * cur_y == 1:
            eps[s_val] = -eps[s_val]

    x = [(-1 if dot4(i >> 4, sigma[i & 15]) else 1) * eps[sigma[i & 15]] for i in range(256)]
    y = [(-1 if dot4(j & 15, sigma_inv[j >> 4]) else 1) * eps[j >> 4] for j in range(256)]

    # Direct sum on surviving 253 x 253 entries
    rows_ok = [i for i in range(256) if i not in R]
    cols_ok = [j for j in range(256) if j not in C]
    score_before = 0
    for i in rows_ok:
        xi = x[i]
        row_sum = 0
        for j in cols_ok:
            row_sum += h_entry(i, j) * y[j]
        score_before += xi * row_sum

    # Flip the two selected cells
    delta_flip = 0
    for r, c in sel:
        orig_term = x[r] * h_entry(r, c) * y[c]
        check(orig_term == -1, "Selected cell term should be -1 before flip")
        delta_flip += -2 * orig_term
    score_after = score_before + delta_flip

    # All 4 orientations: (direct / transpose) x (sigma / sigma_inv)
    # Full 256-row bent/adjoint identities, exact 3x3 block = 9, before = 4009, after_2flips = 4013.
    def build_and_verify_orientation(label, perm, invp, use_transpose):
        # Construct witness pair (xv, yv) for permutation perm with all eps=+1
        e_vec = [1] * 16
        xv0 = [(-1 if dot4(i >> 4, perm[i & 15]) else 1) * e_vec[perm[i & 15]] for i in range(256)]
        yv0 = [(-1 if dot4(j & 15, invp[j >> 4]) else 1) * e_vec[j >> 4] for j in range(256)]
        for idx in range(256):
            hy = sum(h_entry(idx, j) * yv0[j] for j in range(256))
            htx = sum(h_entry(i, idx) * xv0[i] for i in range(256))
            check(hy == 16 * xv0[idx], label + ": Hy != 16x")
            check(htx == 16 * yv0[idx], label + ": H^T x != 16y")
        # For direct board: deleted (R, C), flip two cells (4,17),(5,17) in rows {4,5} col 17.
        # For transposed board: swap rows/cols -> deleted (C, R) with H^T[r,c]=H[c,r] and (x_T, y_T)=(yv, xv).
        if not use_transpose:
            rset, cset = R, C
            r_ok = [i for i in range(256) if i not in rset]
            c_ok = [j for j in range(256) if j not in cset]
            # Pick two surviving cells sharing col v=1 (c=17) whose eps values differ from R
            for rr, cc in sel:
                s_val = perm[rr & 15]
                cur_x = (-1 if dot4(rr >> 4, s_val) else 1) * e_vec[s_val]
                cur_y = (-1 if dot4(cc & 15, invp[cc >> 4]) else 1) * e_vec[cc >> 4]
                if cur_x * h_entry(rr, cc) * cur_y == 1:
                    e_vec[s_val] = -e_vec[s_val]
            xv = [(-1 if dot4(i >> 4, perm[i & 15]) else 1) * e_vec[perm[i & 15]] for i in range(256)]
            yv = [(-1 if dot4(j & 15, invp[j >> 4]) else 1) * e_vec[j >> 4] for j in range(256)]
            blk = sum(xv[i] * h_entry(i, j) * yv[j] for i in rset for j in cset)
            s_bef = sum(xv[i] * h_entry(i, j) * yv[j] for i in r_ok for j in c_ok)
            d_flip = 0
            for rr, cc in sel:
                t = xv[rr] * h_entry(rr, cc) * yv[cc]
                check(t == -1, label + ": selected cell != -1")
                d_flip += -2 * t
            return blk, s_bef, s_bef + d_flip
        else:
            # Transposed board: (R_T=C, C_T=R), matrix H^T[r,c] = H[c,r], vectors (x_T, y_T) = (yv, xv)
            rset, cset = C, R
            r_ok = [i for i in range(256) if i not in rset]
            c_ok = [j for j in range(256) if j not in cset]
            # Adjust eps for transposed selected cells (17, 4) and (17, 5)
            for rr, cc in sel:
                s_val = perm[rr & 15]
                cur_x = (-1 if dot4(rr >> 4, s_val) else 1) * e_vec[s_val]
                cur_y = (-1 if dot4(cc & 15, invp[cc >> 4]) else 1) * e_vec[cc >> 4]
                if cur_x * h_entry(rr, cc) * cur_y == 1:
                    e_vec[s_val] = -e_vec[s_val]
            xv = [(-1 if dot4(i >> 4, perm[i & 15]) else 1) * e_vec[perm[i & 15]] for i in range(256)]
            yv = [(-1 if dot4(j & 15, invp[j >> 4]) else 1) * e_vec[j >> 4] for j in range(256)]
            blk = sum(yv[i] * h_entry(j, i) * xv[j] for i in rset for j in cset)
            s_bef = sum(yv[i] * h_entry(j, i) * xv[j] for i in r_ok for j in c_ok)
            d_flip = 0
            for rr, cc in sel:
                tr, tc = cc, rr
                t = yv[tr] * h_entry(tc, tr) * xv[tc]
                check(t == -1, label + ": transposed selected cell != -1")
                d_flip += -2 * t
            return blk, s_bef, s_bef + d_flip

    # Orientations with R={1,2,3}, C={16,32,48} for sigma, and check all 4 independently
    res = [
        build_and_verify_orientation("direct_sigma", sigma, sigma_inv, False),
        build_and_verify_orientation("direct_sigma_inv", sigma_inv, sigma, False),
        build_and_verify_orientation("transpose_sigma", sigma, sigma_inv, True),
        build_and_verify_orientation("transpose_sigma_inv", sigma_inv, sigma, True),
    ]
    for name, (blk, sb, sa) in zip(("direct_sigma", "direct_sigma_inv", "transpose_sigma", "transpose_sigma_inv"), res):
        check(blk == 9, name + ": blk3x3 != 9")
        check(sb == 4009, name + ": before != 4009")
        check(sa == 4013, name + ": after != 4013")
    check(score_before == 4009 and score_after == 4013, "Reader test direct sum mismatch")
    print(f"G5_COR7_READER_TEST OK before={score_before} after={score_after} all4_orientations=4/4 blk3x3=9")


def main():
    z = verify_small_worked_example()
    verify_witness_and_controls(z)
    verify_upper_exclusion()
    verify_3x3_blocks_and_flips()
    verify_negative_controls(z)
    verify_cor7_reader_test()
    print("INTAKE_FLAG_06_VERIFICATION_PASS")


if __name__ == "__main__":
    main()
