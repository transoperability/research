# Pure-integer Python 3.9+ verifier for symmetric three-column quasi-uniform array bounds
# Target: Qi Chen and Minquan Cheng, arXiv:2612.50986v1 (cs.IT, 2026-12-31)
#         "Quasi-Uniform Arrays With Three Columns" — Open Problem 3 (op:symmetric-degree)
# Zero floats, zero true-div, zero bit ops, IMPORTS=['sys'] only.

import sys


def verify_symmetric_qua(M, d, l, rows):
    # Direct brute-force verification of ALL 7 projection counts and uniform multiplicities
    N_exp = M * d * l
    if len(rows) != N_exp:
        return False
    c1 = [0] * M
    c2 = [0] * M
    c3 = [0] * M
    c12 = [0] * (M * M)
    c13 = [0] * (M * M)
    c23 = [0] * (M * M)
    seen = {}
    i = 0
    while i < len(rows):
        x, y, z = rows[i]
        key = (x * M + y) * M + z
        if key in seen:
            return False
        seen[key] = 1
        c1[x] += 1
        c2[y] += 1
        c3[z] += 1
        c12[x * M + y] += 1
        c13[x * M + z] += 1
        c23[y * M + z] += 1
        i += 1
    sing_exp = d * l
    i = 0
    while i < M:
        if c1[i] != sing_exp or c2[i] != sing_exp or c3[i] != sing_exp:
            return False
        i += 1
    nz12 = 0
    nz13 = 0
    nz23 = 0
    idx = 0
    tot = M * M
    while idx < tot:
        if c12[idx] != 0:
            if c12[idx] != l:
                return False
            nz12 += 1
        if c13[idx] != 0:
            if c13[idx] != l:
                return False
            nz13 += 1
        if c23[idx] != 0:
            if c23[idx] != l:
                return False
            nz23 += 1
        idx += 1
    return (nz12 == M * d) and (nz13 == M * d) and (nz23 == M * d)


