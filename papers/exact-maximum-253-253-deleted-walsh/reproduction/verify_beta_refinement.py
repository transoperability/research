r"""Pure standard-library exact-integer verifier for the beta-refinement extension:
1. 16-pattern normalized 2x2 Gram table and GF(2)-rank characterization of beta in {5, 7, 9}
   (replacing the 512-matrix brute-force check; reproduces {5:192, 7:288, 9:32}).
2. Exact tier frequencies for m = 16 (4096/10795, 6048/10795, 651/10795) verified both
   by Gaussian binomial formulas and by exact enumeration over all 10,795 2D subspaces of F_2^8.
3. Exact tier formula check for m = 32 (65536/174251, 97920/174251, 10795/174251).
4. Explicit end-to-end 253x253 witness certifying M(A_old) >= 4007 for S = {74, 195, 208}
   with beta(S, S) = 7 (and contrast: bent witness z scores only 4001 on A_old).
5. Exact m = 32 (n = 1021) bent witness scoring 32581 on H_1024 \ ({1,2,3}x{1,2,3}).

Zero third-party libraries, zero float pass/fail gates, zero assert statements,
zero os/sys/subprocess imports. Dual-mode safe (-I -B -W error and -I -B -O -W error).
"""

from itertools import product


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def parity(x):
    return bin(x).count("1") & 1


def chi(i, j):
    return -1 if parity(i & j) else 1


def max_switch_3x3(mat):
    best = -9
    for r in product((-1, 1), repeat=3):
        score = 0
        for j in range(3):
            col_sum = r[0] * mat[0][j] + r[1] * mat[1][j] + r[2] * mat[2][j]
            score += col_sum if col_sum >= 0 else -col_sum
        if score > best:
            best = score
    return best


def gf2_rank_2x2(g00, g01, g10, g11):
    if g00 == 0 and g01 == 0 and g10 == 0 and g11 == 0:
        return 0
    det = (g00 * g11 - g01 * g10) & 1
    return 2 if det == 1 else 1


def verify_16_patterns():
    rank_to_beta = {}
    rank_counts = {0: 0, 1: 0, 2: 0}
    for g00, g01, g10, g11 in product((0, 1), repeat=4):
        mat = [
            [1, 1, 1],
            [1, 1 - 2 * g00, 1 - 2 * g01],
            [1, 1 - 2 * g10, 1 - 2 * g11],
        ]
        rk = gf2_rank_2x2(g00, g01, g10, g11)
        beta = max_switch_3x3(mat)
        if rk in rank_to_beta:
            check(rank_to_beta[rk] == beta, "non-constant beta for rank")
        else:
            rank_to_beta[rk] = beta
        rank_counts[rk] += 1
    check(rank_to_beta == {2: 5, 1: 7, 0: 9}, "unexpected rank->beta map")
    check(rank_counts == {2: 6, 1: 9, 0: 1}, "unexpected rank counts")
    hist = {5: rank_counts[2] * 32, 7: rank_counts[1] * 32, 9: rank_counts[0] * 32}
    check(hist == {5: 192, 7: 288, 9: 32}, "histogram mismatch")
    print("G_BETA1_16PATTERNS OK rank_counts={2:6,1:9,0:1} map={2:5,1:7,0:9} hist={5:192,7:288,9:32}")


def rref_pair(u, v):
    # Canonical RREF basis for a 2D subspace spanned by distinct nonzero u, v in F_2^n
    a, b = u, v
    if a < b:
        a, b = b, a
    msba = 1 << (a.bit_length() - 1)
    if b & msba:
        b ^= a
    msbb = 1 << (b.bit_length() - 1)
    if a & msbb:
        a ^= b
    return (a, b)


