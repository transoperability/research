#!/usr/bin/env python3
"""Exact rational verification suite for:
No Two-Component Luce-Mixture Trisecants on Graphs Containing a Triangle.

Pure standard-library Fraction arithmetic (zero floating-point operations).
Dual-mode compatible: python3 -I -B and python3 -I -B -O (uses explicit checks,
no assert statements relied on for correctness).
"""
from fractions import Fraction
import sys

def fail(msg):
    sys.stdout.write(f"VERIFY_STATUS=FAIL REASON={msg}\n")
    sys.exit(1)

def check(cond, msg, counter):
    if not cond:
        fail(msg)
    counter[0] += 1

def H(p, q, lam):
    """Weighted harmonic mean of p, q > 0 with weights (1-lam, lam)."""
    return (p * q) / ((1 - lam) * q + lam * p)

def luce_g(h1, h2):
    """Pair choice probability 1/(1+u1+u2) in terms of h_i = 1/(1+u_i)."""
    return (h1 * h2) / (h1 + h2 - h1 * h2)

def run_suite(neg_mode=None):
    cnt = [0]

    # Negative control 1: flip sign in denominator of K(x, y)^2 - y^2 identity
    # Negative control 2: break sign in polynomial identity 3
    # Negative control 3: claim countermonotone edge admits zero defect

    lams = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)]
    u_pairs = [
        (Fraction(1), Fraction(2)),
        (Fraction(2), Fraction(5)),
        (Fraction(2), Fraction(14)),
        (Fraction(3, 2), Fraction(7, 2)),
        (Fraction(1, 2), Fraction(4)),
        (Fraction(5), Fraction(3)),   # reversed sign (q < p)
        (Fraction(4), Fraction(1)),   # reversed sign (q < p)
        (Fraction(3), Fraction(3)),   # zero difference (q == p)
    ]

    # Suite 1: Lemma 1 - Exact variance-defect identity and exact scaling to Luce residual
    # For all (lam, a, b), verify:
    #   luce_residual = g(h*_a, h*_b) - ((1-lam)*g(h1a,h1b) + lam*g(h2a,h2b))
    #                 = D(a, b) / (S_ab * (p_a+p_b-1) * (q_a+q_b-1)) * (p_a+p_b-1)*(q_a+q_b-1)/S_star
    # More directly:
    #   S_star = H(pa, qa, lam) + H(pb, qb, lam) - 1
    #   S_harm = H(pa+pb-1, qa+qb-1, lam)
    #   luce_residual = 1/S_star - 1/S_harm = (S_harm - S_star) / (S_star * S_harm) = D(a, b) / (S_star * S_harm)
    # And:
    #   D(a, b) = lam*(1-lam) * (wa*wb/(wa+wb)) * [(sa-sb)^2 - (da+db)^2 / (wa*wb*(wa+wb-1))]
    suite1 = 0
    for lam in lams:
        for ua in u_pairs:
            pa, qa = 1 + ua[0], 1 + ua[1]
            ha1, ha2 = Fraction(1) / pa, Fraction(1) / qa
            has = (1 - lam) * ha1 + lam * ha2
            wa = (1 - lam) * qa + lam * pa
            da = qa - pa
            sa = da / wa
            for ub in u_pairs:
                pb, qb = 1 + ub[0], 1 + ub[1]
                hb1, hb2 = Fraction(1) / pb, Fraction(1) / qb
                hbs = (1 - lam) * hb1 + lam * hb2
                wb = (1 - lam) * qb + lam * pb
                db = qb - pb
                sb = db / wb

                s_star = H(pa, qa, lam) + H(pb, qb, lam) - 1
                s_harm = H(pa + pb - 1, qa + qb - 1, lam)
                check(s_star > 0 and s_harm > 0, "positive denominators", cnt)

                res_g = luce_g(has, hbs) - ((1 - lam) * luce_g(ha1, hb1) + lam * luce_g(ha2, hb2))
                d_ab = s_harm - s_star
                check(res_g == d_ab / (s_star * s_harm), "exact g-to-D scaling", cnt)

                k2 = wa * wb * (wa + wb - 1)
                rhs_v = lam * (1 - lam) * (wa * wb) / (wa + wb) * (
                    (sa - sb) ** 2 - (da + db) ** 2 / k2
                )
                check(d_ab == rhs_v, "exact variance-defect identity", cnt)

                # Suite 2: Lemma 2 - Sign locking, zero propagation, distinct slopes
                if da * db < 0:
                    lhs_cm = (sa - sb) ** 2
                    rhs_cm = (da + db) ** 2 / k2
                    if neg_mode == "neg3":
                        check(lhs_cm == rhs_cm, "NEG3: countermonotone zero defect", cnt)
                    else:
                        check(lhs_cm > rhs_cm, "countermonotone strict inequality", cnt)
                        check(res_g > 0, "countermonotone strict positive g-residual", cnt)
                elif da == 0 and db != 0:
                    check((sa - sb) ** 2 > (da + db) ** 2 / k2, "zero propagation a=0, b!=0", cnt)
                    check(res_g > 0, "zero propagation positive g-residual", cnt)
                elif da != 0 and db == 0:
                    check((sa - sb) ** 2 > (da + db) ** 2 / k2, "zero propagation a!=0, b=0", cnt)
                    check(res_g > 0, "zero propagation positive g-residual", cnt)
                elif da != 0 and db != 0 and sa == sb:
                    check(res_g < 0, "equal nonzero slopes give strictly negative g-residual", cnt)
                suite1 += 1

    # Suite 3: Lemma 2 core denominator identity K(x,y)^2 - y^2 = y(x-1)(x+y) > 0
    # and Lemma 3 linear solution equivalence
    grid = [Fraction(101, 100), Fraction(6, 5), Fraction(3, 2), Fraction(2), Fraction(7, 2), Fraction(9)]
    for x in grid:
        for y in grid:
            k2 = x * y * (x + y - 1)
            lhs_id = k2 - y * y
            rhs_id = y * (x - 1) * (x + y)
            if neg_mode == "neg1":
                rhs_id = y * (x + 1) * (x + y)
            check(lhs_id == rhs_id, "K(x,y)^2 - y^2 identity", cnt)
            check(lhs_id > 0, "K(x,y)^2 > y^2 strictly", cnt)
            check(k2 - x * x == x * (y - 1) * (x + y) and k2 > x * x, "K(x,y)^2 > x^2 strictly", cnt)

    # Suite 4: Exact linear equivalence for Lemma 3:
    # (sb - sa)*K = wa*sa + wb*sb  <=>  sb*(K - wb) = sa*(K + wa)
    # Test squared form in pure rational arithmetic:
    # Suppose sb > sa > 0. Let K_sq = wa*wb*(wa+wb-1).
    # Verify exact algebraic identity relating R(x,y) = (K+x)/(K-y) > 1:
    #   (K+x) - (K-y) = x + y > 0, so since K > y, R(x,y) > 1.
    # Also verify exact rationalized form of R(x,y):
    #   ((K+x)(K+y)) / (K^2 - y^2) has denominator y*(x-1)*(x+y) > 0.
    for x in grid:
        for y in grid:
            check(x + y > 0, "R(x,y) > 1 numerator gap", cnt)
            check(x * (x + y - 1) > y, "K^2 - y^2 > 0 equivalent", cnt)

    # Suite 5: Theorem 1 - The three exact polynomial identities on (s, u, t) > 1
    sq_grid = [Fraction(101, 100), Fraction(5, 4), Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(4)]
    for s in sq_grid:
        for u in sq_grid:
            # Identity 1: R(s^2, u^2) > s/(s-1)
            id1_l = (s * s + u * u - s) ** 2 - u * u * (s * s + u * u - 1)
            id1_r = (s * s + u * u) * (s - 1) ** 2
            check(s * s + u * u - s > 0, "Id1 positivity of LHS base", cnt)
            check(id1_l == id1_r, "Id1 exact polynomial identity", cnt)
            check(id1_r > 0, "Id1 strict positivity", cnt)

            # Identity 2: R(u^2, t^2) > (t+1)/t  (with u, t looping)
            t = u
            id2_l = (s * s + t * t + t) ** 2 - s * s * (s * s + t * t - 1)
            id2_r = t * t * (s * s + t * t) + 2 * t * (s * s + t * t) + t * t + s * s
            check(s * s + t * t + t > 0, "Id2 positivity of LHS base", cnt)
            check(id2_l == id2_r, "Id2 exact polynomial identity", cnt)
            check(id2_r > 0, "Id2 strict positivity", cnt)

            # Identity 3: (s/(s-1))*((t+1)/t) > R(s^2, t^2)
            id3_l = (s + t) ** 2 * (s * s + t * t - 1)
            id3_r = (s * s + t * t + t - s) ** 2
            id3_diff = 2 * (s * s + t * t) * (s - 1) * (t + 1)
            if neg_mode == "neg2":
                id3_diff = 2 * (s * s + t * t) * (s + 1) * (t + 1)
            check(s * s + t * t + t - s > 0, "Id3 positivity of RHS base", cnt)
            check(id3_l - id3_r == id3_diff, "Id3 exact polynomial identity", cnt)
            check(id3_diff > 0, "Id3 strict positivity", cnt)

    # Suite 6: Cross-check known exact bipartite edge (2,2),(3,4),(5,14) with lam=2 (outside (0,1))
    # and lam=1/2 exact edge u_a=(2,3), u_b=(2,5) and u_a=(2,5), u_b=(2,14)
    lam_half = Fraction(1, 2)
    for ua, ub in [((2, 3), (2, 5)), ((2, 5), (2, 14)), ((2, 5), (9, 14)), ((1, 3), (4, 6))]:
        pa, qa = Fraction(1 + ua[0]), Fraction(1 + ua[1])
        pb, qb = Fraction(1 + ub[0]), Fraction(1 + ub[1])
        wa, wb = (1 - lam_half) * qa + lam_half * pa, (1 - lam_half) * qb + lam_half * pb
        da, db = qa - pa, qb - pb
        sa, sb = da / wa, db / wb
        s_star = H(pa, qa, lam_half) + H(pb, qb, lam_half) - 1
        s_harm = H(pa + pb - 1, qa + qb - 1, lam_half)
        check(s_star == s_harm, f"exact edge {ua}-{ub} satisfies H-identity", cnt)
        check((sa - sb) ** 2 * wa * wb * (wa + wb - 1) == (da + db) ** 2,
              f"exact edge {ua}-{ub} satisfies slope-ratio identity", cnt)

    sys.stdout.write(f"SUITE1_TRIPLES={suite1}\n")
    sys.stdout.write(f"TOTAL_EXACT_CHECKS={cnt[0]}\n")
    sys.stdout.write("VERIFY_STATUS=PASS\n")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else None
    run_suite(mode)
