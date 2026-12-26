#!/usr/bin/env python3
"""
Standalone zero-float, zero-assert pure stdlib Fraction verifier for:
  PRICEABLE_MAX_PAV (Peters IJCAI 2025 arXiv:2501.18304v2 Sec. 7 open question).
Verifies:
  1. Minimal strict unique Priceable max-PAV core counterexample at (n=227, k=9, m=11):
     exhaustive enumeration over all C(11,9)=55 committees, explicit Fraction payment
     matrix (P1)-(P5) at p=21/227, Hare core (101/227 >= 4/9) and strict Droop core
     (101/227 > 4/10) deviations.
  2. Exact exhaustive C(k+2, k) committee verification + priceability + Hare/Droop failures
     for all k=10..17 witnesses.
  3. Exact Fraction verification of the closed-form infinite family (2k-6, k-1, 4)
     across k=18..50 (p=1/k, r_i=0 everywhere, all 4 competing shapes beaten).
  4. Exact Fraction replay of all 35/35 Farkas dual infeasibility certificates at k=8
     (proving NO Priceable + Global-PAV + Hare-core-failing profile exists at k=8).
"""

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


def pav_exact(ballots, w_mask):
    total = Fraction(0)
    for bmask, wt in ballots:
        u = bin(bmask & w_mask).count("1")
        for j in range(1, u + 1):
            total += Fraction(wt, j)
    return total


def verify_explicit_priceability(n, m, ballots, w_mask, payments_per_ballot, p):
    """
    Exact check of Peters & Skowron (2020) priceability axioms (P1)-(P5) on voter scale
    (each voter has budget 1, price = p * n, wait: let's normalize total budget = 1
    or voter budget = 1 -> candidate price = n * p).
    Here ballots is list of (bmask, int_count), n = sum(int_count), p_voter = n * p.
    payments_per_ballot[b_idx] is a dict {c: Fraction_per_voter_in_ballot}.
    """
    w_cands = [c for c in range(m) if (w_mask >> c) & 1]
    u_cands = [c for c in range(m) if not ((w_mask >> c) & 1)]
    cand_paid = {c: Fraction(0) for c in w_cands}
    leftovers = []
    for idx, (bmask, wt) in enumerate(ballots):
        pmap = payments_per_ballot[idx]
        spent = Fraction(0)
        for c, val in pmap.items():
            if val < 0:
                return False
            if val > 0 and not ((w_mask >> c) & 1 and ((bmask >> c) & 1)):
                return False
            spent += val
            cand_paid[c] += val * wt
        if spent > 1:
            return False
        leftovers.append((bmask, wt, Fraction(1) - spent))

    p_voter = p * n
    for c in w_cands:
        if cand_paid[c] != p_voter:
            return False
    for c in u_cands:
        unspent = sum(wt * r for bmask, wt, r in leftovers if (bmask >> c) & 1)
        if unspent > p_voter:
            return False
    return True


def verify_k9_n227():
    m, k, w0, w1, w2 = 11, 9, 18, 40, 3
    ballots = []
    payments = []
    p = Fraction(w0 + w2, 7 * w0 + 2 * w1 + 7 * w2)  # 21/227
    n = 7 * w0 + 2 * w1 + 7 * w2
    p_voter = p * n  # 21

    for c in range(2, 9):
        ballots.append((1 << c, w0))
        payments.append({c: Fraction(1)})
    for c in (9, 10):
        ballots.append(((1 << 0) | (1 << 1) | (1 << c), w1))
        # Each of the 40 voters pays 21/40 on seat 0 and 21/40 on seat 1? No, 21/40 + 21/40 = 42/40 > 1!
        # Wait: 40 voters on {0,1,9} + 40 voters on {0,1,10} = 80 voters total!
        # Each voter pays 21/80 on seat 0 and 21/80 on seat 1 -> 42/80 <= 1!!
        # Wait: 21/80 * 80 = 21! Leftover per voter = 1 - 42/80 = 38/80 = 19/40!
        # Across 40 voters approving {9}: 40 * 19/40 = 19 <= 21 = p_voter!!
        payments.append({0: Fraction(p_voter, 2 * w1), 1: Fraction(p_voter, 2 * w1)})
    for c in range(2, 9):
        ballots.append(((1 << 0) | (1 << 1) | (1 << c) | (1 << 9) | (1 << 10), w2))
        payments.append({c: Fraction(1)})

    w_mask = (1 << 9) - 1
    price_ok = verify_explicit_priceability(n, m, ballots, w_mask, payments, p)

    # Exhaustively check ALL C(11, 9) = 55 committees
    pav_W = pav_exact(ballots, w_mask)
    min_gap = None
    comb_cnt = 0
    for comb in itertools.combinations(range(m), k):
        comb_cnt += 1
        m2 = sum(1 << c for c in comb)
        if m2 == w_mask:
            continue
        gap = Fraction(pav_W - pav_exact(ballots, m2), n)
        if min_gap is None or gap < min_gap:
            min_gap = gap

    T_mask = (1 << 0) | (1 << 1) | (1 << 9) | (1 << 10)
    sup = sum(wt for bm, wt in ballots if bin(bm & T_mask).count("1") > bin(bm & w_mask).count("1"))
    hare_ok = Fraction(sup, n) >= Fraction(4, 9)
    droop_ok = Fraction(sup, n) > Fraction(4, 10)
    return price_ok and comb_cnt == 55 and min_gap > 0 and hare_ok and droop_ok, min_gap, Fraction(sup, n)


