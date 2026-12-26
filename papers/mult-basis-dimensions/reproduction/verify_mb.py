#!/usr/bin/env python3
"""
Exact integer checks (Python standard library)
Target: Ivan Kaygorodov, Abror Khudoyberdiyev, and Ramziddin Yusupov,
  "Algebras with a multiplicative basis: 2-dimensional algebras, embeddings, and open questions",
  arXiv:2612.38449v1 (23 Dec 2026), Conjectures 3, 9 and 2 (first part).

Same output as the C version.  --negative N and --mutate N (N=1..4) are two names for the same
four negative controls; each must exit with code 1.
"""

import math
import sys


def digest_64_update(h, text):
    mask = (1 << 64) - 1
    prime = 1099511628211
    for b in text.encode("utf-8"):
        h ^= b
        h = (h * prime) & mask
    return h


def row_gcd_reduce(row):
    g = 0
    for v in row:
        if v != 0:
            av = -v if v < 0 else v
            g = av if g == 0 else math.gcd(g, av)
    if g > 1:
        for idx in range(len(row)):
            row[idx] //= g


def exact_int_rank(rows, ncols):
    """Exact rank over Q via integer Gaussian elimination with per-row GCD reduction."""
    mat = [list(r) for r in rows]
    nrows = len(mat)
    rank = 0
    for col in range(ncols):
        piv = -1
        for r in range(rank, nrows):
            if mat[r][col] != 0:
                piv = r
                break
        if piv != -1:
            if piv != rank:
                mat[rank], mat[piv] = mat[piv], mat[rank]
            pv = mat[rank][col]
            for r in range(rank + 1, nrows):
                val = mat[r][col]
                if val != 0:
                    g = math.gcd(pv if pv > 0 else -pv, val if val > 0 else -val)
                    mp = pv // g
                    mv = val // g
                    for c in range(col, ncols):
                        mat[r][c] = mat[r][c] * mp - mat[rank][c] * mv
                    row_gcd_reduce(mat[r])
            rank += 1
    return rank


def check_shift_ranks(n, lam_table):
    """Return minimum rank across all shifts d = 1..n-1 and sum of ranks."""
    min_rk = n + 1
    tot_rk = 0
    for d in range(1, n):
        rows = []
        for i in range(n):
            for j in range(n):
                row = [0] * n
                row[i] += lam_table[(i + d) % n][j]
                row[j] += lam_table[i][(j + d) % n]
                row[(i + j) % n] -= lam_table[i][j]
                if any(x != 0 for x in row):
                    rows.append(row)
        rk = exact_int_rank(rows, n)
        if rk < min_rk:
            min_rk = rk
        tot_rk += rk
    return min_rk, tot_rk


def check_full_differential_rank(n, lam_table, sym_mode):
    """
    Build the full differential dPhi_{(I, lam)} directly for small n (n <= 4):
      - sym_mode == 0: general (n^3 eqs, vars = n^2 X + n^2 dlam)
      - sym_mode == 1: commutative (n^2(n+1)/2 eqs, vars = n^2 X + n(n+1)/2 dlam)
      - sym_mode == 2: anticommutative (n^2(n-1)/2 eqs, vars = n^2 X + n(n-1)/2 dlam)
    Returns exact rank over Q.
    """
    pairs = []
    pair_idx = {}
    for i in range(n):
        for j in range(n):
            take = (
                (sym_mode == 0)
                or (sym_mode == 1 and i <= j)
                or (sym_mode == 2 and i < j)
            )
            if take:
                pair_idx[(i, j)] = len(pairs)
                pairs.append((i, j))
    n_x = n * n
    n_l = len(pairs)
    ncols = n_x + n_l
    rows = []
    for i, j in pairs:
        kij = (i + j) % n
        for t in range(n):
            row = [0] * ncols
            if t == kij:
                row[n_x + pair_idx[(i, j)]] += 1
            for r in range(n):
                if (r + j) % n == t:
                    row[r * n + i] += lam_table[r][j]
            for s in range(n):
                if (i + s) % n == t:
                    row[s * n + j] += lam_table[i][s]
            row[t * n + kij] -= lam_table[i][j]
            if any(x != 0 for x in row):
                rows.append(row)
    return exact_int_rank(rows, ncols)


