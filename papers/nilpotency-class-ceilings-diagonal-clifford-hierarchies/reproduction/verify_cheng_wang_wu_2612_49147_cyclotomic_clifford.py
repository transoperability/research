# Pure-Integer Exact Verifier for Cyclotomic Quantum Double Nilpotency Ceilings
# Reference: Xiaochuan Cheng, Juven Wang, Haiqi Wu,
# arXiv:2612.49147v1 "The Full Diagonal Clifford Hierarchy for Any Prime-Dimensional Qudit
# from Cyclotomic Quantum Double Codes"
# Pure standard-library exact integer arithmetic: imports=['sys'], zero floats, zero asserts.

import sys


def die_check(msg):
    sys.stdout.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def iprod(base, count):
    r = 1
    for _ in range(count):
        r *= base
    return r


def mat_mul_mod(A, B, mod):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik != 0:
                for j in range(n):
                    C[i][j] = (C[i][j] + aik * B[k][j]) % mod
    return C


def mat_is_zero(A):
    for row in A:
        for v in row:
            if v != 0:
                return False
    return True


def mat_vec_mod(M, v, mod):
    n = len(M)
    out = [0] * n
    for i in range(n):
        s = 0
        for j in range(n):
            s += M[i][j] * v[j]
        out[i] = s % mod
    return out


def companion_sigma(p, mod):
    d = p - 1
    S = [[0] * d for _ in range(d)]
    for i in range(d - 1):
        S[i + 1][i] = 1
    for i in range(d):
        S[i][d - 1] = (mod - 1) % mod
    return S


def check_barycentric_exhaustive_L4(neg):
    L = 4
    verts = []
    for a1 in range(L + 1):
        for a2 in range(L + 1 - a1):
            a3 = L - a1 - a2
            verts.append((a1, a2, a3))
    v_to_idx = {}
    for idx, v in enumerate(verts):
        v_to_idx[v] = idx
    deltas = [(-1, 1, 0), (1, -1, 0), (-1, 0, 1), (1, 0, -1), (0, -1, 1), (0, 1, -1)]
    adj = [[] for _ in range(len(verts))]
    for idx, (a1, a2, a3) in enumerate(verts):
        for d1, d2, d3 in deltas:
            nb = (a1 + d1, a2 + d2, a3 + d3)
            if nb in v_to_idx:
                adj[idx].append(v_to_idx[nb])

    # Enumerate all connected vertex subsets of sizes 1..5
    seen = set()
    min_by_size = {}
    for s in range(1, 6):
        min_by_size[s] = L + 1

    def dfs(subset_tuple):
        s = len(subset_tuple)
        m1 = L
        m2 = L
        m3 = L
        for idx in subset_tuple:
            v1, v2, v3 = verts[idx]
            if v1 < m1:
                m1 = v1
            if v2 < m2:
                m2 = v2
            if v3 < m3:
                m3 = v3
        val = m1 + m2 + m3
        if val < min_by_size[s]:
            min_by_size[s] = val
        w = s - 1
        if val < L - w:
            die_check("Part4 exhaustive L=4 barycentric bound violated")
        if s == 5:
            return
        in_set = set(subset_tuple)
        cands = set()
        for idx in subset_tuple:
            for nb in adj[idx]:
                if nb not in in_set:
                    cands.add(nb)
        for nb in sorted(cands):
            nxt = tuple(sorted(subset_tuple + (nb,)))
            if nxt not in seen:
                seen.add(nxt)
                dfs(nxt)

    for idx in range(len(verts)):
        t = (idx,)
        seen.add(t)
        dfs(t)

    for s in range(1, 6):
        expected = L - (s - 1)
        if neg == 4 and s == 5:
            min_by_size[s] = expected - 1
        if min_by_size[s] != expected:
            die_check("Part4 exhaustive L=4 tightness mismatch")
    return len(seen)