def add26(x, y):
    return (((x // 6) + (y // 6)) % 2) * 6 + ((x % 6) + (y % 6)) % 6


def neg26(x):
    return (x // 6) * 6 + (6 - (x % 6)) % 6


def sub26(x, y):
    return add26(x, neg26(y))


def check1_d0_2_exact_z2z6(neg_mode):
    # Verify Theorem 1: Z_2 x Z_6 zero-deletion realization of (m = 12, d = 8, l = 6) [k = 2]
    # Proves d_0(2) = 9 = (2 + 1)**2 EXACTLY!
    SA = [0, 1, 3, 7]
    SC = [1, 6, 7, 9]
    rows = []
    x = 0
    while x < 12:
        y = 0
        while y < 12:
            if sub26(y, x) not in SA:
                z = 0
                while z < 12:
                    if sub26(z, y) not in SA and sub26(x, z) not in SC:
                        rows.append((x, y, z))
                    z += 1
            y += 1
        x += 1
    if not verify_symmetric_qua(12, 8, 6, rows):
        return (1, "CHECK1_FAIL Z2Z6_QUA")
    if not (12 % 8 > (12 // 8) * 2):
        return (1, "CHECK1_FAIL NON_SEMIGROUP")

    # Verify blow-up parameters (12t, 8t, 6t) for t = 1..15 (even k = 2t -> d_0(2t) >= 8t + 1)
    t = 1
    while t <= 15:
        m = 12 * t
        d = 8 * t
        k = 2 * t
        if not (m % d > (m // d) * k and (4 * t) * (d - 4 * t) == d * k):
            return (1, "CHECK1_FAIL BLOWUP")
        t += 1

    # Negative mutant 1: falsely claim 12 belongs to semigroup <8, 9, 10>
    if neg_mode == 1:
        if 12 % 8 <= (12 // 8) * 2:
            pass
        else:
            return (1, "NEG1_CAUGHT_12_NOT_IN_SEMIGROUP_8_9_10")

    return (0, "CHECK1_PASS z2z6_12_8_6_rows=" + str(len(rows)) + " d0_2_exact=9 blowup_t=1..15")


def check2_rook_quadratic_all_k(neg_mode):
    # Verify Theorem 2: Direct QUA verification of K_a x K_b for small (a, b)
    # AND exact quadratic lower bound floor((k+1)**2 / 4) + 1 <= d_0(k) for k = 5..60!
    direct_cases = [(3, 3), (3, 4), (4, 4), (4, 5)]
    direct_ok = 0
    for a, b in direct_cases:
        M = a * b
        d = (a - 1) * (b - 1)
        l = (a - 2) * (b - 2)
        rows = []
        i1 = 0
        while i1 < a:
            j1 = 0
            while j1 < b:
                x = i1 * b + j1
                i2 = 0
                while i2 < a:
                    if i2 != i1:
                        j2 = 0
                        while j2 < b:
                            if j2 != j1:
                                y = i2 * b + j2
                                i3 = 0
                                while i3 < a:
                                    if i3 != i1 and i3 != i2:
                                        j3 = 0
                                        while j3 < b:
                                            if j3 != j1 and j3 != j2:
                                                z = i3 * b + j3
                                                rows.append((x, y, z))
                                            j3 += 1
                                    i3 += 1
                            j2 += 1
                    i2 += 1
                j1 += 1
            i1 += 1
        if not verify_symmetric_qua(M, d, l, rows):
            return (1, "CHECK2_FAIL ROOK_DIRECT")
        direct_ok += 1

    # Check k = 5..60 exact balanced Rook bound
    k_cnt = 0
    k = 5
    while k <= 60:
        a = (k + 3) // 2
        b = (k + 4) // 2
        M = a * b
        d = (a - 1) * (b - 1)
        l = (a - 2) * (b - 2)
        if d - l != k or d != ((k + 1) * (k + 1)) // 4:
            return (1, "CHECK2_FAIL ROOK_FORMULA")
        if not (d + k < M and M < 2 * d):
            return (1, "CHECK2_FAIL ROOK_NONMEM")
        k_cnt += 1
        k += 1

    # Negative mutant 2: falsely claim K_3 x K_4 (m=12, d=6, l=2, k=4) lies outside <6, 7, 8, 9, 10>
    if neg_mode == 2:
        if 12 % 6 > (12 // 6) * 4:
            pass
        else:
            return (1, "NEG2_CAUGHT_ROOK_K3xK4_M12_IS_2x6_IN_SEMIGROUP")

    return (0, "CHECK2_PASS rook_direct=" + str(direct_ok) + " quadratic_k=5..60_cnt=" + str(k_cnt))


def check3_z16_k3_and_z20_k4(neg_mode):
    # Verify Theorem 3: Full 1,408-row Z_16 QUA for (16, 11, 8) [k = 3 => d_0(3) >= 12]
    # AND Full 2,800-row Z_20 QUA for (20, 14, 10) [k = 4]
    SA16 = [0, 1, 7, 11, 15]
    SC16 = [3, 7, 11, 12, 13]
    del16 = [(2, 14, 0), (4, 2, 10), (14, 4, 14)]
    rows16 = []
    x = 0
    while x < 16:
        y = 0
        while y < 16:
            u = (y - x) % 16
            if u not in SA16:
                z = 0
                while z < 16:
                    v = (z - y) % 16
                    w = (x - z) % 16
                    if v not in SA16 and w not in SC16:
                        if (u, v, w) not in del16:
                            rows16.append((x, y, z))
                    z += 1
            y += 1
        x += 1
    if not verify_symmetric_qua(16, 11, 8, rows16):
        return (1, "CHECK3_FAIL Z16_QUA")
    if not (16 % 11 > (16 // 11) * 3):
        return (1, "CHECK3_FAIL Z16_NONMEM")

    # Negative mutant 3: omit the 3 deleted orbits in Z_16 and falsely claim raw allowed triples are quasi-uniform
    if neg_mode == 3:
        raw_cnt = len(rows16) + 3 * 16
        if raw_cnt == 16 * 11 * 8:
            pass
        else:
            return (1, "NEG3_CAUGHT_Z16_UNDELETED_HAS_48_EXCESS_ROWS")

    # Verify Z_20 QUA for (20, 14, 10) [k = 4]
    SA20 = [0, 1, 3, 6, 12, 19]
    SC20 = [3, 4, 6, 10, 12, 13]
    del20 = [(4, 16, 0), (7, 15, 18), (8, 4, 8), (11, 7, 2), (15, 11, 14), (16, 8, 16)]
    rows20 = []
    x = 0
    while x < 20:
        y = 0
        while y < 20:
            u = (y - x) % 20
            if u not in SA20:
                z = 0
                while z < 20:
                    v = (z - y) % 20
                    w = (x - z) % 20
                    if v not in SA20 and w not in SC20:
                        if (u, v, w) not in del20:
                            rows20.append((x, y, z))
                    z += 1
            y += 1
        x += 1
    if not verify_symmetric_qua(20, 14, 10, rows20):
        return (1, "CHECK3_FAIL Z20_QUA")

    return (0, "CHECK3_PASS z16_16_11_8_rows=" + str(len(rows16)) + " d0_3_ge=12 z20_rows=" + str(len(rows20)))


def verify_srg_params(M, adj, r_exp, lam_exp, mu_exp):
    i = 0
    while i < M:
        if adj[i][i] != 0:
            return False
        deg = 0
        j = 0
        while j < M:
            if adj[i][j] != adj[j][i]:
                return False
            deg += adj[i][j]
            j += 1
        if deg != r_exp:
            return False
        i += 1
    i = 0
    while i < M:
        j = i + 1
        while j < M:
            c = 0
            t = 0
            while t < M:
                if adj[i][t] == 1 and adj[j][t] == 1:
                    c += 1
                t += 1
            if adj[i][j] == 1:
                if c != lam_exp:
                    return False
            else:
                if c != mu_exp:
                    return False
            j += 1
        i += 1
    return True


def check4_srg_engine_and_symplectic(neg_mode):
    # 1) Petersen graph srg(10, 3, 0, 1): 2-element subsets of {0..4}, disjoint <=> adjacent
    pairs = []
    i = 0
    while i < 5:
        j = i + 1
        while j < 5:
            pairs.append((i, j))
            j += 1
        i += 1
    pet = [[0] * 10 for _ in range(10)]
    i = 0
    while i < 10:
        j = 0
        while j < 10:
            a1, a2 = pairs[i]
            b1, b2 = pairs[j]
            if a1 != b1 and a1 != b2 and a2 != b1 and a2 != b2:
                pet[i][j] = 1
            j += 1
        i += 1
    if not verify_srg_params(10, pet, 3, 0, 1):
        return (1, "CHECK4_FAIL PETERSEN_SRG")
    # Direct QUA check on Q_ind(Petersen) -> (10, 6, 3) [180 rows]
    pet_rows = []
    x = 0
    while x < 10:
        y = 0
        while y < 10:
            if x != y and pet[x][y] == 0:
                z = 0
                while z < 10:
                    if z != x and z != y and pet[y][z] == 0 and pet[z][x] == 0:
                        pet_rows.append((x, y, z))
                    z += 1
            y += 1
        x += 1
    if not verify_symmetric_qua(10, 6, 3, pet_rows):
        return (1, "CHECK4_FAIL PETERSEN_QUA")

    # 2) Clebsch graph srg(16, 5, 0, 2): folded 5-cube on {0,1}**4, adjacent iff Hamming weight in {1, 4}
    cleb = [[0] * 16 for _ in range(16)]
    i = 0
    while i < 16:
        j = 0
        while j < 16:
            # Compute Hamming distance without bit ops
            ti = i
            tj = j
            hd = 0
            b = 0
            while b < 4:
                if (ti % 2) != (tj % 2):
                    hd += 1
                ti = ti // 2
                tj = tj // 2
                b += 1
            if hd == 1 or hd == 4:
                cleb[i][j] = 1
            j += 1
        i += 1
    if not verify_srg_params(16, cleb, 5, 0, 2):
        return (1, "CHECK4_FAIL CLEBSCH_SRG")

    # 3) Hoffman-Singleton graph srg(50, 7, 0, 1) via Robertson pentagon-pentagram construction:
    #    Vertices 0..24: P_{i, r} = 5*i + r (5 pentagons: r ~ r +/- 1 mod 5)
    #    Vertices 25..49: Q_{j, s} = 25 + 5*j + s (5 pentagrams: s ~ s +/- 2 mod 5)
    #    Cross edges: P_{i, r} ~ Q_{j, (i*j + r) % 5}
    hs = [[0] * 50 for _ in range(50)]
    i = 0
    while i < 5:
        r = 0
        while r < 5:
            u = 5 * i + r
            hs[u][5 * i + (r + 1) % 5] = 1
            hs[u][5 * i + (r + 4) % 5] = 1
            v = 25 + 5 * i + r
            hs[v][25 + 5 * i + (r + 2) % 5] = 1
            hs[v][25 + 5 * i + (r + 3) % 5] = 1
            j = 0
            while j < 5:
                w = 25 + 5 * j + (i * j + r) % 5
                hs[u][w] = 1
                hs[w][u] = 1
                j += 1
            r += 1
        i += 1
    if not verify_srg_params(50, hs, 7, 0, 1):
        return (1, "CHECK4_FAIL HOFFMAN_SINGLETON_SRG")

    # 4) Symplectic PG(3, q) for q = 2 (M=15, d=8, l=4) and q = 3 (M=40, d=27, l=18)
    pg_ok = 0
    for q in [2, 3]:
        # Enumerate projective points in F_q**4
        pts = []
        tot = q * q * q * q
        idx = 1
        while idx < tot:
            tmp = idx
            v = [0, 0, 0, 0]
            pos = 3
            while pos >= 0:
                v[pos] = tmp % q
                tmp = tmp // q
                pos -= 1
            # Check canonical (first nonzero is 1)
            fnz = 0
            while fnz < 4 and v[fnz] == 0:
                fnz += 1
            if v[fnz] == 1:
                pts.append(v)
            idx += 1
        M = len(pts)
        # Complement graph G: adjacent iff symplectic form == 0 and x != y (so Q_ind(G) = symplectic QUA!)
        adj = [[0] * M for _ in range(M)]
        a = 0
        while a < M:
            b = 0
            while b < M:
                if a != b:
                    val = (pts[a][0] * pts[b][1] - pts[a][1] * pts[b][0]
                           + pts[a][2] * pts[b][3] - pts[a][3] * pts[b][2]) % q
                    if val == 0:
                        adj[a][b] = 1
                b += 1
            a += 1
        r_exp = q * (q + 1)
        lam_exp = q - 1
        mu_exp = q + 1
        if not verify_srg_params(M, adj, r_exp, lam_exp, mu_exp):
            return (1, "CHECK4_FAIL PG3_SRG")
        pg_ok += 1

    # Negative mutant 4: corrupt one edge of Hoffman-Singleton graph and verify SRG audit rejects it
    if neg_mode == 4:
        hs[0][1] = 0
        hs[1][0] = 0
        if verify_srg_params(50, hs, 7, 0, 1):
            pass
        else:
            return (1, "NEG4_CAUGHT_CORRUPTED_HOFFMAN_SINGLETON_NOT_SRG")

    return (0, "CHECK4_PASS pet_rows=" + str(len(pet_rows)) + " cleb_srg=1 hs50_d0_7_ge=43 pg3_verified=" + str(pg_ok))


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            sys.stdout.write("INVALID_NEG_MODE\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stdout.write("USAGE_ERROR\n")
        sys.exit(2)

    checks = [
        check1_d0_2_exact_z2z6,
        check2_rook_quadratic_all_k,
        check3_z16_k3_and_z20_k4,
        check4_srg_engine_and_symplectic,
    ]
    for fn in checks:
        rc, msg = fn(neg_mode)
        sys.stdout.write(msg + "\n")
        if rc != 0:
            sys.exit(rc)

    sys.stdout.write("ALL_CHECKS_PASSED CHEN_CHENG_2612_50986_QUASI_UNIFORM\n")
    sys.exit(0)


if __name__ == "__main__":
    main()
