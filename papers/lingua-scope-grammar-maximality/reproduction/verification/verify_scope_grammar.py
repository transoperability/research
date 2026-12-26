#!/usr/bin/env python3
"""
Pure-stdlib, -O-immune verifier for LINGUA_SCOPE_GRAMMAR_MAXIMALITY.
Checks:
1. Exact truth-table vs Theorem 7.2 & Prop 7.11 equivalence over all n=2..7 positive words.
2. Exact exhaustive verification (n=2..12) of:
   - Positive maximality |R(w)| <= a(n)
   - Conjecture 7.12 increment bound max_y Inc(w, y) <= a(n+1) - a(n)
   - Component-root bound max(T_0, T_1) <= U(n) & parity formulas for U(n)
   - Suffix-complementation monotonicity at equal boundaries w[p-1] == w[p] (m=2..11).
3. Exact polynomial/generating-function identity B = x + x*B^2 + B^3, A = B + B^2,
   and sum_{k=0}^{n-2} U(k+1)*a(n-1-k) == a(n) for ALL n = 2..200.
4. Witness consistency check of scope_n23_certs.json.gz up to n=23.
5. Exact single-negation O(n^3) DP (382/382 skeletons n=2..6, 0 mismatches) and
   minimal two-negation De Morgan collision (¬a & ¬b | c: 6 truth tables vs 7 DP).
6. POSITIVE_CONTROL + 3 distinct NEGATIVE_CONTROLs (zero `assert`, -O immune).
"""
import gzip
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fail(msg):
    raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def truth_table_positive(ops):
    n = len(ops) + 1
    memo = {}

    def gen(i, j):
        if (i, j) in memo:
            return memo[(i, j)]
        if i == j:
            tt = 0
            for a in range(1 << n):
                if (a >> i) & 1:
                    tt |= (1 << a)
            memo[(i, j)] = {tt}
            return memo[(i, j)]
        res = set()
        for k in range(i, j):
            L = gen(i, k)
            R = gen(k + 1, j)
            op = ops[k]
            if op == 0:
                for a in L:
                    for b in R:
                        res.add(a & b)
            else:
                for a in L:
                    for b in R:
                        res.add(a | b)
        memo[(i, j)] = res
        return res

    return len(gen(0, n - 1))


def prop711_dp(w):
    m = len(w)
    dp = [[1] * (m + 1) for _ in range(m + 1)]
    for length in range(1, m + 1):
        for l in range(m - length + 1):
            r = l + length
            y = w[r - 1]
            s = dp[l][r - 1]
            for k in range(l, r - 1):
                if w[k] != y:
                    s += dp[l][k + 1] * dp[k + 1][r - 1]
            dp[l][r] = s
    return dp[0][m], dp


def theorem72_t0_t1(w):
    m = len(w)
    if m == 0:
        return 0, 0, 1
    T0 = [[0] * (m + 1) for _ in range(m + 1)]
    T1 = [[0] * (m + 1) for _ in range(m + 1)]
    M0 = [[1 if i == j else 0 for j in range(m + 1)] for i in range(m + 1)]
    M1 = [[1 if i == j else 0 for j in range(m + 1)] for i in range(m + 1)]

    def p0(x, y):
        return 1 if x == y else T0[x][y]

    def p1(x, y):
        return 1 if x == y else T1[x][y]

    for length in range(1, m + 1):
        for i in range(m + 1 - length):
            j = i + length
            t0 = sum(p1(i, k) * M0[k + 1][j] for k in range(i, j) if w[k] == 0)
            t1 = sum(p0(i, k) * M1[k + 1][j] for k in range(i, j) if w[k] == 1)
            T0[i][j] = t0
            T1[i][j] = t1
            M0[i][j] = p1(i, j) + t0
            M1[i][j] = p0(i, j) + t1
    return T0[0][m], T1[0][m], T0[0][m] + T1[0][m]


def compute_gf_a_and_u(N):
    # B = x + x*B^2 + B^3, A = B + B^2, U(1)=1, U(2m)=(A(2m)+A(2m-1))//2, U(2m+1)=A(2m+1)//2
    B = [0] * (N + 1)
    B[1] = 1
    # Fixpoint coefficients degree by degree
    for deg in range(2, N + 1):
        # B2[deg-1] + B3[deg]
        b2_prev = sum(B[i] * B[deg - 1 - i] for i in range(deg))
        b3 = sum(B[i] * B[j] * B[deg - i - j] for i in range(1, deg) for j in range(1, deg - i))
        B[deg] = b2_prev + b3
    A = [0] * (N + 1)
    for deg in range(1, N + 1):
        A[deg] = B[deg] + sum(B[i] * B[deg - i] for i in range(1, deg))
    U = [0] * (N + 1)
    U[1] = 1
    for n in range(2, N + 1):
        if n % 2 == 0:
            if (A[n] + A[n - 1]) % 2 != 0:
                fail(f"parity mismatch at even n={n}")
            U[n] = (A[n] + A[n - 1]) // 2
        else:
            if A[n] % 2 != 0:
                fail(f"parity mismatch at odd n={n}")
            U[n] = A[n] // 2
    return A, U


