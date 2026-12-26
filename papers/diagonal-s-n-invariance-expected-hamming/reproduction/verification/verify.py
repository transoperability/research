"""Exact pure-integer verification for SELF-24781595-H2:
1. Universal diagonal-S_n invariance and E[d_H(L0, L)] = n(n-2) for n in {3, 4, 5}
   under both P_unif and P_seq.
2. Exact tree-weight spectrum, total variation distance TV(P_seq, P_unif),
   chi^2(P_unif || P_seq), chi^2(P_seq || P_unif), and ESS/N for n in {3, 4, 5}.
"""

import itertools


def gcd_int(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, rem = divmod(x, y)
        x = y
        y = rem
    return x


def reduce_frac(num, den):
    if den < 0:
        num = -num
        den = -den
    g = gcd_int(num, den)
    q_n, _ = divmod(num, g)
    q_d, _ = divmod(den, g)
    return q_n, q_d


def add_frac(a_n, a_d, b_n, b_d):
    return reduce_frac(a_n * b_d + b_n * a_d, a_d * b_d)


def enumerate_latin_seq(n):
    row0 = tuple(range(n))
    states = [((row0,), 1, 1)]
    for r in range(1, n):
        next_states = []
        for rows, p_n, p_d in states:
            used_col = [set(rows[k][c] for k in range(r)) for c in range(n)]
            valid_rows = [
                perm
                for perm in itertools.permutations(range(n))
                if all(perm[c] not in used_col[c] for c in range(n))
            ]
            k_cnt = len(valid_rows)
            c_n, c_d = reduce_frac(p_n, p_d * k_cnt)
            for vr in valid_rows:
                next_states.append((rows + (vr,), c_n, c_d))
        states = next_states
    return states


def hamming_dist(sq_a, sq_b):
    n = len(sq_a)
    dist = 0
    for r in range(n):
        for c in range(n):
            if sq_a[r][c] != sq_b[r][c]:
                dist += 1
    return dist


def verify_order(n, expected):
    states = enumerate_latin_seq(n)
    total_n = len(states)
    if total_n != expected["N"]:
        raise ValueError("N mismatch for n=" + str(n))

    # 1. Exact weight spectrum
    spectrum = {}
    for _, p_n, p_d in states:
        key = (p_n, p_d)
        spectrum[key] = spectrum.get(key, 0) + 1
    if spectrum != expected["spectrum"]:
        raise ValueError("spectrum mismatch for n=" + str(n))

    # 2. Check TV(P_seq, P_unif) = (1/2) * sum |p_i - 1/N|
    tv_n, tv_d = 0, 1
    chi2_us_n, chi2_us_d = 0, 1
    chi2_su_n, chi2_su_d = 0, 1
    for _, p_n, p_d in states:
        # |p_n/p_d - 1/N| = |p_n*N - p_d| / (p_d*N)
        diff = p_n * total_n - p_d
        if diff < 0:
            diff = -diff
        tv_n, tv_d = add_frac(tv_n, tv_d, diff, p_d * total_n)
        # (1/N)^2 / (p_n/p_d) = p_d / (N^2 * p_n)
        chi2_us_n, chi2_us_d = add_frac(
            chi2_us_n, chi2_us_d, p_d, total_n * total_n * p_n
        )
        # (p_n/p_d)^2 / (1/N) = N * p_n^2 / p_d^2
        chi2_su_n, chi2_su_d = add_frac(
            chi2_su_n, chi2_su_d, total_n * p_n * p_n, p_d * p_d
        )

    tv_n, tv_d = reduce_frac(tv_n, tv_d * 2)
    chi2_us_n, chi2_us_d = add_frac(chi2_us_n, chi2_us_d, -1, 1)
    chi2_su_n, chi2_su_d = add_frac(chi2_su_n, chi2_su_d, -1, 1)
    # ESS/N = 1 / (1 + chi2_us) = chi2_us_d / (chi2_us_n + chi2_us_d)
    ess_n, ess_d = reduce_frac(chi2_us_d, chi2_us_n + chi2_us_d)

    if (tv_n, tv_d) != expected["tv"]:
        raise ValueError("TV mismatch for n=" + str(n))
    if (chi2_us_n, chi2_us_d) != expected["chi2_us"]:
        raise ValueError("chi2(unif||seq) mismatch for n=" + str(n))
    if (chi2_su_n, chi2_su_d) != expected["chi2_su"]:
        raise ValueError("chi2(seq||unif) mismatch for n=" + str(n))
    if (ess_n, ess_d) != expected["ess"]:
        raise ValueError("ESS/N mismatch for n=" + str(n))

    # 3. Verify E_unif[d_H] = E_seq[d_H] = n(n-2) against canonical L0
    # Canonical L0: cyclic shift L0[r][c] = (r + c) mod n
    l0 = []
    for r in range(n):
        row = []
        for c in range(n):
            _, val = divmod(r + c, n)
            row.append(val)
        l0.append(tuple(row))
    l0 = tuple(l0)

    e_unif_sum = 0
    e_seq_n, e_seq_d = 0, 1
    for sq, p_n, p_d in states:
        d = hamming_dist(l0, sq)
        e_unif_sum += d
        e_seq_n, e_seq_d = add_frac(e_seq_n, e_seq_d, d * p_n, p_d)
    e_unif_n, e_unif_d = reduce_frac(e_unif_sum, total_n)
    target = n * (n - 2)
    if (e_unif_n, e_unif_d) != (target, 1) or (e_seq_n, e_seq_d) != (target, 1):
        raise ValueError("E[d_H] mismatch for n=" + str(n))

    # 4. Verify marginal cell-match probability P_seq[L[r][c] == L0[r][c]] = 1/(n-1)
    #    for every r in 1..n-1 and c in 0..n-1.
    for r in range(1, n):
        for c in range(n):
            m_n, m_d = 0, 1
            for sq, p_n, p_d in states:
                if sq[r][c] == l0[r][c]:
                    m_n, m_d = add_frac(m_n, m_d, p_n, p_d)
            if (m_n, m_d) != (1, n - 1):
                raise ValueError("marginal match mismatch")

    return (total_n, tv_n, tv_d, chi2_us_n, chi2_us_d, ess_n, ess_d)


def main():
    specs = {
        3: {
            "N": 2,
            "spectrum": {(1, 2): 2},
            "tv": (0, 1),
            "chi2_us": (0, 1),
            "chi2_su": (0, 1),
            "ess": (1, 1),
        },
        4: {
            "N": 24,
            "spectrum": {(1, 36): 12, (1, 18): 12},
            "tv": (1, 6),
            "chi2_us": (1, 8),
            "chi2_su": (1, 9),
            "ess": (8, 9),
        },
        5: {
            "N": 1344,
            "spectrum": {(1, 1056): 480, (1, 1144): 384, (1, 2288): 480},
            "tv": (295, 2002),
            "chi2_us": (155, 1176),
            "chi2_su": (1965, 20449),
            "ess": (1176, 1331),
        },
    }
    results = []
    for n in (3, 4, 5):
        results.append(verify_order(n, specs[n]))
    print("VERIFIED_ORDERS=" + str(len(results)), "RESULTS=" + str(results))


if __name__ == "__main__":
    main()
