#!/usr/bin/env python3
"""
Companion code for a note on J. Kurz, arXiv:2612.39280v1, Remark 4.2
Pure-integer verifier for James Kurz's Remark 4.2 Conjecture
(arXiv:2612.39280v1, Section 4, Remark 4.2 [rem:km-barrier]).

Compliance:
  - Pure Python 3.9+ stdlib: ONLY `import sys` (ZERO float/math/decimal/fractions/os).
  - Exact integer-pair rational arithmetic (p, q) with gcd reduction.
  - 60 verification checks (T01..T60) + 4 genuine boundary-perturbation mutations (M1..M4).
  - Runs cleanly under python3 -I -S -B -W error.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

MUTATION_MAP = {
    "1": "M1", "2": "M2", "3": "M3", "4": "M4",
    "M1": "M1", "M2": "M2", "M3": "M3", "M4": "M4",
}


def fnv1a_update(h, text):
    for ch in text:
        h ^= ord(ch)
        h = (h * FNV_PRIME) & MASK64
    return h


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def q_make(p, q=1):
    if q == 0:
        raise ZeroDivisionError("zero denominator")
    if q < 0:
        p = -p
        q = -q
    if p == 0:
        return (0, 1)
    g = igcd(p, q)
    return (p // g, q // g)


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    return q_make(a[0] * b[1], a[1] * b[0])


def q_eq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def q_is_zero(a):
    return a[0] == 0


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def build_closed_form(r, ratio_shift=0, rec_den_shift=0, drop_rp1=False):
    """Build exact closed-form rational solution x_{j,c} for m in {2r-1, 2r}, D = r+1."""
    a = {}
    a[1] = q_make(1, 1)
    for c in range(1, r):
        t1 = q_make(comb(r - 1, c), 1)
        t2 = q_mul(q_make(c + 1, r + c + 1 + rec_den_shift), a[c])
        a[c + 1] = q_sub(t1, t2)
    x = {}
    for j in range(1, r):
        sgn = 1 if (j % 2 == 0) else -1
        for c in range(1, j + 1):
            x[(j, c)] = q_make(sgn * comb(j - 1, c - 1), 1)
    sgn_r = 1 if (r % 2 == 0) else -1
    for c in range(1, r + 1):
        x[(r, c)] = q_mul(q_make(sgn_r, 1), a[c])
    if not drop_rp1:
        for c in range(1, r):
            fac = q_make(-(r + ratio_shift), r + c + 1)
            x[(r + 1, c)] = q_mul(fac, x[(r, c)])
    return x, a


def eval_P(x, k):
    acc = q_make(1, 1)
    for (j, c), xjc in x.items():
        if k - j + 1 >= c:
            acc = q_add(acc, q_mul(xjc, q_make(comb(k - j + 1, c), 1)))
    return acc


def eval_C(x, k):
    acc = q_make(1, 1)
    for (j, c), xjc in x.items():
        if j < k and k - j - 1 >= c - 1:
            coeff = q_make(k * comb(k - j - 1, c - 1), c)
            acc = q_add(acc, q_mul(xjc, coeff))
    return acc


def q_matrix_rank(mat):
    """Exact rational Gaussian elimination rank on list of lists of (p, q)."""
    rows = [list(row) for row in mat]
    nrows = len(rows)
    if nrows == 0:
        return 0
    ncols = len(rows[0])
    rank = 0
    for col in range(ncols):
        piv = -1
        for r in range(rank, nrows):
            if not q_is_zero(rows[r][col]):
                piv = r
                break
        if piv == -1:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv = rows[rank][col]
        for r in range(rank + 1, nrows):
            if not q_is_zero(rows[r][col]):
                fac = q_div(rows[r][col], pv)
                for c in range(col, ncols):
                    rows[r][c] = q_sub(rows[r][c], q_mul(fac, rows[rank][c]))
        rank += 1
    return rank


def run_all(ratio_shift=0, rec_den_shift=0, cat_shift=0, drop_rp1_r3=False):
    results = []
    fp = FNV_OFFSET

    def record(tid, ok, detail):
        nonlocal fp
        tag = "PASS" if ok else "FAIL"
        line = f"{tid}|{tag}|{detail}"
        results.append((tid, ok, detail))
        fp = fnv1a_update(fp, line + "\n")

    # =========================================================================
    # SECTION A (T01..T13): Exact Closed-Form Verification for r = 2..14 (m = 3..28)
    # =========================================================================
    sols = {}
    for idx, r in enumerate(range(2, 15), start=1):
        tid = f"T{idx:02d}"
        drop_flag = drop_rp1_r3 and (r == 3)
        x, a = build_closed_form(r, ratio_shift=ratio_shift, rec_den_shift=rec_den_shift, drop_rp1=drop_flag)
        sols[r] = (x, a)
        ok = True
        # 1. Check explicit alternating sum equals recurrence for all c = 1..r
        for c in range(1, r + 1):
            s = 0
            for i in range(c):
                sgn = 1 if ((i + 1) % 2 == 0) else -1
                s += sgn * comb(r + i + 1, i + 1) * comb(r - 1, i)
            sgn_c = 1 if (c % 2 == 0) else -1
            ac_sum = q_make(sgn_c * s, comb(r + c, c))
            if not q_eq(ac_sum, a[c]):
                ok = False
        # 2. Check exact Catalan terminal identity a_r = 1 / C_r
        Cr = comb(2 * r, r) // (r + 1) + cat_shift
        if not q_eq(a[r], q_make(1, Cr)):
            ok = False
        # 3. Check ALL Path equations P(k) = 0 for k = 1..2r-1
        for k in range(1, 2 * r):
            if not q_is_zero(eval_P(x, k)):
                ok = False
        # 4. Check ALL Cycle equations C(k) = 0 for k = r+2..2r
        for k in range(r + 2, 2 * r + 1):
            if not q_is_zero(eval_C(x, k)):
                ok = False
        # 5. Check ALL full-cycle equations give b_bar(C_k) = (-1)^k for k = 2..r+1
        for k in range(2, r + 2):
            sgn_k = 1 if (k % 2 == 0) else -1
            if not q_eq(eval_C(x, k), q_make(-sgn_k, 1)):
                ok = False
        record(tid, ok, f"r={r} (m={2*r-1},{2*r}; D={r+1}): P/C/full-C & Catalan a_r=1/{Cr}")

    # =========================================================================
    # SECTION B (T14..T26): Exact Catalan Polynomial Laws for P(k) and C(k), r = 2..14
    # =========================================================================
    for idx, r in enumerate(range(2, 15), start=14):
        tid = f"T{idx:02d}"
        x, _ = sols[r]
        Cr = comb(2 * r, r) // (r + 1) + cat_shift
        sgn_r = 1 if (r % 2 == 0) else -1
        ok = True
        for k in range(r, 2 * r + 4):
            pk = eval_P(x, k)
            pk_exp = q_make(sgn_r * comb(k - r, r), Cr)
            if not q_eq(pk, pk_exp):
                ok = False
        for k in range(r + 2, 2 * r + 4):
            ck = eval_C(x, k)
            ck_exp = q_make(sgn_r * (k - 1) * comb(k - r - 2, r - 1), r * Cr)
            if not q_eq(ck, ck_exp):
                ok = False
        # Check exact nonzero jumps at P(2r) and C(2r+1)
        if not q_eq(eval_P(x, 2 * r), q_make(sgn_r, Cr)):
            ok = False
        if not q_eq(eval_C(x, 2 * r + 1), q_make(2 * sgn_r, Cr)):
            ok = False
        record(tid, ok, f"r={r}: exact Catalan polynomials P(k), C(k) & jump P(2r), C(2r+1)")

    # =========================================================================
    # SECTION C (T27..T39): Universal m!-Integrality for BOTH Odd & Even m = 3..28
    # =========================================================================
    for idx, r in enumerate(range(2, 15), start=27):
        tid = f"T{idx:02d}"
        x, _ = sols[r]
        m_odd = 2 * r - 1
        m_even = 2 * r
        f_odd = fact(m_odd)
        f_even = fact(m_even)
        ok = True
        for (j, c), xjc in x.items():
            bbar = q_div(xjc, q_make(comb(j - 1, c - 1), 1))
            if (f_even % bbar[1]) != 0:
                ok = False
            if j + c <= m_odd and (f_odd % bbar[1]) != 0:
                ok = False
        # Also confirm odd-m truncation (dropping j+c = 2r) STILL solves P_1..P_{2r-2} and C_{r+2}..C_{2r-1}
        x_odd = {k_jc: v for k_jc, v in x.items() if k_jc[0] + k_jc[1] <= m_odd}
        for k in range(1, m_odd):
            if not q_is_zero(eval_P(x_odd, k)):
                ok = False
        for k in range(r + 2, m_odd + 1):
            if not q_is_zero(eval_C(x_odd, k)):
                ok = False
        record(tid, ok, f"r={r}: universal m!-integrality for m={m_odd} and m={m_even}")

    # =========================================================================
    # SECTION D (T40): Exact Recovery of Kurz Remark 4.2 Witness (m in {5, 6})
    # =========================================================================
    x3, _ = sols[3]
    kurz_expected = {
        (1, 1): q_make(-1, 1),
        (2, 1): q_make(1, 1),
        (2, 2): q_make(1, 1),
        (3, 1): q_make(-1, 1),
        (3, 2): q_make(-4, 5),
        (3, 3): q_make(-1, 5),
        (4, 1): q_make(3, 5),
        (4, 2): q_make(4, 15),
    }
    ok_t40 = True
    for (j, c), exp_bbar in kurz_expected.items():
        if (j, c) not in x3:
            ok_t40 = False
            break
        got_bbar = q_div(x3[(j, c)], q_make(comb(j - 1, c - 1), 1))
        if not q_eq(got_bbar, exp_bbar):
            ok_t40 = False
    record("T40", ok_t40, "Exact verbatim recovery of Kurz Remark 4.2 (m=5,6) b_bar values")

    # =========================================================================
    # SECTION E (T41..T50): Exact Unsolvability at D = K_m - 1 for m = 3..12
    # =========================================================================
    for idx, m in enumerate(range(3, 13), start=41):
        tid = f"T{idx:02d}"
        D_lo = (m + 3) // 2 - 1
        vars_list = [(j, c) for j in range(1, D_lo + 1) for c in range(1, j + 1) if j + c <= m]
        mat_A = []
        mat_Ab = []
        for k in range(1, m):
            row = [q_make(comb(k - j + 1, c), 1) if k - j + 1 >= c else q_make(0, 1) for (j, c) in vars_list]
            mat_A.append(row)
            mat_Ab.append(row + [q_make(-1, 1)])
        for k in range(D_lo + 1, m + 1):
            row = [q_make(k * comb(k - j - 1, c - 1), c) if k - j - 1 >= c - 1 else q_make(0, 1) for (j, c) in vars_list]
            mat_A.append(row)
            mat_Ab.append(row + [q_make(-1, 1)])
        rA = q_matrix_rank(mat_A)
        rAb = q_matrix_rank(mat_Ab)
        record(tid, rA + 1 == rAb, f"m={m}, D=K_m-1={D_lo}: inconsistent over Q (rk A={rA} < rk [A|b]={rAb})")

    # =========================================================================
    # SECTION F (T51..T58): Exact Uniqueness Rank (2r-1) on Active Block j in {r, r+1}
    # =========================================================================
    for idx, r in enumerate(range(2, 10), start=51):
        tid = f"T{idx:02d}"
        m = 2 * r
        D = r + 1
        active = [(r, c) for c in range(1, r + 1)] + [(r + 1, c) for c in range(1, r)]
        mat = []
        for k in range(r, m):
            mat.append([q_make(comb(k - j + 1, c), 1) if k - j + 1 >= c else q_make(0, 1) for (j, c) in active])
        for k in range(D + 1, m + 1):
            mat.append([q_make(k * comb(k - j - 1, c - 1), c) if k - j - 1 >= c - 1 else q_make(0, 1) for (j, c) in active])
        rk = q_matrix_rank(mat)
        record(tid, len(active) == 2 * r - 1 and rk == 2 * r - 1,
               f"r={r} (m={m}): active j in {{r,r+1}} matrix full rank {rk}/{2*r-1} (unique)")

    # =========================================================================
    # SECTION G (T59..T60): Combinatorial Identities & Global Summary
    # =========================================================================
    ok_t59 = True
    for a_v in range(0, 8):
        for b_v in range(0, 8):
            for r_v in range(0, 6):
                lhs = sum(comb(a_v, r_v - s) * comb(b_v, s) for s in range(r_v + 1))
                if lhs != comb(a_v + b_v, r_v):
                    ok_t59 = False
    for k_v in range(1, 12):
        for D_v in range(0, k_v + 1):
            s_alt = sum((1 if j % 2 == 0 else -1) * comb(k_v, j) for j in range(D_v + 1))
            exp_alt = (1 if D_v % 2 == 0 else -1) * comb(k_v - 1, D_v)
            if s_alt != exp_alt:
                ok_t59 = False
    record("T59", ok_t59, "Chu-Vandermonde & alternating Pascal identities verified across grid")

    prior_pass = sum(1 for _, ok, _ in results if ok)
    record("T60", len(results) == 59 and prior_pass == 59,
           f"All 59 prior checks passed ({prior_pass}/59)")

    return results, fp


def main(argv):
    negative = False
    mutation = None
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                sys.stderr.write("CLI_ERROR: --mutate requires an ID\n")
                return 2
            val = argv[i + 1]
            if val not in MUTATION_MAP:
                sys.stderr.write(f"CLI_ERROR: undeclared --mutate ID rejected: {val}\n")
                return 2
            mutation = MUTATION_MAP[val]
            i += 2
        elif arg.startswith("--mutate="):
            val = arg.split("=", 1)[1]
            if val not in MUTATION_MAP:
                sys.stderr.write(f"CLI_ERROR: undeclared --mutate ID rejected: {val}\n")
                return 2
            mutation = MUTATION_MAP[val]
            i += 1
        else:
            sys.stderr.write(f"CLI_ERROR: unknown flag rejected: {arg}\n")
            return 2

    if negative and mutation is None:
        mutation = "M1"

    ratio_shift = 1 if mutation == "M1" else 0
    rec_den_shift = 1 if mutation == "M2" else 0
    cat_shift = 1 if mutation == "M3" else 0
    drop_rp1_r3 = (mutation == "M4")

    results, fp = run_all(ratio_shift, rec_den_shift, cat_shift, drop_rp1_r3)
    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for tid, ok, detail in results:
        tag = "PASS" if ok else "FAIL"
        sys.stdout.write(f"{tid}|{tag}|{detail}\n")
    status = "PASS_ALL" if passed == total else "FAIL_DETECTED"
    sys.stdout.write(f"SUMMARY|{status}|{passed}/{total}|FNV1A_64={fp:016x}|MUT={mutation or 'NONE'}\n")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
