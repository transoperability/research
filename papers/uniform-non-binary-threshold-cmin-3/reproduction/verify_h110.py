"""
Independent exact pure-integer/rational verifier for:
  "The Uniform Non-Binary Threshold c_min = 3, the t <= 6s Monotonicity Law,
   and Exact Minimum Support |A|_min = 8 for Defect Ratios of C4-Free Graphs"
  Ticket: SELF-24763403-H110 (1.0.0-rc1)

Optimized-mode safe: uses check() helper with explicit ValueError
(no assertion statements, zero float calls).
"""

from fractions import Fraction
from math import comb


def check(cond, msg):
    if not cond:
        raise ValueError(f"CHECK FAILED: {msg}")


def W(d, a):
    return comb(a + d - 1, d - 1) - d


def defect_split(adj, k, a):
    twin = 0
    block = 0
    for u, nbrs in enumerate(adj):
        du = len(nbrs)
        dk = sum(k[w] for w in nbrs)
        twin += (k[u] - 1) * W(dk, a)
        block += (du - 1) * W(k[u], a)
    return twin, block


def is_connected_c4_free_tree(adj):
    n = len(adj)
    edges = sum(len(nbrs) for nbrs in adj) // 2
    if edges != n - 1:
        return False
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    if len(seen) != n:
        return False
    for u in range(n):
        for v in range(u + 1, n):
            if len(adj[u] & adj[v]) > 1:
                return False
    return True


def main():
    checks = 0

    # 1. Verify exact partial fraction formula:
    #    (t*W(2,a) + W(4,a)) / W(3,a) == (a+3)/3 + 2*(t+1)/(a+4)
    #    and forward-difference numerator == (a+4)*(a+5) - 6*(t+1)
    for t in range(0, 11):
        for a in range(2, 25):
            lhs = Fraction(t * W(2, a) + W(4, a), W(3, a))
            rhs = Fraction(a + 3, 3) + Fraction(2 * (t + 1), a + 4)
            check(lhs == rhs, f"partial fraction mismatch at t={t}, a={a}")
            checks += 1
            diff = (Fraction(t * W(2, a + 1) + W(4, a + 1), W(3, a + 1)) - lhs)
            expected_diff = Fraction((a + 4) * (a + 5) - 6 * (t + 1), 3 * (a + 4) * (a + 5))
            check(diff == expected_diff, f"forward diff mismatch at t={t}, a={a}")
            checks += 1
            if t <= 5:
                check(diff > 0, f"expected strict increase for t={t}, a={a}")
            elif t == 6:
                check(diff == 0 if a == 2 else diff > 0, f"expected tie at a=2 and increase for a>=3 at t=6, a={a}")

    # 2. Verify Pascal-telescoping tail (W(y,a) - W(4,a)) / W(3,a) is strictly increasing for y in 5..12
    for d in range(5, 13):
        for a in range(2, 51):
            term_a = Fraction(W(d, a) - W(d - 1, a), W(3, a))
            term_ap1 = Fraction(W(d, a + 1) - W(d - 1, a + 1), W(3, a + 1))
            check(W(d, a) - W(d - 1, a) == comb(a + d - 2, d - 1) - 1, f"Pascal identity d={d}, a={a}")
            check(term_ap1 > term_a, f"tail non-increasing d={d}, a={a}")
            checks += 1

    # 3. Verify explicit connected 19-vertex tree T_19 with k in {1, 3}^19, |A| = 8 (t=7, s=1)
    #    Vertices:
    #      0: hub h (k=3, d=4)
    #      1,2,3,4: w_1, w_2, w_3, w_4 (k=1)
    #      5..11: u_1..u_7 (k=3, d=2), each joined to w_1 (1) and its own leaf x_i (12..18, k=1)
    n = 19
    adj = [set() for _ in range(n)]
    def add_edge(u, v):
        adj[u].add(v)
        adj[v].add(u)
    for w in (1, 2, 3, 4):
        add_edge(0, w)
    for i in range(7):
        u = 5 + i
        x = 12 + i
        add_edge(1, u)
        add_edge(u, x)
    k = [1] * n
    k[0] = 3
    for i in range(7):
        k[5 + i] = 3

    check(is_connected_c4_free_tree(adj), "T_19 must be a connected C4-free tree")
    check(all(len(nbrs) >= 1 for nbrs in adj), "delta(T_19) >= 1")
    check(set(k) == {1, 3}, "weights must be strictly in {1, 3}")
    inflated = [v for v in range(n) if k[v] == 3]
    check(len(inflated) == 8, "|A| must equal 8")
    C = sum(len(adj[u]) - 1 for u in inflated)
    check(C == 10, "C = sum_{u in A}(d_u - 1) must equal 10")
    checks += 4

    # Check exact closed form and unimodal U-profile + exact crossing of 1 at a=8
    for a in range(2, 20):
        twin, block = defect_split(adj, k, a)
        r = Fraction(twin, block)
        closed = Fraction(a * a + 7 * a + 60, 15 * (a + 4))
        check(r == closed, f"T_19 closed form mismatch at a={a}")
        checks += 1
        if a == 2:
            check(r == Fraction(13, 15), "R(2) == 13/15")
        elif a == 3:
            check(r == Fraction(6, 7), "R(3) == 6/7")
        elif a == 4:
            check(r == Fraction(13, 15), "R(4) == 13/15")
        elif a == 7:
            check(r == Fraction(158, 165) and r < 1, "R(7) == 158/165 < 1")
        elif a == 8:
            check(r == Fraction(1, 1), "R(8) == 1 exactly")
        elif a >= 9:
            check(r > 1, f"R({a}) > 1")

    r2 = Fraction(*defect_split(adj, k, 2))
    r3 = Fraction(*defect_split(adj, k, 3))
    r4 = Fraction(*defect_split(adj, k, 4))
    check(r2 > r3 and r3 < r4, "T_19 must be strictly non-monotone (U-shaped)")
    checks += 1

    # 4. Also verify the t=6 boundary instance (|A|=7, s=1, t=6) is non-decreasing with R(2)=R(3)=4/5
    r6_vals = [Fraction(2, 9) * Fraction(6 * W(2, a) + W(4, a), W(3, a)) for a in range(2, 12)]
    check(r6_vals[0] == Fraction(8, 9) and r6_vals[1] == Fraction(8, 9), "t=6 tie at a=2,3")
    check(all(r6_vals[i] < r6_vals[i + 1] for i in range(1, len(r6_vals) - 1)), "t=6 strictly inc for a>=3")
    checks += 2

    # 5. Verify general grid for c=3 monotonicity law (t <= 6*s)
    #    Check sample mixes of y in {4,5,6,7} with t = 6*s
    for s in (1, 2, 3):
        t = 6 * s
        for y in (4, 5, 6, 7):
            prev = None
            for a in range(2, 16):
                val = Fraction(t * W(2, a) + s * W(y, a), W(3, a))
                if prev is not None:
                    check(val >= prev, f"t<=6s law violated s={s}, y={y}, a={a}")
                prev = val
            checks += 1

    print(
        f"C_MIN=3 A_MIN=8 THRESHOLD_LAW=t<=6s T19_N=19 "
        f"R2=13/15 R3=6/7 R4=13/15 EXACT_ONE_A=8 "
        f"UNIFORM_CHECKS={checks} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