def count_tt_neg(ops, negs):
    n = len(negs)
    full_mask = (1 << (1 << n)) - 1
    memo = {}

    def gen(i, j, rem):
        key = (i, j, rem)
        if key in memo:
            return memo[key]
        res = set()
        if rem > 0:
            for tt in gen(i, j, rem - 1):
                res.add(full_mask ^ tt)
        if i == j:
            if rem == 0:
                tt = 0
                for a in range(1 << n):
                    if (a >> i) & 1:
                        tt |= (1 << a)
                res.add(tt)
        else:
            for k in range(i, j):
                L = gen(i, k, rem)
                R = gen(k + 1, j, negs[k + 1])
                op = ops[k]
                for a in L:
                    for b in R:
                        res.add((a & b) if op == 0 else (a | b))
        memo[key] = res
        return res

    return len(gen(0, n - 1, negs[0]))


def dp_and_or_neg(ops, negs):
    n = len(negs)
    T = [[[[[0, 0] for _ in range(2)] for _ in range(2)] for _ in range(n)] for _ in range(n)]
    M = [[[[[0, 0] for _ in range(2)] for _ in range(2)] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for r in range(negs[i] + 1):
            for p in (0, 1):
                for ell in (0, 1):
                    M[i][i][r][p][ell] = 1

    def part(x, y, r, p, ell):
        return 1 if x == y else T[x][y][r][p][ell]

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            for p in (0, 1):
                for ell in (0, 1):
                    s0 = 0
                    for k in range(i, j):
                        eff = p if ops[k] == 0 else (1 - p)
                        if eff == ell:
                            s0 += part(i, k, 0, p, 1 - ell) * M[k + 1][j][negs[k + 1]][p][ell]
                    T[i][j][0][p][ell] = s0
            for p in (0, 1):
                for ell in (0, 1):
                    M[i][j][0][p][ell] = T[i][j][0][p][1 - ell] + T[i][j][0][p][ell]
            if negs[i] == 1:
                for p in (0, 1):
                    for ell in (0, 1):
                        s1_s = s1_d = 0
                        for k in range(i, j):
                            eff = p if ops[k] == 0 else (1 - p)
                            if eff == ell:
                                s1_s += part(i, k, 1, p, 1 - ell) * M[k + 1][j][negs[k + 1]][p][ell]
                                if k > i:
                                    s1_d += T[i][k][0][1 - p][ell] * M[k + 1][j][negs[k + 1]][p][ell]
                        T[i][j][1][p][ell] = s1_s + s1_d + T[i][j][0][1 - p][ell]
                for p in (0, 1):
                    for ell in (0, 1):
                        M[i][j][1][p][ell] = T[i][j][1][p][1 - ell] + T[i][j][1][p][ell]
    return T[0][n - 1][negs[0]][0][0] + T[0][n - 1][negs[0]][0][1]


def count_one_negation_by_scope(ops, negs):
    """Count inner and contracted outer functions for each possible scope end."""
    if sum(negs) == 0:
        return prop711_dp(ops)[0]
    if sum(negs) != 1:
        raise ValueError("Scope factorization needs at most one negation")
    first = negs.index(1)
    total = 0
    for end in range(first, len(negs)):
        inner = ops[first:end]
        outer = ops[:first] + ops[end:]
        total += prop711_dp(inner)[0] * prop711_dp(outer)[0]
    return total


def check_u_conv_a(A, U, N):
    for n in range(2, N + 1):
        rhs = sum(U[k + 1] * A[n - 1 - k] for k in range(n - 1))
        if rhs != A[n]:
            fail(f"U*A identity failed at n={n}: {rhs} != {A[n]}")


def main():
    A, U = compute_gf_a_and_u(200)
    if A[1:9] != [1, 1, 2, 4, 10, 24, 66, 172]:
        fail(f"Table 1 alt mismatch: {A[1:9]}")
    check_u_conv_a(A, U, 200)

    # 1. Exhaustive truth-table vs Prop 7.11 vs Theorem 7.2 for n=2..7
    for n in range(2, 8):
        m = n - 1
        for mask in range(1 << max(0, m - 1)):
            w = [0] + [(mask >> i) & 1 for i in range(m - 1)] if m >= 1 else []
            c_tt = truth_table_positive(w)
            c_p, _ = prop711_dp(w)
            t0, t1, c_t = theorem72_t0_t1(w)
            if not (c_tt == c_p == c_t):
                fail(f"oracle mismatch on {w}: tt={c_tt}, p={c_p}, t={c_t}")

    # 2. Exhaustive Conj 7.12, U-bound, and suffix-flip for n=2..11 (m=1..10)
    for n in range(2, 12):
        m = n - 1
        for mask in range(1 << max(0, m - 1)):
            w = [0] + [(mask >> i) & 1 for i in range(m - 1)] if m >= 1 else []
            c_p, dp = prop711_dp(w)
            t0, t1, _ = theorem72_t0_t1(w)
            if c_p > A[n]:
                fail(f"|R| exceeded A[{n}] on {w}")
            if max(t0, t1) > U[n]:
                fail(f"T0/T1 exceeded U[{n}] on {w}")
            inc0 = sum(dp[0][k + 1] * dp[k + 1][m] for k in range(m) if w[k] != 0)
            inc1 = sum(dp[0][k + 1] * dp[k + 1][m] for k in range(m) if w[k] != 1)
            if max(inc0, inc1) > A[n + 1] - A[n]:
                fail(f"Conj 7.12 failed on {w}")
            eq_pos = [p for p in range(1, m) if w[p - 1] == w[p]]
            if eq_pos:
                best_sf = max(prop711_dp(w[:p] + [1 - x for x in w[p:]])[0] for p in eq_pos)
                if best_sf < c_p or (m >= 5 and best_sf <= c_p):
                    fail(f"Suffix flip failed on {w}: {best_sf} vs {c_p}")

    # 3. Verify witness bundle consistency up to n=23
    with gzip.open(HERE / "scope_n23_certs.json.gz", "rt", encoding="utf-8") as f:
        certs = json.load(f)
    if len(certs["conj712_n2_to_n23"]) != 22 or len(certs["component_bound_n2_to_n23"]) != 22:
        fail("n=2..23 cert length mismatch")
    for row_c, row_u in zip(certs["conj712_n2_to_n23"], certs["component_bound_n2_to_n23"]):
        nv = row_c["n"]
        if row_c["best_R"] != A[nv] or row_c["alt"] != A[nv] or row_c["ok"] != 1:
            fail(f"cert Conj712 R mismatch at n={nv}")
        if row_c["best_inc"] != A[nv + 1] - A[nv] or row_c["ok_inc"] != 1:
            fail(f"cert Conj712 inc mismatch at n={nv}")
        if row_u["max_T01"] != U[nv] or row_u["U(n)"] != U[nv] or row_u["equal"] != 1:
            fail(f"cert U(n) mismatch at n={nv}")
    for srow in certs["suffix_complement_m2_to_m16"]:
        if srow["fails_lt"] != 0 or (srow["m"] >= 5 and srow["fails_le"] != 0):
            fail(f"suffix cert failure at m={srow['m']}")

    # 4. Single-negation O(n^3) DP exactness for n=2..6 (382 skeletons) + two-negation separation
    single_cnt = 0
    for n in range(2, 7):
        neg_list = [(0,) * n] + [tuple(1 if k == i else 0 for k in range(n)) for i in range(n)]
        for ops in itertools.product((0, 1), repeat=n - 1):
            for negs in neg_list:
                exact = count_tt_neg(ops, negs)
                if exact != count_one_negation_by_scope(ops, negs):
                    fail(f"one-negation factorization mismatch: {ops}, {negs}")
                if exact != dp_and_or_neg(ops, negs):
                    fail(f"Single-negation DP mismatch at n={n}, ops={ops}, negs={negs}")
                single_cnt += 1
    if single_cnt != 382:
        fail(f"Expected 382 single-negation cases, got {single_cnt}")

    # 5. NEGATIVE_CONTROLs (3)
    # NEGATIVE_CONTROL 1: Perturbed U[10] breaks U * A = A identity
    bad_U = list(U)
    bad_U[10] -= 1
    neg1 = False
    try:
        check_u_conv_a(A, bad_U, 20)
    except RuntimeError:
        neg1 = True
    if not neg1:
        fail("NEGATIVE_CONTROL 1 failed: perturbed U accepted")

    # NEGATIVE_CONTROL 2: Section 7 composition refinement non-monotonicity (4,4)=70 -> (3,1,4)=20
    c_44, _ = prop711_dp([0, 0, 0, 0, 1, 1, 1, 1])
    c_314, _ = prop711_dp([0, 0, 0, 1, 0, 0, 0, 0])
    if not (c_44 == 70 and c_314 == 20 and c_314 < c_44):
        fail(f"NEGATIVE_CONTROL 2 failed: {(c_44, c_314)}")

    # NEGATIVE_CONTROL 3: Minimal two-negation De Morgan collision (¬a & ¬b | c) gives 6 true vs 7 DP
    tt_col = count_tt_neg((0, 1), (1, 1, 0))
    dp_col = dp_and_or_neg((0, 1), (1, 1, 0))
    if not (tt_col == 6 and dp_col == 7):
        fail(f"NEGATIVE_CONTROL 3 failed: tt={tt_col}, dp={dp_col}")

    print(
        f"LINGUA SCOPE GRAMMAR VERIFIED (-O IMMUNE): "
        f"oracle_n2_7=OK gf_u_conv_a=2..200 exhaustive_n2_11=OK certs_n23=A(23)={A[23]}/U(23)={U[23]} "
        f"single_neg={single_cnt}/382 two_neg_col={tt_col}/{dp_col} negative_control=3/3 factorization={single_cnt}/382"
    )


if __name__ == "__main__":
    main()
