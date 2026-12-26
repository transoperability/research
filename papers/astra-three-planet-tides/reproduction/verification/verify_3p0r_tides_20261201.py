#!/usr/bin/env python3
"""Pure-Python stdlib verifier for ASTRA_THREE_PLANET_TIDES (arXiv:2611.39183)."""

import cmath
from fractions import Fraction
import json
import math
from pathlib import Path
import sys


def fail(msg: str) -> None:
    print(f"ASTRA_3P0R_FAIL {msg}")
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def cdet(M):
    """Floating-point determinant and whether the old pivot cutoff would apply."""
    n = len(M)
    A = [[complex(M[i][j]) for j in range(n)] for i in range(n)]
    det = 1.0 + 0j
    small_pivot = False
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(A[r][col]))
        small_pivot |= abs(A[piv][col]) < 1e-30
        if A[piv][col] == 0j:
            return 0j, small_pivot
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            if fac != 0j:
                for c in range(col + 1, n):
                    A[r][c] -= fac * A[col][c]
    return det, small_pivot


def rsolve_inv3(A):
    """Invert 3x3 real matrix cleanly via Gauss-Jordan."""
    M = [[A[i][j] for j in range(3)] + [1.0 if i == j else 0.0 for j in range(3)] for i in range(3)]
    for col in range(3):
        piv = max(range(col, 3), key=lambda r: abs(M[r][col]))
        check(abs(M[piv][col]) > 1e-15, "singular A matrix")
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]
        for j in range(6):
            M[col][j] /= d
        for r in range(3):
            if r != col and M[r][col] != 0.0:
                f = M[r][col]
                for j in range(6):
                    M[r][j] -= f * M[col][j]
    return [row[3:] for row in M]