def verify_exact_tier_counts_m16():
    # Fix C = {0, 1, 2}, so c1^c0 = 1, c2^c0 = 2.
    # Enumerate ALL 2D subspaces A = {0, u, v, u^v} of F_2^8.
    seen = set()
    tier_counts = {5: 0, 7: 0, 9: 0}
    c_diffs = (1, 2)
    for u in range(1, 256):
        for v in range(u + 1, 256):
            basis = rref_pair(u, v)
            if basis in seen:
                continue
            seen.add(basis)
            a, b = basis
            g00 = parity(a & c_diffs[0])
            g01 = parity(a & c_diffs[1])
            g10 = parity(b & c_diffs[0])
            g11 = parity(b & c_diffs[1])
            rk = gf2_rank_2x2(g00, g01, g10, g11)
            beta = {2: 5, 1: 7, 0: 9}[rk]
            tier_counts[beta] += 1
    total = len(seen)
    check(total == 10795, "2D subspace count != 10795")
    check(tier_counts == {5: 4096, 7: 6048, 9: 651}, "m=16 tier counts mismatch")

    # Also verify Gaussian binomial formulas for r=4 (m=16) and r=5 (m=32)
    for r, exp_tot, exp_b5, exp_b7, exp_b9 in (
        (4, 10795, 4096, 6048, 651),
        (5, 174251, 65536, 97920, 10795),
    ):
        m = 1 << r
        tot = (m * m - 1) * (m * m - 2) // 6
        b9 = ((m * m // 4) - 1) * ((m * m // 4) - 2) // 6
        b5 = (m * m * m * m) // 16
        b7 = tot - b5 - b9
        check((tot, b5, b7, b9) == (exp_tot, exp_b5, exp_b7, exp_b9), "Gaussian formula mismatch")
    print("G_BETA2_TIERS OK m16=(4096,6048,651)/10795 m32=(65536,97920,10795)/174251")


def find_separating_witness(S, r_bits=4):
    # Find an r-dimensional subspace U0 (basis of r vectors in F_2^{2r}) separating S in both U0 and U0^perp
    # For S = {74, 195, 208}, try deterministic basis permutations until both projections are 3 distinct elements.
    m = 1 << r_bits
    n = m * m
    # S diffs:
    s_list = list(S)
    # Build standard-basis coordinate splitting using bit masks first (works cleanly if bits separate S)
    # More generally, test invertible linear maps over F_2^8 represented by 8 basis rows e_k -> b_k.
    def eval_dot(a, b):
        return parity(a & b)

    # First check direct split (u = low 4, v = high 4) or bit-permuted splits, else simple XOR basis
    def test_basis(u_basis, w_basis):
        # Verify u_basis + w_basis is invertible over F_2^8
        rows = u_basis + w_basis
        # Build dual rows so <(p,q), (u,v)> = p.u + q.v
        # Represent col = sum u_i * u_basis[i] + sum v_i * w_basis[i]
        # Build inverse matrix of columns [u_basis | w_basis]
        cols = u_basis + w_basis
        inv = [1 << i for i in range(2 * r_bits)]
        mat = []
        for row_idx in range(2 * r_bits):
            val = 0
            for col_idx in range(2 * r_bits):
                if (cols[col_idx] >> row_idx) & 1:
                    val |= 1 << col_idx
            mat.append(val)
        # Gaussian elimination over GF(2)
        for col in range(2 * r_bits):
            piv = -1
            for r in range(col, 2 * r_bits):
                if (mat[r] >> col) & 1:
                    piv = r
                    break
            if piv == -1:
                return None
            if piv != col:
                mat[col], mat[piv] = mat[piv], mat[col]
                inv[col], inv[piv] = inv[piv], inv[col]
            for r in range(2 * r_bits):
                if r != col and ((mat[r] >> col) & 1):
                    mat[r] ^= mat[col]
                    inv[r] ^= inv[col]
        # Now inv[k] gives the k-th coordinate of (u, v) for any col vector c: parity(inv[k] & c)
        # And dual representation of row r: <r, col> = sum_k parity(r & cols[k]) * coord_k(col)
        # So p_i(r) = parity(r & u_basis[i]), q_i(r) = parity(r & w_basis[i])!
        def to_uv(c):
            u = 0
            v = 0
            for i in range(r_bits):
                if parity(inv[i] & c):
                    u |= 1 << i
                if parity(inv[r_bits + i] & c):
                    v |= 1 << i
            return u, v

        def to_pq(r):
            p = 0
            q = 0
            for i in range(r_bits):
                if parity(r & u_basis[i]):
                    p |= 1 << i
                if parity(r & w_basis[i]):
                    q |= 1 << i
            return p, q

        vs = [to_uv(c)[1] for c in s_list]
        ps = [to_pq(r)[0] for r in s_list]
        if len(set(vs)) != 3 or len(set(ps)) != 3:
            return None
        # Find translation t disjoint
        t_found = None
        v_set = set(vs)
        for t in range(m):
            pt_set = {p ^ t for p in ps}
            if not pt_set.intersection(v_set):
                t_found = t
                break
        if t_found is None:
            return None
        return to_pq, to_uv, ps, vs, t_found

    # Deterministic search over simple basis pairs (canonical basis + one shear if needed)
    candidates = [
        ([1, 2, 4, 8], [16, 32, 64, 128]),
        ([1, 2, 4, 16], [8, 32, 64, 128]),
        ([1, 2, 4, 32], [8, 16, 64, 128]),
        ([1, 2, 8, 16], [4, 32, 64, 128]),
        ([1, 2, 8, 32], [4, 16, 64, 128]),
        ([1, 4, 8, 16], [2, 32, 64, 128]),
        ([1, 4, 16, 64], [2, 8, 32, 128]),
        ([1, 2, 16, 32], [4, 8, 64, 128]),
        ([1, 2, 16, 64], [4, 8, 32, 128]),
    ]
    for ub, wb in candidates:
        res = test_basis(ub, wb)
        if res is not None:
            return res
    raise ValueError("no separating basis found")


def walsh_vec(vec):
    a = list(vec)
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
    return a


def verify_aold_4007():
    S = [74, 195, 208]
    # Check beta(S, S) = 7 and explicit (r, c) = ((-1,1,-1), (1,-1,1))
    H_ss = [[chi(i, j) for j in S] for i in S]
    beta = max_switch_3x3(H_ss)
    check(beta == 7, "beta(S,S) != 7")
    r_opt = (-1, 1, -1)
    c_opt = (1, -1, 1)
    corner_val = sum(r_opt[a] * H_ss[a][b] * c_opt[b] for a in range(3) for b in range(3))
    check(corner_val == 7, "explicit corner != 7")

    to_pq, to_uv, ps, vs, t = find_separating_witness(S, r_bits=4)
    eps = [1] * 16
    # Choose eps on {p^t} and {v} to match r_opt, c_opt
    for idx, r in enumerate(S):
        p, q = to_pq(r)
        # x(p,q) = (-1)^{q . (p^t)} * eps[p^t] == r_opt[idx]
        eps[p ^ t] = r_opt[idx] * chi(q, p ^ t)
    for idx, c in enumerate(S):
        u, v = to_uv(c)
        # y(u,v) = (-1)^{u . (v^t)} * eps[v] == c_opt[idx]
        eps[v] = c_opt[idx] * chi(u, v ^ t)

    x = [0] * 256
    y = [0] * 256
    for i in range(256):
        p, q = to_pq(i)
        x[i] = chi(q, p ^ t) * eps[p ^ t]
        u, v = to_uv(i)
        y[i] = chi(u, v ^ t) * eps[v]

    Hy = walsh_vec(y)
    Hx = walsh_vec(x)
    check(all(Hy[i] == 16 * x[i] for i in range(256)), "Hy != 16x")
    check(all(Hx[i] == 16 * y[i] for i in range(256)), "Hx != 16y")
    full = sum(x[i] * Hy[i] for i in range(256))
    check(full == 4096, "full score != 4096")

    # Zero out S and compute exact 253x253 score directly
    xd = list(x)
    yd = list(y)
    for s in S:
        xd[s] = 0
        yd[s] = 0
    Hyd = walsh_vec(yd)
    board_score = sum(xd[i] * Hyd[i] for i in range(256))
    check(board_score == 4007, f"A_old board score != 4007 (got {board_score})")

    # Contrast: standard bent witness z = z_(2)^otimes 4 on A_old
    z = [-1 if ((i & 1) and (i & 2)) ^ ((i & 4) and (i & 8)) ^ ((i & 16) and (i & 32)) ^ ((i & 64) and (i & 128)) else 1 for i in range(256)]
    z = [
        -1 if (((i & 1) & ((i >> 1) & 1)) ^ (((i >> 2) & 1) & ((i >> 3) & 1)) ^ (((i >> 4) & 1) & ((i >> 5) & 1)) ^ (((i >> 6) & 1) & ((i >> 7) & 1))) else 1
        for i in range(256)
    ]
    Hz = walsh_vec(z)
    check(all(Hz[i] == 16 * z[i] for i in range(256)), "Hz != 16z")
    zd = list(z)
    for s in S:
        zd[s] = 0
    Hzd = walsh_vec(zd)
    bent_aold = sum(zd[i] * Hzd[i] for i in range(256))
    bent_corner = sum(z[a] * chi(a, b) * z[b] for a in S for b in S)
    check(bent_corner == 1 and bent_aold == 4001, f"bent on A_old mismatch: corner={bent_corner} score={bent_aold}")
    print(f"G_BETA3_AOLD_4007 OK beta=7 corner=7 score=4007 bent_aold=4001 bent_corner=1 t={t}")


def verify_m32_bent():
    n = 1024
    z = []
    for i in range(n):
        e = (
            (((i >> 0) & 1) & ((i >> 1) & 1))
            ^ (((i >> 2) & 1) & ((i >> 3) & 1))
            ^ (((i >> 4) & 1) & ((i >> 5) & 1))
            ^ (((i >> 6) & 1) & ((i >> 7) & 1))
            ^ (((i >> 8) & 1) & ((i >> 9) & 1))
        )
        z.append(-1 if e else 1)
    Hz = walsh_vec(z)
    check(all(Hz[i] == 32 * z[i] for i in range(n)), "m=32 Hz != 32z")
    S = [1, 2, 3]
    zd = list(z)
    for s in S:
        zd[s] = 0
    Hzd = walsh_vec(zd)
    score = sum(zd[i] * Hzd[i] for i in range(n))
    r1021 = (1021 * 1021 - score) // 2
    check(score == 32581 and r1021 == 504930, f"m=32 score mismatch: {score}")
    print(f"G_BETA4_M32_BENT OK score={score} R_1021={r1021}")


def main():
    verify_16_patterns()
    verify_exact_tier_counts_m16()
    verify_aold_4007()
    verify_m32_bent()
    print("BETA_REFINEMENT_VERIFICATION_PASS")


if __name__ == "__main__":
    main()
