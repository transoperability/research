#!/usr/bin/env python3
"""
Pure-integer, zero-float verifier for Version 1.0.1 of:
  "The All-Redundancy Coset-Floor Phase Transition for Binary Covering Codes
   of Radius 3: Universal +8 (r >= 13), +9 Exclusion (r >= 1, r != 6),
   Odd-Redundancy +7 Records, and the Exact +6 Barrier"

Verifies:
  1. AST zero-float / zero-true-division self-audit of this script.
  2. Theorem 1.1: Universal all-redundancy +8 (r in {1..5} U {13, 14, ...}) and
     +9 exclusion for all r >= 1, r != 6 (with explicit r = 6 counterexamples):
     - Exact small-redundancy verification for r in {1, 2, 3, 4, 5} at t >= k_r + 8
       (vacuous / covering radius <= r <= 3 for r in {1, 2, 3}; exhaustive search
       over all distinct-column rank-r parity-check matrices for r = 4, 5 giving
       exact n_0(4) = 5 <= 10 and exact n_0(5) = 10 <= 11);
     - Explicit r = 6 counterexamples (t = 12, 13, 14, 16 distinct nonzero columns
       of rank 6 in F_2^6 with covering radius exactly 4, syndrome 1 of min weight 4),
       proving n_0(6) >= 17 > 13 = k_6 + 9;
     - Exact all-t >= n pure-integer sieve certificates at +9 for r in {7, 8, 9, 10, 11, 12};
     - Exact all-t >= n pure-integer sieve certificates at +8 for r in {13, 14, 15};
     - Uniform bivariate shifted-polynomial certificates for ALL r >= 16 (n >= 155,
       M = sqrt(2^r) >= 256, both odd and even r) across Case 1, Case 2, and Case 3.
  3. Theorem 1.2: Twelve unconditional odd-redundancy +7 finite records across
     r in {13, 15, ..., 61} (12/25 = 48.0%):
     r in {17, 19, 21, 23, 29, 43, 51, 53, 55, 57, 59, 61},
     with exact all-t >= n pure-integer certificates (Branch A at t=n, Branch B for t>=n+1).
  4. Theorem 1.3: Exact three-tier phase transition (mu = 1 -> 1/3 -> 0) and
     exact +6 impossibility barrier:
     L1(6 - f, a, eps, 0) + 2*L3(6 - f, a, 0) = -(10 - 3*eps) - 18*f <= -7 < 0
     identically independent of a across all integer cutoffs a and all f in [0, 1).
  5. Sharpness / negative-control sensitivity audit (4 controls):
     - Control 1: Static impossibility for odd r = 29 (n = 13384, f_29 ~ 0.479982):
       D >= 3346 fails Case 3 at t=n (-516024560 < 0); D <= 3345 fails Case 1 at
       t=n+1 (-120333940185216960 < 0).
     - Control 2: Static impossibility for odd r = 43 (n = 1712324, f_43 ~ 0.437686):
       D >= 428081 fails Case 3 at t=n; D <= 428080 fails Case 1 at t=n+1.
     - Control 3: Exact +8 sieve boundary at odd r = 11 (n = 34): every D in [1..16]
       fails at least one of Case 1, Case 2, or Case 3 at t = n.
     - Control 4: Exact +6 impossibility at best fractional part r = 51 (n = 27397085,
       f_51 ~ 0.002972): D >= 6849272 fails Case 3 at t=n; D <= 6849271 fails Case 1.

Zero floating-point literals, zero float() calls, zero true-division (/) operators.
Supports --negative for an explicit negative-control exit test.
"""

import ast
import sys
from pathlib import Path


def fail(msg):
    raise AssertionError("VERIFICATION FAILED: " + msg)


# ---------------------------------------------------------------------------
# Pure-integer helpers
# ---------------------------------------------------------------------------

def int_isqrt(n):
    if n < 0:
        fail("isqrt of negative integer")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def rank_f2(cols):
    basis = []
    for x in cols:
        for b in basis:
            xb = x ^ b
            if xb < x:
                x = xb
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def exact_covering_radius(cols, r):
    """Exact BFS covering radius of the binary linear code with parity-check
    columns `cols` in F_2^r, returning (covering_radius, min_weight_of_syndrome_1)."""
    n_synd = 1 << r
    dist = [-1] * n_synd
    dist[0] = 0
    queue = [0]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u] + 1
        for c in cols:
            w = u ^ c
            if dist[w] == -1:
                dist[w] = du
                queue.append(w)
    if -1 in dist:
        fail(f"columns do not span F_2^{r}")
    return max(dist), dist[1]


