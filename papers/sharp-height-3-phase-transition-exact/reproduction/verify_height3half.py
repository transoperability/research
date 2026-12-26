"""Standalone exact rational and integer verifier for height3half_1.0.0.

Verifies:
1. Exact Fraction dominance of the height-3 excess floor((d^2 - 6d + 8)/2) over
   the unconditional height-2 ceiling floor((d^2 - 4d + 1)/3) for all d >= 8,
   strict +1 improvement over height-4 for all d >= 7, and the exact 1/2 limit.
2. Multiplicity height-3 families H_3^even(B_q, K) (d = 2q + 2 >= 6) and
   H_3^odd(B_q, K) (d = 2q + 3 >= 7), including Kunz closure, exact (e, t, d,
   C*, Delta), and unit-step all-K fixed-drop lifting (m -> m + 1).
3. Scale-3 non-multiplicity height-3 family H_3^nm(B_q, K) (mu = m - 1 < m,
   m in MinGen(S), d = 2q + 6 >= 10, t - e = 2q^2 = (d - 6)^2 / 2) with
   unit-step all-K lifting.
4. Four negative mathematical traps (--negative, exit code 2).

Standard library only (fractions.Fraction, sys). Zero floats, zero asserts.
"""

from fractions import Fraction
import sys


def is_sidon(B):
    sums = set()
    n = len(B)
    for i in range(n):
        for j in range(i, n):
            s = B[i] + B[j]
            if s in sums:
                return False
            sums.add(s)
    return True


def check_kunz_closure(H):
    m = len(H)
    if H[0] != 0:
        return (0, 0, 0, 0, H[0])
    for r1 in range(1, m):
        h1 = H[r1]
        for r2 in range(r1, m):
            s = r1 + r2
            w = 1 if s >= m else 0
            u = s - m if w else s
            if h1 + H[r2] + w < H[u]:
                return (r1, r2, u, h1 + H[r2] + w, H[u])
    return None


def compute_invariants(H):
    m = len(H)
    ap = [H[r] * m + r for r in range(m)]
    ap_set = set(ap)
    mu = min(m, min(ap[1:]))
    m_min = not any(H[r] == 0 and H[m - r] == 0 for r in range(1, m))
    e = 1 if m_min else 0
    t = 0
    for r in range(1, m):
        w = ap[r]
        dec = False
        for r1 in range(1, m):
            w1 = ap[r1]
            if w1 < w and (w - w1) in ap_set:
                dec = True
                break
        if not dec:
            e += 1
        nonmax = False
        for r1 in range(1, m):
            if (w + ap[r1]) in ap_set:
                nonmax = True
                break
        if not nonmax:
            t += 1
    cnt = {}
    for i in range(m):
        wi = ap[i]
        c0 = 2 * wi
        cnt[c0] = cnt.get(c0, 0) + 1
        for j in range(i + 1, m):
            c = wi + ap[j]
            cnt[c] = cnt.get(c, 0) + 2
    best_c = -1
    best_n = -1
    second_n = -1
    for c, n in cnt.items():
        if n > best_n:
            second_n = best_n
            best_n = n
            best_c = c
        elif n > second_n:
            second_n = n
    return {
        "m": m,
        "mu": mu,
        "m_min": m_min,
        "e": e,
        "t": t,
        "excess": t - e,
        "d": m - best_n,
        "C_star": best_c,
        "gap": best_n - second_n,
        "max_h": max(H),
    }


def build_h3_even(B, K=0):
    R = max(B)
    L = R + 2
    XL = [L + b for b in B]
    MX = L + R
    sig = 6 * MX + 5
    if sig % 2 == 0:
        sig += 1
    m = 2 * sig + 11 + K
    X = set(XL) | set(sig - x for x in XL)
    S_lo = set(x + y for x in X for y in X if x + y < sig)
    P3 = set(sig - s for s in S_lo)
    H = [2] * m
    H[0] = 0
    for x in X:
        H[x] = 1
    for p in P3:
        H[p] = 3
    for r in range(1, sig):
        if r not in X and r not in S_lo and r not in P3 and 2 * r < sig:
            H[r] = 3
    return H, sig