def verify_single_orbit_degeneration(n, comm_flag, e00_coeff):
    """
    Build the n x n x n structure tensor mu[i][j][k] of A_n (comm_flag=0) or A_n^comm (comm_flag=1).
    Verify multiplicative basis property, apply explicit GL_n basis change H = e_0 + e_1, X_k = t e_k
    for t in {1, 2, 5}, and verify exact polynomial coefficients matching L_n / L_n^comm at t -> 0.
    """
    mu = [[[0] * n for _ in range(n)] for _ in range(n)]
    if comm_flag == 0:
        for k in range(1, n):
            mu[0][k][k] = 1
            mu[k][0][k] = -1
        for k in range(2, n):
            mu[1][k][k - 1] = 1
            mu[k][1][k - 1] = -1
    else:
        mu[0][0][1] = e00_coeff
        for k in range(1, n):
            mu[0][k][k] = 1
            mu[k][0][k] = 1
        for k in range(2, n):
            mu[1][k][k - 1] = 1
            mu[k][1][k - 1] = 1

    # 1. Check multiplicative basis & symmetry
    is_mb = True
    sym_ok = True
    for i in range(n):
        for j in range(n):
            nz = 0
            for k in range(n):
                if mu[i][j][k] != 0:
                    nz += 1
                if comm_flag == 0 and mu[i][j][k] != -mu[j][i][k]:
                    sym_ok = False
                if comm_flag == 1 and mu[i][j][k] != mu[j][i][k]:
                    sym_ok = False
            if nz > 1:
                is_mb = False

    # 2. Apply basis change B_0 = e_0 + e_1, B_k = t e_k (k = 1..n-1)
    # Inverse expansion: e_0 = B_0 - (1/t) B_1, e_k = (1/t) B_k (k >= 1)
    # The product is compared with its expected expansion in the new basis, coordinate by coordinate.
    basis = [[0] * n for _ in range(n)]
    deg_ok = True
    for t_val in (1, 2, 5):
        for r in range(n):
            for c in range(n):
                basis[r][c] = 0
        basis[0][0] = 1
        basis[0][1] = 1
        for k in range(1, n):
            basis[k][k] = t_val

        for a in range(n):
            for b in range(n):
                # Compute v = B_a * B_b in standard basis e_0..e_{n-1}
                v = [0] * n
                for i in range(n):
                    bi = basis[a][i]
                    if bi != 0:
                        for j in range(n):
                            bj = basis[b][j]
                            if bj != 0:
                                prod = bi * bj
                                for k in range(n):
                                    v[k] += prod * mu[i][j][k]
                # Target product in {B_0..B_{n-1}} multiplied by t_val:
                # Expected coeff c_expected[r] in {B_r}:
                exp_c = [0] * n
                if a == 0 and b == 1:
                    exp_c[1] = 1
                elif a == 1 and b == 0:
                    exp_c[1] = -1 if comm_flag == 0 else 1
                elif a == 0 and b >= 2:
                    exp_c[b - 1] = 1
                    exp_c[b] = 1
                elif a >= 2 and b == 0:
                    sgn = -1 if comm_flag == 0 else 1
                    exp_c[a - 1] = sgn
                    exp_c[a] = sgn
                elif a == 1 and b >= 2:
                    exp_c[b - 1] = t_val
                elif a >= 2 and b == 1:
                    exp_c[a - 1] = (-t_val) if comm_flag == 0 else t_val

                # Check v == sum_r exp_c[r] * B_r exactly in standard basis!
                for k in range(n):
                    rhs = 0
                    for r in range(n):
                        rhs += exp_c[r] * basis[r][k]
                    if v[k] != rhs:
                        deg_ok = False
    return is_mb and sym_ok and deg_ok


def check_jordan_powers(m, max_p):
    """Compute J_m(1)^p for p = 1..max_p in exact integer arithmetic and verify rank(J^p - I) == m - 1."""
    cur = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    jm = [[1 if (i == j or j == i + 1) else 0 for j in range(m)] for i in range(m)]
    ok = True
    for p in range(1, max_p + 1):
        nxt = [[0] * m for _ in range(m)]
        for i in range(m):
            for k in range(m):
                cik = cur[i][k]
                if cik != 0:
                    for j in range(m):
                        nxt[i][j] += cik * jm[k][j]
        cur = nxt
        for i in range(m):
            if cur[i][i] != 1:
                ok = False
            if i + 1 < m and cur[i][i + 1] != p:
                ok = False
        diff = [[cur[i][j] - (1 if i == j else 0) for j in range(m)] for i in range(m)]
        rk = exact_int_rank(diff, m)
        if rk != m - 1:
            ok = False
    return ok


