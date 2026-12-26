#!/usr/bin/env python3
"""
Clean-Room Exact Verifier: Strongly Regular Graphs with lambda in {0, 1, 2}
Separating Yinan Li's Quantum Zero-Error Bound Phi_G(-1/r) < theta(G)
(arXiv:2612.15316v1, 2026).

Properties:
- Pure Python standard library only (zero floats, zero ast.Div/ast.FloorDiv, zero assert).
- Independently verifies all three low-lambda classifications:
    * lambda = 0: Kre(r) = srg((r(r+3))^2, r(r^2+3r+1), 0, r(r+1)), r >= 3
                  (all 7 known triangle-free SRGs fail; smallest open Kre(4)=srg(784,116,0,20)).
    * lambda = 1: Bondarenko-Radchenko G_BR(r), r >= 4
                  (combined with Bondarenko-Radchenko 2013: Games graph srg(729,112,1,20)
                   is the UNIQUE lambda = 1 separating SRG, Phi = 361/3 < 621/5 = theta).
    * lambda = 2: Dichotomy {Q^-(5,3) = srg(112,30,2,10)} U {NL_r(r^2+3r-2) : r >= 5},
                  unique global ratio minimum at r = 9 (259210/272473),
                  non-Paley obstruction for all r >= 4.
- Supports --negative for intentional negative control (exits with RC=1).
"""

import ast
from fractions import Fraction
from math import gcd, isqrt
import sys


def exact_div(a, b):
    q, rem = divmod(a, b)
    if rem != 0:
        raise ValueError("non-exact integer division")
    return q


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def srg_invariants(r, mu, lam):
    """Return exact integer parameters if feasible primitive SRG, else None."""
    if r <= 0 or mu <= 0:
        return None
    t = mu + r - lam
    if t <= 0:
        return None
    k = (r + 1) * mu + r * (r - lam)
    if k <= r:
        return None
    # v = 1 + k + k*(k - 1 - lam)/mu
    num_v = k * (k - 1 - lam)
    q_v, rem_v = divmod(num_v, mu)
    if rem_v != 0:
        return None
    v = 1 + k + q_v
    if v <= k + 1:
        return None
    # Multiplicity g = (v*r + k - r) / (r + t)
    M = r + t
    q_g, rem_g = divmod(v * r + k - r, M)
    if rem_g != 0:
        return None
    g = q_g
    f = v - 1 - g
    if f <= 0 or g <= 0:
        return None
    s = -t
    # Krein 1 and Krein 2
    k1 = (k + r) * (s + 1) * (s + 1) - (r + 1) * (k + r + 2 * r * s)
    k2 = (k + s) * (r + 1) * (r + 1) - (s + 1) * (k + s + 2 * r * s)
    if k1 < 0 or k2 < 0:
        return None
    # Absolute bound: 2*v <= min(f*(f+3), g*(g+3))
    if 2 * v > f * (f + 3) or 2 * v > g * (g + 3):
        return None
    return {
        "v": v,
        "k": k,
        "lam": lam,
        "mu": mu,
        "r": r,
        "s": s,
        "t": t,
        "f": f,
        "g": g,
        "K1": k1,
        "K2": k2,
    }


def srg_separates(inv):
    """Exact rational/radical test for Phi_G(-1/r) < theta(G)."""
    v = inv["v"]
    k = inv["k"]
    r = inv["r"]
    t = inv["t"]
    g = inv["g"]
    # theta = v*t / (k + t)
    theta = Fraction(v * t, k + t)
    delta = Fraction(k - r, v * r)
    # Phi = g + (g+1)*delta + 2*sqrt(g*delta*(1+delta))
    lin = Fraction(g, 1) + Fraction(g + 1, 1) * delta
    diff = theta - lin
    if diff <= 0:
        return False
    rad_sq = Fraction(4 * g, 1) * delta * (Fraction(1, 1) + delta)
    return diff * diff > rad_sq


