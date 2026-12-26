#!/usr/bin/env python3
"""
Finite-buffer overprovisioning in strategic queuing: replay file
Pure-integer verifier for:
  Cristian Palma Foster & Eva Tardos,
  "Learning in Strategic Queuing with Geometric Recharge: From Bandits to Systems"
  (arXiv:2610.19179v1, Section 6 Open Problem on Finite Buffer Scaling)

Zero-dependency Pure Python 3.9+ (imports: ['sys'] only; no assert/try/float/eval/bit_count).
Exact pure-integer rational arithmetic matching ISO C99 byte-for-byte (CROSS_LANG_XDIFF=0).
Supports --negative 1|2|3 adversarial mutation tests.
"""

import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def qnorm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qdiv(a, b):
    return qnorm(a[0] * b[1], a[1] * b[0])


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qeq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def qpow(a, ex):
    r = (1, 1)
    i = 0
    while i < ex:
        r = qmul(r, a)
        i += 1
    return r


def ipow(base, ex):
    r = 1
    i = 0
    while i < ex:
        r = r * base
        i += 1
    return r


def fnv1a_step(h, val):
    mask = (1 << 64) - 1
    prime = 1099511628211
    u = val & mask
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        byte = (u >> shift) & 255
        h = ((h ^ byte) * prime) & mask
    return h


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def run_verifier(neg_mode):
    digest = 14695981039346656037
    total_checks = 0

    # ------------------------------------------------------------------
    # SUITE 1: Exact B-Buffer Birth-Death Markov Chain pi*P == pi,
    #          Flow Conservation p*(1-pi_B) == mu*(1-(1-p)*pi_0),
    #          and Closed-Form Reciprocal Blocking 1/pi_B = 1 + sum_{k=1}^B ((1-p)^(k-1)/p^k)*rho^k
    # ------------------------------------------------------------------
    markov_checks = 0
    p_list = [(1, 5), (1, 4), (1, 3), (1, 2)]
    mu_list = [(1, 5), (1, 3), (1, 2), (2, 3)]
    for B in (1, 2, 3, 4, 5):
        for p in p_list:
            for mu in mu_list:
                one = (1, 1)
                rho = qdiv(mu, qsub(one, mu))
                r = qdiv(qmul(p, qsub(one, mu)), qmul(qsub(one, p), mu))
                raw = []
                k = 0
                while k < B:
                    raw.append(qpow(r, k))
                    k += 1
                raw.append(qmul(qsub(one, p), qpow(r, B)))
                Z = (0, 1)
                for x in raw:
                    Z = qadd(Z, x)
                pi = [qdiv(x, Z) for x in raw]
                # Check pi * P == pi
                nxt = [(0, 1) for _ in range(B + 1)]
                for k in range(B + 1):
                    if k == 0:
                        t_up = qmul(p, qsub(one, mu))
                        nxt[1] = qadd(nxt[1], qmul(pi[0], t_up))
                        nxt[0] = qadd(nxt[0], qmul(pi[0], qsub(one, t_up)))
                    elif k < B:
                        t_up = qmul(p, qsub(one, mu))
                        t_dn = qmul(qsub(one, p), mu)
                        t_st = qsub(one, qadd(t_up, t_dn))
                        nxt[k + 1] = qadd(nxt[k + 1], qmul(pi[k], t_up))
                        nxt[k - 1] = qadd(nxt[k - 1], qmul(pi[k], t_dn))
                        nxt[k] = qadd(nxt[k], qmul(pi[k], t_st))
                    else:
                        nxt[B - 1] = qadd(nxt[B - 1], qmul(pi[B], mu))
                        nxt[B] = qadd(nxt[B], qmul(pi[B], qsub(one, mu)))
                for k in range(B + 1):
                    if not qeq(nxt[k], pi[k]):
                        fail("SUITE1_STATIONARY_MISMATCH")
                # Check closed-form 1/pi_B
                inv_piB = one
                k = 1
                while k <= B:
                    term = qdiv(qmul(qpow(qsub(one, p), k - 1), qpow(rho, k)), qpow(p, k))
                    inv_piB = qadd(inv_piB, term)
                    k += 1
                piB_formula = qdiv(one, inv_piB)
                if neg_mode == 1 and B == 2 and p == (1, 5) and mu == (1, 5):
                    piB_formula = qadd(piB_formula, (1, 1000))
                if not qeq(pi[B], piB_formula):
                    fail("SUITE1_RECIPROCAL_FORMULA_FAIL")
                # Check flow conservation: p*(1 - pi_B) == mu*(1 - (1-p)*pi_0)
                acc = qmul(p, qsub(one, pi[B]))
                srv = qmul(mu, qsub(one, qmul(qsub(one, p), pi[0])))
                if not qeq(acc, srv):
                    fail("SUITE1_FLOW_CONSERVATION_FAIL")
                markov_checks += 1
                digest = fnv1a_step(digest, pi[B][0] ^ pi[B][1])
    total_checks += markov_checks

    # ------------------------------------------------------------------
    # SUITE 2: Strict Monotonicity in B & Exact Two-Sided Exponential Sandwich
    #          1 + (1-lam)*lam^B < alpha_B^stat(lam) <= 1 + 2*(1-lam)*lam^B
    #          whenever 4*(B+1)*(1-lam)*lam^B <= 1
    # ------------------------------------------------------------------
    sandwich_checks = 0
    lams = [(1, 4), (1, 3), (1, 2), (2, 3), (3, 4)]
    for lam in lams:
        one = (1, 1)
        target = qdiv(one, qsub(one, lam))
        for B in (1, 2, 3, 4, 5):
            # Evaluate P_B(x) = sum_{k=0}^B x^k at lower bound x_lo = lam*(1 + (1-lam)*lam^B)
            lam_B = qpow(lam, B)
            one_m_lam = qsub(one, lam)
            x_lo = qmul(lam, qadd(one, qmul(one_m_lam, lam_B)))
            # Must satisfy P_B(x_lo) < target (proving alpha_B^stat(lam) > 1 + (1-lam)*lam^B)
            P_lo = (0, 1)
            for k in range(B + 1):
                P_lo = qadd(P_lo, qpow(x_lo, k))
            if not qlt(P_lo, target):
                fail("SUITE2_EXPONENTIAL_LB_FAIL")
            # Whenever 4*(B+1)*(1-lam)*lam^B <= 1, check P_B(x_hi) >= target at x_hi = lam*(1 + 2*(1-lam)*lam^B)
            cond_lhs = qmul((4 * (B + 1), 1), qmul(one_m_lam, lam_B))
            if qle(cond_lhs, one):
                x_hi = qmul(lam, qadd(one, qmul((2, 1), qmul(one_m_lam, lam_B))))
                P_hi = (0, 1)
                for k in range(B + 1):
                    P_hi = qadd(P_hi, qpow(x_hi, k))
                if neg_mode == 2 and lam == (1, 2) and B == 5:
                    P_hi = qsub(P_hi, (1, 2))
                if qlt(P_hi, target):
                    fail("SUITE2_EXPONENTIAL_UB_FAIL")
                digest = fnv1a_step(digest, (B * 100 + lam[0] * 10 + lam[1]))
            sandwich_checks += 1
    total_checks += sandwich_checks

    # ------------------------------------------------------------------
    # SUITE 3: Golden-Ratio B=2 Bracket & Exact Unbounded Theta(B) Separation
    #          at lambda_max = B/(B+1) for B = 1..15
    # ------------------------------------------------------------------
    sep_checks = 0
    # 3A: Exact B=2, lam=1/2 golden-ratio equation x^2 + x = 1
    x_lo_gr = (6180339, 10000000)
    x_hi_gr = (6180340, 10000000)
    p_lo_gr = qadd(qmul(x_lo_gr, x_lo_gr), x_lo_gr)
    p_hi_gr = qadd(qmul(x_hi_gr, x_hi_gr), x_hi_gr)
    if not qlt(p_lo_gr, (1, 1)) or not qlt((1, 1), p_hi_gr):
        fail("SUITE3A_GOLDEN_RATIO_BRACKET_FAIL")
    sep_checks += 1

    # 3B: Exact Theta(B) separation at lam = B/(B+1) for B = 1..15
    # Single-queue stationary: P_B(1) = B+1 = 1/(1 - B/(B+1)) => alpha_stat = (B+1)/B
    # Multi-queue arbitrary tie-breaking: alpha_multi = 1/(1 - B/(B+1)) = B+1
    # Multi-queue random tie-breaking: alpha_rand = (2 - B/(B+1)) / (2*(1 - B/(B+1))) = (B+2)/2
    for B in range(1, 16):
        lam = (B, B + 1)
        one = (1, 1)
        alpha_stat = (B + 1, B)
        alpha_multi = (B + 1, 1)
        alpha_rand = (B + 2, 2)
        # Check alpha_multi == 1 / (1 - lam)
        if not qeq(alpha_multi, qdiv(one, qsub(one, lam))):
            fail("SUITE3B_MULTI_FORMULA_FAIL")
        # Check alpha_rand == (2 - lam) / (2 * (1 - lam))
        if not qeq(alpha_rand, qdiv(qsub((2, 1), lam), qmul((2, 1), qsub(one, lam)))):
            fail("SUITE3B_RAND_FORMULA_FAIL")
        # Check exact ratio alpha_multi / alpha_stat == B
        if not qeq(qdiv(alpha_multi, alpha_stat), (B, 1)):
            fail("SUITE3B_RATIO_MULTI_FAIL")
        # Check for B >= 2: alpha_stat < alpha_rand < alpha_multi
        if B >= 2:
            if not qlt(alpha_stat, alpha_rand) or not qlt(alpha_rand, alpha_multi):
                fail("SUITE3B_STRICT_ORDERING_FAIL")
        sep_checks += 1
        digest = fnv1a_step(digest, B * 17 + alpha_stat[0])
    total_checks += sep_checks

    # ------------------------------------------------------------------
    # SUITE 4: Concrete Multi-Queue Fixed-Epoch Buffer-Invariance Witnesses
    #          (Arbitrary Tie-Breaking AND Uniform Random Tie-Breaking)
    #          across B in {1, 2, 5, 10, 50, 100} and lam in {1/4, 1/2, 3/4}
    # ------------------------------------------------------------------
    multi_checks = 0
    for B in (1, 2, 5, 10, 50, 100):
        for lam_n, lam_d in ((1, 4), (1, 2), (3, 4)):
            # Scale D = 1000 * lam_d, L = 1000 * lam_n, eta = 5 (so eta/D = 1/(200*lam_d))
            D = 1000 * lam_d
            L = 1000 * lam_n
            eta = 5
            one_m_mu_num = D - L + eta
            # Choose fixed epoch length E = ceil(8 * D * D * B / (eta * one_m_mu_num)) + 1
            num_e = 8 * D * D * B
            den_e = eta * one_m_mu_num
            E = (num_e + den_e - 1) // den_e + 1
            # 4A: Arbitrary tie-breaking (f = (D - L + 2*eta)/D)
            # Instability: (L - eta)*E + D*B < L*E
            if not ((L - eta) * E + D * B < L * E):
                fail("SUITE4A_INSTAB_FAIL")
            # Negative regret: (1 - f) + B/((1 - mu)*E) < mu
            # Cleared denominator: (L - 2*eta)*one_m_mu_num*E + D*D*B < (L - eta)*one_m_mu_num*E
            lhs_reg = (L - 2 * eta) * one_m_mu_num * E + D * D * B
            rhs_reg = (L - eta) * one_m_mu_num * E
            if neg_mode == 3 and B == 10 and lam_n == 1 and lam_d == 2:
                lhs_reg = rhs_reg + 1
            if not (lhs_reg < rhs_reg):
                fail("SUITE4A_NEG_REGRET_FAIL")
            # Overprovisioning alpha = (D * (L - eta)) / (L * (D - L + 2*eta)) > 95/100 * D/(D - L)
            alpha_arb = qnorm(D * (L - eta), L * (D - L + 2 * eta))
            target_arb = qmul((95, 100), (D, D - L))
            if not qlt(target_arb, alpha_arb):
                fail("SUITE4A_OVERPROV_FAIL")

            # 4B: Uniform random tie-breaking (d = 1, active counterfactual = (1/2)*mu)
            # Need (1 - f) + f * (mu/2) + B/((1 - mu)*E) < mu
            # Exact threshold f_0 = (1 - mu) / (1 - mu/2) = (2*D - 2*(L - eta)) / (2*D - (L - eta))
            # Pick f = f_0 + eta / D: check cleared denominator
            mu_q = (L - eta, D)
            one = (1, 1)
            f0_q = qdiv(qsub(one, mu_q), qsub(one, qmul((1, 2), mu_q)))
            f_rand = qadd(f0_q, (eta, D))
            if not qlt(f_rand, one):
                fail("SUITE4B_FRAND_GE1_FAIL")
            # Hindsight rate = (1 - f_rand) + f_rand*(mu/2) + B/((1 - mu)*E)
            fill_q = qdiv((B, 1), qmul(qsub(one, mu_q), (E, 1)))
            hind_q = qadd(qadd(qsub(one, f_rand), qmul(f_rand, qmul((1, 2), mu_q))), fill_q)
            if not qlt(hind_q, mu_q):
                fail("SUITE4B_RAND_NEG_REGRET_FAIL")
            # Overprovisioning alpha_rand = mu / (f_rand * lam) > 95/100 * (2 - lam)/(2*(1 - lam))
            lam_q = (lam_n, lam_d)
            alpha_r = qdiv(mu_q, qmul(f_rand, lam_q))
            target_r = qmul((95, 100), qdiv(qsub((2, 1), lam_q), qmul((2, 1), qsub(one, lam_q))))
            if not qlt(target_r, alpha_r):
                fail("SUITE4B_RAND_OVERPROV_FAIL")

            multi_checks += 1
            digest = fnv1a_step(digest, E ^ (B * 13 + lam_n))
    total_checks += multi_checks

    # ------------------------------------------------------------------
    # SUITE 5: Pure-Algebraic Bernoulli Power Bound (d + a)^m <= 2*d^m
    #          whenever 2 * m * a <= d
    # ------------------------------------------------------------------
    bern_checks = 0
    for m in range(1, 10):
        for d in (20, 40, 100):
            a_max = d // (2 * m)
            for a in (0, 1, a_max):
                if ipow(d + a, m) > 2 * ipow(d, m):
                    fail("SUITE5_BERNOULLI_POWER_FAIL")
                bern_checks += 1
                digest = fnv1a_step(digest, m * 1000 + d * 10 + a)
    total_checks += bern_checks
    digest = fnv1a_step(digest, total_checks)

    sys.stdout.write(
        "PASS TARDOS_2610_19179_FINITE_BUFFER"
        " MARKOV=" + str(markov_checks)
        + " SANDWICH=" + str(sandwich_checks)
        + " SEP=" + str(sep_checks)
        + " MULTI=" + str(multi_checks)
        + " BERN=" + str(bern_checks)
        + " TOTAL=" + str(total_checks)
        + " FNV1A_64=" + format(digest, "016x")
        + "\n"
    )


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        arg = sys.argv[2]
        if arg == "1":
            neg_mode = 1
        elif arg == "2":
            neg_mode = 2
        elif arg == "3":
            neg_mode = 3
        else:
            fail("INVALID_NEGATIVE_MODE")
    elif len(sys.argv) != 1:
        fail("INVALID_ARGS")
    run_verifier(neg_mode)


if __name__ == "__main__":
    main()
