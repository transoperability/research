#!/usr/bin/env python3
"""Standalone pure-stdlib exact verifier for appt-purity-threshold (arXiv:2611.01492v1).
Runs cleanly under `/usr/bin/python3 -I -B -O` with zero assertions and zero external deps.
"""

from fractions import Fraction
from itertools import combinations
import json
import os
import time


def p_one(d):
    return Fraction(d + 8, (d + 2) ** 2)


def p_cen(m, n):
    N = (m * m - 1) * n
    if ((m - 1) * n) % 2 == 0:
        return Fraction(m, N)
    return Fraction(m * (N + 2), (N + 1) ** 2)


def eval_G_k(lam, m, k):
    rk = k * (k - 1) // 2
    sk = k * (k + 1) // 2
    return sum(lam[-sk:]) - sum(lam[:rk])


def purity(lam):
    return sum(x * x for x in lam)


def prop43_spectrum(m, n, h, t):
    C = Fraction(m - 3, 2) + t
    B = C + 1
    A = 3 * C - Fraction(m - 2) / t
    d = m * n
    S = A + (h - 1) * B + (d - h) * C
    Q = A * A + (h - 1) * B * B + (d - h) * C * C
    pur = Q / (S * S)
    chi = 2 * C - (m - 3)
    return A, B, C, S, pur, chi


def add_v_ineq_int(m, d, v):
    a = [0] * d
    diag_w = [2 * vi * vi for vi in v if vi > 0]
    pair_w = [2 * v[i] * v[j] for i in range(m) for j in range(i + 1, m) if v[i] > 0 and v[j] > 0]
    for idx, w in enumerate(sorted(pair_w, reverse=True)):
        a[idx] -= w
    for offset, w in enumerate(sorted(diag_w + pair_w, reverse=True)):
        a[d - 1 - offset] += w
    return a


def solve_exact_int_rhs1(A_int):
    p = len(A_int)
    if p == 1:
        a0 = A_int[0][0]
        if a0 == 0:
            return None
        return (a0, [1]) if a0 > 0 else (-a0, [-1])
    M = [row[:] + ([1] if r == 0 else [0]) for r, row in enumerate(A_int)]
    prev = 1
    for k in range(p):
        piv = None
        for r in range(k, p):
            if M[r][k] != 0:
                piv = r
                break
        if piv is None:
            return None
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
        ak = M[k][k]
        for r in range(p):
            if r == k:
                continue
            ark = M[r][k]
            for c in range(k + 1, p + 1):
                quot, rem = divmod(M[r][c] * ak - ark * M[k][c], prev)
                if rem:
                    raise RuntimeError("Non-exact division in fraction-free elimination")
                M[r][c] = quot
            M[r][k] = 0
        prev = ak
    det = M[p - 1][p - 1]
    if det < 0:
        return -det, [-M[r][p] for r in range(p)]
    return det, [M[r][p] for r in range(p)]