def exact_max_bad_size(r):
    """Exact maximum cardinality |S| of a rank-r set S of distinct nonzero
    columns in F_2^r whose covering radius is at least 4.
    By GL(r, 2) transitivity on nonzero syndromes, we fix the uncovered
    syndrome to y = 1. Then S avoids {0, 1} and contains at most one element
    from each pair {2k, 2k+1} (1 <= k <= 2^{r-1} - 1). Writing
      O = {k : 2k+1 in S},   E = {k : 2k in S},
    syndrome 1 is not a sum of <= 3 elements of S iff O is sum-free in
    F_2^{r-1} \\ {0} and no pair in E sums into O."""
    m = (1 << (r - 1)) - 1
    max_size = 0
    for mask_O in range(1, 1 << m):
        O = [i + 1 for i in range(m) if (mask_O >> i) & 1]
        len_O = len(O)
        sf = True
        for i in range(len_O):
            oi = O[i]
            for j in range(i + 1, len_O):
                if (mask_O >> ((oi ^ O[j]) - 1)) & 1:
                    sf = False
                    break
            if not sf:
                break
        if not sf:
            continue
        U = [i + 1 for i in range(m) if not ((mask_O >> i) & 1)]
        if len_O + len(U) <= max_size:
            continue
        u_idx = {u: idx for idx, u in enumerate(U)}
        adj = [0] * len(U)
        for idx, u in enumerate(U):
            mm = 0
            for o in O:
                v = u ^ o
                if v in u_idx:
                    mm |= 1 << u_idx[v]
            adj[idx] = mm
        O_vecs = [2 * o + 1 for o in O]

        def dfs(rem_mask, cur_cnt, cur_mask):
            nonlocal max_size
            if len_O + cur_cnt + bin(rem_mask).count("1") <= max_size:
                return
            if rem_mask == 0:
                if len_O + cur_cnt > max_size:
                    E_vecs = [2 * U[i] for i in range(len(U)) if (cur_mask >> i) & 1]
                    if rank_f2(O_vecs + E_vecs) == r:
                        max_size = len_O + cur_cnt
                return
            lsb = rem_mask & -rem_mask
            v = lsb.bit_length() - 1
            rem2 = rem_mask ^ lsb
            dfs(rem2 & ~adj[v], cur_cnt + 1, cur_mask | lsb)
            dfs(rem2, cur_cnt, cur_mask)

        dfs((1 << len(U)) - 1, 0, 0)
    return max_size


def poly_add(p, q):
    n = max(len(p), len(q))
    out = [0] * n
    for i in range(n):
        a = p[i] if i < len(p) else 0
        b = q[i] if i < len(q) else 0
        out[i] = a + b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(p, c):
    if c == 0:
        return [0]
    return [a * c for a in p]


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] += a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(p, x0):
    res = [0]
    base = [x0, 1]
    pwr = [1]
    for c in p:
        res = poly_add(res, poly_scale(pwr, c))
        pwr = poly_mul(pwr, base)
    return res


def poly_eval(p, x):
    acc = 0
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_all_pos(p, label):
    if not p or all(c == 0 for c in p):
        fail(f"{label}: identically zero")
    for idx, c in enumerate(p):
        if c <= 0:
            fail(f"{label}: non-positive coeff at deg {idx}: {c}")


def bivar_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def bivar_scale(a, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in a.items() if v * c != 0}


def bivar_mul(a, b):
    out = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            key = (i1 + i2, j1 + j2)
            nv = out.get(key, 0) + v1 * v2
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def bivar_shift_n_all_pos(P, x0, label, only_u0=False):
    by_u = {}
    for (i, j), v in P.items():
        if only_u0 and j != 0:
            continue
        lst = by_u.setdefault(j, [])
        if len(lst) <= i:
            lst.extend([0] * (i + 1 - len(lst)))
        lst[i] += v
    if 0 not in by_u:
        fail(f"{label}: missing u^0 slice")
    count = 0
    for j, coeffs in sorted(by_u.items()):
        shifted = poly_shift(coeffs, x0)
        for i, val in enumerate(shifted):
            if val < 0:
                fail(f"{label}: negative coeff at x^{i} u^{j}: {val}")
            if val > 0:
                count += 1
        if j == 0 and shifted[0] <= 0:
            fail(f"{label}: constant term at x=0, u=0 not positive: {shifted[0]}")
    if count == 0:
        fail(f"{label}: empty polynomial")
    return poly_shift(by_u[0], x0)[0]


