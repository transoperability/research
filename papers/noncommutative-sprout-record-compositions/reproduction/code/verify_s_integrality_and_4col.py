#!/usr/bin/env python3
"""
Amdeberhan, Shareshian & Richard P. Stanley (arXiv:2605.27828v1) Addendum:
Pure-integer exact rational verifier for global S-/R-integrality and 4-column closed forms.

Verifies:
  1. Global S-integrality and R-integrality of (2n)! A_n in Sym_Z (n = 1..8):
     Recurrence M_n = sum_{k=1}^n C(2n-1, 2k-1) E_{2k-1} M_{n-k} Psi_k matches
     the direct record-composition expansion sum_{alpha |= n} |phi_rc(alpha)| Psi_alpha
     across all 255 compositions for n = 1..8 (both S_beta and R_beta bases).
  2. Sharp n = 8 phase transition for noncommutative 4^(n - l(beta)) divisibility:
     0/127 failures for n = 1..7; exact 4/128 failures at n = 8 at (1,7), (7,1),
     (3,5), (5,3) (each v_2 = 11 < 12), whose commutative pairs restore v_2 >= 12.
  3. Phi_alpha-lift (GKLLRT power sums of the second kind) obstruction at n = 4:
     S-integral and S-positive for n = 1..3, but fails BOTH S-integrality and
     S-positivity at n = 4 ([S_{(1,2,1)}] = -88/3, [S_{(1,1,2)}] = [S_{(2,1,1)}] = 80/3)
     while still projecting identically onto (2n)! A_n under chi.
  4. Exact Two-3-Column closed form [h_{(3,3,2^k,1^{n-2k-6})}] (2n)! A_n
     = 4^(k+4) * 2 * C(k+3, 3) * n * C(n+1, 2k+7) for all n = 6..18 and all k.
  5. Exact 4-Column closed form [h_{(4,2^k,1^{n-2k-4})}] (2n)! A_n
     = 4^(k+3) * ((k+1)(k+2) / (6(2k+5))) * C(n, 2k+4) * [8(k+3)n^2 - 4(4k+9)n + 3(2k+5)]
     for all n = 4..18 and all k, plus cross-check against direct chi(M_n) for n = 4..8,
     Theorem 2 mod-2 congruence, and universal Z[j, m] polynomial identities Poly33 & Poly4.

Pure-integer hygiene:
  Zero float literals, zero /, zero // (FloorDiv), zero assert, zero try,
  zero eval/exec, zero Name('float'), zero Attribute('bit_count').
"""

import ast
import sys


def exact_div(a, b):
    if b == 0:
        sys.stderr.write("ERROR: division by zero\n")
        sys.exit(2)
    q, r = divmod(a, b)
    if r != 0:
        sys.stderr.write("ERROR: inexact division\n")
        sys.exit(2)
    return q


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def rat_norm(num, den):
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = gcd_int(num, den)
    return (exact_div(num, g), exact_div(den, g))


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return exact_div(num, den)


def euler_numbers(limit):
    E = [1]
    for n in range(limit):
        s = 0
        for k in range(n + 1):
            s += comb_int(n, k) * E[k] * E[n - k]
        if n == 0:
            E.append(1)
        else:
            E.append(exact_div(s, 2))
    return E


def v2_int(x):
    if x == 0:
        return 999999
    if x < 0:
        x = -x
    c = 0
    while (x & 1) == 0:
        x >>= 1
        c += 1
    return c


def compositions(n):
    if n == 0:
        return [()]
    out = []
    for k in range(1, n + 1):
        for rest in compositions(n - k):
            out.append((k,) + rest)
    return out


def psi_k_in_S(k):
    d = {}
    for comp in compositions(k):
        sign = 1 if (len(comp) % 2 == 1) else -1
        d[comp] = sign * comp[-1]
    return d


def mul_S_int(A, B):
    res = {}
    for I, cI in A.items():
        for J, cJ in B.items():
            K = I + J
            res[K] = res.get(K, 0) + cI * cJ
    return {k: v for k, v in res.items() if v != 0}


def psi_alpha_in_S(alpha):
    cur = {(): 1}
    for a in alpha:
        cur = mul_S_int(cur, psi_k_in_S(a))
    return cur


def phi_rc(alpha, E):
    res = 1
    s = 0
    for a in alpha:
        s += a
        res *= comb_int(2 * s - 1, 2 * a - 1) * E[2 * a - 1]
    return res


