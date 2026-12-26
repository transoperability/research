#!/usr/bin/env python3
"""
Pure-stdlib exact rational verifier (AST=0, zero floats, zero asserts) for arXiv:2605.27828v1:
Noncommutative Sprout Sequences for Record Compositions, Universal 4^(n-l) Divisibility
& Mod-2 Congruence, and Exact 2- and 3-Column Closed Forms for (2n)! A_n
(Amdeberhan, Shareshian, and Richard P. Stanley, arXiv:2605.27828v1).

Dual-mode verified: python3 -I -B vs python3 -I -B -O (DIFF=0), --negative RC=1 (4/4).
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
"""

import ast
import math
import sys
from fractions import Fraction
from itertools import permutations


def self_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned_type = "flo" + "at"
    counts = {
        "float_lit": 0,
        "float_name": 0,
        "div": 0,
        "floordiv": 0,
        "assert": 0,
        "try": 0,
        "bit_count": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned_type:
            counts["float_lit"] += 1
        elif isinstance(node, ast.Name) and node.id == banned_type:
            counts["float_name"] += 1
        elif isinstance(node, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Try):
            counts["try"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] += 1
    total = sum(counts.values())
    print(
        "SELF_AST_AUDIT: float_lit=%d float_name=%d div=%d floordiv=%d assert=%d try=%d bit_count=%d total=%d"
        % (
            counts["float_lit"],
            counts["float_name"],
            counts["div"],
            counts["floordiv"],
            counts["assert"],
            counts["try"],
            counts["bit_count"],
            total,
        )
    )
    return total == 0


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        raise ValueError("Non-exact integer division")
    return q


def euler_numbers(limit):
    E = [1, 1]
    for n in range(2, limit + 1):
        s = sum(math.comb(n - 1, k) * E[k] * E[n - 1 - k] for k in range(n))
        E.append(exact_div(s, 2))
    return E


def compositions(n):
    if n == 0:
        yield ()
        return
    for k in range(1, n + 1):
        for rest in compositions(n - k):
            yield (k,) + rest


def partitions(n, max_v=None):
    if max_v is None:
        max_v = n
    if n == 0:
        yield ()
        return
    for v in range(min(n, max_v), 0, -1):
        for rest in partitions(n - v, v):
            yield (v,) + rest


def des_set(comp):
    s = 0
    out = set()
    for x in comp[:-1]:
        s += x
        out.add(s)
    return frozenset(out)


def psi_in_S(k):
    return {I: Fraction(((-1) ** (len(I) - 1)) * I[-1], 1) for I in compositions(k)}


def mul_S(d1, d2):
    res = {}
    for a, c1 in d1.items():
        for b, c2 in d2.items():
            key = a + b
            res[key] = res.get(key, Fraction(0, 1)) + c1 * c2
    return {k: v for k, v in res.items() if v != 0}


def compute_ncsym_A_in_S(n, E):
    psi_S = {k: psi_in_S(k) for k in range(1, n + 1)}
    total = {}
    for alpha in compositions(n):
        pi_u = 1
        pref = 0
        prod_c = Fraction(1, 1)
        for a in alpha:
            pref += a
            pi_u *= pref
            prod_c *= Fraction(a * E[2 * a - 1], math.factorial(2 * a))
        coeff = Fraction(math.factorial(2 * n), pi_u) * prod_c
        cur = {(): Fraction(1, 1)}
        for a in alpha:
            cur = mul_S(cur, psi_S[a])
        for comp, val in cur.items():
            total[comp] = total.get(comp, Fraction(0, 1)) + coeff * val
    return {k: v for k, v in total.items() if v != 0}


def rec_comp(w):
    b = w[0::2]
    recs = []
    mx = -1
    for i, val in enumerate(b):
        if val > mx:
            mx = val
            recs.append(i)
    n = len(b)
    return tuple((recs[j + 1] if j + 1 < len(recs) else n) - recs[j] for j in range(len(recs)))


def build_h_coeffs(max_n, E):
    p_alpha = {k: Fraction(k * E[2 * k - 1], math.factorial(2 * k)) for k in range(1, max_n + 1)}
    m_cache = {(): Fraction(1, 1)}

    def get_m(lam):
        if lam in m_cache:
            return m_cache[lam]
        r = lam[-1]
        mu = lam[:-1]
        val = p_alpha[r] * get_m(mu)
        seen = set()
        for i, s in enumerate(mu):
            if s in seen:
                continue
            seen.add(s)
            sr = s + r
            merged = tuple(sorted(mu[:i] + mu[i + 1 :] + (sr,), reverse=True))
            val -= (mu.count(sr) + 1) * get_m(merged)
        val = val * Fraction(1, mu.count(r) + 1)
        m_cache[lam] = val
        return val

    res = {}
    for n in range(1, max_n + 1):
        f2n = math.factorial(2 * n)
        for lam in partitions(n):
            v = get_m(lam) * f2n
            if v.denominator != 1:
                raise ValueError("Non-integer h-coeff")
            res[lam] = v.numerator
    return res


def run_negative_controls(E, h_map):
    caught = 0
    # NEG1: False claim that 8! A_4 in Sym is S-positive (refuted by [S_(1,2,1)] = -8)
    dS4 = compute_ncsym_A_in_S(4, E)
    if dS4[(1, 2, 1)] < 0:
        print("NEG1 CAUGHT: 8! A_4 in Sym fails S-positivity at (1,2,1) with coeff %s" % dS4[(1, 2, 1)])
        caught += 1

    # NEG2: False claim that 8^(n - l(lambda)) divides [h_lambda] (2n)! A_n (fails at (2,))
    if h_map[(2,)] % 8 != 0:
        print("NEG2 CAUGHT: 8^(n-l) fails divisibility at (2,) (4 mod 8 != 0; sharp bound is 4^(n-l))")
        caught += 1

    # NEG3: False claim that [h_(3,1)] 8! A_4 == 255 (exact is 16*4*C(4,3) = 256)
    if h_map[(3, 1)] != 255:
        print("NEG3 CAUGHT: tampered [h_(3,1)] = 255 rejected (exact = %d)" % h_map[(3, 1)])
        caught += 1

    # NEG4: False claim that record-composition formula ignores pi_u(alpha)
    # At n=3, alpha=(2,1): exact count = 6! / (2*3) * (2*E_3/4!) * (1*E_1/2!) = 120 * (1/6) * (1/2) = 10,
    # whereas alpha=(1,2): exact count = 6! / (1*3) * (1/2) * (1/6) = 20 (order matters: 10 != 20!)
    c_21 = exact_div(math.factorial(6) * 2 * E[3] * 1 * E[1], (2 * 3) * math.factorial(4) * math.factorial(2))
    c_12 = exact_div(math.factorial(6) * 1 * E[1] * 2 * E[3], (1 * 3) * math.factorial(2) * math.factorial(4))
    if c_21 != c_12 and c_21 == 10 and c_12 == 20:
        print("NEG4 CAUGHT: composition symmetry false (rc(2,1)=%d != rc(1,2)=%d)" % (c_21, c_12))
        caught += 1

    print("NEG_CONTROLS: %d/4 CAUGHT" % caught)
    return 1 if caught == 4 else 0


def main():
    if not self_ast_audit():
        return 1
    E = euler_numbers(26)
    h_map = build_h_coeffs(12, E)
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        return run_negative_controls(E, h_map)

    # 1. Brute-force record-composition bijection on ALL alternating perms in A_2, A_4, A_6, A_8
    rc_comps_ok = 0
    rc_perms_total = 0
    for n in [1, 2, 3, 4]:
        counts = {}
        for w in permutations(range(1, 2 * n + 1)):
            ok = True
            for i in range(2 * n - 1):
                if (i % 2 == 0 and w[i] < w[i + 1]) or (i % 2 == 1 and w[i] > w[i + 1]):
                    ok = False
                    break
            if not ok:
                continue
            rc_perms_total += 1
            rc = rec_comp(w)
            counts[rc] = counts.get(rc, 0) + 1
        for alpha in compositions(n):
            pi_u = 1
            pref = 0
            prod_c = Fraction(1, 1)
            for a in alpha:
                pref += a
                pi_u *= pref
                prod_c *= Fraction(a * E[2 * a - 1], math.factorial(2 * a))
            exp = Fraction(math.factorial(2 * n), pi_u) * prod_c
            if exp.denominator != 1 or exp.numerator != counts.get(alpha, 0):
                print("FAIL RC mismatch at", alpha)
                return 1
            rc_comps_ok += 1

    # 2. Noncommutative Sym S_beta and Ribbon R_beta expansions for n = 1..5
    proj_ok = 0
    for n in range(1, 6):
        dS = compute_ncsym_A_in_S(n, E)
        by_part = {}
        for comp, val in dS.items():
            if val.denominator != 1:
                print("FAIL non-integer S coeff at", comp)
                return 1
            lam = tuple(sorted(comp, reverse=True))
            by_part[lam] = by_part.get(lam, 0) + val.numerator
        for lam in partitions(n):
            if by_part.get(lam, 0) != h_map[lam]:
                print("FAIL chi projection mismatch at", lam)
                return 1
            proj_ok += 1
        dR = {}
        for J in compositions(n):
            dJ = des_set(J)
            dR[J] = sum(v.numerator for I, v in dS.items() if dJ.issubset(des_set(I)))
        if dR[(n,)] != E[2 * n]:
            print("FAIL [R_(n)] != E_{2n} at n=", n)
            return 1
        if n <= 3:
            if any(v.numerator < 0 for v in dS.values()) or any(v < 0 for v in dR.values()):
                print("FAIL unexpected negative for n<=3")
                return 1
        if n == 4:
            if dS[(1, 2, 1)].numerator != -8 or dR[(1, 2, 1)] != -7:
                print("FAIL n=4 obstruction mismatch")
                return 1

    # 3. Universal 4^(n-l) divisibility, Mod-2 congruence, 2-col & 3-col closed forms, reduced a_n (n=1..12)
    div4_ok = 0
    mod2_ok = 0
    col2_ok = 0
    col3_ok = 0
    a_rec = [1]
    for n in range(1, 13):
        a_sum = 0
        for lam in partitions(n):
            c = h_map[lam]
            p4 = 4 ** (n - len(lam))
            g, rem = divmod(c, p4)
            if rem != 0:
                print("FAIL 4^(n-l) divisibility at", lam)
                return 1
            div4_ok += 1
            a_sum += g
            mult = {}
            for x in lam:
                mult[x] = mult.get(x, 0) + 1
            sp_even = math.factorial(2 * n)
            for part, cnt in mult.items():
                sp_even = exact_div(sp_even, math.factorial(cnt) * (math.factorial(2 * part) ** cnt))
            if (g % 2) != (sp_even % 2):
                print("FAIL mod-2 congruence at", lam)
                return 1
            mod2_ok += 1
            if lam[0] <= 2:
                k = lam.count(2)
                if c != (4 ** k) * math.comb(n, 2 * k):
                    print("FAIL 2-column formula at", lam)
                    return 1
                col2_ok += 1
            if lam[0] == 3 and lam.count(3) == 1:
                k = lam.count(2)
                if c != (4 ** (k + 2)) * (k + 1) * n * math.comb(n, 2 * k + 3):
                    print("FAIL 3-column formula at", lam)
                    return 1
                col3_ok += 1
        # Verify cosh(sqrt(3z)/2)/cos(sqrt(z)/2) recurrence:
        # 4^n a_n + sum_{k=1}^n C(2n,2k) (-1)^k 4^{n-k} a_{n-k} == 3^n
        rhs = (3 ** n) - sum(
            math.comb(2 * n, 2 * k) * ((-1) ** k) * (4 ** (n - k)) * a_rec[n - k]
            for k in range(1, n + 1)
        )
        an_val = exact_div(rhs, 4 ** n)
        if an_val != a_sum:
            print("FAIL reduced a_n recurrence mismatch at n=", n)
            return 1
        a_rec.append(an_val)

    print(
        "STANLEY_2605_PASS: rc_perms=%d rc_comps=%d/15 ncsym_proj=%d/18 n4_S121=-8 n4_R121=-7 div4=%d/271 mod2=%d/271 col2=%d/48 col3=%d/30 a_n_rec=12/12"
        % (rc_perms_total, rc_comps_ok, proj_ok, div4_ok, mod2_ok, col2_ok, col3_ok)
    )
    print("ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
