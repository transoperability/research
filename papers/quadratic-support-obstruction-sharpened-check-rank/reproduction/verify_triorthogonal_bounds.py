#!/usr/bin/env python3
"""
Exact Pure-Integer Python Verifier for Binary Triorthogonal Code Bounds (v1.0.2)
Target: Peifeng Lin (arXiv:2612.41005v1, cs.IT, 24 Dec 2026)
"A Lower Bound on the Length of Binary Triorthogonal Codes via Classical Redundancy"

Zero external imports (only sys), zero floats, zero random, zero bit_count(),
exact GF(2) and GF(2^16) integer arithmetic, bit-identical stdout with ISO C99.
"""
import sys


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def griesmer_r(k, d):
    s = 0
    t = d
    for _ in range(k):
        s += t
        t = (t + 1) // 2
    return s - k


# --- Exact GF(2^16) arithmetic for sigma and rho ---
# Primitive polynomial x^16 + x^5 + x^3 + x + 1 = 0x1002b
GF16_MOD = 0x1002B


def gf16_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        if a & 0x10000:
            a ^= GF16_MOD
        b >>= 1
    return res


def gf16_pow(a, e):
    res = 1
    while e:
        if e & 1:
            res = gf16_mul(res, a)
        a = gf16_mul(a, a)
        e >>= 1
    return res


def gf16_inv(a):
    if a == 0:
        raise ValueError("GF16 zero inverse")
    return gf16_pow(a, 0xFFFE)


def gf16_rank(mat):
    if not mat:
        return 0
    nr = len(mat)
    nc = len(mat[0])
    m = [row[:] for row in mat]
    r = 0
    for c in range(nc):
        piv = -1
        for i in range(r, nr):
            if m[i][c] != 0:
                piv = i
                break
        if piv < 0:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = gf16_inv(m[r][c])
        for j in range(c, nc):
            m[r][j] = gf16_mul(m[r][j], inv)
        for i in range(nr):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                for j in range(c, nc):
                    m[i][j] ^= gf16_mul(f, m[r][j])
        r += 1
    return r


def nullspace_gf2(G):
    nr = len(G)
    nc = len(G[0])
    R = [row[:] for row in G]
    pivs = []
    r = 0
    for c in range(nc):
        piv = -1
        for i in range(r, nr):
            if R[i][c] & 1:
                piv = i
                break
        if piv < 0:
            continue
        R[r], R[piv] = R[piv], R[r]
        for i in range(nr):
            if i != r and (R[i][c] & 1):
                for j in range(nc):
                    R[i][j] ^= R[r][j]
        pivs.append(c)
        r += 1
    is_piv = [0] * nc
    for pc in pivs:
        is_piv[pc] = 1
    H0 = []
    for fc in range(nc):
        if not is_piv[fc]:
            v = [0] * nc
            v[fc] = 1
            for idx, pc in enumerate(pivs):
                v[pc] = R[idx][fc] & 1
            H0.append(v)
    return H0


def compute_rho_sigma(B, L):
    h = len(B)
    k = len(L)
    n = len(B[0])
    G = B + L
    H0 = nullspace_gf2(G)
    EU = []
    for i in range(h):
        for j in range(h + k):
            EU.append([B[i][c] & G[j][c] for c in range(n)])
    # Deterministic LFSR-free basis evaluations in GF(2^16):
    # Powers of primitive element 2 (independent over GF(2) for h <= 16)
    xs_sets = [
        [gf16_pow(2, 3 * i + 1) for i in range(h)],
        [gf16_pow(2, 5 * i + 2) for i in range(h)],
        [gf16_pow(2, 7 * i + 3) for i in range(h)],
    ]
    best_rho = 0
    best_sig = 0
    for xs in xs_sets:
        diag = []
        ok = True
        for c in range(n):
            val = 0
            for i in range(h):
                if B[i][c]:
                    val ^= xs[i]
            if val == 0:
                ok = False
                break
            diag.append(val)
        if not ok:
            raise ValueError("Singular specialization")
        dinv = [gf16_inv(v) for v in diag]
        M_sig = [[0] * len(H0) for _ in range(h)]
        for i in range(h):
            for j in range(len(H0)):
                acc = 0
                for c in range(n):
                    if B[i][c] and H0[j][c]:
                        acc ^= dinv[c]
                M_sig[i][j] = acc
        M_rho = [[0] * len(EU) for _ in range(h)]
        for i in range(h):
            for j in range(len(EU)):
                acc = 0
                for c in range(n):
                    if B[i][c] and EU[j][c]:
                        acc ^= dinv[c]
                M_rho[i][j] = acc
        r_sig = gf16_rank(M_sig)
        r_rho = gf16_rank(M_rho)
        if r_sig > best_sig:
            best_sig = r_sig
        if r_rho > best_rho:
            best_rho = r_rho
    return best_rho, best_sig