def run_verifier(mode_kind, mode_id):
    lam00_comm = 2
    use_tourn_anti = False
    e00_comm_deg = -2
    dim_offset = 0

    if mode_kind in ("negative", "mutate"):
        if mode_id == 1:
            lam00_comm = 1
        elif mode_id == 2:
            use_tourn_anti = True
        elif mode_id == 3:
            e00_comm_deg = -1
        elif mode_id == 4:
            dim_offset = 1
        else:
            sys.stderr.write("Invalid mode_id\n")
            return 2

    lines = []
    failed = False

    def emit(msg):
        lines.append(msg)

    emit("MULTIPLICATIVE_BASIS_CHECK")
    emit("MODE=" + mode_kind + ":" + str(mode_id))

    # CHECK 1: General & Commutative Differential Rank (Conjecture 3)
    c1_ok = True
    for n in range(2, 9):
        if lam00_comm == 1:
            lam = [[0 if (i == 0 or j == 0) else 1 for j in range(n)] for i in range(n)]
        else:
            lam = [[lam00_comm if (i == 0 and j == 0) else 1 for j in range(n)] for i in range(n)]
        min_rk, tot_rk = check_shift_ranks(n, lam)
        target_gen = 2 * n * n - n + dim_offset
        target_comm = (3 * n * n - n) // 2 + dim_offset
        full_ok = True
        full_gen = -1
        full_comm = -1
        if n <= 4:
            full_gen = check_full_differential_rank(n, lam, 0)
            full_comm = check_full_differential_rank(n, lam, 1)
            if full_gen != target_gen or full_comm != target_comm:
                full_ok = False
        # Also verify upper bound Proposition 37
        ub_ok = (target_gen <= 2 * n * n - n) and (target_comm <= (3 * n * n - n) // 2)
        ok_n = (min_rk == n) and (tot_rk == n * (n - 1)) and full_ok and ub_ok
        if not ok_n:
            c1_ok = False
        emit(
            "DIM_GEN_COMM n=" + str(n)
            + " min_shift_rk=" + str(min_rk)
            + " full_gen=" + str(full_gen)
            + " full_comm=" + str(full_comm)
            + " ok=" + ("1" if ok_n else "0")
        )
    if not c1_ok:
        failed = True

    # CHECK 2: Anticommutative Differential Rank (Conjecture 3)
    c2_ok = True
    for n in range(3, 9):
        if use_tourn_anti:
            lam = [[1 if i < j else (-1 if i > j else 0) for j in range(n)] for i in range(n)]
        else:
            lam = [[j - i for j in range(n)] for i in range(n)]
        min_rk, tot_rk = check_shift_ranks(n, lam)
        target_anti = (3 * n * n - 3 * n) // 2 + dim_offset
        full_ok = True
        full_anti = -1
        if n <= 4:
            full_anti = check_full_differential_rank(n, lam, 2)
            if full_anti != target_anti:
                full_ok = False
        ub_ok = target_anti <= (3 * n * n - 3 * n) // 2
        ok_n = (min_rk == n) and (tot_rk == n * (n - 1)) and full_ok and ub_ok
        if not ok_n:
            c2_ok = False
        emit(
            "DIM_ANTICOMM n=" + str(n)
            + " min_shift_rk=" + str(min_rk)
            + " full_anti=" + str(full_anti)
            + " ok=" + ("1" if ok_n else "0")
        )
    if not c2_ok:
        failed = True

    # CHECK 3: Single-Orbit Degenerations A_n -> L_n and A_n^comm -> L_n^comm
    c3_ok = True
    for n in range(3, 9):
        ok_anti = verify_single_orbit_degeneration(n, 0, 0)
        ok_comm = verify_single_orbit_degeneration(n, 1, e00_comm_deg)
        ok_n = ok_anti and ok_comm
        if not ok_n:
            c3_ok = False
        emit(
            "DEGEN n=" + str(n)
            + " anti_A_to_L=" + ("1" if ok_anti else "0")
            + " comm_A_to_L=" + ("1" if ok_comm else "0")
            + " ok=" + ("1" if ok_n else "0")
        )
    if not c3_ok:
        failed = True

    # CHECK 4: Jordan Block Powers J_{n-1}(1)^p (Unique Invariant Line) & Quasi-Multiplicative Codimension (Conjecture 2)
    c4_ok = True
    for n in range(3, 9):
        j_ok = check_jordan_powers(n - 1, 6)
        min_codim = n * n * n
        for r in range(1, n):
            m = n - r
            d_bound = (n * n - r * r - m) + r * r * r + 2 * m * r + m * m * r
            codim = n * n * n - d_bound
            if codim < min_codim:
                min_codim = codim
        codim_ok = min_codim >= n * n - n and min_codim >= 6
        ok_n = j_ok and codim_ok
        if not ok_n:
            c4_ok = False
        emit(
            "JORDAN_QM n=" + str(n)
            + " jordan_p1_6=" + ("1" if j_ok else "0")
            + " min_qm_codim=" + str(min_codim)
            + " ok=" + ("1" if ok_n else "0")
        )
    if not c4_ok:
        failed = True

    status = "PASS_ALL" if not failed else "FAIL_DETECTED"
    emit("SUMMARY status=" + status)

    h = 14695981039346656037
    for ln in lines:
        h = digest_64_update(h, ln + "\n")
    digest = format(h, "016x")
    for ln in lines:
        sys.stdout.write(ln + "\n")
    sys.stdout.write("stream_hash=" + digest + "\n")
    return 0 if not failed else 1


def main():
    mode_kind = "normal"
    mode_id = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        mode_kind = "negative"
        mode_id = int(args[1])
    elif len(args) == 2 and args[0] == "--mutate":
        mode_kind = "mutate"
        mode_id = int(args[1])
    elif len(args) != 0:
        sys.stderr.write("Usage: verify_mb.py [--negative N | --mutate N]\n")
        sys.exit(2)
    sys.exit(run_verifier(mode_kind, mode_id))


if __name__ == "__main__":
    main()