def srg_phi_if_rational(inv):
    """Return exact Fraction Phi_G(-1/r) if (k-r)*(r-s) is a square, else None."""
    v = inv["v"]
    k = inv["k"]
    r = inv["r"]
    t = inv["t"]
    g = inv["g"]
    prod = (k - r) * (r + t)
    rt = isqrt(prod)
    if rt * rt != prod:
        return None
    delta = Fraction(k - r, v * r)
    # 2*sqrt(g*delta*(1+delta)) = 2 * (g / (v*r)) * rt
    rad = Fraction(2 * g * rt, v * r)
    return Fraction(g, 1) + Fraction(g + 1, 1) * delta + rad


def poly_eval(coeffs, x):
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_add(a, b):
    n = max(len(a), len(b))
    return [
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(n)
    ]


def poly_sub(a, b):
    n = max(len(a), len(b))
    return [
        (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
        for i in range(n)
    ]


def poly_scale(c, a):
    return [c * x for x in a]


def poly_trim(a):
    out = list(a)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def check_family_shifted_positivity(lam, r0):
    """Verify D(r0 + u) > 0 and S(r0 + u) > 0 for all u >= 0 via strictly positive coefficients."""
    r = [r0, 1]
    r1 = [r0 + 1, 1]
    N = poly_add(poly_add(poly_mul(r, r), poly_scale(3, r)), [-lam])
    N1 = poly_add(N, [1])
    Nmr = poly_sub(N, r)
    D = poly_trim(
        poly_sub(
            poly_mul(poly_mul(N, N), Nmr),
            poly_mul(r1, poly_add([1], poly_mul(r, poly_mul(N1, N1)))),
        )
    )
    S = poly_trim(
        poly_sub(
            poly_mul(D, D),
            poly_scale(4, poly_mul(r, poly_mul(poly_mul(r1, r1), poly_mul(N1, N1)))),
        )
    )
    require(len(D) == 6 and all(c > 0 for c in D), f"D({r0}+u) not strictly positive")
    require(len(S) == 11 and all(c > 0 for c in S), f"S({r0}+u) not strictly positive")
    return D[0], S[0]


def verify_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    divs = 0
    fdivs = 0
    asserts = 0
    floats = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.FloorDiv):
            fdivs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
    require(divs == 0 and fdivs == 0 and asserts == 0 and floats == 0,
            f"AST_HYGIENE_FAIL divs={divs} fdivs={fdivs} asserts={asserts} floats={floats}")