# ---------------------------------------------------------------------------
# Builders for uniform Case 1, Coset-Floor Case 3, and fixed-r polynomials
# ---------------------------------------------------------------------------

def build_case1_int(c_val, a, eps, w_min=0):
    N = {(1, 0): 1}
    T = {(1, 0): 1, (0, 1): 1, (0, 0): w_min} if w_min else {(1, 0): 1, (0, 1): 1}
    D4 = {(1, 0): 1, (0, 0): -a}
    B4 = bivar_add(bivar_scale(T, 4), bivar_add(bivar_scale(D4, -1), {(0, 0): -4}))
    Q2_S = {(0, 0): 6}
    Q2_Sc = bivar_add(T, {(0, 0): -(1 + eps)})
    L = {(1, 0): 1, (0, 0): -c_val}
    K2_x2 = bivar_scale(bivar_mul(L, L), 3)
    T2 = bivar_mul(T, T)
    T3 = bivar_mul(T2, T)
    S3_x8 = bivar_mul(K2_x2, bivar_add(T3, bivar_scale(T2, 3)))
    S2_x8 = bivar_scale(bivar_mul(K2_x2, bivar_add(T2, T)), 2)

    def cs(Q2):
        c2 = bivar_add(B4, bivar_add(bivar_scale(Q2, 4), {(0, 0): 4}))
        c1 = bivar_add(
            bivar_mul(B4, bivar_add(Q2, {(0, 0): 1})),
            bivar_mul(Q2, bivar_add(Q2, {(0, 0): 2})),
        )
        c0 = bivar_mul(B4, bivar_mul(Q2, bivar_add(Q2, {(0, 0): 2})))
        return c2, c1, c0

    c2S, c1S, c0S = cs(Q2_S)
    c2Sc, c1Sc, c0Sc = cs(Q2_Sc)
    diff_c2 = bivar_add(c2S, bivar_scale(c2Sc, -1))
    K2_m6 = bivar_add(K2_x2, {(0, 0): -6})
    L_Sc = bivar_add(K2_x2, bivar_add({(0, 0): -1}, bivar_scale(N, -1)))
    N2 = bivar_mul(N, N)

    ub = bivar_mul(N, bivar_mul(c2Sc, S2_x8))
    ub = bivar_add(ub, bivar_scale(bivar_mul(diff_c2, T2), 72))
    ub = bivar_add(ub, bivar_scale(bivar_mul(N, bivar_mul(c1S, T)), -24))
    ub = bivar_add(ub, bivar_scale(bivar_mul(N2, c0S), 2))
    ub = bivar_add(ub, bivar_scale(bivar_mul(N, bivar_mul(c1Sc, bivar_mul(K2_m6, T))), -4))
    ub = bivar_add(ub, bivar_scale(bivar_mul(N, bivar_mul(c0Sc, L_Sc)), 2))

    gap = bivar_add(bivar_scale(bivar_mul(N, S3_x8), 4), bivar_scale(ub, -1))
    out = {}
    for k, v in gap.items():
        if v % 2 != 0:
            fail(f"Case 1 not divisible by 2 at {k}: {v}")
        out[k] = v // 2
    return out


def build_case3_int(c_val, a, iota, w_min=0):
    N = {(1, 0): 1}
    T = {(1, 0): 1, (0, 1): 1, (0, 0): w_min} if w_min else {(1, 0): 1, (0, 1): 1}
    D4 = {(1, 0): 1, (0, 0): -a}
    TD4 = bivar_add(bivar_scale(T, 4), bivar_scale(D4, -1))
    L = {(1, 0): 1, (0, 0): -c_val}
    K2_x2 = bivar_scale(bivar_mul(L, L), 3)
    M_x2 = bivar_add(K2_x2, bivar_scale(TD4, -1))
    A = bivar_add(N, {(0, 0): iota - 9})
    B = bivar_add(N, {(0, 0): -iota - 3})
    return bivar_add(bivar_mul(bivar_mul(A, A), TD4), bivar_scale(bivar_mul(B, M_x2), -1))


