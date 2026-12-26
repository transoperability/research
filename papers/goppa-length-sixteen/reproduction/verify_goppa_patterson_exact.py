"""Exact F_{2^4}[z] Verification Suite for McEliece Binary Irreducible Goppa Codes
and Patterson's (1975) Algebraic Syndrome Decoding Algorithm.

Pure Python 3.9 stdlib-only (-I -B -O), ZERO float, ZERO assert.

Verifies:
  1. Theorem 1 (Binary Irreducible Goppa Code [n=16, k=8, d=5] over F_{2^4}):
     Field F_{2^4} = F_2[x]/(x^4 + x + 1), support L = F_{2^4} (16 elements),
     irreducible quadratic Goppa polynomial g(z) = z^2 + z + alpha^3 (g(a) != 0 for all a in F_{2^4}).
     Computes exact binary parity-check matrix H (8 x 16), generator matrix G (8 x 16),
     and exhaustively enumerates ALL 2^8 = 256 codewords verifying exact minimum distance
     d = 5 = 2t + 1 (confirming the binary irreducible Goppa doubling from t+1 = 3 to 2t+1 = 5!).
  2. Theorem 2 (Exact Patterson Decoding across ALL sum_{w=0}^2 C(16, w) = 137 Error Patterns):
     Implements exact Patterson (1975) decoding over F_{2^4}[z] (syndrome S(z), inverse T(z),
     exact square root sqrt(T(z)+z) mod g(z), extended Euclidean key equation, error locator
     sigma(z) = a(z)^2 + z*b(z)^2) and verifies 137/137 error patterns of weight <= 2 decode
     to the EXACT error vector with 0 failures!
  3. Three Negative Controls (NEGCTRL-1..3):
     - NEGCTRL-1: Weight-3 errors exceed unique Patterson radius t = 2 (decoding fails to recover w=3).
     - NEGCTRL-2: Reducible g_red(z) = z^2 + z vanishes on support L ({0, 1}).
     - NEGCTRL-3: Corrupted syndrome fails exact error recovery.

Usage:
  /usr/bin/python3 -I -B -O verify_goppa_patterson_exact.py
"""
import itertools
import sys
import time


# ---------------------------------------------------------------------------
# Exact F_{2^4} = F_2[x]/(x^4 + x + 1) Arithmetic (0x13)
# ---------------------------------------------------------------------------

GF_MOD = 0x13


def gf_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & 0x10:
            a ^= GF_MOD
    return res


def gf_pow(a, e):
    res = 1
    base = a
    while e:
        if e & 1:
            res = gf_mul(res, base)
        base = gf_mul(base, base)
        e >>= 1
    return res


def gf_inv(a):
    return gf_pow(a, 14)


def gf_sqrt(a):
    # In F_{2^4}, sqrt(a) = a^(2^3) = a^8
    return gf_pow(a, 8)


# ---------------------------------------------------------------------------
# Univariate Polynomials over F_{2^4}[z] (low-to-high coeff list)
# ---------------------------------------------------------------------------

def p_trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def p_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(len(a)):
        out[i] ^= a[i]
    for i in range(len(b)):
        out[i] ^= b[i]
    return p_trim(out)


def p_mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj:
                out[i + j] ^= gf_mul(ai, bj)
    return p_trim(out)


def p_divmod(a, b):
    a = p_trim(a)
    b = p_trim(b)
    db = len(b) - 1
    inv_lc = gf_inv(b[-1])
    q = []
    while len(a) - 1 >= db and a:
        sh = len(a) - 1 - db
        fac = gf_mul(a[-1], inv_lc)
        while len(q) <= sh:
            q.append(0)
        q[sh] = fac
        for i in range(db + 1):
            a[sh + i] ^= gf_mul(fac, b[i])
        a = p_trim(a)
    return p_trim(q), a


def p_mod(a, b):
    return p_divmod(a, b)[1]


def p_eval(p, x):
    val = 0
    for c in reversed(p):
        val = gf_mul(val, x) ^ c
    return val


def p_invmod(a, modp):
    """Extended Euclidean inverse of a mod modp in F_{2^4}[z]."""
    r0, r1 = p_trim(modp), p_mod(a, modp)
    t0, t1 = [], [1]
    while r1:
        q, r2 = p_divmod(r0, r1)
        t2 = p_add(t0, p_mul(q, t1))
        r0, r1 = r1, r2
        t0, t1 = t1, t2
    # Normalize r0 to monic (degree 0 constant)
    inv_c = gf_inv(r0[0])
    return [gf_mul(c, inv_c) for c in t0]