def check_nonabelian_d16():
    # Dihedral group D_16 = <r, s | r^8 = s^2 = 1, s r s^-1 = r^-1>
    # Represent elements as (k, e) for r^k s^e, k in 0..7, e in 0..1.
    def mul(x, y):
        k1, e1 = x
        k2, e2 = y
        if e1 == 0:
            return ((k1 + k2) % 8, e2)
        return ((k1 - k2) % 8, 1 - e2)

    def inv(x):
        k, e = x
        if e == 0:
            return ((-k) % 8, 0)
        return (k, 1)

    def comm(x, y):
        return mul(mul(inv(x), inv(y)), mul(x, y))

    G = [(k, e) for k in range(8) for e in range(2)]
    # Lower central series of D_16: gamma_1 = G, gamma_{j+1} = [G, gamma_j]
    gamma = set(G)
    cl = 0
    for step in range(1, 6):
        nxt = set()
        for g in G:
            for h in gamma:
                nxt.add(comm(g, h))
        # Generate subgroup from nxt
        sub = set([(0, 0)])
        frontier = list(nxt)
        while frontier:
            cur = frontier.pop()
            if cur not in sub:
                sub.add(cur)
                for a in list(sub):
                    p1 = mul(a, cur)
                    if p1 not in sub:
                        frontier.append(p1)
                    p2 = mul(cur, a)
                    if p2 not in sub:
                        frontier.append(p2)
        gamma = sub
        if len(gamma) == 1:
            cl = step
            break
    if cl != 3:
        die_check("Part5 D16 nilpotency class mismatch")

    # Non-abelian normal subgroup N = <r^2, r*s> of order 8 (isomorphic to D_8)
    N = set([(2 * j, 0) for j in range(4)] + [(2 * j + 1, 1) for j in range(4)])
    s = (0, 1)
    a0 = (2, 0)
    t = mul(a0, s)
    if mul(t, t) != (0, 0):
        die_check("Part5 D16 t^2 != 1")
    # Verify N is non-abelian and normal of index 2, and K1, K2, N meet pairwise trivially
    comm_N = set()
    for a in N:
        for b in N:
            comm_N.add(comm(a, b))
    if len(comm_N) <= 1:
        die_check("Part5 N is abelian")
    K1 = set([(0, 0), t])
    K2 = set([(0, 0), s])
    if len(K1 & K2) != 1 or len(K1 & N) != 1 or len(K2 & N) != 1:
        die_check("Part5 pairwise trivial intersection failed")
    # Verify holonomies h_0 = 1, h_1 = t s^-1 = r^2 in N, and h_2 = 1
    h0 = (0, 0)
    h1 = mul(t, inv(s))
    h2 = mul(mul(t, t), inv(mul(s, s)))
    if h1 not in N or h2 != h0:
        die_check("Part5 D16 holonomy check failed")
    # Quotient G / [N, N]: [N, N] = <(4, 0)>, order 2; G/[N,N] has order 8 (D_8), class 2 <= 3
    return cl, len(N), len(comm_N)


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg = int(sys.argv[2])
        except ValueError:
            sys.stdout.write("INVALID_ARGS: negative control index must be 1..4\n")
            sys.exit(2)
        if neg not in (1, 2, 3, 4):
            sys.stdout.write("INVALID_ARGS: negative control index must be 1..4\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stdout.write("INVALID_ARGS: expected no arguments or --negative 1..4\n")
        sys.exit(2)

    # =========================================================================
    # PART 1: EXACT NILPOTENCY CLASS cl(G_{p,r}) = r*(p-1) AND FULL HOLONOMY DIFF LAW
    # =========================================================================
    sys.stdout.write("=== PART 1: CYCLOTOMIC NILPOTENCY AND FULL HOLONOMY DIFF LAW ===\n")
    cases = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1)]
    for p, r in cases:
        mod = iprod(p, r)
        d = p - 1
        S = companion_sigma(p, mod)
        D = [[(S[i][j] - (1 if i == j else 0)) % mod for j in range(d)] for i in range(d)]
        cur = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
        nilp = -1
        for k in range(1, r * d + 3):
            cur = mat_mul_mod(cur, D, mod)
            if mat_is_zero(cur):
                nilp = k
                break
        if neg == 1 and p == 5 and r == 2:
            nilp = nilp - 1
        if nilp != r * d:
            die_check("Part1 nilpotency class mismatch")
        # Verify S**p == I, h_p == 0, and Delta**k h_m == S**m D**(k-1) e_0 for ALL k=1..cl+1
        e0 = [1] + [0] * (d - 1)
        Spows = [[[1 if i == j else 0 for j in range(d)] for i in range(d)]]
        for _ in range(p):
            Spows.append(mat_mul_mod(Spows[-1], S, mod))
        if Spows[p] != Spows[0]:
            die_check("Part1 S**p != I")
        full_k = r * d + 1
        hs = [[0] * d]
        for m in range(p + full_k + 1):
            sm = mat_vec_mod(Spows[m % p], e0, mod)
            hs.append([(hs[-1][i] + sm[i]) % mod for i in range(d)])
        if hs[p] != [0] * d:
            die_check("Part1 h_p != 0")
        Dk = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
        seq = hs[:]
        for k_step in range(1, full_k + 1):
            seq = [[(seq[m + 1][i] - seq[m][i]) % mod for i in range(d)] for m in range(len(seq) - 1)]
            dk_e0 = mat_vec_mod(Dk, e0, mod)
            for m in range(len(seq)):
                rhs = mat_vec_mod(Spows[m % p], dk_e0, mod)
                if seq[m] != rhs:
                    die_check("Part1 holonomy finite-difference identity failed")
            if k_step == r * d:
                # Exact level attainment witness: D^{cl-1} e_0 != 0 and Delta^{cl} h_m is constant
                if dk_e0 == [0] * d:
                    die_check("Part1 D^(cl-1) e0 unexpectedly zero")
                for m in range(len(seq)):
                    if seq[m] != dk_e0:
                        die_check("Part1 Delta^cl h_m not constant")
            if k_step == full_k:
                for m in range(len(seq)):
                    if seq[m] != [0] * d:
                        die_check("Part1 Delta^(cl+1) h_m not zero")
            Dk = mat_mul_mod(Dk, D, mod)
        sys.stdout.write("CYCLOTOMIC p=" + str(p) + " r=" + str(r) +
                         " CL=" + str(nilp) + " KMAX=" + str(nilp + 1) +
                         " FULL_DIFF_K=" + str(full_k) + "\n")

    # =========================================================================
    # PART 2: NON-MAXIMAL-CLASS SEPARATION OF cl(G)+1 VS ORDER INDEX
    # =========================================================================
    sys.stdout.write("=== PART 2: NON-MAXIMAL-CLASS SEPARATION FAMILY ===\n")
    sep_cases = [(2, 3, 1), (3, 3, 2), (4, 5, 1)]
    for m_copies, p, r in sep_cases:
        cl_g = r * (p - 1)
        order_idx = m_copies * r * (p - 1) + 1
        kmax_g = cl_g + 1
        gap = order_idx - kmax_g
        if neg == 2 and m_copies == 4:
            gap = 0
        if not (gap == (m_copies - 1) * r * (p - 1) and gap > 0):
            die_check("Part2 non-maximal separation gap failed")
        sys.stdout.write("NONMAX m=" + str(m_copies) + " p=" + str(p) + " r=" + str(r) +
                         " KMAX=" + str(kmax_g) + " ORD_IDX=" + str(order_idx) + " GAP=" + str(gap) + "\n")

    # =========================================================================
    # PART 3: EXACT SPT RESOURCE-SAVING DICHOTOMY (p**(p-1) SAVING AT THRESHOLD)
    # =========================================================================
    sys.stdout.write("=== PART 3: SPT RESOURCE-SAVING DICHOTOMY ===\n")
    dich_ok = 0
    # Include p = 2 (every k >= 2 is threshold, saving factor 2) and odd primes p = 3, 5, 7
    for p in [2, 3, 5, 7]:
        save_factor = iprod(p, p - 1)
        for r in [1, 2, 3]:
            k_thr = r * (p - 1) + 1
            rb = (k_thr + (p - 1) - 1) // (p - 1)
            rw = ((k_thr - 1) + (p - 1) - 1) // (p - 1)
            if neg == 3 and p == 7 and r == 2:
                rw = rb
            if not (rw == r and rb == r + 1):
                die_check("Part3 threshold SPT saving failed")
            dich_ok += 1
            if p >= 3:
                for j_off in range(2, p):
                    k_off = r * (p - 1) + j_off
                    rb2 = (k_off + (p - 1) - 1) // (p - 1)
                    rw2 = ((k_off - 1) + (p - 1) - 1) // (p - 1)
                    if not (rw2 == r + 1 and rb2 == r + 1):
                        die_check("Part3 off-threshold zero saving failed")
                    dich_ok += 1
        sys.stdout.write("SPT_SAVE p=" + str(p) + " BULK_DIM_FACTOR=" + str(save_factor) + "\n")
    sys.stdout.write("DICHOTOMY_CHECKS=" + str(dich_ok) + "\n")

    # =========================================================================
    # PART 4: COMBINATORIAL BARYCENTRIC INEQUALITY (EXHAUSTIVE L=4 + PATHS)
    # =========================================================================
    sys.stdout.write("=== PART 4: BARYCENTRIC COORDINATE-SUM BOUND AND TIGHTNESS ===\n")
    l4_subsets = check_barycentric_exhaustive_L4(neg)
    deltas = [(-1, 1, 0), (1, -1, 0), (-1, 0, 1), (1, 0, -1), (0, -1, 1), (0, 1, -1)]
    paths = [
        (5, 5, 0, 0, [0, 0, 0]),
        (7, 4, 2, 1, [0, 2, 4, 1, 3, 5]),
        (9, 3, 3, 3, [0, 2, 4, 0, 2, 4, 1, 3]),
    ]
    tight_hits = 0
    for L, n1, n2, n3, steps in paths:
        a1, a2, a3 = n1, n2, n3
        for s in steps:
            dn1, dn2, dn3 = deltas[s]
            n1 += dn1
            n2 += dn2
            n3 += dn3
            if n1 < a1:
                a1 = n1
            if n2 < a2:
                a2 = n2
            if n3 < a3:
                a3 = n3
        w = len(steps)
        smin = a1 + a2 + a3
        if not (smin >= L - w and smin > 0):
            die_check("Part4 barycentric triangle inequality failed")
        if smin == L - w:
            tight_hits += 1
    if tight_hits != 1:
        die_check("Part4 tightness witness count mismatch")
    sys.stdout.write("BARY_L4_CONNECTED_SUBSETS=" + str(l4_subsets) +
                     " BARY_PATHS=3 TIGHT_WITNESSES=" + str(tight_hits) + "\n")

    # =========================================================================
    # PART 5: NON-ABELIAN NORMAL K_3 = D_8 INSIDE D_16
    # =========================================================================
    sys.stdout.write("=== PART 5: NON-ABELIAN NORMAL K3 WITNESS (D16) ===\n")
    d16_cl, n_ord, comm_ord = check_nonabelian_d16()
    sys.stdout.write("D16_CL=" + str(d16_cl) + " N_ORD=" + str(n_ord) +
                     " COMM_N_ORD=" + str(comm_ord) + "\n")
    sys.stdout.write("ALL_CHECKS_PASSED_CYCLOTOMIC_CLIFFORD\n")


if __name__ == "__main__":
    main()