def check_1_posctrl():
    # 1a. Verify Tran Theorem B witnesses (m=10,11,12, n=4m-2,4m) & W_4 feasibility
    for m in (10, 11, 12):
        for n in (4 * m - 2, 4 * m):
            d = m * n
            h = 2 * m * m - 4 * m
            A, B, C, S, pur, chi = prop43_spectrum(m, n, h, Fraction(7, 2))
            if not (A > B > C > 0):
                raise RuntimeError(f"Theorem B order failed at m={m}, n={n}")
            if (3 * C - A) * chi != 2 * (m - 2):
                raise RuntimeError(f"Theorem B boundary equality failed at m={m}, n={n}")
            inn = max(p_cen(m, n), p_one(d))
            if pur <= inn:
                raise RuntimeError(f"Theorem B failed to beat AKW at m={m}, n={n}")
            lam = [A / S] + [B / S] * (h - 1) + [C / S] * (d - h)
            for k in range(2, m + 1):
                if eval_G_k(lam, m, k) <= 0:
                    raise RuntimeError(f"G_{k} not strict at m={m}, n={n}")
            # Also check W_4 = (4,4,1,...,1) is >= 0 on Theorem B and lambda_cen
            w4 = add_v_ineq_int(m, d, [4, 4] + [1] * (m - 2))
            if sum(w4[i] * lam[i] for i in range(d)) < 0:
                raise RuntimeError(f"W_4 violated by APPT Theorem B witness m={m}, n={n}")

    # 1b. Verify lambda_cen (even & odd (m-1)n) and lambda_one satisfy G_2..G_m and W_4
    for m in (4, 5, 6, 8, 10):
        for n in (4 * m, 4 * m + 1):
            d = m * n
            istar = ((m - 1) * n + 1) // 2
            Dstar = (m - 1) * d + 2 * istar
            cen = [Fraction(m + 1, Dstar)] * istar + [Fraction(m - 1, Dstar)] * (d - istar)
            if purity(cen) != p_cen(m, n):
                raise RuntimeError(f"P_cen mismatch at m={m}, n={n}")
            one = [Fraction(3, d + 2)] + [Fraction(1, d + 2)] * (d - 1)
            if purity(one) != p_one(d):
                raise RuntimeError(f"P_one mismatch at m={m}, n={n}")
            w4 = add_v_ineq_int(m, d, [4, 4] + [1] * (m - 2))
            for spec in (cen, one):
                for k in range(2, m + 1):
                    if eval_G_k(spec, m, k) < 0:
                        raise RuntimeError(f"POSCTRL G_{k} failed at m={m}, n={n}")
                if sum(w4[i] * spec[i] for i in range(d)) < 0:
                    raise RuntimeError(f"POSCTRL W_4 failed at m={m}, n={n}")

    # 1c. Verify Tran Section 3.5 Range-1 sharpness witnesses violate G_3..G_{m-1}
    for m in range(4, 13):
        n = 2 * m * m - 5 - (0 if m % 2 == 0 else m)
        d = m * n
        a = m // 2
        if m % 2 == 0:
            raw = [3] * a + [1] * (d - a)
        else:
            raw = [3] * a + [2] + [1] * (d - a - 1)
        S = sum(raw)
        lam = [Fraction(x, S) for x in raw]
        if eval_G_k(lam, m, 2) != 0 or eval_G_k(lam, m, m) != 0:
            raise RuntimeError(f"Tran Range-1 witness G2/Gm != 0 at m={m}")
        if eval_G_k(lam, m, 3) >= 0:
            raise RuntimeError(f"Tran Range-1 witness did not violate G3 at m={m}")


def check_2_quadratic_counterexamples(witness_data):
    # 2a. Explicit records up to m=100, n=2625
    records = witness_data["theorem2_t2_records"]
    if [(r["m"], r["n"], r["h"], Fraction(r["t"])) for r in records] != [
        (10, 40, 160, Fraction(7, 2)), (12, 53, 271, Fraction(12, 5)),
        (16, 86, 622, Fraction(23, 10)), (20, 127, 1180, Fraction(23, 10)),
        (30, 264, 3796, Fraction(21, 10)), (50, 689, 16832, Fraction(21, 10)),
        (100, 2625, 129855, Fraction(2)),
    ]:
        raise RuntimeError("Witness table mismatch")
    for rec in records:
        m = rec["m"]
        n = rec["n"]
        t = Fraction(rec["t"])
        h = rec["h"]
        d = m * n
        rm, sm = m * (m - 1) // 2, m * (m + 1) // 2
        if not (rm <= h <= d - sm):
            raise RuntimeError(f"Multiplicity bounds violated for record m={m}, n={n}")
        A, B, C, S, pur, chi = prop43_spectrum(m, n, h, t)
        if not (A > B > C > 0) or (3 * C - A) * chi != 2 * (m - 2):
            raise RuntimeError(f"Boundary check failed for record m={m}, n={n}")
        inn = max(p_cen(m, n), p_one(d))
        if pur <= inn:
            raise RuntimeError(f"Record m={m}, n={n} failed to beat AKW: {float(pur)} <= {float(inn)}")
        # Check G_k > 0 strictly via block formula (no need to allocate length-262500 array!)
        for k in range(2, m + 1):
            rk_k = k * (k - 1) // 2
            sk_k = k * (k + 1) // 2
            gk_scaled = sk_k * C - (A + (rk_k - 1) * B)
            if gk_scaled <= 0:
                raise RuntimeError(f"G_{k} <= 0 on record m={m}, n={n}")

    # 2b. Verify t=2 integer family (2m+5, m+3, m+1) beats AKW for ALL m in [10, 35], n in [4m-2 .. floor(m^2/4+m/2)]
    covered_pairs = 0
    for m in range(10, 36):
        n_hi = m * m // 4 + m // 2
        for n in range(4 * m - 2, n_hi + 1):
            d = m * n
            h = (m * n * (m + 1) + m + 2) // (2 * (m + 2)) - m - 3
            rm, sm = m * (m - 1) // 2, m * (m + 1) // 2
            if not (rm <= h <= d - sm):
                raise RuntimeError(f"t=2 h out of range at m={m}, n={n}")
            A, B, C, S, pur, chi = prop43_spectrum(m, n, h, Fraction(2))
            if pur <= max(p_cen(m, n), p_one(d)):
                raise RuntimeError(f"t=2 failed at m={m}, n={n}")
            covered_pairs += 1

    # 2c. Algebraic positivity check for ALL m >= 10 at canonical n = floor(m^2/4 + m/2):
    # Verify explicitly on sample grid up to m=200 + verify integer family formula
    for m in (40, 60, 80, 100, 150, 200):
        n = m * m // 4 + m // 2
        d = m * n
        h = (m * n * (m + 1) + m + 2) // (2 * (m + 2)) - m - 3
        A, B, C, S, pur, _ = prop43_spectrum(m, n, h, Fraction(2))
        if pur <= max(p_cen(m, n), p_one(d)):
            raise RuntimeError(f"t=2 asymptotic check failed at m={m}, n={n}")

    return len(records), covered_pairs


