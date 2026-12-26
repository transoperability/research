#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Universal All-n Complete-Graph Classification, Foster-Leverage Null Trace Laws,
  All-q Discrete Parity Dichotomy, and Permutation-Null Factorization for Hodge Vorticity.

Standards:
  - Pure Python 3.9+ stdlib only (0 float, 0 assert, -I -B -O safe)
  - Exact integer and Fraction arithmetic throughout
  - Final line: POSITIVE_CONTROL 7/7 PASS | NEGATIVE_CONTROL 3/3 PASS
"""

import ast
from fractions import Fraction
from itertools import combinations, permutations, product
import pathlib
import sys


# ---------------------------------------------------------------------------
# Exact rational linear algebra helpers (zero floats, zero asserts)
# ---------------------------------------------------------------------------

def mat_invert_exact(A):
    """Exact Gauss-Jordan inverse of square matrix A of Fractions."""
    n = len(A)
    aug = [
        [Fraction(A[i][j]) for j in range(n)]
        + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][c] - f * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def build_graph_hodge(n, edges, custom_weights=None):
    """
    Build incidence matrix B1 (n x m), triangle-degree weights D2 (length m),
    reduced weighted Laplacian G0 = (B1 D2 B1^T)_{>=1, >=1}, its inverse,
    weighted gradient projection Pi_grad, rotational projection Pi_rot,
    leverage scores p_e, and null trace Q(G, D2).
    """
    m = len(edges)
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    if custom_weights is None:
        w = []
        for u, v in edges:
            deg_tri = len(adj[u].intersection(adj[v]))
            w.append(Fraction(deg_tri if deg_tri >= 1 else 1))
    else:
        w = [Fraction(x) for x in custom_weights]

    # B1: n x m with -1 at tail u, +1 at head v
    B1 = [[Fraction(0) for _ in range(m)] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        B1[u][idx] = Fraction(-1)
        B1[v][idx] = Fraction(1)

    # Reduced B0: rows 1..n-1
    B0 = B1[1:]
    nr = n - 1
    G0 = [[Fraction(0) for _ in range(nr)] for _ in range(nr)]
    for i in range(nr):
        for j in range(nr):
            s = Fraction(0)
            for e in range(m):
                if B0[i][e] != 0 and B0[j][e] != 0:
                    s += B0[i][e] * w[e] * B0[j][e]
            G0[i][j] = s
    G0_inv = mat_invert_exact(G0)
    if G0_inv is None:
        return None

    # Compute M_tmp = G0_inv * B0 (nr x m)
    G0inv_B0 = [[Fraction(0) for _ in range(m)] for _ in range(nr)]
    for i in range(nr):
        for e in range(m):
            u, v = edges[e]
            val = Fraction(0)
            if u >= 1:
                val -= G0_inv[i][u - 1]
            if v >= 1:
                val += G0_inv[i][v - 1]
            G0inv_B0[i][e] = val

    # Pi_grad = B0^T * G0_inv * B0 * D2 (m x m)
    Pi_grad = [[Fraction(0) for _ in range(m)] for _ in range(m)]
    for e1 in range(m):
        u1, v1 = edges[e1]
        for e2 in range(m):
            val = Fraction(0)
            if u1 >= 1:
                val -= G0inv_B0[u1 - 1][e2]
            if v1 >= 1:
                val += G0inv_B0[v1 - 1][e2]
            Pi_grad[e1][e2] = val * w[e2]

    Pi_rot = [
        [Fraction(1 if i == j else 0) - Pi_grad[i][j] for j in range(m)]
        for i in range(m)
    ]

    # Leverage scores p_e = (Pi_grad)_{ee} = w_e * b_e^T G0_inv b_e
    p = [Pi_grad[e][e] for e in range(m)]
    W = sum(w, Fraction(0))
    # Direct trace Q = 1 - tr(G0_inv B0 D2^2 B0^T) / tr(D2)
    T_direct = Fraction(0)
    for i in range(nr):
        for e in range(m):
            if B0[i][e] != 0:
                T_direct += G0inv_B0[i][e] * (w[e] * w[e]) * B0[i][e]
    Q = Fraction(1) - T_direct / W
    return {
        "n": n,
        "m": m,
        "edges": edges,
        "w": w,
        "W": W,
        "B1": B1,
        "Pi_grad": Pi_grad,
        "Pi_rot": Pi_rot,
        "p": p,
        "T": T_direct,
        "Q": Q,
    }


def wrap_turns_exact(diff):
    """
    Wrap a rational phase difference (in turns, i.e. divided by 2*pi)
    into (-1/2, 1/2].
    """
    d = Fraction(diff)
    # Reduce modulo 1 into (-1/2, 1/2]
    k = d.numerator // d.denominator
    r = d - k
    if r > Fraction(1, 2):
        r -= 1
    elif r <= Fraction(-1, 2):
        r += 1
    return r


def wrap_int_mod_q(diff_int, q):
    """
    Wrap an integer difference mod q into the half-open interval
    (-q/2, q/2] (i.e., {-(q-1)//2, ..., (q-1)//2} for odd q,
    and {-(q//2)+1, ..., q//2} for even q).
    """
    r = diff_int % q
    if 2 * r > q:
        r -= q
    return r


def edge_energy_and_rot_energy(hodge, X):
    """Exact ||X||_E^2 and ||Pi_rot X||_E^2 in Fraction arithmetic."""
    m = hodge["m"]
    w = hodge["w"]
    Pi_rot = hodge["Pi_rot"]
    R = [
        sum(Pi_rot[i][j] * X[j] for j in range(m))
        for i in range(m)
    ]
    eX = sum(w[i] * X[i] * X[i] for i in range(m))
    eR = sum(w[i] * R[i] * R[i] for i in range(m))
    return eX, eR, R


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 1: Theorem 1 — All-n K_n Classification & Analytic K_4 Obstruction
# ---------------------------------------------------------------------------

def check_positive_control_1():
    # Part A: Analytic K_4 obstruction — every nonempty Eulerian subgraph of K_4
    # with edge signs in {-1, +1} (balanced in-deg = out-deg) has a triangle with
    # sum not divisible by 4.
    edges_k4 = list(combinations(range(4), 2))
    eulerian_nonempty = 0
    for y in product((-1, 0, 1), repeat=6):
        if all(v == 0 for v in y):
            continue
        # Check ker(B1)
        deg = [0, 0, 0, 0]
        for (u, v), val in zip(edges_k4, y):
            deg[u] -= val
            deg[v] += val
        if any(d != 0 for d in deg):
            continue
        eulerian_nonempty += 1
        # Check triangle sums mod 4
        ymap = {}
        for (u, v), val in zip(edges_k4, y):
            ymap[(u, v)] = val
            ymap[(v, u)] = -val
        all_div4 = True
        for a, b, c in combinations(range(4), 3):
            tsum = ymap[(a, b)] + ymap[(b, c)] + ymap[(c, a)]
            if tsum % 4 != 0:
                all_div4 = False
                break
        if all_div4:
            return False, f"unexpected K4 Eulerian mod-4 witness {y}"
    # K4 has 4*2 = 8 directed 3-cycles and 3*2 = 6 directed 4-cycles => 14 total
    if eulerian_nonempty != 14:
        return False, f"expected 14 nonempty unit Eulerian flows on K4, got {eulerian_nonempty}"

    # Cross-check baseline 3^6 = 729 histogram
    hist = [0] * 7
    for a in product((-1, 0, 1), repeat=6):
        s = [0, 0, 0, 0]
        for (u, v), t in zip(edges_k4, a):
            s[u] -= t
            s[v] += t
        mx = max(abs(4 * t - s[v] + s[u]) for (u, v), t in zip(edges_k4, a))
        hist[mx] += 1
    if hist != [15, 0, 204, 168, 186, 120, 36]:
        return False, f"K4 histogram mismatch: {hist}"

    # Part B: Universal 3-cluster construction for ALL n in {3} U {5..30}
    # For EVERY integer c with n/4 < c < n/2:
    # a = n - 2c vertices at 0, c at +c/n turns, c at -c/n turns.
    total_valid_constructions = 0
    for n in [3] + list(range(5, 31)):
        c_min = n // 4 + 1
        c_max = (n - 1) // 2
        if c_min > c_max:
            return False, f"no valid c for n={n}"
        for c in range(c_min, c_max + 1):
            a = n - 2 * c
            alpha = Fraction(c, n)
            # Check strict interior bounds analytically and directly
            phases = [Fraction(0)] * a + [alpha] * c + [-alpha] * c
            # Check vertex balances and max |X_e| < 1/2
            max_abs = Fraction(0)
            nonzero = False
            bal = [Fraction(0)] * n
            for u in range(n):
                for v in range(u + 1, n):
                    x = wrap_turns_exact(phases[v] - phases[u])
                    ax = abs(x)
                    if ax > max_abs:
                        max_abs = ax
                    if x != 0:
                        nonzero = True
                    bal[u] -= x
                    bal[v] += x
            if not nonzero:
                return False, f"zero flow at n={n}, c={c}"
            if max_abs >= Fraction(1, 2):
                return False, f"not strictly interior at n={n}, c={c}: max={max_abs}"
            if any(b != 0 for b in bal):
                return False, f"unbalanced at n={n}, c={c}: {bal}"
            total_valid_constructions += 1

    return True, f"K4_eulerian=14(0_mod4) hist_729=OK Kn_3cluster_n3_5to30={total_valid_constructions}"


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 2: Theorem 2A — Foster-Leverage Identity, Covariance Sign & Bounds
# ---------------------------------------------------------------------------

def check_positive_control_2():
    # 5 baseline graphs + 2 non-uniform test graphs
    graphs = [
        ("Diamond", 4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)], Fraction(7, 18)),
        ("Grid3x3", 9, [
            (0, 1), (1, 2), (3, 4), (4, 5), (6, 7), (7, 8),
            (0, 3), (3, 6), (1, 4), (4, 7), (2, 5), (5, 8)
        ], Fraction(1, 3)),
        ("K4", 4, list(combinations(range(4), 2)), Fraction(1, 2)),
        ("Petersen", 10, [
            (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
            (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
            (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)
        ], Fraction(2, 5)),
        ("P5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], Fraction(0)),
        ("K4_plus_pendant", 5, list(combinations(range(4), 2)) + [(0, 4)], Fraction(6, 13)),
        ("K5_minus_e", 5, [e for e in combinations(range(5), 2) if e != (3, 4)], None),
    ]
    checked = 0
    for name, n, edges, expected_Q in graphs:
        h = build_graph_hodge(n, edges)
        if h is None:
            return False, f"singular Laplacian on {name}"
        m = h["m"]
        w = h["w"]
        p = h["p"]
        W = h["W"]
        Q = h["Q"]
        if expected_Q is not None and Q != expected_Q:
            return False, f"{name}: Q={Q} != expected {expected_Q}"
        # Foster check: sum p_e = n - 1, 0 <= p_e <= 1
        if sum(p, Fraction(0)) != Fraction(n - 1):
            return False, f"{name}: Foster sum failed"
        if any(pe < 0 or pe > 1 for pe in p):
            return False, f"{name}: leverage out of [0,1]"
        # Identity 1: Q = 1 - sum(w_e p_e) / W
        Q_foster = Fraction(1) - sum(w[e] * p[e] for e in range(m)) / W
        if Q != Q_foster:
            return False, f"{name}: Foster identity mismatch"
        # Identity 2: Q - Q_unw = -Cov_E(w, p) / w_bar
        Q_unw = Fraction(m - n + 1, m)
        w_bar = W / m
        p_bar = Fraction(n - 1, m)
        cov_wp = sum((w[e] - w_bar) * (p[e] - p_bar) for e in range(m)) / m
        if Q - Q_unw != -cov_wp / w_bar:
            return False, f"{name}: covariance sign law mismatch"
        # Sharp sorted-weight bounds
        ws = sorted(w)
        q_lo = Fraction(1) - sum(ws[m - (n - 1):], Fraction(0)) / W
        q_hi = Fraction(1) - sum(ws[:n - 1], Fraction(0)) / W
        if not (q_lo <= Q <= q_hi):
            return False, f"{name}: sorted-weight bound violated"
        checked += 1

    # Also verify S1000 unweighted fraction
    s1000_N, s1000_M = 998, 232384
    if Fraction(s1000_M - s1000_N + 1, s1000_M) != Fraction(231387, 232384):
        return False, "S1000 unweighted fraction mismatch"

    return True, f"graphs_verified={checked}/7 baseline_5_exact=OK foster_cov_bounds=OK"


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 3: Theorem 2B — Infinite Two-Sided Separation Families B_k and K_r^+
# ---------------------------------------------------------------------------

def check_positive_control_3():
    # Family 1: k-book B_k for k = 2..12 -> strictly below Q_unw
    bk_count = 0
    for k in range(2, 13):
        n = k + 2
        edges = [(0, 1)]
        for j in range(2, n):
            edges.append((0, j))
            edges.append((1, j))
        h = build_graph_hodge(n, edges)
        Q_formula = Fraction(4 * k - 1, 9 * k)
        Q_unw = Fraction(k, 2 * k + 1)
        diff_formula = -Fraction((k - 1) * (k - 1), 9 * k * (2 * k + 1))
        if h["Q"] != Q_formula:
            return False, f"B_{k}: Q={h['Q']} != {Q_formula}"
        if h["Q"] - Q_unw != diff_formula or diff_formula >= 0:
            return False, f"B_{k}: diff mismatch"
        bk_count += 1

    # Family 2: K_r^+ (K_r + pendant edge) for r = 3..12 -> strictly above Q_unw for r >= 4
    kr_count = 0
    for r in range(3, 13):
        n = r + 1
        edges = list(combinations(range(r), 2)) + [(0, r)]
        h = build_graph_hodge(n, edges)
        Q_formula = Fraction((r - 1) * (r - 2) * (r - 2), r * (r - 1) * (r - 2) + 2)
        Q_unw = Fraction((r - 1) * (r - 2), r * r - r + 2)
        diff_formula = Fraction(
            2 * (r - 1) * (r - 2) * (r - 3),
            (r * r - r + 2) * (r * (r - 1) * (r - 2) + 2),
        )
        if h["Q"] != Q_formula:
            return False, f"K_{r}^+: Q={h['Q']} != {Q_formula}"
        if h["Q"] - Q_unw != diff_formula:
            return False, f"K_{r}^+: diff mismatch"
        if r == 3 and diff_formula != 0:
            return False, "K_3^+ should have diff=0"
        if r >= 4 and diff_formula <= 0:
            return False, f"K_{r}^+ should have diff>0"
        kr_count += 1

    return True, f"B_k_strictly_below={bk_count}/11 K_r_plus_strictly_above={kr_count - 1}/9(r=3_eq)"


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 4: Theorem 3A — Universal Odd-q Discrete Wrapped-Moment Law
# ---------------------------------------------------------------------------

def check_positive_control_4():
    test_cases = [
        ("K3", 3, [(0, 1), (1, 2), (2, 0)], [3, 5, 7, 9]),
        ("Diamond", 4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)], [3, 5, 7]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [3, 5, 7]),
    ]
    checked = 0
    k3_q9_sq_sum = None
    for name, n, edges, qs in test_cases:
        h = build_graph_hodge(n, edges)
        m = h["m"]
        for q in qs:
            # Fix t_0 = 0 by translation invariance of wrapped differences (factor q)
            cov_sum = [[0 for _ in range(m)] for _ in range(m)]
            num_cfg = q ** (n - 1)
            for rest in product(range(q), repeat=n - 1):
                t = (0,) + rest
                X = [wrap_int_mod_q(t[v] - t[u], q) for (u, v) in edges]
                for i in range(m):
                    xi = X[i]
                    for j in range(m):
                        cov_sum[i][j] += xi * X[j]
            # Exact expected matrix E[XX^T] = ((q^2 - 1)/12) I_m
            expected_diag = Fraction(q * q - 1, 12)
            for i in range(m):
                for j in range(m):
                    val = Fraction(cov_sum[i][j], num_cfg)
                    exp_val = expected_diag if i == j else Fraction(0)
                    if val != exp_val:
                        return False, f"{name} q={q}: E[X_{i}X_{j}]={val} != {exp_val}"
            if name == "K3" and q == 9:
                k3_q9_sq_sum = cov_sum[0][0] * q
            # Verify exact finite-grid energy ratio == Q(G, D2)
            # E[||R||_E^2] = tr(D2 Pi_rot E[XX^T])
            w = h["w"]
            Pi_rot = h["Pi_rot"]
            num_E = Fraction(0)
            den_E = Fraction(0)
            for i in range(m):
                den_E += w[i] * Fraction(cov_sum[i][i], num_cfg)
                for j in range(m):
                    num_E += w[i] * Pi_rot[i][j] * Fraction(cov_sum[j][i], num_cfg)
            if num_E / den_E != h["Q"]:
                return False, f"{name} q={q}: Q_grid={num_E/den_E} != Q={h['Q']}"
            checked += 1

    if k3_q9_sq_sum != 4860:
        return False, f"K3 q=9 sum x_01^2={k3_q9_sq_sum} != 4860"

    return True, f"odd_q_exact_checks={checked}/10 K3_q9_sum_sq={k3_q9_sq_sum}"


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 5: Theorem 3B — Exact Even-q Orientation-Bias Dichotomy
# ---------------------------------------------------------------------------

def check_positive_control_5():
    # Test TWO orientations of K3 (cyclic vs acyclic) and Diamond (oriented vs reversed)
    cases = [
        ("K3_cyclic", 3, [(0, 1), (1, 2), (2, 0)], [4, 6, 8], 1),
        ("K3_acyclic", 3, [(0, 1), (1, 2), (0, 2)], [4, 6, 8], -1),
        ("Diamond_oriA", 4, [(0, 1), (1, 2), (2, 0), (1, 3), (3, 0)], [4, 6], 1),
        ("Diamond_oriB", 4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)], [4, 6], -1),
    ]
    checked = 0
    for name, n, edges, qs, expected_sign in cases:
        h = build_graph_hodge(n, edges)
        m = h["m"]
        w = h["w"]
        W = h["W"]
        Pi_rot = h["Pi_rot"]
        # Quadratic form 1^T D2 Pi_rot 1
        quad1 = sum(w[i] * Pi_rot[i][j] for i in range(m) for j in range(m))
        for q in qs:
            cov_sum = [[0 for _ in range(m)] for _ in range(m)]
            num_cfg = q ** (n - 1)
            for rest in product(range(q), repeat=n - 1):
                t = (0,) + rest
                X = [wrap_int_mod_q(t[v] - t[u], q) for (u, v) in edges]
                for i in range(m):
                    xi = X[i]
                    for j in range(m):
                        cov_sum[i][j] += xi * X[j]
            # Verify E[XX^T] = ((q^2 - 1)/12) I_m + (1/4) 1 1^T
            for i in range(m):
                for j in range(m):
                    val = Fraction(cov_sum[i][j], num_cfg)
                    exp_val = (
                        Fraction(q * q + 2, 12) if i == j else Fraction(1, 4)
                    )
                    if val != exp_val:
                        return False, f"{name} q={q}: cov mismatch {val} != {exp_val}"
            # Verify exact energy ratio and orientation bias formula
            num_E = Fraction(0)
            den_E = Fraction(0)
            for i in range(m):
                den_E += w[i] * Fraction(cov_sum[i][i], num_cfg)
                for j in range(m):
                    num_E += w[i] * Pi_rot[i][j] * Fraction(cov_sum[j][i], num_cfg)
            q_grid = num_E / den_E
            bias_formula = Fraction(3, q * q + 2) * (quad1 / W - h["Q"])
            if q_grid - h["Q"] != bias_formula:
                return False, f"{name} q={q}: bias mismatch"
            if expected_sign > 0 and bias_formula <= 0:
                return False, f"{name} q={q}: expected positive bias, got {bias_formula}"
            if expected_sign < 0 and bias_formula >= 0:
                return False, f"{name} q={q}: expected negative bias, got {bias_formula}"
            checked += 1

    return True, f"even_q_orientation_bias_checks={checked}/10 pos_and_neg_verified=OK"


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 6: Theorem 4 — Universal Permutation-Null Factorization Theorem
# ---------------------------------------------------------------------------

def check_positive_control_6():
    # Graphs on N = 4 and N = 5 (exhaustive over ALL N! = 24 or 120 permutations!)
    graph_specs = [
        ("Diamond_N4", 4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)], None),
        ("Diamond_customW", 4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)], [5, 2, 3, 7, 1]),
        ("K4_plus_pendant_N5", 5, list(combinations(range(4), 2)) + [(0, 4)], None),
        ("House_N5", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (2, 4), (3, 4)], None),
        ("C5_N5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], None),
    ]
    # Eligible (antipodal-free, non-constant) phase vectors in turns
    phases_by_n = {
        4: [
            # Semicircle-contained -> V_H(K4) = 0
            [Fraction(0), Fraction(1, 11), Fraction(2, 11), Fraction(4, 11)],
            # Non-semicircle intermediate -> 0 < V_H(K4) < 1
            [Fraction(0), Fraction(2, 7), Fraction(4, 7), Fraction(6, 7)],
        ],
        5: [
            # Semicircle-contained -> V_H(K5) = 0
            [Fraction(0), Fraction(1, 13), Fraction(2, 13), Fraction(3, 13), Fraction(5, 13)],
            # Intermediate -> 0 < V_H(K5) < 1
            [Fraction(0), Fraction(1, 9), Fraction(3, 9), Fraction(6, 9), Fraction(7, 9)],
            # K5 unit-vorticity -> V_H(K5) = 1 -> exact factor N/(N-2) = 5/3!
            [Fraction(0), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)],
        ],
    }

    checked = 0
    hit_zero_factor = 0
    hit_max_factor = 0
    for gname, n, edges, cw in graph_specs:
        h = build_graph_hodge(n, edges, custom_weights=cw)
        h_kn = build_graph_hodge(n, list(combinations(range(n), 2)))
        m = h["m"]
        B1 = h["B1"]
        # Precompute B1^T B1
        BtB = [
            [sum(B1[v][i] * B1[v][j] for v in range(n)) for j in range(m)]
            for i in range(m)
        ]
        for theta in phases_by_n[n]:
            # Compute pairwise wrapped differences d_{ij}
            d = [
                [wrap_turns_exact(theta[j] - theta[i]) for j in range(n)]
                for i in range(n)
            ]
            # Verify eligibility: antipodal-free (|d_{ij}| < 1/2) & non-constant
            for i in range(n):
                for j in range(n):
                    if abs(d[i][j]) >= Fraction(1, 2):
                        return False, f"test phase not antipodal-free: {theta}"
            # Exact mu2 and tau
            mu2 = sum(
                d[i][j] * d[i][j] for i in range(n) for j in range(n) if i != j
            ) / Fraction(n * (n - 1))
            tau = sum(
                d[i][j] * d[j][k]
                for i in range(n) for j in range(n) for k in range(n)
                if i != j and j != k and i != k
            ) / Fraction(n * (n - 1) * (n - 2))

            # Exact V_H(K_n; theta)^2
            X_kn = [d[u][v] for (u, v) in h_kn["edges"]]
            eX_kn, eR_kn, _ = edge_energy_and_rot_energy(h_kn, X_kn)
            vh2_kn = eR_kn / eX_kn
            factor = Fraction(1) + Fraction(2) * tau / mu2
            if factor != Fraction(n, n - 2) * vh2_kn:
                return False, f"{gname}: factor identity mismatch {factor} != {Fraction(n, n-2)*vh2_kn}"

            # Exhaustive average over ALL N! permutations in S_N
            cov_sum = [[Fraction(0) for _ in range(m)] for _ in range(m)]
            tot_eX = Fraction(0)
            tot_eR = Fraction(0)
            n_perms = 0
            for perm in permutations(range(n)):
                X = [d[perm[u]][perm[v]] for (u, v) in edges]
                eX, eR, _ = edge_energy_and_rot_energy(h, X)
                tot_eX += eX
                tot_eR += eR
                for i in range(m):
                    xi = X[i]
                    for j in range(m):
                        cov_sum[i][j] += xi * X[j]
                n_perms += 1

            # Verify matrix identity E_sigma[XX^T] = (mu2 + 2*tau)*I_M - tau*(B1^T B1)
            for i in range(m):
                for j in range(m):
                    emp = cov_sum[i][j] / n_perms
                    exp_ij = (mu2 + 2 * tau if i == j else Fraction(0)) - tau * BtB[i][j]
                    if emp != exp_ij:
                        return False, f"{gname}: E_sigma[XX^T] mismatch at ({i},{j})"

            # Verify exact factorization
            ratio_emp = tot_eR / tot_eX
            ratio_thm = Fraction(n, n - 2) * vh2_kn * h["Q"]
            if ratio_emp != ratio_thm:
                return False, f"{gname}: ratio={ratio_emp} != {ratio_thm}"
            if vh2_kn == 0:
                hit_zero_factor += 1
            if vh2_kn == 1:
                hit_max_factor += 1
            checked += 1

    if hit_zero_factor == 0 or hit_max_factor == 0:
        return False, "missing endpoint attainment"

    return True, f"perm_factorization_exact={checked}/13 zero_end={hit_zero_factor} max_end={hit_max_factor}"


# ---------------------------------------------------------------------------
# POSITIVE_CONTROL 7: Self-AST Audit (0 float, 0 assert)
# ---------------------------------------------------------------------------

def check_positive_control_7():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_consts = 0
    float_calls = 0
    asserts = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
    ok = (float_consts == 0 and float_calls == 0 and asserts == 0)
    return ok, f"AST_AUDIT: float_consts={float_consts} float_calls={float_calls} asserts={asserts}"


# ---------------------------------------------------------------------------
# NEGATIVE_CONTROL 1-3: Sharp Boundary / Parity / Eligibility Rejection Controls
# ---------------------------------------------------------------------------

def check_negative_control_1():
    """K_4 fails n/4 < c < n/2 and regular 4-phase hits antipodal boundary 1/2."""
    n = 4
    c_min = n // 4 + 1  # 2
    c_max = (n - 1) // 2  # 1
    has_c = (c_min <= c_max)
    phases = [Fraction(0), Fraction(1, 4), Fraction(2, 4), Fraction(3, 4)]
    max_abs = max(
        abs(wrap_turns_exact(phases[v] - phases[u]))
        for u, v in combinations(range(4), 2)
    )
    ok = (not has_c) and (max_abs == Fraction(1, 2))
    return ok, f"K4_has_3cluster={has_c} regular4_max_abs={max_abs}(boundary_rejected)"


def check_negative_control_2():
    """Even grid q=4 on cyclic K3 strictly violates odd-q zero-bias identity Q_grid == Q."""
    edges = [(0, 1), (1, 2), (2, 0)]
    h = build_graph_hodge(3, edges)
    q = 4
    tot_eX = Fraction(0)
    tot_eR = Fraction(0)
    for t1, t2 in product(range(q), repeat=2):
        t = (0, t1, t2)
        X = [Fraction(wrap_int_mod_q(t[v] - t[u], q)) for (u, v) in edges]
        eX, eR, _ = edge_energy_and_rot_energy(h, X)
        tot_eX += eX
        tot_eR += eR
    q_grid = tot_eR / tot_eX
    ok = (q_grid != h["Q"]) and (q_grid == Fraction(4, 9))
    return ok, f"K3_cyclic_q4_Qgrid={q_grid}!=Q={h['Q']}(odd_identity_rejected)"


def check_negative_control_3():
    """Ineligible phase vector with antipodal pair breaks skew-symmetry d_ji == -d_ij."""
    theta = [Fraction(0), Fraction(1, 2), Fraction(1, 4), Fraction(3, 4)]
    d01 = wrap_turns_exact(theta[1] - theta[0])
    d10 = wrap_turns_exact(theta[0] - theta[1])
    skew_ok = (d10 == -d01)
    ok = (not skew_ok) and (d01 == Fraction(1, 2)) and (d10 == Fraction(1, 2))
    return ok, f"antipodal_d01={d01}_d10={d10}_skew={skew_ok}(ineligible_rejected)"


def main():
    pos_tests = [
        ("POSITIVE_CONTROL 1 (Thm 1: All-n K_n & Analytic K4)", check_positive_control_1),
        ("POSITIVE_CONTROL 2 (Thm 2A: Foster-Leverage & Cov Law)", check_positive_control_2),
        ("POSITIVE_CONTROL 3 (Thm 2B: Infinite B_k & K_r^+ Families)", check_positive_control_3),
        ("POSITIVE_CONTROL 4 (Thm 3A: Odd-q Exact Moment Law)", check_positive_control_4),
        ("POSITIVE_CONTROL 5 (Thm 3B: Even-q Orientation Bias)", check_positive_control_5),
        ("POSITIVE_CONTROL 6 (Thm 4: Permutation Factorization)", check_positive_control_6),
        ("POSITIVE_CONTROL 7 (Self-AST Audit)", check_positive_control_7),
    ]
    neg_tests = [
        ("NEGATIVE_CONTROL 1 (K4 Antipodal Boundary Rejection)", check_negative_control_1),
        ("NEGATIVE_CONTROL 2 (Even-q Odd-Identity Rejection)", check_negative_control_2),
        ("NEGATIVE_CONTROL 3 (Antipodal Ineligibility Rejection)", check_negative_control_3),
    ]

    pos_pass = 0
    for label, fn in pos_tests:
        ok, msg = fn()
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}: {msg}")
        if ok:
            pos_pass += 1

    neg_pass = 0
    for label, fn in neg_tests:
        ok, msg = fn()
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}: {msg}")
        if ok:
            neg_pass += 1

    print(f"POSITIVE_CONTROL {pos_pass}/{len(pos_tests)} PASS | NEGATIVE_CONTROL {neg_pass}/{len(neg_tests)} PASS")
    return 0 if (pos_pass == len(pos_tests) and neg_pass == len(neg_tests)) else 1


if __name__ == "__main__":
    sys.exit(main())