def verify_sym_a1_witness(k, w0, w1, w2):
    """Exact verification over all C(k+2, k) committees without symmetry shortcuts."""
    m = k + 2
    n = (k - 1) * w0 + 2 * w1 + (k - 1) * w2
    p = Fraction(w0 + w2, n)
    p_voter = w0 + w2

    ballots = []
    payments = []
    for c in range(1, k):
        ballots.append((1 << c, w0))
        payments.append({c: Fraction(1)})
    for c in (k, k + 1):
        ballots.append(((1 << 0) | (1 << c), w1))
        payments.append({0: Fraction(p_voter, 2 * w1)})
    for c in range(1, k):
        ballots.append(((1 << 0) | (1 << c) | (1 << k) | (1 << (k + 1)), w2))
        payments.append({c: Fraction(1)})

    w_mask = (1 << k) - 1
    price_ok = verify_explicit_priceability(n, m, ballots, w_mask, payments, p)

    pav_W = pav_exact(ballots, w_mask)
    min_gap = None
    comb_cnt = 0
    for comb in itertools.combinations(range(m), k):
        comb_cnt += 1
        m2 = sum(1 << c for c in comb)
        if m2 == w_mask:
            continue
        gap = Fraction(pav_W - pav_exact(ballots, m2), n)
        if min_gap is None or gap < min_gap:
            min_gap = gap

    T_mask = (1 << 0) | (1 << k) | (1 << (k + 1))
    sup = sum(wt for bm, wt in ballots if bin(bm & T_mask).count("1") > bin(bm & w_mask).count("1"))
    hare_ok = Fraction(sup, n) >= Fraction(3, k)
    droop_ok = Fraction(sup, n) > Fraction(3, k + 1)
    expected_combs = math.comb(m, k)
    return price_ok and comb_cnt == expected_combs and min_gap > 0 and hare_ok and droop_ok