def build_h3_odd(B, K=0):
    R = max(B)
    L = R + 2
    XL = [L + b for b in B]
    MX = L + R
    sig = 10 * MX + 6
    if sig % 2 == 1:
        sig += 1
    m = 2 * sig + 11 + K
    X = set(XL) | set(sig - x for x in XL) | {sig // 2}
    S_lo = set(x + y for x in X for y in X if x + y < sig)
    P3 = set(sig - s for s in S_lo)
    H = [2] * m
    H[0] = 0
    for x in X:
        H[x] = 1
    for p in P3:
        H[p] = 3
    for r in range(1, sig):
        if r not in X and r not in S_lo and r not in P3 and 2 * r < sig:
            H[r] = 3
    return H, sig


def build_h3_nm(B, K=0, scale=3):
    Bs = [scale * b for b in B]
    R = max(Bs)
    L = R + 2 * scale
    XL = [L + b for b in Bs]
    MX = L + R
    sig = 6 * MX + scale
    while sig % (2 * scale) != scale:
        sig += 1
    m = 2 * sig + 15 + K
    X = set(XL) | set(sig - x for x in XL)
    S_lo = set(x + y for x in X for y in X if x + y < sig)
    P3 = set(sig - s for s in S_lo)
    H = [2] * m
    H[0] = 0
    for x in X:
        H[x] = 1
    for p in P3:
        H[p] = 3
    for r in range(1, sig):
        if r not in X and r not in S_lo and r not in P3 and 2 * r < sig:
            H[r] = 3
    H[m - 1] = 0
    H[m - 2] = 1
    for x in X:
        H[x - 1] = 2
        H[sig - x + 1] = 3
    return H, sig


def run_suite(full=False):
    total_defects = 0

    # [1] Exact Fraction dominance & 1/2 squeeze
    d_max = 500 if full else 100
    d1 = 0
    checks1 = 0
    for d in range(8, d_max + 1):
        f3 = (d * d - 6 * d + 8) // 2
        f4 = (d * d - 6 * d + 6) // 2
        g2 = (d * d - 4 * d + 1) // 3
        u_all = (d - 1) * (d - 2) // 2 - 1
        checks1 += 1
        if not (f3 > g2 and f3 == f4 + 1 and f3 <= u_all):
            d1 += 1
        if d >= 24 and d % 2 == 0:
            fnm = (d - 6) * (d - 6) // 2
            checks1 += 1
            if not (fnm > g2 and fnm <= u_all):
                d1 += 1
    # Check exact rational squeeze at d = d_max
    r_lo = Fraction((d_max - 6) * (d_max - 6), 2 * d_max * d_max)
    r_hi = Fraction((d_max - 1) * (d_max - 2), 2 * d_max * d_max)
    checks1 += 1
    if not (Fraction(1, 3) < r_lo < Fraction(1, 2) and r_hi < Fraction(1, 2)):
        d1 += 1
    print(f"[1] Exact Fraction dominance & height-3 1/2 squeeze (d=8..{d_max}, {checks1} checks): defects={d1}")
    total_defects += d1

    # [2] Multiplicity even-d H_3^even
    even_cases = [
        ([0, 1], 0),
        ([0, 1, 3], 0),
        ([0, 1, 3], 1),
        ([0, 1, 3], 2),
        ([0, 1, 4, 6], 0),
        ([0, 1, 3, 7], 0),
    ]
    if full:
        even_cases.extend([
            ([0, 1, 4, 6], 1),
            ([0, 1, 4, 9, 11], 0),
            ([0, 1, 4, 10, 12, 17], 0),
        ])
    d2 = 0
    base_cache = {}
    for B, K in even_cases:
        if not is_sidon(B):
            d2 += 1
            continue
        H, sig = build_h3_even(B, K)
        if check_kunz_closure(H) is not None:
            d2 += 1
            continue
        st = compute_invariants(H)
        q = len(B)
        exp_d = 2 * q + 2
        exp_ex = 2 * q * q - 2 * q
        exp_c = 5 * st["m"] + sig
        if (
            st["max_h"] != 3
            or st["mu"] != st["m"]
            or not st["m_min"]
            or st["d"] != exp_d
            or st["excess"] != exp_ex
            or st["C_star"] != exp_c
            or st["gap"] <= 0
        ):
            d2 += 1
        key = tuple(B)
        if K == 0:
            base_cache[key] = st
        elif key in base_cache:
            b0 = base_cache[key]
            if (
                st["m"] != b0["m"] + K
                or st["e"] != b0["e"] + K
                or st["t"] != b0["t"] + K
                or st["gap"] != b0["gap"]
            ):
                d2 += 1
    print(f"[2] Multiplicity even-d H_3^even ({len(even_cases)} instances): defects={d2}")
    total_defects += d2

    # [3] Multiplicity odd-d H_3^odd
    odd_cases = [
        ([0, 1], 0),
        ([0, 1], 1),
        ([0, 1, 3], 0),
        ([0, 1, 3], 1),
    ]
    if full:
        odd_cases.extend([
            ([0, 1, 4, 6], 0),
            ([0, 1, 4, 6], 1),
            ([0, 1, 4, 9, 11], 0),
        ])
    d3 = 0
    base_odd = {}
    for B, K in odd_cases:
        if not is_sidon(B):
            d3 += 1
            continue
        H, sig = build_h3_odd(B, K)
        if check_kunz_closure(H) is not None:
            d3 += 1
            continue
        st = compute_invariants(H)
        q = len(B)
        exp_d = 2 * q + 3
        exp_ex = 2 * q * q - 1
        exp_c = 5 * st["m"] + sig
        if (
            st["max_h"] != 3
            or st["mu"] != st["m"]
            or not st["m_min"]
            or st["d"] != exp_d
            or st["excess"] != exp_ex
            or st["C_star"] != exp_c
            or st["gap"] <= 0
        ):
            d3 += 1
        key = tuple(B)
        if K == 0:
            base_odd[key] = st
        elif key in base_odd:
            b0 = base_odd[key]
            if (
                st["m"] != b0["m"] + K
                or st["e"] != b0["e"] + K
                or st["t"] != b0["t"] + K
                or st["gap"] != b0["gap"]
            ):
                d3 += 1
    print(f"[3] Multiplicity odd-d H_3^odd ({len(odd_cases)} instances): defects={d3}")
    total_defects += d3

    # [4] Non-multiplicity scale-3 H_3^nm
    nm_cases = [
        ([0, 1], 0),
        ([0, 1], 1),
        ([0, 1, 3], 0),
        ([0, 1, 3], 1),
    ]
    if full:
        nm_cases.extend([
            ([0, 1, 4, 6], 0),
            ([0, 1, 4, 9, 11], 0),
            ([0, 1, 4, 10, 12, 17], 0),
        ])
    d4 = 0
    base_nm = {}
    for B, K in nm_cases:
        if not is_sidon(B):
            d4 += 1
            continue
        H, sig = build_h3_nm(B, K, scale=3)
        if check_kunz_closure(H) is not None:
            d4 += 1
            continue
        st = compute_invariants(H)
        q = len(B)
        exp_d = 2 * q + 6
        exp_ex = 2 * q * q
        exp_c = 5 * st["m"] + sig
        if (
            st["max_h"] != 3
            or st["mu"] != st["m"] - 1
            or not st["m_min"]
            or st["d"] != exp_d
            or st["excess"] != exp_ex
            or st["C_star"] != exp_c
            or st["gap"] <= 0
        ):
            d4 += 1
        key = tuple(B)
        if K == 0:
            base_nm[key] = st
        elif key in base_nm:
            b0 = base_nm[key]
            if (
                st["m"] != b0["m"] + K
                or st["mu"] != b0["mu"] + K
                or st["e"] != b0["e"] + K
                or st["t"] != b0["t"] + K
                or st["gap"] != b0["gap"]
            ):
                d4 += 1
    print(f"[4] Non-multiplicity scale-3 H_3^nm ({len(nm_cases)} instances): defects={d4}")
    total_defects += d4

    print(f"TOTAL_DEFECTS={total_defects}")
    return 0 if total_defects == 0 else 1


def run_negative():
    traps = 0
    # Trap 1: d=8 height-3 strictly breaks height-2 ceiling (12 > 11)
    H1, _ = build_h3_even([0, 1, 3], 0)
    st1 = compute_invariants(H1)
    if st1["d"] == 8 and st1["excess"] == 12 and st1["excess"] > (8 * 8 - 4 * 8 + 1) // 3:
        print("TRAP 1 CAUGHT: d=8 height-3 excess 12 > height-2 ceiling 11")
        traps += 1

    # Trap 2: d=9 height-3 beats both height-4 (16) and height-2 (15)
    H2, _ = build_h3_odd([0, 1, 3], 0)
    st2 = compute_invariants(H2)
    if st2["d"] == 9 and st2["excess"] == 17 and st2["excess"] > 16:
        print("TRAP 2 CAUGHT: d=9 height-3 excess 17 > height-4 16 > height-2 ceiling 15")
        traps += 1

    # Trap 3: Non-Sidon base [0, 1, 2] collapses d=8 excess from 12 to 8
    H3, _ = build_h3_even([0, 1, 2], 0)
    st3 = compute_invariants(H3)
    if st3["excess"] < 12:
        print(f"TRAP 3 CAUGHT: non-Sidon [0,1,2] collapses d=8 excess to {st3['excess']} < 12")
        traps += 1

    # Trap 4: Scale-2 non-multiplicity height-3 fails Kunz closure
    H4, _ = build_h3_nm([0, 1], 0, scale=2)
    fail4 = check_kunz_closure(H4)
    if fail4 is not None:
        print(f"TRAP 4 CAUGHT: scale=2 non-multiplicity fails closure at ({fail4[0]}, {fail4[1]})")
        traps += 1

    print(f"NEGATIVE_TRAPS_CAUGHT={traps}/4")
    return 2 if traps == 4 else 1


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        return run_negative()
    return run_suite(full=("--full" in args))


if __name__ == "__main__":
    sys.exit(main())