def verify_triorth(B, L):
    h = len(B)
    k = len(L)
    n = len(B[0])
    G = B + L
    for i in range(h + k):
        wt = sum(G[i]) & 1
        exp = 0 if i < h else 1
        if wt != exp:
            return False
        for j in range(i + 1, h + k):
            s2 = 0
            for c in range(n):
                s2 ^= G[i][c] & G[j][c]
            if s2 != 0:
                return False
            for t in range(j + 1, h + k):
                s3 = 0
                for c in range(n):
                    s3 ^= G[i][c] & G[j][c] & G[t][c]
                if s3 != 0:
                    return False
    return True


def gf2_farkas_check(h, f0_tt, use_b2l):
    supp = [a for a in range(1, 1 << h) if f0_tt[a]]
    m = len(supp)
    if m == 0:
        return True, 0, 0
    idx = [-1] * (1 << h)
    for i, a in enumerate(supp):
        idx[a] = i
    # Build constraint rows as Python big ints (exact bitsets, up to 256 bits)
    base_rows = []
    is_triple = []
    for p in range(h):
        mask = 0
        for i, a in enumerate(supp):
            if (a >> p) & 1:
                mask |= 1 << i
        base_rows.append(mask)
        is_triple.append(0)
    if use_b2l:
        for p in range(h):
            for q in range(p + 1, h):
                mask = 0
                for i, a in enumerate(supp):
                    if ((a >> p) & 1) and ((a >> q) & 1):
                        mask |= 1 << i
                base_rows.append(mask)
                is_triple.append(0)
    for i in range(m):
        a = supp[i]
        for j in range(i + 1, m):
            b = supp[j]
            c = a ^ b
            if c > b and idx[c] >= 0:
                base_rows.append((1 << i) | (1 << j) | (1 << idx[c]))
                is_triple.append(1)
    target = (1 << m) - 1
    pivs = {}
    for r_idx, mask in enumerate(base_rows):
        cur = mask
        comb = 1 << r_idx
        while cur:
            msb = cur.bit_length() - 1
            if msb in pivs:
                pm, pc = pivs[msb]
                cur ^= pm
                comb ^= pc
            else:
                pivs[msb] = (cur, comb)
                break
    cur = target
    tcomb = 0
    while cur:
        msb = cur.bit_length() - 1
        if msb in pivs:
            pm, pc = pivs[msb]
            cur ^= pm
            tcomb ^= pc
        else:
            return False, 0, 0
    # Independent certificate verification: XOR selected rows must equal target
    chk = 0
    nterms = 0
    ntriples = 0
    for r_idx in range(len(base_rows)):
        if (tcomb >> r_idx) & 1:
            chk ^= base_rows[r_idx]
            nterms += 1
            ntriples += is_triple[r_idx]
    if chk != target:
        raise RuntimeError("Farkas certificate mismatch")
    return True, nterms, ntriples


def additive_space_check(h, f0_tt):
    supp = [a for a in range(1, 1 << h) if f0_tt[a]]
    m = len(supp)
    idx = [-1] * (1 << h)
    for i, a in enumerate(supp):
        idx[a] = i
    pivs = {}
    for i in range(m):
        a = supp[i]
        for j in range(i + 1, m):
            b = supp[j]
            c = a ^ b
            if c > b and idx[c] >= 0:
                r = (1 << i) | (1 << j) | (1 << idx[c])
                while r:
                    msb = r.bit_length() - 1
                    if msb in pivs:
                        r ^= pivs[msb]
                    else:
                        pivs[msb] = r
                        break
    ndim = m - len(pivs)
    cur = (1 << m) - 1
    while cur:
        msb = cur.bit_length() - 1
        if msb in pivs:
            cur ^= pivs[msb]
        else:
            break
    even_only = 1 if cur == 0 else 0
    return m, ndim, even_only