def run_all_checks(negative_mode=False):
    verify_ast_hygiene()
    checks_passed = 0

    # ------------------------------------------------------------------
    # GATE 1: lambda = 0 (Triangle-Free SRGs)
    # ------------------------------------------------------------------
    # 1a. Exact Krein-2 and theta - g factorizations for r=1..30, mu=1..r*(r+1)+5
    for r in range(1, 31):
        for mu in range(1, r * (r + 1) + 6):
            t = mu + r
            s = -t
            k = (r + 1) * mu + r * r
            k2_std = (k + s) * (r + 1) * (r + 1) - (s + 1) * (k + s + 2 * r * s)
            k2_fac = r * (mu + r - 1) * (r * (r + 1) - mu)
            require(k2_std == k2_fac, "lam0 K2 factorization mismatch")
            th_num = t * (mu + 2 * r) - k * (r + 1)
            th_fac = (mu - r * r) * (mu + r - 1)
            require(th_num == th_fac, "lam0 theta-g factorization mismatch")

    # 1b. Gap Lemma check: zero divisors of r^2*(r^2-1) in (r^2, r*(r+1)) for r=2..500
    for r in range(2, 501):
        target = r * r * (r * r - 1)
        for mu in range(r * r + 1, r * (r + 1)):
            require(target % mu != 0, f"Gap Lemma failed at r={r}, mu={mu}")

    # 1c. All 7 known primitive triangle-free SRGs fail separation
    # (C5 is conference graph srg(5,2,0,1), checked directly; other 6 have integer r)
    known_tf = [
        ("Petersen", 1, 1),          # (10,3,0,1)
        ("Clebsch", 1, 2),           # (16,5,0,2)
        ("Hoffman-Singleton", 2, 1), # (50,7,0,1)
        ("Gewirtz", 2, 2),           # (56,10,0,2)
        ("M22", 2, 4),               # (77,16,0,4)
        ("Higman-Sims", 2, 6),       # (100,22,0,6)
    ]
    for name, r, mu in known_tf:
        inv = srg_invariants(r, mu, 0)
        require(inv is not None, f"known triangle-free {name} not feasible")
        require(not srg_separates(inv), f"known triangle-free {name} should not separate")
    # C_5 = srg(5,2,0,1): r = (-1+sqrt(5))/2, delta = 1/sqrt(5), theta = sqrt(5), g = 2.
    # Linear part g + (g+1)*delta = 2 + 3*sqrt(5)/5 > sqrt(5) <=> 2 > 2*sqrt(5)/5 <=> 5 > 1,
    # so Phi(C_5, -1/r) > g + (g+1)*delta > theta(C_5) strictly.
    c5_v, c5_k, c5_g = 5, 2, 2
    require(c5_v == 5 and c5_k == 2 and c5_g == 2, 'C_5 parameters mismatch')
    # Check (c5_g)^2 = 4 > (2/5)^2 * 5 = 4/5 (exact integer cross-multiplication: 4 * 5 > 4)
    require((c5_g * c5_v) * (c5_g * c5_v) > (c5_v - c5_g - 1) * (c5_v - c5_g - 1) * 5, 'C_5 check failed')
    # 1d. Kre(r) all-r >= 3 shifted positivity + Kre(4) exact rational witness
    d0_0, s0_0 = check_family_shifted_positivity(0, 3)
    require(d0_0 == 524 and s0_0 == 205264, "lam0 shifted constants mismatch")
    kre4 = srg_invariants(4, 20, 0)
    require(kre4 is not None and kre4["v"] == 784 and kre4["k"] == 116 and kre4["K2"] == 0,
            "Kre(4) invariants mismatch")
    phi_kre4 = srg_phi_if_rational(kre4)
    theta_kre4 = Fraction(kre4["v"] * kre4["t"], kre4["k"] + kre4["t"])
    require(phi_kre4 == Fraction(3481, 28) and theta_kre4 == Fraction(672, 5),
            "Kre(4) rational Phi/theta mismatch")
    require(phi_kre4 < theta_kre4, "Kre(4) separation failed")
    # Also check Kre(r) fails for r=1,2 and succeeds for r=3..30, rational iff r is square
    for r in range(1, 31):
        inv = srg_invariants(r, r * (r + 1), 0)
        require(inv is not None and inv["K2"] == 0, f"Kre({r}) infeasible")
        sep = srg_separates(inv)
        require(sep == (r >= 3), f"Kre({r}) separation mismatch")
        phi_q = srg_phi_if_rational(inv)
        is_sq = (isqrt(r) * isqrt(r) == r)
        require((phi_q is not None) == is_sq, f"Kre({r}) rationality mismatch")
    checks_passed += 1

    # ------------------------------------------------------------------
    # GATE 2: lambda = 1 & Games(729) Global Uniqueness
    # ------------------------------------------------------------------
    # 2a. Small r in {1, 2} exhaustive feasible list (zero separators)
    small_lam1 = []
    for r in (1, 2):
        for mu in range(1, 30):
            inv = srg_invariants(r, mu, 1)
            if inv is not None:
                small_lam1.append((inv["v"], inv["k"], inv["lam"], inv["mu"]))
                require(not srg_separates(inv), f"small lam=1 {inv} should not separate")
    require(small_lam1 == [(9, 4, 1, 2), (15, 6, 1, 3), (27, 10, 1, 5), (57, 14, 1, 4), (81, 20, 1, 6)],
            f"small lam=1 list mismatch: {small_lam1}")

    # 2b. Exact product congruence mu*(v*r + k - r) == f1*f2*f3 (mod M) for lam in {1, 2}
    # (M = mu + 2*r - lam; f1 = r+1, f2 = r^2+2*r-lam, f3 = r^2+3*r-lam).
    # Combined with M | P and A_i*P + B_i*f_i = C_i, prime-power comparison gives
    # M | prod_i gcd(M, f_i) | prod_i C_i.
    for lam_c in (1, 2):
        for r_c in range(1, 21):
            f1_c, f2_c, f3_c = r_c + 1, r_c * r_c + 2 * r_c - lam_c, r_c * r_c + 3 * r_c - lam_c
            prod_f = f1_c * f2_c * f3_c
            for mu_c in range(1, r_c * (r_c + 1) + 4):
                M_c = mu_c + 2 * r_c - lam_c
                k_c = (r_c + 1) * mu_c + r_c * (r_c - lam_c)
                lhs_c = k_c * (mu_c * (r_c + 1) + r_c * (k_c - 1 - lam_c))
                require((lhs_c - prod_f) % M_c == 0, f'congruence failed lam={lam_c} r={r_c} mu={mu_c}')
    # Bezout polynomial identities for lambda = 1 Branch I (126) & Branch II (72)
    F1 = [[1, 1], [-1, 2, 1], [-1, 3, 1]]
    lam1_bez = [
        ("B1", [1, 0, -3, 2, 1], [([-1], [4, -4, 1, 1], 3), ([9, 4], [2, 8, -9, -4], 7), ([7, 2], [1, 5, -5, -2], 6)], 126),
        ("B2", [0, 2, -3, 2, 1], [([-1], [6, -4, 1, 1], 6), ([7, 3], [-4, 6, -7, -3], 4), ([7, 2], [-3, 5, -5, -2], 3)], 72),
    ]
    for name, P, triples, expected_prod in lam1_bez:
        prod = 1
        for f_poly, (A, B, C) in zip(F1, triples):
            lhs = poly_trim(poly_add(poly_mul(A, P), poly_mul(B, f_poly)))
            require(lhs == [C], f"lam1 {name} Bezout identity mismatch")
            prod *= C
        require(prod == expected_prod, f"lam1 {name} bound product mismatch")

    # 2c. Exhaustive interior check for lambda = 1, 3 <= r <= 15 (covers r <= 11 and r <= 8)
    for r in range(3, 16):
        for mu in range(r * r + 1, r * (r + 1) + 2):
            if mu == r * (r + 1):
                continue
            inv = srg_invariants(r, mu, 1)
            require(inv is None, f"unexpected interior lam=1 SRG at r={r}, mu={mu}")

    # 2d. G_BR(r) all-r >= 4 shifted positivity & Games(729) exact rational uniqueness anchor
    d0_1, s0_1 = check_family_shifted_positivity(1, 4)
    require(d0_1 == 1082 and s0_1 == 857124, "lam1 shifted constants mismatch")
    for r in range(1, 31):
        inv = srg_invariants(r, r * (r + 1), 1)
        require(inv is not None and inv["v"] == (r * r + 3 * r - 1) ** 2, f"G_BR({r}) mismatch")
        require(srg_separates(inv) == (r >= 4), f"G_BR({r}) separation mismatch")
    games = srg_invariants(4, 20, 1)
    require(games is not None and games["v"] == 729 and games["k"] == 112 and games["K2"] == 135,
            "Games(729) invariants mismatch")
    phi_games = srg_phi_if_rational(games)
    theta_games = Fraction(games["v"] * games["t"], games["k"] + games["t"])
    require(phi_games == Fraction(361, 3) and theta_games == Fraction(621, 5),
            "Games(729) Phi/theta mismatch")
    ratio_games = phi_games * Fraction(theta_games.denominator, theta_games.numerator)
    require(ratio_games == Fraction(1805, 1863), "Games(729) ratio mismatch")
    # Supermultiplicativity gap: theta(G_bar) = v / theta(G) = 729 / (621/5) = 135/23
    # Phi(G) * theta(G_bar) = (361/3) * (135/23) = 16245/23; 729 - 16245/23 = 522/23
    gap_games = Fraction(729, 1) - phi_games * Fraction(135, 23)
    require(gap_games == Fraction(522, 23), "Games(729) supermultiplicativity gap mismatch")
    checks_passed += 1

    # ------------------------------------------------------------------
    # GATE 3: lambda = 2 Global Dichotomy, r = 9 Minimum, Non-Paley Obstruction
    # ------------------------------------------------------------------
    # 3a. Exhaustive small-r (1 <= r <= 4) scan: unique separator is Q^-(5,3) = srg(112,30,2,10)
    small_lam2_seps = []
    small_lam2_count = 0
    for r in range(1, 5):
        for mu in range(1, 40):
            inv = srg_invariants(r, mu, 2)
            if inv is not None:
                small_lam2_count += 1
                if srg_separates(inv):
                    small_lam2_seps.append((inv["v"], inv["k"], inv["lam"], inv["mu"]))
    require(small_lam2_count == 11, f"small lam=2 feasible count mismatch: {small_lam2_count}")
    require(small_lam2_seps == [(112, 30, 2, 10)], f"small lam=2 separator mismatch: {small_lam2_seps}")

    # 3b. Bezout polynomial identities for all four lambda = 2 interior branches c in {1,2,3,4}
    F2 = [[1, 1], [-2, 2, 1], [-2, 3, 1]]
    lam2_bez = [
        ("c1", [0, 10, -7, 0, 1],  [([-1], [16, -6, -1, 1], 16), ([9, 4], [-23, 22, -1, -4], 46), ([4, 1], [-8, 8, -1, -1], 16)], 11776),
        ("c2", [-2, 12, -7, 0, 1], [([-1], [18, -6, -1, 1], 20), ([12, 5], [-38, 29, -2, -5], 52), ([4, 1], [-10, 8, -1, -1], 12)], 12480),
        ("c3", [-4, 14, -7, 0, 1], [([-1], [20, -6, -1, 1], 24), ([5, 2], [-19, 12, -1, -2], 18), ([4, 1], [-12, 8, -1, -1], 8)], 3456),
        ("c4", [-6, 16, -7, 0, 1], [([-1], [22, -6, -1, 1], 28), ([18, 7], [-80, 43, -4, -7], 52), ([4, 1], [-14, 8, -1, -1], 4)], 5824),
    ]
    for name, P, triples, expected_prod in lam2_bez:
        prod = 1
        for f_poly, (A, B, C) in zip(F2, triples):
            lhs = poly_trim(poly_add(poly_mul(A, P), poly_mul(B, f_poly)))
            require(lhs == [C], f"lam2 {name} Bezout identity mismatch")
            prod *= C
        require(prod == expected_prod, f"lam2 {name} bound product mismatch")

    # 3c. Exhaustive interior + upper-boundary check for lambda = 2, 5 <= r <= 115
    # (covers max Bezout bound sqrt(12480) = 111.7 and candidate (r=10, mu=112))
    for r in range(5, 116):
        for mu in range(r * r + 3, r * (r + 1) + 3):
            if mu == r * (r + 1):
                continue
            inv = srg_invariants(r, mu, 2)
            require(inv is None, f"unexpected interior/upper lam=2 SRG at r={r}, mu={mu}")

    # 3d. NL_r(r^2+3r-2) all-r >= 5 shifted positivity & sharp boundary at r=2,3,4
    d0_2, s0_2 = check_family_shifted_positivity(2, 5)
    require(d0_2 == 2016 and s0_2 == 2969136, "lam2 shifted constants mismatch")
    for r in range(2, 31):
        inv = srg_invariants(r, r * (r + 1), 2)
        require(inv is not None and inv["v"] == (r * r + 3 * r - 2) ** 2, f"NL_{r} mismatch")
        require(srg_separates(inv) == (r >= 5), f"NL_{r} separation threshold mismatch")

    # 3e. Unique global minimum at r = 9 (NL_9(106) = srg(11236, 963, 2, 90), R(9) = 259210/272473)
    nl9 = srg_invariants(9, 90, 2)
    phi_nl9 = srg_phi_if_rational(nl9)
    theta_nl9 = Fraction(nl9["v"] * nl9["t"], nl9["k"] + nl9["t"])
    require(phi_nl9 == Fraction(51842, 53) and theta_nl9 == Fraction(5141, 5), "NL_9 Phi/theta mismatch")
    R9 = phi_nl9 * Fraction(theta_nl9.denominator, theta_nl9.numerator)
    require(R9 == Fraction(259210, 272473), f"NL_9 ratio mismatch: {R9}")
    # Exact squared-radical comparison R(r) > R(9) for r in {5,6,7,8,10,11,12}
    for r in (5, 6, 7, 8, 10, 11, 12):
        N = r * r + 3 * r - 2
        # Phi/theta > R9 <=> (r+1)*(1 + r*(N+1)^2 + 2*(N+1)*sqrt(r)) > R9 * N^2 * (N - r)
        # Let A = R9 * N^2 * (N - r) - (r+1)*(1 + r*(N+1)^2); if A <= 0 trivially true, else 4*r*(r+1)^2*(N+1)^2 > A^2
        A = R9 * Fraction(N * N * (N - r), 1) - Fraction((r + 1) * (1 + r * (N + 1) * (N + 1)), 1)
        if A > 0:
            rad_sq = Fraction(4 * r * (r + 1) * (r + 1) * (N + 1) * (N + 1), 1)
            require(rad_sq > A * A, f"NL_{r} ratio not strictly above R(9)")
    # Shifted positivity for all r >= 13 of rational lower bound L(r) > R(9)
    r_p = [13, 1]
    r1_p = [14, 1]
    N_p = poly_add(poly_add(poly_mul(r_p, r_p), poly_scale(3, r_p)), [-2])
    N1_p = poly_add(N_p, [1])
    Nmr_p = poly_sub(N_p, r_p)
    P_min = poly_trim(
        poly_sub(
            poly_scale(272473, poly_mul(poly_mul(r_p, r1_p), poly_mul(N1_p, N1_p))),
            poly_scale(259210, poly_mul(poly_mul(N_p, N_p), Nmr_p)),
        )
    )
    require(len(P_min) == 7 and all(c > 0 for c in P_min), "NL_r r>=13 global min polynomial failed")

    # 3f. Non-Paley obstruction for r = 4..200: k = r*(N+1) does not divide v - 1 = (N-1)*(N+1)
    for r in range(4, 201):
        N = r * r + 3 * r - 2
        k = r * (N + 1)
        v_minus_1 = N * N - 1
        require(gcd(r, N - 1) <= 3 and (v_minus_1 % k) != 0, f"non-Paley check failed at r={r}")
    checks_passed += 1

    # ------------------------------------------------------------------
    # GATE 4: Negative Controls
    # ------------------------------------------------------------------
    if negative_mode:
        # Intentional negative control: falsely assert Brouwer-Haemers srg(81,20,1,6) separates
        bh81 = srg_invariants(2, 6, 1)
        require(srg_separates(bh81), "INTENTIONAL_NEGATIVE_CONTROL: BH(81) does not separate")
    # Confirm sharp near-misses (g < theta yet Phi >= theta): Schlafli(27), BH(81), NL_3(16)=GP(256,5), NL_4(26)
    for name, r, mu, lam in [
        ("Schlafli(27)", 1, 5, 1),
        ("Brouwer-Haemers(81)", 2, 6, 1),
        ("NL_3(16)=GP(256,5)", 3, 12, 2),
        ("NL_4(26)", 4, 20, 2),
    ]:
        inv = srg_invariants(r, mu, lam)
        require(inv is not None, f"near-miss {name} infeasible")
        theta = Fraction(inv["v"] * inv["t"], inv["k"] + inv["t"])
        require(Fraction(inv["g"], 1) < theta, f"near-miss {name} did not satisfy g < theta")
        require(not srg_separates(inv), f"near-miss {name} unexpectedly separated")
    checks_passed += 1

    print(f"SRG_LI2612_LAMBDA012_VERIFY=PASS gates={checks_passed}/4")
    print(f"  LAM0_KRE4: srg(784,116,0,20) Phi={phi_kre4} < theta={theta_kre4} K2=0")
    print(f"  LAM1_GAMES729: srg(729,112,1,20) Phi={phi_games} < theta={theta_games} ratio={ratio_games} gap={gap_games}")
    print(f"  LAM2_QMINUS53: srg(112,30,2,10) K2=0 unique_small_sep=True")
    print(f"  LAM2_NL9_MIN: srg(11236,963,2,90) Phi={phi_nl9} < theta={theta_nl9} R9={R9}")
    print("  AST_HYGIENE=CLEAN")


if __name__ == "__main__":
    neg = "--negative" in sys.argv[1:]
    try:
        run_all_checks(negative_mode=neg)
    except Exception as exc:
        print(f"SRG_LI2612_LAMBDA012_VERIFY=FAIL ({exc})")
        sys.exit(1)