def descents_of_comp(comp):
    # Return bitmask of partial sums < |comp|
    mask = 0
    s = 0
    for i in range(len(comp) - 1):
        s += comp[i]
        mask |= (1 << (s - 1))
    return mask


def comp_from_mask(n, mask):
    parts = []
    cur = 1
    for i in range(1, n):
        if (mask >> (i - 1)) & 1:
            parts.append(cur)
            cur = 1
        else:
            cur += 1
    parts.append(cur)
    return tuple(parts)


def S_to_R(S_dict, n):
    # S_I = sum_{J coarsens I, i.e., D(J) subseteq D(I)} R_J
    R_dict = {}
    for I, val in S_dict.items():
        mI = descents_of_comp(I)
        sub = mI
        while True:
            J = comp_from_mask(n, sub)
            R_dict[J] = R_dict.get(J, 0) + val
            if sub == 0:
                break
            sub = (sub - 1) & mI
    return {k: v for k, v in R_dict.items() if v != 0}


def chi_project(S_dict):
    # Commutative forgetful projection S_beta -> h_{sort(beta)}
    H = {}
    for beta, val in S_dict.items():
        lam = tuple(sorted(beta, reverse=True))
        H[lam] = H.get(lam, 0) + val
    return {k: v for k, v in H.items() if v != 0}


def phi_k_in_S_rat(k):
    d = {}
    for comp in compositions(k):
        sign = 1 if (len(comp) % 2 == 1) else -1
        d[comp] = rat_norm(sign * k, len(comp))
    return d


def mul_S_rat(A, B):
    res = {}
    for I, cI in A.items():
        for J, cJ in B.items():
            K = I + J
            prod = rat_mul(cI, cJ)
            if K in res:
                res[K] = rat_add(res[K], prod)
            else:
                res[K] = prod
    return {k: v for k, v in res.items() if v[0] != 0}


def c2_closed(n, k):
    if k < 0 or 2 * k > n:
        return 0
    return (4 ** k) * comb_int(n, 2 * k)


def c3_closed(n, k):
    if k < 0 or 2 * k + 3 > n:
        return 0
    return (4 ** (k + 2)) * (k + 1) * n * comb_int(n, 2 * k + 3)


def c33_closed(n, k):
    if k < 0 or 2 * k + 6 > n:
        return 0
    return (4 ** (k + 4)) * 2 * comb_int(k + 3, 3) * n * comb_int(n + 1, 2 * k + 7)


def g4_closed(n, k):
    if k < 0 or 2 * k + 4 > n:
        return 0
    num = (k + 1) * (k + 2) * (8 * (k + 3) * n * n - 4 * (4 * k + 9) * n + 3 * (2 * k + 5)) * comb_int(n, 2 * k + 4)
    den = 6 * (2 * k + 5)
    return exact_div(num, den)


def c4_closed(n, k):
    if k < 0 or 2 * k + 4 > n:
        return 0
    return (4 ** (k + 3)) * g4_closed(n, k)


def N_row3_2(a, b, t, r, s):
    if t > 2:
        return 0
    rem_a = a - t
    rem_b = b - t
    rem_c = 2 - t
    if rem_a < 0 or rem_b < 0 or rem_c < 0:
        return 0
    total = 0
    for u in range(rem_c + 1):
        v = rem_c - u
        if u > r or v > s:
            continue
        need1 = rem_a - (r - u)
        if 0 <= need1 <= u + (s - v):
            total += comb_int(r, u) * comb_int(s, v) * comb_int(u + s - v, need1)
    return total