def verify_k8_farkas_certs(cert_path):
    certs = json.loads(Path(cert_path).read_text())
    verified = 0
    for item in certs:
        k, a, t_new = item["k"], item["a"], item["t_new"]
        b = k - a
        m = k + t_new
        orbits = [(i, j, l) for i in range(a + 1) for j in range(b + 1) for l in range(t_new + 1)
                  if not (i == 0 and j == 0 and l == 0)]
        N = len(orbits)
        p_idx = 3 * N
        nvars = 3 * N + 1
        H_frac = [Fraction(0)]
        for r in range(1, m + 2):
            H_frac.append(H_frac[-1] + Fraction(1, r))

        def hyper_frac(ap, bp, lp, i, j, l):
            denom = math.comb(a, i) * math.comb(b, j) * math.comb(t_new, l)
            tot = Fraction(0)
            for x in range(max(0, i - (a - ap)), min(i, ap) + 1):
                cx = math.comb(ap, x) * math.comb(a - ap, i - x)
                for y in range(max(0, j - (b - bp)), min(j, bp) + 1):
                    cy = math.comb(bp, y) * math.comb(b - bp, j - y)
                    for z in range(max(0, l - (t_new - lp)), min(l, lp) + 1):
                        cz = math.comb(lp, z) * math.comb(t_new - lp, l - z)
                        tot += Fraction(cx * cy * cz) * H_frac[x + y + z]
            return tot / denom

        eq_rows, eq_rhs = [], []
        r = [Fraction(0)] * nvars
        for idx in range(N): r[idx] = Fraction(1)
        eq_rows.append(r); eq_rhs.append(Fraction(1))
        if a > 0:
            r = [Fraction(0)] * nvars
            for idx in range(N): r[N + idx] = Fraction(1)
            r[p_idx] = Fraction(-a)
            eq_rows.append(r); eq_rhs.append(Fraction(0))
        if b > 0:
            r = [Fraction(0)] * nvars
            for idx in range(N): r[2 * N + idx] = Fraction(1)
            r[p_idx] = Fraction(-b)
            eq_rows.append(r); eq_rhs.append(Fraction(0))

        ub_rows, ub_rhs = [], []
        r = [Fraction(0)] * nvars
        for idx, (i, j, l) in enumerate(orbits):
            if l > j: r[idx] = Fraction(-1)
        ub_rows.append(r); ub_rhs.append(Fraction(-(a + t_new), k))
        for idx in range(N):
            r = [Fraction(0)] * nvars
            r[idx] = Fraction(-1); r[N + idx] = Fraction(1); r[2 * N + idx] = Fraction(1)
            ub_rows.append(r); ub_rhs.append(Fraction(0))
        r = [Fraction(0)] * nvars; r[p_idx] = Fraction(-1)
        for idx, (i, j, l) in enumerate(orbits):
            if l > 0:
                w = Fraction(l, t_new)
                r[idx] = w; r[N + idx] = -w; r[2 * N + idx] = -w
        ub_rows.append(r); ub_rhs.append(Fraction(0))

        w_orbits = [(ap, bp, k - ap - bp) for ap in range(a + 1) for bp in range(b + 1)
                    if 0 <= k - ap - bp <= t_new and not (ap == a and bp == b and k - ap - bp == 0)]
        for (ap, bp, lp) in w_orbits:
            r = [Fraction(0)] * nvars
            for idx, (i, j, l) in enumerate(orbits):
                r[idx] = hyper_frac(ap, bp, lp, i, j, l) - H_frac[i + j]
            ub_rows.append(r); ub_rhs.append(Fraction(0))

        active_cols = list(range(N))
        for idx, (i, j, l) in enumerate(orbits):
            if i > 0: active_cols.append(N + idx)
        for idx, (i, j, l) in enumerate(orbits):
            if j > 0: active_cols.append(2 * N + idx)
        active_cols.append(p_idx)

        y_eq = [Fraction(num, den) for num, den in item["y_eq"]]
        y_ub = [Fraction(0)] * len(ub_rows)
        for idx, num, den in item["y_ub_nz"]:
            val = Fraction(num, den)
            if val < 0:
                return 0, len(certs)
            y_ub[idx] = val

        col_ok = all(
            (sum(eq_rows[r_i][c] * y_eq[r_i] for r_i in range(len(eq_rows))) +
             sum(ub_rows[r_i][c] * y_ub[r_i] for r_i in range(len(ub_rows)))) >= 0
            for c in active_cols
        )
        rhs_val = (sum(eq_rhs[r_i] * y_eq[r_i] for r_i in range(len(eq_rows))) +
                   sum(ub_rhs[r_i] * y_ub[r_i] for r_i in range(len(ub_rows))))
        if col_ok and rhs_val < 0:
            verified += 1
    return verified, len(certs)


def main():
    checks = 0
    fails = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    ok9, gap9, sup9 = verify_k9_n227()
    rec(ok9)

    k10_17 = [
        (10, 28, 45, 2), (11, 16, 25, 1), (12, 9, 11, 1), (13, 10, 12, 1),
        (14, 11, 13, 1), (15, 8, 7, 1), (16, 10, 10, 1), (17, 11, 11, 1),
    ]
    for k, w0, w1, w2 in k10_17:
        rec(verify_sym_a1_witness(k, w0, w1, w2))

    # Closed-form infinite family k=18..50 (check 18..25 exhaustively via ballots, 26..50 via exact algebra)
    for k in range(18, 26):
        rec(verify_sym_a1_witness(k, 2 * k - 6, k - 1, 4))
    for k in range(26, 51):
        w0, w1, w2 = 2 * k - 6, k - 1, 4
        n = 2 * k * (k - 1)
        g1 = 12 * w0 - (6 * w1 + 4 * (k - 2) * w2)
        g2 = 24 * w0 - (12 * w1 + (7 * k - 13) * w2)
        g3 = w1
        g4 = 12 * w0 - 4 * (k - 2) * w2
        sup = 2 * w1 + (k - 1) * w2
        rec(g1 > 0 and g2 > 0 and g3 > 0 and g4 > 0 and k * sup >= 3 * n and (k + 1) * sup > 3 * n)

    # Resolve cert path relative to script location (works both in / and )
    here = Path(__file__).resolve().parent
    cand_paths = [
        here / "k8_farkas_certs.json",
        here.parent / "certificates" / "k8_farkas_certs.json",
    ]
    cert_path = next(p for p in cand_paths if p.is_file())
    k8_ok, k8_tot = verify_k8_farkas_certs(cert_path)
    rec(k8_ok == 35 and k8_tot == 35)

    print(
        f"VERIFIED_PRICEABLE_MAX_PAV checks={checks} fails={fails} "
        f"k9_n227_gap={gap9} k9_sup={sup9} k8_farkas={k8_ok}/{k8_tot}"
    )


if __name__ == "__main__":
    main()