def poly_mul(p, q):
    out = [0.0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_eval(p, z: complex) -> complex:
    acc = 0j
    for c in p:
        acc = acc * z + c
    return acc


def durand_kerner_roots(p, max_iter: int = 800):
    """Monic degree-d polynomial solver via scaled Durand-Kerner + Halley polish."""
    deg = len(p) - 1
    lead = p[0]
    pn = [c / lead for c in p]
    # Scale z = s * w so product of |roots| ~ O(1) -> prevents overflow/underflow across Gamma_j scales
    c_last = abs(pn[-1])
    s = (c_last ** (1.0 / deg)) if c_last > 0 else 1.0
    if s == 0.0:
        s = 1.0
    ps = [pn[k] / (s ** k) for k in range(deg + 1)]
    # Make leading coeff 1:
    ps = [ps[k] / ps[0] for k in range(deg + 1)]
    # Cauchy radius initial circle
    radius = 1.0 + max(abs(x) for x in ps[1:])
    if radius > 5.0:
        radius = 1.8
    roots = [radius * cmath.exp(1j * (2.0 * math.pi * k / deg + 0.37)) for k in range(deg)]
    for _ in range(max_iter):
        max_step = 0.0
        for i in range(deg):
            val = poly_eval(ps, roots[i])
            denom = 1.0 + 0j
            for j in range(deg):
                if i != j:
                    denom *= (roots[i] - roots[j])
            step = val / denom if abs(denom) > 1e-300 else 0j
            roots[i] -= step
            max_step = max(max_step, abs(step))
        if max_step < 1e-14:
            break
    # Newton polish directly on scaled polynomial
    dp = [ps[k] * (deg - k) for k in range(deg)]
    for i in range(deg):
        for _ in range(12):
            fv = poly_eval(ps, roots[i])
            dfv = poly_eval(dp, roots[i])
            if abs(dfv) > 1e-300:
                roots[i] -= fv / dfv
    return [r * s for r in roots]


def build_system(p: int, q: int, Xi: float, masses, R_a1, k2Q, alpha: float = 0.22, Delta: float = 0.02):
    n1 = 2.0 * math.pi
    n2 = n1 * p / ((p + 1) * (1.0 + Delta))
    n3 = ((p + q) * n2 - p * n1) / q
    ns = [n1, n2, n3]
    a = [(n1 / nj) ** (2.0 / 3.0) for nj in ns]
    L0 = [masses[j] * n1 * math.sqrt(a[j]) for j in range(3)]
    c = [float(p), float(-(p + q)), float(q)]
    K = sum((c[j] ** 2) * ns[j] / L0[j] for j in range(3))
    Cphi = masses[0] * masses[1] * ns[2] * L0[2] * Xi
    omega_lib = math.sqrt(3.0 * K * Cphi)
    qj = [k2Q[j] * (R_a1[j] / a[j]) ** 5 for j in range(3)]
    tau_inv = [ns[j] / masses[j] * qj[j] for j in range(3)]
    Sj = [alpha * L0[j] * ((R_a1[j] / a[j]) ** 2) for j in range(3)]
    for j in range(3):
        check(L0[j] > 3.0 * Sj[j], f"orbital AM <= 3*spin AM for j={j}")

    # Exact rational collapse parameters
    Keff = sum((c[j] ** 2) * ns[j] / (L0[j] - 3.0 * Sj[j]) for j in range(3))
    weff2 = 3.0 * Keff * Cphi
    Gamma = [3.0 * tau_inv[j] * (L0[j] / Sj[j] - 3.0) for j in range(3)]
    beta = [9.0 * (c[j] ** 2) * ns[j] * Sj[j] * Cphi / (L0[j] * (L0[j] - 3.0 * Sj[j])) for j in range(3)]

    # Exact quintic numerator of (lam^2 + weff^2) - sum_j beta_j * lam / (lam + Gamma_j)
    poly = [1.0, 0.0, weff2]
    for j in range(3):
        poly = poly_mul(poly, [1.0, Gamma[j]])
    for j in range(3):
        term = [beta[j], 0.0]
        for k in range(3):
            if k != j:
                term = poly_mul(term, [1.0, Gamma[k]])
        for idx in range(len(term)):
            poly[2 + idx] -= term[idx]

    # Exact 5x5 matrix M5 from (dPhi, phi, dGamma, dUpsilon, th1, th2, th3) restricted to J1=J2=0
    A = [[float(p), 0.0, 0.0], [float(-(p + q)), 1.0, 0.0], [float(q), -1.0, 1.0]]
    Ainv = rsolve_inv3(A)
    M7 = [[0.0] * 7 for _ in range(7)]
    M7[0][1] = Cphi
    for col_idx, v_idx in enumerate((0, 2, 3)):
        M7[1][v_idx] = -3.0 * sum(c[j] * (ns[j] / L0[j]) * A[j][col_idx] for j in range(3))
    for j in range(3):
        E_row = [0.0] * 7
        E_row[4 + j] = 1.0
        for col_idx, v_idx in enumerate((0, 2, 3)):
            E_row[v_idx] -= 3.0 * A[j][col_idx] / L0[j]
        for row_idx, v_idx in enumerate((0, 2, 3)):
            coeff = Ainv[row_idx][j] * (-3.0 * L0[j] * tau_inv[j])
            for k in range(7):
                M7[v_idx][k] += coeff * E_row[k]
        coeff_th = -3.0 * tau_inv[j] * L0[j] / Sj[j]
        for k in range(7):
            M7[4 + j][k] += coeff_th * E_row[k]
    T = [[0.0] * 5 for _ in range(7)]
    for i in range(5):
        T[i][i] = 1.0
    T[5][2] = 1.0 / Sj[1]
    T[5][4] = -((p + q) / p) * Sj[0] / Sj[1]
    T[6][2] = -1.0 / Sj[2]
    T[6][3] = 1.0 / Sj[2]
    T[6][4] = (q / p) * Sj[0] / Sj[2]
    M5 = [[sum(M7[i][k] * T[k][j] for k in range(7)) for j in range(5)] for i in range(5)]

    roots = durand_kerner_roots(poly)
    # Evaluate the scaled matrix determinant at each computed root.
    max_M = max(abs(M5[i][j]) for i in range(5) for j in range(5))
    max_det_res = 0.0
    former_cutoffs = 0
    for lam in roots:
        # Check polynomial root residual and scaled det(lam*I - M5)
        Lm = [[-M5[i][j] + (lam if i == j else 0j) for j in range(5)] for i in range(5)]
        scale = max(abs(lam), max_M, 1e-12)
        Lm_scaled = [[x / scale for x in row] for row in Lm]
        dval, cutoff = cdet(Lm_scaled)
        former_cutoffs += cutoff
        max_det_res = max(max_det_res, abs(dval))

    # Check Eq. (32), bandpass Re_pred, and AM-GM universal bound
    Re_terms = [4.5 * (c[j] ** 2) * (ns[j] ** 2) / (K * L0[j] * masses[j]) * qj[j] for j in range(3)]
    Re_eq32 = sum(Re_terms)
    Re_bandpass = sum(Re_terms[j] * (omega_lib ** 2) / (omega_lib ** 2 + Gamma[j] ** 2) for j in range(3))
    Re_ceiling = sum(
        0.75 * (c[j] ** 2) * ns[j] / (K * L0[j]) * omega_lib / ((L0[j] / Sj[j]) - 3.0)
        for j in range(3)
    )
    pos_roots = [r for r in roots if r.real > 0.0]
    neg_roots = [r for r in roots if r.real < 0.0]
    check(len(pos_roots) == 2 and len(neg_roots) == 3, f"expected N+=2, N-=3, got {len(pos_roots)}, {len(neg_roots)}")
    Re_exact = max(r.real for r in pos_roots)
    check(Re_exact <= Re_bandpass * (1.0 + 1e-6), f"quintic rate exceeded B: {Re_exact} versus {Re_bandpass}")
    check(Re_bandpass <= Re_ceiling * (1.0 + 1e-6), f"B exceeded its upper bound: {Re_bandpass} versus {Re_ceiling}")
    return max_det_res, former_cutoffs, Re_eq32, Re_bandpass, Re_exact, Re_ceiling, omega_lib, Gamma


def check_stationary_count(coefficients):
    # U_0 through U_4 in descending order with leading padding.
    chebyshev = ((0, 0, 0, 0, 1), (0, 0, 0, 2, 0), (0, 0, 4, 0, -1),
                 (0, 8, 0, -4, 0), (16, 0, -12, 0, 1))
    quartic = [sum(k * coeff * u[j] for k, (coeff, u) in
                   enumerate(zip(coefficients, chebyshev), start=1)) for j in range(5)]
    derivative = [(4 - j) * quartic[j] for j in range(4)]
    sturm = [quartic, derivative]
    while sturm[-1]:
        rest = sturm[-2][:]
        divisor = sturm[-1]
        while len(rest) >= len(divisor):
            factor = rest[0] / divisor[0]
            rest = [value - factor * divisor[j] if j < len(divisor) else value
                    for j, value in enumerate(rest)][1:]
            while rest and rest[0] == 0:
                rest.pop(0)
        if not rest:
            break
        sturm.append([-value for value in rest])

    def evaluate(poly, point):
        value = Fraction(0)
        for coefficient in poly:
            value = value * point + coefficient
        return value

    def sign_changes(point):
        values = [evaluate(poly, point) for poly in sturm]
        signs = [value > 0 for value in values if value]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    left = (Fraction(-3713, 10000), Fraction(-3711, 10000))
    right = (Fraction(6809, 10000), Fraction(6811, 10000))
    check(sign_changes(-1) == 3 and sign_changes(1) == 1, "Wrong number of stationary abscissas")
    for low, high in (left, right):
        check(sign_changes(low) - sign_changes(high) == 1, "Expected one root in the isolating interval")
    check(-evaluate(quartic, 1) < 0 and evaluate(quartic, -1) > 0,
          "Unexpected signs of curvature at 0 and pi")


def check_multiharmonic_34_23():
    """Exact multi-harmonic potential extrema for 3:4-2:3 (Table 4, p=3, q=3)."""
    coefficients = list(map(Fraction, ["-8.316", "-59.90", "70.429", "3.7389", "1.0943"]))
    check_stationary_count(coefficients)
    Xis = list(map(float, coefficients))
    ks = [1, 2, 3, 4, 5]

    def dU(phi):
        return -sum(k * X * math.sin(k * phi) for k, X in zip(ks, Xis))

    def d2U(phi):
        return -sum((k * k) * X * math.cos(k * phi) for k, X in zip(ks, Xis))

    def U(phi):
        return sum(X * math.cos(k * phi) for k, X in zip(ks, Xis))

    N = 4000
    step = 2.0 * math.pi / N
    fps = []
    for i in range(N):
        a = i * step
        b = (i + 1) * step
        va, vb = dU(a), dU(b)
        if abs(va) < 1e-13 or va * vb < 0.0:
            lo, hi = a, b
            for _ in range(55):
                mid = 0.5 * (lo + hi)
                vm = dU(mid)
                if va * vm <= 0.0:
                    hi, vb = mid, vm
                else:
                    lo, va = mid, vm
            phi_r = 0.5 * (lo + hi)
            # deduplicate near 0 and 2pi
            if fps and min(abs(phi_r - fps[0]), abs(phi_r - fps[0] - 2.0 * math.pi)) < 1e-5:
                continue
            if fps and abs(phi_r - fps[-1]) < 1e-5:
                continue
            fps.append(phi_r)

    check(len(fps) == 6, f"expected 6 fixed points on 3:4-2:3, got {len(fps)}")
    elliptic = sorted([(math.degrees(p), U(p), d2U(p)) for p in fps if d2U(p) > 0.0], key=lambda x: x[1])
    hyperbolic = sorted([(math.degrees(p), U(p), d2U(p)) for p in fps if d2U(p) < 0.0], key=lambda x: x[1])
    # Single-harmonic Xi_3 only: barrier = +70.429, center = -70.429, d2U = 633.861
    check(hyperbolic[0][1] < 8.0 and hyperbolic[2][1] > 109.0, f"unexpected hyperbolic levels: {hyperbolic}")
    check(elliptic[0][1] < -119.0 and abs(elliptic[0][0] - 180.0) < 0.1, f"unexpected main elliptic: {elliptic}")
    # Width amplification at main 180 deg well: sqrt(U_hyp_outer - U_180) vs sqrt(2 * 70.429)
    w_multi = math.sqrt(hyperbolic[2][1] - elliptic[0][1])
    w_single = math.sqrt(2.0 * 70.429)
    width_boost = w_multi / w_single - 1.0
    freq_boost = math.sqrt(elliptic[0][2] / (9.0 * 70.429)) - 1.0
    check(width_boost > 0.27 and freq_boost > 0.14, f"boosts too small: {width_boost}, {freq_boost}")
    return hyperbolic[0][1], hyperbolic[2][1], elliptic[0][1], width_boost, freq_boost


def check_local_drift():
    """Verify convex-weighted Top/Bottom exit theorem (Sec 2.3 correction)."""
    # Pair ratios on 3P0R locus: p*n1 - (p+q)*n2 + q*n3 = 0, p=1, q=3
    p, q = 1, 3
    n1 = 1.0
    n2 = n1 * p / ((p + 1) * 1.02)
    n3 = ((p + q) * n2 - p * n1) / q
    w_mid = (p * n1) / (p * n1 + q * n3)
    w_out = (q * n3) / (p * n1 + q * n3)
    check(abs(w_mid + w_out - 1.0) < 1e-14, "weights do not sum to 1")
    # Under constant-AM tidal eccentricity damping, gamma_j = (3/2)|da_j/dt|/a_j = 3 * e_j^2 * (n_j/m_j) * (q_j/Q_j) * c_e
    # Take equal m_j, R_j, k2/Q_j, so base_j proportional to n_j * a_j^{-5} = n_j^{13/3}
    # Middle planet e2=0.08 vs inner e1=0.015, outer e3=0.015
    e1, e2, e3 = 0.015, 0.08, 0.015
    base1, base2, base3 = n1 ** (13.0 / 3.0), n2 ** (13.0 / 3.0), n3 ** (13.0 / 3.0)
    g1, g2, g3 = base1 * e1 * e1, base2 * e2 * e2, base3 * e3 * e3
    # Top exit criterion: g2 > w_mid * g1 + w_out * g3
    dot_R = p * n1 * g1 - (p + q) * n2 * g2 + q * n3 * g3
    check(dot_R < 0.0 and g2 > w_mid * g1 + w_out * g3, f"expected upward local drift, dot_R={dot_R}")
    # Also check baseline equal-eccentricity system exits from bottom:
    g1_eq, g2_eq, g3_eq = base1 * 0.02**2, base2 * 0.02**2, base3 * 0.02**2
    dot_R_eq = p * n1 * g1_eq - (p + q) * n2 * g2_eq + q * n3 * g3_eq
    check(dot_R_eq > 0.0, "equal-e witness should drift downward")
    return g2 / (w_mid * g1 + w_out * g3)


def main():
    wit_path = Path(__file__).resolve().parent.parent / "witnesses" / "astra_3p0r_witnesses.json"
    with wit_path.open() as f:
        wit = json.load(f)
    b1 = wit["pq13_benchmark"]
    b2 = wit["pq23_benchmark"]

    max_det_res = 0.0
    former_cutoffs = 0
    max_bp_err = 0.0
    pq13_m = b1["masses"]
    pq13_r = b1["R_over_a1"]
    pq13_k = b1["k2_over_Q_base"]
    pq13_t_eq32_x100 = None
    pq13_t_exact_x100 = None
    pq13_t_exact_x1e4 = None
    pq13_t_eq32_x1e4 = None
    pq13_t_ceil = None

    for scale in b1["scales"]:
        k_scaled = [x * scale for x in pq13_k]
        dres, cutoffs, r32, rbp, rex, rceil, wlib, gam = build_system(
            b1["p"], b1["q"], b1["Xi"], pq13_m, pq13_r, k_scaled, alpha=b1["alpha"], Delta=b1["Delta"]
        )
        max_det_res = max(max_det_res, dres)
        former_cutoffs += cutoffs
        print(f"Tidal case k2Q={k_scaled} det={dres:.2e} old_cutoff={cutoffs}/5 growth={rex:.9e} B={rbp:.9e}")
        rel_err = abs(rbp - rex) / rex
        max_bp_err = max(max_bp_err, rel_err)
        if scale == 100.0:
            pq13_t_eq32_x100 = 1.0 / r32
            pq13_t_exact_x100 = 1.0 / rex
        if scale == 1e4:
            pq13_t_eq32_x1e4 = 1.0 / r32
            pq13_t_exact_x1e4 = 1.0 / rex
        pq13_t_ceil = 1.0 / rceil

    # Also verify pq23 (p=2,q=3)
    pq23_m = b2["masses"]
    pq23_r = b2["R_over_a1"]
    pq23_k = b2["k2_over_Q_base"]
    for scale in b2["scales"]:
        dres, cutoffs, r32, rbp, rex, rceil, _, _ = build_system(
            b2["p"], b2["q"], b2["Xi"], pq23_m, pq23_r, [x * scale for x in pq23_k], alpha=b2["alpha"], Delta=b2["Delta"]
        )
        max_det_res = max(max_det_res, dres)
        former_cutoffs += cutoffs
        print(f"Tidal case (2,3) x{scale:g} det={dres:.2e} old_cutoff={cutoffs}/5 growth={rex:.9e} B={rbp:.9e}")
        max_bp_err = max(max_bp_err, abs(rbp - rex) / rex)

    # Three asymmetric or equal absolute dissipation inputs
    for k_asym in ([1e-8, 1e-1, 1e-6], [1e-1, 1e-8, 1e-2], [1e-2, 1e-2, 1e-2]):
        dres, cutoffs, r32, rbp, rex, rceil, _, _ = build_system(1, 3, 2.0 * 19.874, pq13_m, pq13_r, k_asym, alpha=0.25)
        max_det_res = max(max_det_res, dres)
        former_cutoffs += cutoffs
        print(f"Tidal case k2Q={k_asym} det={dres:.2e} old_cutoff={cutoffs}/5 growth={rex:.9e} B={rbp:.9e}")

    check(max_det_res < 1e-10, f"5x5 det residual too large: {max_det_res}")
    check(max_bp_err < 1e-5, f"bandpass approximation error too large: {max_bp_err}")

    u_b0, u_b2, u_180, w_boost, f_boost = check_multiharmonic_34_23()
    top_ratio = check_local_drift()

    ratio_x1e4 = pq13_t_exact_x1e4 / pq13_t_eq32_x1e4
    print(
        f"ASTRA_3P0R_PASS det_res={max_det_res:.2e} old_cutoff={former_cutoffs}/60 bp_err={max_bp_err:.2e} "
        f"x100_slowdown={pq13_t_exact_x100/pq13_t_eq32_x100:.4f}x x1e4_err={ratio_x1e4:.1f}x "
        f"ceil={pq13_t_ceil:.3e} mh_wboost={100*w_boost:.2f}% mh_fboost={100*f_boost:.2f}% top_ratio={top_ratio:.3f}"
    )


if __name__ == "__main__":
    main()