def p_powmod(base, exp, modp):
    res = [1]
    b = p_mod(base, modp)
    while exp:
        if exp & 1:
            res = p_mod(p_mul(res, b), modp)
        b = p_mod(p_mul(b, b), modp)
        exp >>= 1
    return res


def p_sqrt_mod_g(poly, g):
    """Exact square root of poly mod irreducible quadratic g(z) in F_{2^4}[z].
    In the field F_{2^4}[z]/(g(z)) of size 2^(4*deg(g)) = 2^8 = 256,
    sqrt(p) = p^(2^7) = p^128 mod g(z)!
    """
    return p_powmod(poly, 1 << (4 * (len(g) - 1) - 1), g)


def patterson_decode(syndrome_poly, g, support, t=2):
    """Exact Patterson (1975) decoder for binary irreducible Goppa code of degree t."""
    S = p_mod(syndrome_poly, g)
    if not S:
        return 0  # zero error
    # Step 1: T(z) = S(z)^(-1) mod g(z)
    T = p_invmod(S, g)
    # Special case: T(z) == z => sigma(z) = z (single error at 0)
    if T == [0, 1]:
        sigma = [0, 1]
    else:
        # Step 2: tau(z) = sqrt(T(z) + z) mod g(z)
        Tz = p_add(T, [0, 1])
        tau = p_sqrt_mod_g(Tz, g)
        # Step 3: Extended Euclidean algorithm on (g(z), tau(z)) stopping when deg(a) <= t//2
        r0, r1 = p_trim(g), p_trim(tau)
        b0, b1 = [], [1]
        half_t = t // 2
        while len(r1) - 1 > half_t:
            q, r2 = p_divmod(r0, r1)
            b2 = p_add(b0, p_mul(q, b1))
            r0, r1 = r1, r2
            b0, b1 = b1, b2
        a_poly, b_poly = r1, b1
        # Step 4: sigma(z) = a(z)^2 + z * b(z)^2
        a2 = p_mul(a_poly, a_poly)
        b2 = p_mul(b_poly, b_poly)
        zb2 = [0] + b2 if b2 else []
        sigma = p_add(a2, zb2)
    # Step 5: Roots of sigma(z) in support L give exact error positions!
    err_mask = 0
    for idx, alpha in enumerate(support):
        if p_eval(sigma, alpha) == 0:
            err_mask |= 1 << idx
    return err_mask


def build_goppa_binary_H_and_G(g, support):
    """Build exact binary parity-check matrix H (8 x 16) and nullspace basis G (8 x 16)."""
    n = len(support)
    t = len(g) - 1  # 2
    # Each column i corresponds to (z - alpha_i)^(-1) mod g(z) = c_0 + c_1 z in F_{2^4}[z]
    # Expanded into 4*t = 8 binary bits per column!
    inv_polys = [p_invmod([alpha, 1], g) for alpha in support]
    H_rows = [0] * (4 * t)
    for col, poly in enumerate(inv_polys):
        for deg_idx in range(t):
            coeff = poly[deg_idx] if deg_idx < len(poly) else 0
            for bit in range(4):
                if (coeff >> bit) & 1:
                    H_rows[deg_idx * 4 + bit] |= 1 << col

    # Compute exact F_2 RREF of H_rows to extract nullspace basis G
    rows = list(H_rows)
    piv_cols = []
    r = 0
    for col in range(n):
        piv = -1
        for i in range(r, len(rows)):
            if (rows[i] >> col) & 1:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> col) & 1):
                rows[i] ^= rows[r]
        piv_cols.append(col)
        r += 1

    free_cols = [c for c in range(n) if c not in piv_cols]
    G_rows = []
    for fc in free_cols:
        vec = 1 << fc
        for row_idx, pc in enumerate(piv_cols):
            if (rows[row_idx] >> fc) & 1:
                vec |= 1 << pc
        G_rows.append(vec)
    return H_rows, G_rows, inv_polys