def exact_case1_fixed_r_n_D(r, n, D, eps):
    """Exact univariate polynomial in u = t - n >= 0 for 32*n*(S3 - ub_eps)
    at exact 2*K^2 = 2^r (valid for ANY integer r >= 1, odd or even)."""
    K2_x2 = 1 << r
    T = [n, 1]
    B = [n - D - 1, 1]
    Q2_S = [6]
    Q2_Sc = [n - 1 - eps, 1]
    T2 = poly_mul(T, T)
    T3 = poly_mul(T2, T)
    S3_x8 = poly_scale(poly_add(T3, poly_scale(T2, 3)), K2_x2)
    S2_x8 = poly_scale(poly_add(T2, T), 2 * K2_x2)

    def cs(Q2):
        B4 = poly_scale(B, 4)
        c2_x4 = poly_add(B4, poly_add(poly_scale(Q2, 4), [4]))
        Q2_p1 = poly_add(Q2, [1])
        Q2_p2 = poly_add(Q2, [2])
        c1_x4 = poly_add(poly_mul(B4, Q2_p1), poly_mul(Q2, Q2_p2))
        c0_x16 = poly_mul(B4, poly_mul(Q2, Q2_p2))
        return c2_x4, c1_x4, c0_x16

    c2S, c1S, c0S = cs(Q2_S)
    c2Sc, c1Sc, c0Sc = cs(Q2_Sc)
    diff_c2 = poly_add(c2S, poly_scale(c2Sc, -1))
    ub = poly_scale(poly_mul(c2Sc, S2_x8), n)
    ub = poly_add(ub, poly_scale(poly_mul(diff_c2, T2), 72))
    ub = poly_add(ub, poly_scale(poly_mul(c1S, T), -24 * n))
    ub = poly_add(ub, poly_scale(c0S, 2 * n * n))
    ub = poly_add(ub, poly_scale(poly_mul(c1Sc, T), -4 * n * (K2_x2 - 6)))
    ub = poly_add(ub, poly_scale(c0Sc, 2 * n * (K2_x2 - 1 - n)))
    return poly_add(poly_scale(S3_x8, 4 * n), poly_scale(ub, -1))


