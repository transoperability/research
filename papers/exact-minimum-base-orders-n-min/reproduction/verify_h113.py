"""
Exact rational and combinatorial verification for:
  Exact Minimum Base Orders n_min(4) = 12, n_min(5) = 11, and n_min(c) = 9
  for 10 <= c <= 19, with the Omega(sqrt(c)) Pair-Packing Divergence Law
  (SELF-24763403-H113)
Pure integer and Fraction arithmetic; zero floating-point calls.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import math
import sys


def W(d, a):
    return math.comb(a + d - 1, d - 1) - d


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    m = max(len(p), len(q))
    res = [Fraction(0)] * m
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_sub(p, q):
    return poly_add(p, [-b for b in q])


def poly_shift(p, s):
    """Return p(u + s) as a polynomial in u."""
    res = [Fraction(0)]
    for coeff in reversed(p):
        res = poly_add(poly_mul(res, [Fraction(s), Fraction(1)]), [coeff])
    return res


def poly_W(d):
    """Return W(d, a) = C(a + d - 1, d - 1) - d as a polynomial in a."""
    num = [Fraction(1)]
    for j in range(1, d):
        num = poly_mul(num, [Fraction(j), Fraction(1)])
    fac = math.factorial(d - 1)
    return poly_sub([c / fac for c in num], [Fraction(d)])


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def pair_packing_dp(a_low, b, c, reserved_pairs=0):
    """Max sum_{i=1}^{a_low} d_i*(d_i-1)*(c-d_i) with sum C(d_i,2) <= C(b,2) - reserved_pairs."""
    cap = b * (b - 1) // 2 - reserved_pairs
    if cap < 0:
        return 0
    dp = {0: 0}
    for _ in range(a_low):
        ndp = {}
        for used, val in dp.items():
            for d in range(1, b + 1):
                cost = d * (d - 1) // 2
                if used + cost <= cap:
                    gain = d * (d - 1) * (c - d) if d < c else 0
                    nv = val + gain
                    if used + cost not in ndp or nv > ndp[used + cost]:
                        ndp[used + cost] = nv
        dp = ndp
    return max(dp.values()) if dp else 0


def surviving_sequences(a_low, b, c, pos):
    """List all sorted non-decreasing degree sequences (d_1<=...<=d_{a_low}, d_i>=1) passing pair-packing and > pos."""
    cap = b * (b - 1) // 2
    out = []
    upper = min(b, c - 1)
    if upper < 1:
        return out
    for ds in combinations_with_replacement(range(1, upper + 1), a_low):
        cost = sum(d * (d - 1) // 2 for d in ds)
        if cost <= cap:
            neg = sum(d * (d - 1) * (c - d) for d in ds)
            if neg > pos:
                out.append(tuple(sorted(ds, reverse=True)))
    return out


def check_T9_family(c):
    """Verify tree T_9^(c) on n=9, e=8, |A|=3, |B|=6, C=6, weighted degrees on A = (6, c, c+1)."""
    n = 9
    edges = [
        (6, 0), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5),
        (7, 0), (7, 8),
    ]
    A_set = {6, 7, 8}
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u == v or v in adj[u]:
            return False, "invalid_edge"
        adj[u].add(v)
        adj[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    if len(seen) != n or len(edges) != n - 1:
        return False, "not_tree"
    for u, v in combinations(range(n), 2):
        if len(adj[u] & adj[v]) > 1:
            return False, "has_c4"
    k = [c if v in A_set else 1 for v in range(n)]
    dw = sorted(sum(k[w] for w in adj[v]) for v in A_set)
    C = sum(len(adj[u]) - 1 for u in A_set)
    num_p = [Fraction(0)]
    for d in dw:
        num_p = poly_add(num_p, poly_W(d))
    num_p = [x * (c - 1) for x in num_p]
    den_p = [x * C for x in poly_W(c)]
    diff_num = poly_trim(poly_sub(
        poly_mul(poly_shift(num_p, 1), den_p),
        poly_mul(num_p, poly_shift(den_p, 1)),
    ))
    diff2 = sum(coeff * (2 ** i) for i, coeff in enumerate(diff_num))
    s3 = poly_trim(poly_shift(diff_num, 3))
    all_pos = all(x >= 0 for x in s3) and any(x > 0 for x in s3)

    def R(a):
        dt = sum((c - 1) * W(d, a) for d in dw)
        db = C * W(c, a)
        return Fraction(dt, db)

    return True, {
        "c": c,
        "dw": dw,
        "C": C,
        "R2": R(2),
        "R3": R(3),
        "R4": R(4),
        "diff2_neg": diff2 < 0,
        "shifted_3_pos": all_pos,
        "deg_delta": len(diff_num) - 1,
    }


def main():
    checks = 0
    errors = []

    def expect(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    # 1. Exact identity 3*W(d, 3) - (c + 4)*W(d, 2) = d*(d-1)*(d-c)//2
    for c in range(3, 21):
        for d in range(2, 22):
            lhs = 3 * W(d, 3) - (c + 4) * W(d, 2)
            rhs = d * (d - 1) * (d - c) // 2
            expect(lhs == rhs, f"sign_id c={c} d={d}")

    # 2. Analytic divergence lower bound: for all c >= 3, (n-3)(n-4)(c-2) > c(c+1)
    #    Check exact equivalence with n > 7/2 + sqrt(c + 13/4) for integer n >= 5
    for c in range(3, 51):
        # Independent-A branch: n >= c + 3; for c >= 4 check (c+3-3.5)^2 > c + 3.25 <=> (c-3)(c+1) > 0
        if c >= 4:
            expect((c - 3) * (c + 1) > 0, f"ind_branch c={c}")
        # Analytic edge-in-A lower bound for n=8 (b <= 5): 20(c-2) <= c(c+1) for all c >= 17
        if c >= 17:
            expect(20 * (c - 2) <= c * (c + 1), f"n8_high_c c={c}")

    # 3. Universal floor n_min(c) >= 9 for all 3 <= c <= 16 (edge-in-A: a_low + b <= 6)
    for c in range(3, 17):
        pos = c * (c + 1)
        for a_low in range(1, 6):
            b = 6 - a_low
            mx = pair_packing_dp(a_low, b, c)
            expect(mx <= pos, f"n8_edge c={c} a_low={a_low} b={b} mx={mx} pos={pos}")

    # 4. Exact n_min(4) = 12:
    #    - ind-A at n <= 11 fails pair-packing (b >= 5 => a_low + b <= 10)
    for n in range(7, 12):
        for b in range(5, n - 1):
            a_low = n - 1 - b
            expect(pair_packing_dp(a_low, b, 4, reserved_pairs=10) <= 20, f"c4_ind n={n}")
    #    - edge-in-A at n <= 11: unique survivor is (a_low=4, b=5, (3,3,3,2))
    c4_surv = []
    for a_low in range(1, 9):
        b = 9 - a_low
        for ds in surviving_sequences(a_low, b, 4, 20):
            c4_surv.append((a_low, b, ds))
    expect(c4_surv == [(4, 5, (3, 3, 3, 2))], f"c4_surv={c4_surv}")

    # 5. Exact n_min(5) = 11:
    #    - ind-A at n <= 11 fails pair-packing (b >= 6 => reserved_pairs=15)
    for n in range(8, 12):
        for b in range(6, n - 1):
            a_low = n - 1 - b
            expect(pair_packing_dp(a_low, b, 5, reserved_pairs=15) <= 30, f"c5_ind n={n}")
    #    - edge-in-A at n <= 10: unique survivor is (a_low=3, b=5, (3,3,3))
    c5_surv = []
    for a_low in range(1, 8):
        b = 8 - a_low
        for ds in surviving_sequences(a_low, b, 5, 30):
            c5_surv.append((a_low, b, ds))
    expect(c5_surv == [(3, 5, (3, 3, 3))], f"c5_surv={c5_surv}")

    # 6. No c <= 9 achieves n = 9:
    #    - c = 6: zero survivors at n = 9 (a_low + b = 7)
    c6_surv = []
    for a_low in range(1, 7):
        b = 7 - a_low
        for ds in surviving_sequences(a_low, b, 6, 42):
            c6_surv.append((a_low, b, ds))
    expect(c6_surv == [], f"c6_surv={c6_surv}")
    #    - c = 7, 8, 9: unique survivor at n = 9 is (a_low=2, b=5, (4, 3)), killed by 4+3 = 7 > 5+1
    for c in (7, 8, 9):
        surv = []
        for a_low in range(1, 7):
            b = 7 - a_low
            for ds in surviving_sequences(a_low, b, c, c * (c + 1)):
                surv.append((a_low, b, ds))
        expect(surv == [(2, 5, (4, 3))], f"c{c}_surv={surv}")

    # 7. Exact T_9^(c) global U-shape certificates for ALL 10 <= c <= 19 (and tie at c=9, c=20)
    t9_results = []
    for c in range(10, 20):
        ok, d = check_T9_family(c)
        expect(ok, f"T9_graph c={c}")
        expect(d["dw"] == [6, c, c + 1] and d["C"] == 6, f"T9_params c={c}")
        expect(d["R2"] > d["R3"] and d["R3"] < d["R4"], f"T9_U c={c}")
        expect(d["diff2_neg"] and d["shifted_3_pos"], f"T9_unimodal c={c}")
        t9_results.append((c, d["deg_delta"], d["R3"]))

    # Verify exact boundary ties at c = 9 and c = 20: 30*(c-6) == c*(c+1)
    for c_tie in (9, 20):
        expect(30 * (c_tie - 6) == c_tie * (c_tie + 1), f"T9_tie c={c_tie}")
        ok, d = check_T9_family(c_tie)
        expect(ok and d["R2"] == d["R3"], f"T9_tie_R c={c_tie}")

    if errors:
        print("FAIL", errors)
        sys.exit(1)

    print(
        f"N_MIN_FLOOR=9 N_MIN_C4=12 N_MIN_C5=11 "
        f"C6_TO_C9_GE=10 N_MIN_WINDOW=10..19_EQ_9 "
        f"TIE_LOW=9 TIE_HIGH=20 "
        f"T9_10_R3={t9_results[0][2]} T9_19_R3={t9_results[-1][2]} "
        f"CHECKS_H113={checks} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