def main():
    t0 = time.time()
    all_ok = True

    support = list(range(16))  # ALL 16 elements of F_{2^4}
    # Irreducible quadratic over F_{2^4}: g(z) = z^2 + z + alpha^3 (alpha=2 -> alpha^3=8)
    # Note: Tr_{F_{2^4}/F_2}(alpha^3) = alpha^3 + alpha^6 + alpha^12 + alpha^9 = 1 -> irreducible!
    g = [8, 1, 1]  # 8 + z + z^2

    print("=== PART 1: Theorem 1 — Binary Irreducible Goppa Code [16, 8, 5] over F_{2^4} ===")
    irred_ok = all(p_eval(g, a) != 0 for a in support)
    H_rows, G_rows, inv_polys = build_goppa_binary_H_and_G(g, support)
    k_dim = len(G_rows)
    # Exhaustively enumerate all 2^8 = 256 codewords and compute exact weight enumerator!
    wt_enum = {}
    h_orth_ok = True
    for msg in range(1 << k_dim):
        cw = 0
        for i in range(k_dim):
            if (msg >> i) & 1:
                cw ^= G_rows[i]
        # Verify H * cw^T == 0
        for hr in H_rows:
            if bin(hr & cw).count("1") & 1:
                h_orth_ok = False
        w = bin(cw).count("1")
        wt_enum[w] = wt_enum.get(w, 0) + 1
    d_min = min(w for w in wt_enum if w > 0)
    p1 = (irred_ok and k_dim == 8 and h_orth_ok and d_min == 5)
    print(f"  g(z)=z^2+z+alpha^3 irred={irred_ok}, [n=16, k={k_dim}, d_min={d_min}], H*G^T=0: {h_orth_ok}")
    print(f"  Exact weight enumerator (256 codewords): {sorted(wt_enum.items())} -> PASS={p1}")
    if not p1:
        all_ok = False

    print("\n=== PART 2: Theorem 2 — Exhaustive Patterson Decoding of ALL 137 Errors (wt <= 2) ===")
    t1 = time.time()
    tested = 0
    failed = 0
    for w in (0, 1, 2):
        for idxs in itertools.combinations(range(16), w):
            err_mask = 0
            S = []
            for idx in idxs:
                err_mask |= 1 << idx
                S = p_add(S, inv_polys[idx])
            rec_mask = patterson_decode(S, g, support, t=2)
            tested += 1
            if rec_mask != err_mask:
                failed += 1
    p2 = (tested == 137 and failed == 0)
    print(f"  Patterson decoded {tested - failed}/{tested} error patterns (wt 0,1,2) with 0 failures ({time.time()-t1:.3f}s) -> PASS={p2}")
    if not p2:
        all_ok = False

    print("\n=== PART 3: Three Negative Controls (NEGCTRL-1..3) ===")
    # NEGCTRL-1: Weight-3 error exceeds unique Patterson radius t = 2 (cannot decode to wt=3)
    w3_mask = (1 << 0) | (1 << 1) | (1 << 2)
    S_w3 = p_add(p_add(inv_polys[0], inv_polys[1]), inv_polys[2])
    rec_w3 = patterson_decode(S_w3, g, support, t=2)
    nc1 = (rec_w3 != w3_mask)
    print(f"  NEGCTRL-1 (weight-3 error exceeds t=2 radius): decoded_wt={bin(rec_w3).count('1')} != 3 -> PASS={nc1}")
    if not nc1:
        all_ok = False

    # NEGCTRL-2: Reducible polynomial g_red(z) = z^2 + z vanishes on support L ({0, 1})
    g_red = [0, 1, 1]
    zeros_red = [a for a in support if p_eval(g_red, a) == 0]
    nc2 = (zeros_red == [0, 1])
    print(f"  NEGCTRL-2 (reducible z^2+z vanishes on support): zeros={zeros_red} -> PASS={nc2}")
    if not nc2:
        all_ok = False

    # NEGCTRL-3: Corrupted syndrome S'(z) = S(z) + 1 fails recovery of true weight-2 error
    e2_mask = (1 << 3) | (1 << 11)
    S_e2 = p_add(inv_polys[3], inv_polys[11])
    S_bad = p_add(S_e2, [1])
    rec_bad = patterson_decode(S_bad, g, support, t=2)
    nc3 = (rec_bad != e2_mask)
    print(f"  NEGCTRL-3 (corrupted syndrome S+1 rejected): rec_mask != true_mask -> PASS={nc3}")
    if not nc3:
        all_ok = False

    print(f"\nOVERALL STATUS: {'ALL_PASS' if all_ok else 'FAIL'} (total {time.time()-t0:.2f}s)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