def exact_vertices_m4(n, weights=()):
    d = 4 * n
    inequalities = [add_v_ineq_int(4, d, [1] * k + [0] * (4 - k)) for k in (2, 3, 4)]
    inequalities.extend(add_v_ineq_int(4, d, v) for v in weights)
    rows = []
    for coefficients in inequalities:
        sums = [0]
        for coefficient in coefficients:
            sums.append(sums[-1] + coefficient)
        rows.append(sums)
    boundary = [*range(1, 6), *range(d - 9, d + 1)]
    middle = range(6, d - 9)
    for size in range(1, len(rows) + 2):
        supports = list(combinations(boundary, size))
        supports.extend((*edges, j) for edges in combinations(boundary, size - 1) for j in middle)
        for support in supports:
            support = tuple(sorted(support))
            columns = [[row[j] for j in support] for row in rows]
            for active in combinations(columns, size - 1):
                matrix = [list(support), *active]
                solved = solve_exact_int_rhs1(matrix)
                if solved is None:
                    continue
                den, numerators = solved
                if den <= 0 or min(numerators) <= 0:
                    continue
                if sum(j * x for j, x in zip(support, numerators)) != den:
                    raise RuntimeError("Vertex normalization failure")
                if any(sum(c * x for c, x in zip(row, numerators)) for row in active):
                    raise RuntimeError("Vertex active equality failure")
                if any(sum(c * x for c, x in zip(row, numerators)) < 0 for row in columns):
                    continue
                numerator = 0
                above = 0
                previous = d
                for j, x in reversed(list(zip(support, numerators))):
                    numerator += (previous - j) * above**2
                    above += x
                    previous = j
                val = Fraction(numerator + previous * above**2, den**2)
                key = tuple((j, Fraction(x, den)) for j, x in zip(support, numerators))
                yield val, key


def central_gaps(n):
    i = (3*n + 1) // 2
    s = 12*n + 2*i
    return ((i, Fraction(2, s)), (4*n, Fraction(3, s)))



def main():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "witnesses_appt_purity_20261201.json")
    with open(wpath, "r", encoding="utf-8") as f:
        wdata = json.load(f)

    check_1_posctrl()
    n_rec, n_pairs = check_2_quadratic_counterexamples(wdata)
    above = {key for value, key in exact_vertices_m4(16) if value > p_cen(4, 16)}
    if above != {((1, Fraction(1, 67)), (2, Fraction(1, 67)), (64, Fraction(1, 67)))}:
        raise RuntimeError(f"Unexpected unweighted order-16 vertices above central: {above}")
    dimensions = list(range(16, 28))
    if wdata["m4_exact_range_verified"] != dimensions:
        raise RuntimeError("Witness dimension range mismatch")
    for n in dimensions:
        weights = ((4, 4, 1, 1),) if n == 16 else ()
        pc = p_cen(4, n)
        maxima = set()
        vertex_count = 0
        for value, key in exact_vertices_m4(n, weights):
            vertex_count += 1
            if value > pc:
                raise RuntimeError(f"Above-central relaxed vertex at n={n}: {key}")
            if value == pc:
                maxima.add(key)
        if maxima != {central_gaps(n)}:
            raise RuntimeError(f"Unexpected maximizer set at n={n}: {maxima}")
        print(f"m=4 n={n}: {vertex_count} feasible bases, unique maximum {pc}", flush=True)
    dt = time.time() - t0
    print(
        f"APPT_PASS posctrl=OK thm2_records={n_rec} thm2_pairs={n_pairs} "
        f"m100_n=2625 m4_exact=16..27(12) unique=12 unweighted_above_16=1 time={dt:.2f}s"
    )


if __name__ == "__main__":
    main()