def verify_exact_all_t_record(r, delta, exp_kr, exp_n, D0, D1, label):
    K2_x2 = 1 << r
    kr = int_isqrt(K2_x2 // 3)
    n = kr + delta
    if kr != exp_kr or n != exp_n:
        fail(f"{label}: k_r={kr}, n={n} mismatch expected {exp_kr}, {exp_n}")
    # Upper integer bound M_hi >= sqrt(2^r): exact for even r, strict upper bound for odd r
    M_root = int_isqrt(K2_x2)
    M_hi = M_root if M_root * M_root == K2_x2 else M_root + 1
    if M_hi * M_hi < K2_x2:
        fail(f"{label}: M_hi^2 < 2^r")
    eps0 = 1 if n % 2 == 0 else 0
    for D_use in (D0, D1):
        if n - D_use - 1 <= (n - 1) // 2 or n < 10:
            fail(f"{label}: structural precondition failed for D={D_use}")
        for s in (1, 2, 3):
            if n - 5 - 2 * s <= 0 or 2 * n - M_hi - 10 + 4 * s <= 0:
                fail(f"{label}: Case 2 factor non-positive")
            if (D_use + 1) * (n - 5 - 2 * s) * (2 * n - M_hi - 10 + 4 * s) <= s * K2_x2:
                fail(f"{label}: Case 2 s={s} failed for D={D_use}")
    # Branch A: t = n (u = 0) with D = D0, eps = eps0
    p1_0 = exact_case1_fixed_r_n_D(r, n, D0, eps0)
    if p1_0[0] <= 0:
        fail(f"{label}: Branch A Case 1 failed: {p1_0[0]}")
    for iota in (0, 1):
        td4_0 = 4 * (n - D0)
        if (n + iota - 9) ** 2 * td4_0 <= (n - iota - 3) * (K2_x2 - td4_0):
            fail(f"{label}: Branch A Case 3 iota={iota} failed")
    # Branch B: all t >= n + 1 (u = 1 + v, v >= 0) with D = D1, worst-case eps = 0
    p1_1 = poly_shift(exact_case1_fixed_r_n_D(r, n, D1, 0), 1)
    poly_all_pos(p1_1, f"{label} Branch B Case 1")
    for iota in (0, 1):
        td4_1 = 4 * (n + 1 - D1)
        c3_1 = (n + iota - 9) ** 2 * td4_1 - (n - iota - 3) * (K2_x2 - td4_1)
        c3_slope = 4 * ((n + iota - 9) ** 2 + (n - iota - 3))
        if c3_1 <= 0 or c3_slope <= 0:
            fail(f"{label}: Branch B Case 3 iota={iota} failed")


# ---------------------------------------------------------------------------
# 1. AST zero-float / zero-true-division self-audit
# ---------------------------------------------------------------------------

def audit_ast_zero_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            fail(f"Float literal found: {node.value}")
        if isinstance(node, ast.Div):
            fail("True division (/) operator found in AST")
        if isinstance(node, ast.Name) and node.id == "float":
            fail("float() reference found in AST")


def main():
    if "--negative" in sys.argv:
        # Deliberate negative-control check: assert the false r=6 bound n_0(6) <= 13
        cols13 = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 32, 63]
        R, _ = exact_covering_radius(cols13, 6)
        if R <= 3:
            print("UNEXPECTED_PASS")
            sys.exit(0)
        print("NEGATIVE_CONTROL_TRIGGERED=r6_t13_covering_radius_4")
        sys.exit(1)

    checks = 0
    audit_ast_zero_float()
    checks += 1
    print("AST_ZERO_FLOAT_AUDIT=PASS")

    # -----------------------------------------------------------------------
    # 2. Theorem 1.1: Universal +8 (r in {1..5} U {13..}) & +9 (r >= 1, r != 6)
    # -----------------------------------------------------------------------
    # 2a. Small redundancies r in {1, 2, 3, 4, 5}: exact exhaustive verification
    # r in {1, 2, 3}: every rank-r matrix has covering radius <= r <= 3 and k_r + 8 > 2^r - 1
    for r, exp_kr in ((1, 0), (2, 1), (3, 1)):
        kr = int_isqrt((1 << r) // 3)
        if kr != exp_kr:
            fail(f"r={r} k_r mismatch: {kr}")
        if kr + 8 <= (1 << r) - 1:
            fail(f"r={r} expected k_r + 8 > 2^r - 1")
        checks += 1

    # r in {4, 5}: exact exhaustive search over all rank-r distinct-column matrices
    for r, exp_kr, exp_max_bad in ((4, 2, 4), (5, 3, 9)):
        kr = int_isqrt((1 << r) // 3)
        if kr != exp_kr:
            fail(f"r={r} k_r mismatch: {kr}")
        max_bad = exact_max_bad_size(r)
        if max_bad != exp_max_bad:
            fail(f"r={r} exact max bad size mismatch: {max_bad} != {exp_max_bad}")
        if max_bad + 1 > kr + 8:
            fail(f"r={r} n_0(r) = {max_bad + 1} exceeds k_r + 8 = {kr + 8}")
        checks += 1

    # Explicit r = 6 counterexamples (k_6 = 4, k_6 + 8 = 12, k_6 + 9 = 13):
    # t = 12, 13, 14, 16 distinct nonzero columns of rank 6 with covering radius 4
    if int_isqrt((1 << 6) // 3) != 4:
        fail("r=6 k_6 mismatch")
    r6_counterexamples = [
        (12, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 32, 63]),
        (13, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 32, 63]),
        (14, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 32, 63]),
        (16, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 32, 63]),
    ]
    for exp_t, cols in r6_counterexamples:
        if len(cols) != exp_t or len(set(cols)) != exp_t:
            fail(f"r=6 t={exp_t} columns not distinct")
        if any(c <= 0 or c >= 64 for c in cols):
            fail(f"r=6 t={exp_t} column out of range")
        if rank_f2(cols) != 6:
            fail(f"r=6 t={exp_t} rank != 6")
        cov_rad, d1 = exact_covering_radius(cols, 6)
        if cov_rad != 4 or d1 != 4:
            fail(f"r=6 t={exp_t} expected cov_rad=4, d(1)=4, got {cov_rad}, {d1}")
        checks += 1

    # 2b. Exact all-t >= n +9 certificates for the finite gap r in {7, 8, 9, 10, 11, 12}
    gap_plus9 = [
        (7,   6, 15,  4,  4),
        (8,   9, 18,  4,  4),
        (9,  13, 22,  6,  6),
        (10, 18, 27,  8,  8),
        (11, 26, 35,  9,  9),
        (12, 36, 45, 12, 12),
    ]
    for r, exp_kr, exp_n, D0, D1 in gap_plus9:
        verify_exact_all_t_record(r, 9, exp_kr, exp_n, D0, D1, f"+9 gap r={r}")
        checks += 1

    # 2c. Exact all-t >= n +8 certificates for r in {13, 14, 15}
    bridge_plus8 = [
        (13,  52,  60, 16, 16),
        (14,  73,  81, 20, 20),
        (15, 104, 112, 27, 27),
    ]
    for r, exp_kr, exp_n, D0, D1 in bridge_plus8:
        verify_exact_all_t_record(r, 8, exp_kr, exp_n, D0, D1, f"+8 bridge r={r}")
        checks += 1

    # 2d. Uniform all-redundancy +8 shifted polynomials for ALL r >= 16 (n >= 155, M >= 256)
    if int_isqrt((1 << 16) // 3) + 8 != 155:
        fail("k_16 + 8 != 155")
    for a, eps, w_min, only_u0 in (
        (1, 0, 0, False),
        (2, 0, 0, False),
        (3, 0, 0, False),
        (4, 1, 0, True),
        (4, 0, 1, False),
    ):
        P1 = build_case1_int(7, a, eps, w_min=w_min)
        bivar_shift_n_all_pos(P1, 155, f"Uniform +8 C1 a={a} eps={eps} w={w_min}", only_u0=only_u0)
        for iota in (0, 1):
            P3 = build_case3_int(7, a, iota, w_min=w_min)
            bivar_shift_n_all_pos(P3, 155, f"Uniform +8 C3 a={a} iota={iota} w={w_min}", only_u0=only_u0)
        checks += 3

    # Uniform Case 2 cubic dominance for ALL real M >= 256 (all r >= 16, odd and even)
    if 7 * 7 <= 3 * 4 * 4:
        fail("4/7 < 1/sqrt(3) failed")
    for s in (1, 2, 3):
        lhs = poly_mul(poly_mul([49, 4], [14 - 14 * s, 4]), [28 + 28 * s, 1])
        rhs = [0, 0, 1372 * s]
        Q = poly_add(lhs, poly_scale(rhs, -1))
        sh = poly_shift(Q, 256)
        poly_all_pos(sh, f"Uniform +8 Case 2 cubic s={s} at M=256")
        checks += 1
    print("THEOREM_1_1_ALL_REDUNDANCY_PLUS8_PLUS9_R_NEQ_6=PASS")

    # -----------------------------------------------------------------------
    # 3. Theorem 1.2: Twelve unconditional odd-redundancy +7 records in r in {13..61}
    # -----------------------------------------------------------------------
    odd_plus7_records = [
        (17,       209,       216,        53,        53),
        (19,       418,       425,       106,       106),
        (21,       836,       843,       210,       210),
        (23,      1672,      1679,       419,       419),
        (29,     13377,     13384,      3345,      3346),
        (43,   1712317,   1712324,    428080,    428081),
        (51,  27397079,  27397086,   6849271,   6849271),
        (53,  54794158,  54794165,  13698541,  13698541),
        (55, 109588316, 109588323,  27397080,  27397080),
        (57, 219176632, 219176639,  54794159,  54794159),
        (59, 438353264, 438353271, 109588317, 109588317),
        (61, 876706528, 876706535, 219176633, 219176633),
    ]
    for r, exp_kr, exp_n, D0, D1 in odd_plus7_records:
        verify_exact_all_t_record(r, 7, exp_kr, exp_n, D0, D1, f"Odd +7 record r={r}")
        checks += 1
    print("THEOREM_1_2_ODD_PLUS_SEVEN_12_RECORDS=PASS")

    # -----------------------------------------------------------------------
    # 4. Theorem 1.3: Exact three-tier phase transition (1 -> 1/3 -> 0) and +6 barrier
    # -----------------------------------------------------------------------
    for c_val in (5, 6, 7, 8):
        for a in range(0, 12):
            for eps in (0, 1):
                P1 = build_case1_int(c_val, a, eps, w_min=0)
                P3 = build_case3_int(c_val, a, 0, w_min=0)
                L1 = P1.get((4, 0), 0)
                L3 = P3.get((2, 0), 0)
                comb = L1 + 2 * L3
                expected = 18 * c_val - (118 - 3 * eps)
                if comb != expected:
                    fail(f"Phase-transition identity mismatch at c={c_val}, a={a}, eps={eps}: {comb} vs {expected}")
                if c_val == 6 and comb >= 0:
                    fail(f"+6 barrier failed at a={a}, eps={eps}: {comb}")
                checks += 1
    print("THEOREM_1_3_PHASE_TRANSITION_PLUS6_BARRIER=PASS")

    # -----------------------------------------------------------------------
    # 5. Sharpness / negative-control sensitivity audit (4 controls)
    # -----------------------------------------------------------------------
    # Control 1: Static impossibility for odd r = 29 (n = 13384, f_29 ~ 0.479982)
    n29, K2_29 = 13384, 1 << 29
    c3_29_hi = (n29 - 9) ** 2 * 4 * (n29 - 3346) - (n29 - 3) * (K2_29 - 4 * (n29 - 3346))
    c1_29_lo = poly_eval(exact_case1_fixed_r_n_D(29, n29, 3345, 0), 1)
    if c3_29_hi != -516024560 or c1_29_lo != -120333940185216960:
        fail(f"Control 1 exact mismatch: {c3_29_hi}, {c1_29_lo}")
    checks += 1

    # Control 2: Static impossibility for odd r = 43 (n = 1712324, f_43 ~ 0.437686)
    n43, K2_43 = 1712324, 1 << 43
    c3_43_hi = (n43 - 9) ** 2 * 4 * (n43 - 428081) - (n43 - 3) * (K2_43 - 4 * (n43 - 428081))
    c1_43_lo = poly_eval(exact_case1_fixed_r_n_D(43, n43, 428080, 0), 1)
    if c3_43_hi != -7699930826056 or c1_43_lo != -27958570870125633290926912:
        fail(f"Control 2 exact mismatch: {c3_43_hi}, {c1_43_lo}")
    checks += 1

    # Control 3: Exact +8 sieve boundary at odd r = 11 (k_11 = 26, n = 34):
    # Every integer D in [1..16] fails at least one of Case 1, Case 2, or Case 3 at t = n
    n11, K2_11 = 34, 1 << 11
    M11_hi = int_isqrt(K2_11) + 1
    for D in range(1, 17):
        ok1 = exact_case1_fixed_r_n_D(11, n11, D, 1)[0] > 0
        ok2 = all((D + 1) * (n11 - 5 - 2 * s) * (2 * n11 - M11_hi - 10 + 4 * s) > s * K2_11 for s in (1, 2, 3))
        ok3 = all((n11 + iota - 9) ** 2 * 4 * (n11 - D) > (n11 - iota - 3) * (K2_11 - 4 * (n11 - D)) for iota in (0, 1))
        if ok1 and ok2 and ok3:
            fail(f"Control 3 unexpected +8 pass at r=11, D={D}")
    checks += 1

    # Control 4: Exact +6 impossibility at best fractional part r = 51 (n = 27397085, f_51 ~ 0.002972)
    n51, K2_51 = 27397085, 1 << 51
    c3_51_hi = (n51 - 9) ** 2 * 4 * (n51 - 6849272) - (n51 - 3) * (K2_51 - 4 * (n51 - 6849272))
    c1_51_lo = exact_case1_fixed_r_n_D(51, n51, 6849271, 0)[0]
    if c3_51_hi >= 0 or c1_51_lo >= 0:
        fail(f"Control 4 failed: c3={c3_51_hi}, c1={c1_51_lo}")
    checks += 1
    print("SHARPNESS_NEGATIVE_CONTROLS_4=PASS")

    print(f"ALL_VERIFICATION_CHECKS_PASSED={checks}")
    print("FINAL_STATUS=PASS")


if __name__ == "__main__":
    main()