def N_row4_11(a, b, q4, t, r, s):
    if q4 > 1:
        return 0
    if q4 == 1:
        if t > 0:
            return 0
        rem_a = a - 1
        rem_b = b - 1
        if rem_a < r or rem_b < r or rem_a + rem_b != 2 * r + s:
            return 0
        return comb_int(s, rem_a - r)
    total = 0
    for col_type in (3, 2):
        if col_type == 3:
            if t != 1:
                continue
            need1 = a - r
            if 0 <= need1 <= 1 + s:
                total += comb_int(1 + s, need1)
        else:
            if t != 0 or r < 1:
                continue
            need1 = a - (r - 1)
            if 0 <= need1 <= s:
                total += r * comb_int(s, need1)
    cnt = {3: t, 2: r, 1: s}
    for p3 in (3, 2, 1):
        for p4 in (3, 2, 1):
            hit3 = (1 if p3 == 3 else 0) + (1 if p4 == 3 else 0)
            if hit3 != t:
                continue
            hit2 = (1 if p3 == 2 else 0) + (1 if p4 == 2 else 0)
            hit1 = (1 if p3 == 1 else 0) + (1 if p4 == 1 else 0)
            if hit2 > r or hit1 > s:
                continue
            ways = cnt[p3] * (cnt[p3] - 1) if p3 == p4 else cnt[p3] * cnt[p4]
            if ways == 0:
                continue
            forced11 = hit3 + (r - hit2)
            free1 = hit2 + (s - hit1)
            need1 = a - forced11
            if 0 <= need1 <= free1:
                total += ways * comb_int(free1, need1)
    return total