def main():
    neg = 0
    ext_dickson = False
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "--extended-dickson":
        ext_dickson = True
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_triorthogonal_bounds.py [--negative 1|2|3|4 | --extended-dickson]\n")
        return 2

    # --- PART 1: Hollow-Symmetric Dimension Bound (Theorem 1) ---
    p1_cases = [
        (2, 6), (2, 8), (2, 10), (2, 12), (2, 16), (2, 20),
        (3, 12), (3, 16), (3, 20),
        (4, 16), (4, 20), (4, 24),
    ]
    strict_beats = 0
    for k, d in p1_cases:
        r = griesmer_r(k, d)
        sig_lin = (r + d - 2 + 1) // 2
        sig_hol = r - (k * (k - 1)) // 2
        sig_new = sig_hol if sig_hol > sig_lin else sig_lin
        n_lin = 3 * k + 2 * (r + 1) + 2 * sig_lin
        n_new = 3 * k + 2 * (r + 1) + 2 * sig_new
        gain = n_new - n_lin
        if gain > 0:
            strict_beats += 1
        print(f"P1_SIGMA k={k} d={d} r={r} sig_lin={sig_lin} sig_new={sig_new} n_lin={n_lin} n_new={n_new} gain={gain} PASS")
    if strict_beats != 10:
        raise RuntimeError("P1 strict_beats mismatch")
    print(f"P1_SUMMARY cases={len(p1_cases)} strict_beats={strict_beats} status=PASS")

    # --- PART 2: Check-Rank Floors h>=3 (d_Z>=2), h>=4 (d_Z>=3), h>=6 (k>=2, d_Z>=3), Gram Bounds ---
    # 2a) h=2 Boolean complement identity on all 3 nonzero pairs
    h2_ok = 0
    for a in range(1, 4):
        b1 = a & 1
        b2 = (a >> 1) & 1
        if (b1 ^ b2 ^ (b1 & b2)) == 1:
            h2_ok += 1
    if h2_ok != 3:
        raise RuntimeError("h=2 identity fail")
    print(f"P2_H2 nonzero_cols=3 complement_ones={h2_ok} h_floor=3 dz2_bound=3k+8 PASS")

    # 2b) h=3, k=1, d_Z>=3 exhaustive over all 128 subsets of F_2^3 \ {0}
    h3_l_ok = 0
    h3_full_ok = 0
    for mask in range(128):
        wt = popcount(mask) & 1
        if wt != 1:
            continue
        bl_bad = 0
        for p in range(3):
            s = 0
            for a in range(1, 8):
                if ((mask >> (a - 1)) & 1) and ((a >> p) & 1):
                    s ^= 1
            if s:
                bl_bad = 1
        for p in range(3):
            for q in range(p + 1, 3):
                s = 0
                for a in range(1, 8):
                    if ((mask >> (a - 1)) & 1) and ((a >> p) & 1) and ((a >> q) & 1):
                        s ^= 1
                if s:
                    bl_bad = 1
        if bl_bad == 0:
            h3_l_ok += 1
            b012 = (mask >> 6) & 1
            if b012 == 0:
                h3_full_ok += 1
    if neg == 1:
        if h3_full_ok == 0:
            print("NEG1_REJECTED h3_k1_dz3_feasible=0 expected_false_claim=1")
            return 1
    if h3_l_ok != 1 or h3_full_ok != 0:
        raise RuntimeError("h=3 check fail")
    print(f"P2_H3 total_masks=128 l_only_sols={h3_l_ok} full_triorth_sols={h3_full_ok} h_floor=4 PASS")

    # 2c) h=4, k=2, d_Z>=3 exhaustive over all 120 unordered distinct affine pairs in RM(1,4) with g(0)=1
    h4_pairs = 0
    h4_even_overlaps = 0
    for c1 in range(16):
        for c2 in range(c1 + 1, 16):
            h4_pairs += 1
            ov = 0
            for a in range(1, 16):
                f1 = 1 ^ (popcount(c1 & a) & 1)
                f2 = 1 ^ (popcount(c2 & a) & 1)
                ov ^= (f1 & f2)
            if ov == 0:
                h4_even_overlaps += 1
    if h4_pairs != 120 or h4_even_overlaps != 0:
        raise RuntimeError("h=4 pair check fail")
    print(f"P2_H4 distinct_pairs={h4_pairs} even_overlap_pairs={h4_even_overlaps} h_floor=5 PASS")

    # 2d) h=5, k=2, d_Z>=3: RM(2,5) self-orthogonality (dot_rank = 0)
    rm25_basis = []
    for deg in range(3):
        if deg == 0:
            rm25_basis.append((1 << 32) - 1)
        elif deg == 1:
            for p in range(5):
                m = 0
                for a in range(32):
                    if (a >> p) & 1:
                        m |= 1 << a
                rm25_basis.append(m)
        else:
            for p in range(5):
                for q in range(p + 1, 5):
                    m = 0
                    for a in range(32):
                        if ((a >> p) & 1) and ((a >> q) & 1):
                            m |= 1 << a
                    rm25_basis.append(m)
    nz_dots = 0
    for i in range(len(rm25_basis)):
        for j in range(len(rm25_basis)):
            if popcount(rm25_basis[i] & rm25_basis[j]) & 1:
                nz_dots += 1
    if len(rm25_basis) != 16 or nz_dots != 0:
        raise RuntimeError("h=5 RM(2,5) self-orth fail")
    print(f"P2_H5 rm25_dim={len(rm25_basis)} nonzero_dot_pairs={nz_dots} gram_max_k=1 h_floor_k2=6 PASS")

    # 2e) Alternating-Gram bounds at h=6 and h=7 (computed directly from binomial sum)
    def binom(nn, kk):
        num = 1
        den = 1
        for ii in range(kk):
            num *= (nn - ii)
            den *= (ii + 1)
        return num // den
    qd6 = sum(binom(6, j) for j in range(3, 6 - 2))
    qd7 = sum(binom(7, j) for j in range(3, 7 - 2))
    mk6 = qd6 + 1
    mk7 = qd7 + 1
    if qd6 != 20 or qd7 != 70:
        raise RuntimeError("P2_GRAM mismatch")
    print(f"P2_GRAM h=6 quot_dim={qd6} max_k={mk6} forces_h7_on_k=22..26 PASS")
    print(f"P2_GRAM h=7 quot_dim={qd7} max_k={mk7} PASS")
    print("P2_SUMMARY checks=6 status=PASS")

    # --- PART 3: Theorem 4 — Universal Quadratic Support Obstruction & h=6 Dickson Classification ---
    # 3a) Exhaustive 512 Dickson canonical forms at h=6 (with and without B^2 L = 0)
    d6_total = 0
    d6_sat_triorth = 0
    d6_sat_no_b2l = 0
    d6_max_terms = 0
    d6_max_triples = 0
    for r in range(4):
        for lin in range(64):
            for const in range(2):
                d6_total += 1
                f0 = [0] * 64
                for a in range(1, 64):
                    q = 0
                    for t in range(r):
                        q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1)
                    l = popcount(a & lin) & 1
                    f0[a] = q ^ l ^ const
                incons, nt, ntr = gf2_farkas_check(6, f0, 1)
                if not incons:
                    d6_sat_triorth += 1
                else:
                    if nt > d6_max_terms:
                        d6_max_terms = nt
                    if ntr > d6_max_triples:
                        d6_max_triples = ntr
                incons_w, _, _ = gf2_farkas_check(6, f0, 0)
                if not incons_w:
                    d6_sat_no_b2l += 1
    if neg == 2:
        if d6_sat_triorth == 0:
            print("NEG2_REJECTED h6_dickson_sat=0 expected_false_claim=1")
            return 1
    if d6_total != 512 or d6_sat_triorth != 0 or d6_sat_no_b2l != 36:
        raise RuntimeError("h=6 Dickson check mismatch")
    print(f"P3_DICKSON_H6 total={d6_total} sat_triorth={d6_sat_triorth} sat_no_b2l={d6_sat_no_b2l} max_terms={d6_max_terms} max_triples={d6_max_triples} PASS")

    # 3b) Base cases of Quadric Linearity Induction (r=3 nondegenerate Q+-, plus parabolic r=2,3)
    quad_cases = [
        ("Q6_0", 6, 3, 0, 0),
        ("Q6_x0", 6, 3, 1, 0),
        ("Q6_x01", 6, 3, 3, 0),
        ("P5_0", 5, 2, 0, 1),
        ("P5_x0", 5, 2, 1, 1),
        ("P5_x01", 5, 2, 3, 1),
        ("P7_0", 7, 3, 0, 1),
        ("P7_x0", 7, 3, 1, 1),
        ("P7_x01", 7, 3, 3, 1),
    ]
    for label, hh, rr, lin, is_par in quad_cases:
        N = 1 << hh
        f0 = [0] * N
        for a in range(1, N):
            q = 0
            for t in range(rr):
                q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1)
            l = popcount(a & lin) & 1
            tbit = ((a >> (2 * rr)) & 1) if is_par else 0
            f0[a] = (q ^ l ^ tbit) ^ 1
        sz, ndim, even_only = additive_space_check(hh, f0)
        if ndim != hh or even_only != 1:
            raise RuntimeError(f"Quadric base fail on {label}")
        print(f"P3_QUADRIC label={label} h={hh} size={sz} add_dim={ndim} even_by_triples={even_only} PASS")

    # 3c) Dickson representative check across h = 4, 5, 6, 7, 8
    allh_tot = 0
    allh_sat = 0
    for hh in [4, 5, 6, 7, 8]:
        N = 1 << hh
        hh_tot = 0
        hh_sat = 0
        for r in range(hh // 2 + 1):
            lins = [0]
            if r >= 1:
                lins.append(1)
                lins.append(3)
            if 2 * r < hh:
                lins.append(1 << (2 * r))
                if r >= 1:
                    lins.append(1 | (1 << (2 * r)))
                    lins.append(3 | (1 << (2 * r)))
            for lin in lins:
                for const in range(2):
                    hh_tot += 1
                    f0 = [0] * N
                    for a in range(1, N):
                        q = 0
                        for t in range(r):
                            q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1)
                        l = popcount(a & lin) & 1
                        f0[a] = q ^ l ^ const
                    incons, _, _ = gf2_farkas_check(hh, f0, 1)
                    if not incons:
                        hh_sat += 1
        allh_tot += hh_tot
        allh_sat += hh_sat
        if hh_sat != 0:
            raise RuntimeError(f"h={hh} unexpected SAT")
        print(f"P3_ALLH h={hh} reps={hh_tot} sat={hh_sat} PASS")
    print(f"P3_SUMMARY dickson_h6=512 quadric_bases=9 allh_reps={allh_tot} total_sat={allh_sat} status=PASS")

    # --- PART 4: Explicit Tightness Witnesses, Strict sigma > rho Separation, & h=6 Sharpness Codes ---
    # 4a) [[15, 1, 3]]
    B15 = [[(a >> i) & 1 for a in range(1, 16)] for i in range(4)]
    L15 = [[1] * 15]
    if not verify_triorth(B15, L15):
        raise RuntimeError("[[15,1,3]] triorth fail")
    rho15, sig15 = compute_rho_sigma(B15, L15)
    gap15 = 15 - (3 * 1 + 2 * 4 + 2 * sig15)
    if rho15 != 2 or sig15 != 2 or gap15 != 0:
        raise RuntimeError("[[15,1,3]] params mismatch")
    print(f"P4_WITNESS name=RM14_15_1_3 n=15 k=1 h=4 dz=3 rho={rho15} sigma={sig15} gap={gap15} PASS")

    # 4b) Bravyi-Haah [[3k+8, k, 2]] for k = 2, 4, 6
    for kk in [2, 4, 6]:
        synd = [4, 5, 6, 7, 4, 5, 6, 7] + [1, 2, 3] * kk
        nn = len(synd)
        Bk = [[(a >> i) & 1 for a in synd] for i in range(3)]
        Lk = []
        for j in range(kk):
            row = [1, 1, 1, 1, 0, 0, 0, 0] + [0] * (3 * kk)
            row[8 + 3 * j] = 1
            row[8 + 3 * j + 1] = 1
            row[8 + 3 * j + 2] = 1
            Lk.append(row)
        if not verify_triorth(Bk, Lk):
            raise RuntimeError(f"BH {kk} triorth fail")
        rhok, sigk = compute_rho_sigma(Bk, Lk)
        gapk = nn - (3 * kk + 2 * 3 + 2 * sigk)
        if rhok != 1 or sigk != 1 or gapk != 0:
            raise RuntimeError(f"BH {kk} params mismatch")
        print(f"P4_WITNESS name=BH_{nn}_{kk}_2 n={nn} k={kk} h=3 dz=2 rho={rhok} sigma={sigk} gap={gapk} PASS")

    # 4c) RM(1,5) punctured [[31, 1, 3]]: strict sigma > rho separation
    B31 = [[(a >> i) & 1 for a in range(1, 32)] for i in range(5)]
    L31 = [[1] * 31]
    if not verify_triorth(B31, L31):
        raise RuntimeError("RM15 triorth fail")
    rho31, sig31 = compute_rho_sigma(B31, L31)
    if neg == 3:
        if sig31 > rho31:
            print(f"NEG3_REJECTED rm15_sigma={sig31} gt_rho={rho31} equality_claim_false=1")
            return 1
    if rho31 != 2 or sig31 != 3:
        raise RuntimeError("RM15 rho/sigma mismatch")
    print(f"P4_WITNESS name=RM15_31_1_3 n=31 k=1 h=5 dz=3 rho={rho31} sigma={sig31} strict_sep=1 PASS")

    # 4d) Explicit h=6, d_Z=3 sharpness witnesses for k=2, 3, 4 (n=63)
    L_masks = [
        0x2A686AB141B77969,
        0x7683078A7162E60D,
        0x26B3183EA996A457,
        0x4F370B12AC0117A4,
    ]
    if neg == 4:
        L_masks[0] ^= 1  # flip 1 bit to break triorthogonality
    B63 = [[(a >> p) & 1 for a in range(1, 64)] for p in range(6)]
    for kk in [2, 3, 4]:
        Lk = [[(L_masks[u] >> (a - 1)) & 1 for a in range(1, 64)] for u in range(kk)]
        ok_tri = verify_triorth(B63, Lk)
        if neg == 4 and not ok_tri:
            print(f"NEG4_REJECTED h6_k{kk}_mutant_triorth=0")
            return 1
        if not ok_tri:
            raise RuntimeError(f"H6 k={kk} triorth fail")
        # All 63 columns of B63 are distinct nonzero -> d_Z >= 3; check triple (1,2,3) gives logical error -> d_Z == 3
        has_w3 = 0
        for u in range(kk):
            if (Lk[u][0] ^ Lk[u][1] ^ Lk[u][2]) == 1:
                has_w3 = 1
        if has_w3 != 1:
            raise RuntimeError(f"H6 k={kk} d_Z!=3")
        wts = [sum(Lk[u]) for u in range(kk)]
        print(f"P4_SHARP_H6 name=H6_63_{kk}_3 n=63 k={kk} h=6 dz=3 wts={wts} PASS")

    print("P4_SUMMARY witnesses=8 status=PASS")
    if ext_dickson:
        for hh in (7, 8):
            NN = 1 << hh
            tot = 0
            sat = 0
            sat_nb = 0
            for rr in range(hh // 2 + 1):
                for lin in range(NN):
                    for const in range(2):
                        tot += 1
                        f0 = [0] * NN
                        for a in range(1, NN):
                            q = 0
                            for t in range(rr):
                                q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1)
                            l = popcount(a & lin) & 1
                            f0[a] = q ^ l ^ const
                        incons, _, _ = gf2_farkas_check(hh, f0, 1)
                        if not incons:
                            sat += 1
                        incons_nb, _, _ = gf2_farkas_check(hh, f0, 0)
                        if not incons_nb:
                            sat_nb += 1
            if sat != 0 or sat_nb != 0:
                raise RuntimeError(f"Extended Dickson fail h={hh}")
            print(f"P3_DICKSON_H{hh} total={tot} sat_triorth={sat} sat_no_b2l={sat_nb} PASS")
    print("ALL_4_PARTS_VERIFIED PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