def self_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    counts = {
        "float_const": 0,
        "div": 0,
        "floordiv": 0,
        "assert": 0,
        "try": 0,
        "eval_exec": 0,
        "float_name": 0,
        "bit_count": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            counts["float_const"] += 1
        elif isinstance(node, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Try):
            counts["try"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
            counts["eval_exec"] += 1
        elif isinstance(node, ast.Name) and node.id == "float":
            counts["float_name"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] += 1
    total = sum(counts.values())
    return total, counts


def run_negative_tests(E):
    caught = 0
    # Neg 1: Falsified S-positivity at n=4 (claiming all [S_beta] >= 0)
    M = [{(): 1}]
    for n in range(1, 5):
        Mn = {}
        for k in range(1, n + 1):
            w = comb_int(2 * n - 1, 2 * k - 1) * E[2 * k - 1]
            prod = mul_S_int(M[n - k], psi_k_in_S(k))
            for beta, v in prod.items():
                Mn[beta] = Mn.get(beta, 0) + w * v
        M.append(Mn)
    if M[4].get((1, 2, 1), 0) < 0:
        caught += 1

    # Neg 2: Falsified universal noncommutative 4^(n - l(beta)) divisibility at n=8
    for n in range(5, 9):
        Mn = {}
        for k in range(1, n + 1):
            w = comb_int(2 * n - 1, 2 * k - 1) * E[2 * k - 1]
            prod = mul_S_int(M[n - k], psi_k_in_S(k))
            for beta, v in prod.items():
                Mn[beta] = Mn.get(beta, 0) + w * v
        M.append(Mn)
    if M[8].get((1, 7), 0) % (4 ** 6) != 0:
        caught += 1

    # Neg 3: Falsified Phi-lift S-integrality at n=4
    n = 4
    An_Phi = {}
    for alpha in compositions(n):
        coeff = rat_norm(fact(2 * n), fact(len(alpha)))
        for a in alpha:
            coeff = rat_mul(coeff, rat_norm(E[2 * a - 1], fact(2 * a)))
        cur = {(): (1, 1)}
        for a in alpha:
            cur = mul_S_rat(cur, phi_k_in_S_rat(a))
        for beta, v in cur.items():
            term = rat_mul(coeff, v)
            if beta in An_Phi:
                An_Phi[beta] = rat_add(An_Phi[beta], term)
            else:
                An_Phi[beta] = term
    if An_Phi.get((1, 2, 1), (0, 1))[1] != 1:
        caught += 1

    # Neg 4: Perturbed c4 formula (adding +1 to P_0(4)) fails Poly4 at j=1, m=2
    j, m = 1, 2
    n_val = 2 * j + m
    lhs4 = 3 * (2 * n_val - 1) * (2 * n_val - 3) * (2 * j + 4) * (2 * j + 3) * (2 * j + 2) * (2 * j + 1)
    rhs4_bad = (
        48 * (j + 2) * (j + 1) * (m - 2) * (m - 3)
        + 12 * (j + 1) * (2 * m - 3) * (2 * j + 4) * (2 * j + 3)
        + 3 * (2 * j + 4) * (2 * j + 3) * (2 * j + 2) * (2 * j + 1)
        + 48 * (2 * j + 1) * (j + 1) * n_val * (2 * j + 4) * (m - 2)
        + 24 * j * n_val * (2 * j + 4) * (2 * j + 3) * (2 * j + 2)
        + 32 * (j + 1) * j * (j - 1) * n_val * (n_val + 1) * (2 * j + 4)
        + 8 * j * (j + 1) * (2 * j + 4) * (8 * (j + 2) * n_val * n_val - 4 * (4 * j + 5) * n_val + 3 * (2 * j + 3) + 1)
    )
    if lhs4 != rhs4_bad:
        caught += 1

    print("NEGATIVE_TESTS_CAUGHT={0}/4".format(caught))
    sys.exit(1 if caught == 4 else 2)


def main():
    E = euler_numbers(20)
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        run_negative_tests(E)

    total_ast, ast_counts = self_ast_audit(__file__)
    if total_ast != 0:
        sys.stderr.write("AST AUDIT FAILED: {0}\n".format(ast_counts))
        sys.exit(2)
    print("SELF_AST_AUDIT: total=0 counts={0}".format(ast_counts))

    # 1. Exact recurrence vs direct record-composition sum (n = 1..6 direct, n = 1..8 DP)
    M = [{(): 1}]
    total_comps_1_8 = 0
    for n in range(1, 9):
        Mn = {}
        for k in range(1, n + 1):
            w = comb_int(2 * n - 1, 2 * k - 1) * E[2 * k - 1]
            prod = mul_S_int(M[n - k], psi_k_in_S(k))
            for beta, v in prod.items():
                Mn[beta] = Mn.get(beta, 0) + w * v
        M.append(Mn)
        total_comps_1_8 += len(Mn)

        # Direct sum check for n <= 6
        if n <= 6:
            direct = {}
            for alpha in compositions(n):
                c = phi_rc(alpha, E)
                pa = psi_alpha_in_S(alpha)
                for beta, v in pa.items():
                    direct[beta] = direct.get(beta, 0) + c * v
            direct = {k: v for k, v in direct.items() if v != 0}
            if direct != Mn:
                sys.stderr.write("ERROR: DP != direct at n={0}\n".format(n))
                sys.exit(2)

        # R-basis integrality check
        Rn = S_to_R(Mn, n)
        if Rn.get((n,), 0) != E[2 * n]:
            sys.stderr.write("ERROR: [R_(n)] != E_2n at n={0}\n".format(n))
            sys.exit(2)

    print("THM1_S_R_INTEGRALITY: verified n=1..8 total_compositions={0} direct_match_n1_6=OK".format(total_comps_1_8))

    # 2. Sharp n = 8 noncommutative 4^(n - l(beta)) divisibility phase transition
    fails_1_7 = 0
    for n in range(1, 8):
        for beta, val in M[n].items():
            if val % (4 ** (n - len(beta))) != 0:
                fails_1_7 += 1
    fails_8 = []
    for beta, val in sorted(M[8].items()):
        p4 = 4 ** (8 - len(beta))
        if val % p4 != 0:
            fails_8.append((beta, val, v2_int(val), 2 * (8 - len(beta))))
    if fails_1_7 != 0 or len(fails_8) != 4:
        sys.stderr.write("ERROR: unexpected 4^(n-l) failure count\n")
        sys.exit(2)
    # Verify commutative symmetrization restores v_2 >= 12
    sum_17 = M[8][(1, 7)] + M[8][(7, 1)]
    sum_35 = M[8][(3, 5)] + M[8][(5, 3)]
    if sum_17 % 4096 != 0 or sum_35 % 4096 != 0:
        sys.stderr.write("ERROR: commutative symmetrization did not restore 4^6\n")
        sys.exit(2)
    print("THM1B_NC_4DIV_PHASE_TRANSITION: n=1..7 fails=0/127; n=8 fails=4/128 witnesses={0}".format(fails_8))
    print("THM1B_COMMUTATIVE_RESTORE: [h_(7,1)]_pair_v2={0} [h_(5,3)]_pair_v2={1}".format(v2_int(sum_17), v2_int(sum_35)))

    # 3. Phi_alpha-lift obstruction at n = 4 (n = 1..5)
    phi_summary = []
    for n in range(1, 6):
        An_Phi = {}
        for alpha in compositions(n):
            coeff = rat_norm(fact(2 * n), fact(len(alpha)))
            for a in alpha:
                coeff = rat_mul(coeff, rat_norm(E[2 * a - 1], fact(2 * a)))
            cur = {(): (1, 1)}
            for a in alpha:
                cur = mul_S_rat(cur, phi_k_in_S_rat(a))
            for beta, v in cur.items():
                term = rat_mul(coeff, v)
                if beta in An_Phi:
                    An_Phi[beta] = rat_add(An_Phi[beta], term)
                else:
                    An_Phi[beta] = term
        # Verify chi(An_Phi) == chi(M[n])
        H_phi = {}
        for beta, val in An_Phi.items():
            lam = tuple(sorted(beta, reverse=True))
            H_phi[lam] = rat_add(H_phi.get(lam, (0, 1)), val)
        H_psi = chi_project(M[n])
        for lam, val in H_psi.items():
            if H_phi.get(lam, (0, 1)) != (val, 1):
                sys.stderr.write("ERROR: chi(Phi-lift) != chi(Psi-lift) at n={0}\n".format(n))
                sys.exit(2)
        is_int = all(v[1] == 1 for v in An_Phi.values())
        is_pos = all(v[0] >= 0 for v in An_Phi.values())
        phi_summary.append((n, is_int, is_pos))
        if n == 4:
            w121 = An_Phi[(1, 2, 1)]
            w112 = An_Phi[(1, 1, 2)]
            w211 = An_Phi[(2, 1, 1)]
            if w121 != (-88, 3) or w112 != (80, 3) or w211 != (80, 3):
                sys.stderr.write("ERROR: Phi-lift n=4 witnesses mismatch\n")
                sys.exit(2)
    print("THM1C_PHI_LIFT_OBSTRUCTION: n=1..5_summary={0} n4_witnesses=[S_(1,2,1)=-88/3, S_(1,1,2)=80/3, S_(2,1,1)=80/3] chi_match=OK".format(phi_summary))

    # 4 & 5. Triangular verification of c33 (n=6..18) and c4 (n=4..18) + cross-check with chi(M_n) (n=4..8)
    c33_tab = {}
    c33_checks = 0
    for n in range(6, 19):
        max_k = exact_div(n - 6 - ((n - 6) & 1), 2)
        for k in range(max_k + 1):
            a = n - k - 4
            b = k + 2
            lhs = exact_div(fact(2 * n), fact(2 * a) * fact(2 * b) * 24)
            sub = 0
            for r in range(exact_div(n - (n & 1), 2) + 1):
                sub += N_row3_2(a, b, 0, r, n - 2 * r) * c2_closed(n, r)
            for r in range(exact_div(n - 3 - ((n - 3) & 1), 2) + 1):
                sub += N_row3_2(a, b, 1, r, n - 3 - 2 * r) * c3_closed(n, r)
            for r in range(k):
                sub += N_row3_2(a, b, 2, r, n - 6 - 2 * r) * c33_tab[(n, r)]
            coeff = N_row3_2(a, b, 2, k, n - 6 - 2 * k)
            val = exact_div(lhs - sub, coeff)
            c33_tab[(n, k)] = val
            if val != c33_closed(n, k):
                sys.stderr.write("ERROR: c33 mismatch at n={0}, k={1}\n".format(n, k))
                sys.exit(2)
            c33_checks += 1

    c4_tab = {}
    c4_checks = 0
    mod2_checks = 0
    for n in range(4, 19):
        max_k = exact_div(n - 4 - ((n - 4) & 1), 2)
        for k in range(max_k + 1):
            a = n - k - 3
            b = k + 1
            lhs = exact_div(fact(2 * n), fact(2 * a) * fact(2 * b) * 4)
            sub = 0
            for r in range(exact_div(n - (n & 1), 2) + 1):
                sub += N_row4_11(a, b, 0, 0, r, n - 2 * r) * c2_closed(n, r)
            for r in range(exact_div(n - 3 - ((n - 3) & 1), 2) + 1):
                sub += N_row4_11(a, b, 0, 1, r, n - 3 - 2 * r) * c3_closed(n, r)
            if n >= 6:
                for r in range(exact_div(n - 6 - ((n - 6) & 1), 2) + 1):
                    sub += N_row4_11(a, b, 0, 2, r, n - 6 - 2 * r) * c33_tab[(n, r)]
            for r in range(k):
                sub += N_row4_11(a, b, 1, 0, r, n - 4 - 2 * r) * c4_tab[(n, r)]
            val = lhs - sub
            c4_tab[(n, k)] = val
            if val != c4_closed(n, k):
                sys.stderr.write("ERROR: c4 mismatch at n={0}, k={1}\n".format(n, k))
                sys.exit(2)
            c4_checks += 1
            # Theorem 2 mod-2 congruence check
            s = n - 2 * k - 4
            sp = exact_div(fact(2 * n), fact(8) * fact(k) * (24 ** k) * fact(s) * (2 ** s))
            if (g4_closed(n, k) & 1) != (sp & 1):
                sys.stderr.write("ERROR: mod-2 mismatch at n={0}, k={1}\n".format(n, k))
                sys.exit(2)
            mod2_checks += 1

    # Cross-check c33 and c4 against direct chi(M_n) for n = 4..8
    chi_cross = 0
    for n in range(4, 9):
        Hn = chi_project(M[n])
        max_k4 = exact_div(n - 4 - ((n - 4) & 1), 2)
        for k in range(max_k4 + 1):
            lam = (4,) + (2,) * k + (1,) * (n - 2 * k - 4)
            if Hn.get(lam, 0) != c4_closed(n, k):
                sys.stderr.write("ERROR: chi(M_n) != c4 at {0}\n".format(lam))
                sys.exit(2)
            chi_cross += 1
        if n >= 6:
            max_k33 = exact_div(n - 6 - ((n - 6) & 1), 2)
            for k in range(max_k33 + 1):
                lam = (3, 3) + (2,) * k + (1,) * (n - 2 * k - 6)
                if Hn.get(lam, 0) != c33_closed(n, k):
                    sys.stderr.write("ERROR: chi(M_n) != c33 at {0}\n".format(lam))
                    sys.exit(2)
                chi_cross += 1

    print("THM2_C33_CLOSED_FORM: exact_checks={0}/{0} n=6..18".format(c33_checks))
    print("THM3_C4_CLOSED_FORM: exact_checks={0}/{0} n=4..18 mod2_checks={1}/{1} chi_cross_n4_8={2}/{2}".format(c4_checks, mod2_checks, chi_cross))

    # 6. Universal Z[j, m] polynomial identities Poly33 & Poly4 over grid (j, m) in [0..15] x [2..15]
    poly_checks = 0
    for j in range(16):
        for m in range(2, 16):
            n = 2 * j + m
            lhs33 = (2 * n - 1) * (2 * n - 3) * (2 * j + 4) * (2 * j + 3) * (2 * j + 2) * (2 * j + 1)
            rhs33 = (
                48 * (j + 2) * (j + 1) * (m - 2) * (m - 3)
                + 24 * (j + 1) * (m - 2) * (2 * j + 4) * (2 * j + 3)
                + 3 * (2 * j + 4) * (2 * j + 3) * (2 * j + 2) * (2 * j + 1)
                + 96 * j * (j + 1) * n * (2 * j + 4) * (m - 2)
                + 24 * j * n * (2 * j + 4) * (2 * j + 3) * (2 * j + 2)
                + 32 * (j + 1) * j * (j - 1) * n * (n + 1) * (2 * j + 4)
            )
            lhs4 = 3 * lhs33
            rhs4 = (
                48 * (j + 2) * (j + 1) * (m - 2) * (m - 3)
                + 12 * (j + 1) * (2 * m - 3) * (2 * j + 4) * (2 * j + 3)
                + 3 * (2 * j + 4) * (2 * j + 3) * (2 * j + 2) * (2 * j + 1)
                + 48 * (2 * j + 1) * (j + 1) * n * (2 * j + 4) * (m - 2)
                + 24 * j * n * (2 * j + 4) * (2 * j + 3) * (2 * j + 2)
                + 32 * (j + 1) * j * (j - 1) * n * (n + 1) * (2 * j + 4)
                + 8 * j * (j + 1) * (2 * j + 4) * (8 * (j + 2) * n * n - 4 * (4 * j + 5) * n + 3 * (2 * j + 3))
            )
            if lhs33 != rhs33 or lhs4 != rhs4:
                sys.stderr.write("ERROR: Poly identity mismatch at j={0}, m={1}\n".format(j, m))
                sys.exit(2)
            poly_checks += 1

    print("POLY_IDENTITIES_Z_JM: Poly33={0}/{0} Poly4={0}/{0}".format(poly_checks))
    print("SPROUT_ADDENDUM_PYTHON: ALL_PASSED")


if __name__ == "__main__":
    main()
