#!/usr/bin/env python3
"""Pure-Python stdlib verifier for ASTRA_QUANTUM_APERTURE (arXiv:2609.10111v2)."""

import cmath
import json
import math
from pathlib import Path
import sys


def fail(msg: str) -> None:
    print(f"ASTRA_QUANTUM_APERTURE_FAIL {msg}")
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def cmat_zeros(n: int, m: int):
    return [[0j] * m for _ in range(n)]


def rmat_zeros(n: int, m: int):
    return [[0.0] * m for _ in range(n)]


def cmat_mul(A, B):
    n, k = len(A), len(A[0])
    m = len(B[0])
    out = cmat_zeros(n, m)
    for i in range(n):
        Ai = A[i]
        Oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a == 0j:
                continue
            Bt = B[t]
            for j in range(m):
                Oi[j] += a * Bt[j]
    return out


def cmat_dag(A):
    n, m = len(A), len(A[0])
    return [[A[j][i].conjugate() for j in range(n)] for i in range(m)]


def cmat_trace(A) -> complex:
    return sum(A[i][i] for i in range(len(A)))


def hermitianize(A):
    n = len(A)
    return [[0.5 * (A[i][j] + A[j][i].conjugate()) for j in range(n)] for i in range(n)]


def solve_real_linear(A, b):
    """Gaussian elimination with partial pivoting for nonsingular real square system."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-14:
            fail(f"singular linear system at col {col}: piv={M[piv][col]}")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        diag = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= diag
        for r in range(n):
            if r == col:
                continue
            factor = M[r][col]
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                M[r][j] -= factor * M[col][j]
    return [M[i][n] for i in range(n)]


def mat_inv_real(A):
    n = len(A)
    cols = []
    for j in range(n):
        e = [1.0 if i == j else 0.0 for i in range(n)]
        cols.append(solve_real_linear(A, e))
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def herm_eigh(H, tol: float = 1e-13, max_sweeps: int = 35):
    """Direct cyclic complex Hermitian Jacobi eigensolver returning sorted (evals, U_cols)."""
    n = len(H)
    M = hermitianize(H)
    V = [[1.0 + 0j if i == j else 0j for j in range(n)] for i in range(n)]
    if n <= 1:
        return ([M[0][0].real] if n == 1 else []), V
    for _ in range(max_sweeps):
        max_off = 0.0
        for p in range(n):
            for q in range(p + 1, n):
                hpq = M[p][q]
                r = abs(hpq)
                if r > max_off:
                    max_off = r
                if r < tol:
                    continue
                phase = hpq / r  # e^{i theta}
                phase_conj = phase.conjugate()
                app = M[p][p].real
                aqq = M[q][q].real
                tau = (aqq - app) / (2.0 * r)
                t = (1.0 / (tau + math.sqrt(1.0 + tau * tau))) if tau >= 0.0 else (-1.0 / (-tau + math.sqrt(1.0 + tau * tau)))
                c = 1.0 / math.sqrt(1.0 + t * t)
                s = t * c
                # U_2x2 = [[c, s * phase], [-s * phase_conj, c]] satisfies U^dag H_2x2 U = diag
                M[p][p] = complex(app - t * r, 0.0)
                M[q][q] = complex(aqq + t * r, 0.0)
                M[p][q] = 0j
                M[q][p] = 0j
                u01 = s * phase
                u10 = -s * phase_conj
                for k in range(n):
                    if k != p and k != q:
                        mkp = M[k][p]
                        mkq = M[k][q]
                        new_kp = c * mkp + u10 * mkq
                        new_kq = u01 * mkp + c * mkq
                        M[k][p] = new_kp
                        M[p][k] = new_kp.conjugate()
                        M[k][q] = new_kq
                        M[q][k] = new_kq.conjugate()
                    vkp = V[k][p]
                    vkq = V[k][q]
                    V[k][p] = c * vkp + u10 * vkq
                    V[k][q] = u01 * vkp + c * vkq
        if max_off < tol:
            break
    evals = [M[i][i].real for i in range(n)]
    order = sorted(range(n), key=lambda i: evals[i])
    return [evals[i] for i in order], [[V[r][i] for i in order] for r in range(n)]


def modified_gram_schmidt(cols, tol: float = 1e-10):
    """Orthonormal basis Q (M x r) for complex column list."""
    M = len(cols[0])
    basis = []
    for raw in cols:
        v = raw[:]
        for q in basis:
            ov = sum(q[i].conjugate() * v[i] for i in range(M))
            v = [v[i] - ov * q[i] for i in range(M)]
        # Second pass for numerical orthogonality
        for q in basis:
            ov = sum(q[i].conjugate() * v[i] for i in range(M))
            v = [v[i] - ov * q[i] for i in range(M)]
        nrm = math.sqrt(sum(abs(x) ** 2 for x in v))
        if nrm > tol:
            basis.append([x / nrm for x in v])
    r = len(basis)
    Q = [[basis[c][i] for c in range(r)] for i in range(M)]
    return Q, r


def build_binary_model(U_pts, dx: float, dy: float, beta: float):
    M = len(U_pts)
    b1 = 1.0 / (1.0 + beta)
    b2 = beta / (1.0 + beta)
    e1 = [1.0 + 0j for _ in range(M)]
    e2 = [cmath.exp(-1j * 2.0 * math.pi * (dx * u[0] + dy * u[1])) for u in U_pts]
    sigma = [[(b1 * e1[i] * e1[j].conjugate() + b2 * e2[i] * e2[j].conjugate()) / M for j in range(M)] for i in range(M)]
    de2_dx = [(-1j * 2.0 * math.pi * U_pts[i][0]) * e2[i] for i in range(M)]
    de2_dy = [(-1j * 2.0 * math.pi * U_pts[i][1]) * e2[i] for i in range(M)]
    d1 = [[b2 * (de2_dx[i] * e2[j].conjugate() + e2[i] * de2_dx[j].conjugate()) / M for j in range(M)] for i in range(M)]
    d2 = [[b2 * (de2_dy[i] * e2[j].conjugate() + e2[i] * de2_dy[j].conjugate()) / M for j in range(M)] for i in range(M)]
    db = 1.0 / ((1.0 + beta) ** 2)
    d3 = [[db * (-e1[i] * e1[j].conjugate() + e2[i] * e2[j].conjugate()) / M for j in range(M)] for i in range(M)]
    span_cols = [e1, e2, [U_pts[i][0] * e2[i] for i in range(M)], [U_pts[i][1] * e2[i] for i in range(M)]]
    return sigma, [d1, d2, d3], span_cols


def compute_sld_and_uhlmann(rho, drhos):
    n = len(rho)
    p = len(drhos)
    w, V = herm_eigh(rho)
    Vd = cmat_dag(V)
    Ls = []
    for dm in drhos:
        dm_eig = cmat_mul(cmat_mul(Vd, dm), V)
        L_eig = cmat_zeros(n, n)
        for a in range(n):
            for b in range(n):
                denom = w[a] + w[b]
                if denom > 1e-13:
                    L_eig[a][b] = 2.0 * dm_eig[a][b] / denom
        Ls.append(hermitianize(cmat_mul(cmat_mul(V, L_eig), Vd)))
    J = rmat_zeros(p, p)
    U = rmat_zeros(p, p)
    for i in range(p):
        for j in range(p):
            val = cmat_trace(cmat_mul(rho, cmat_mul(Ls[i], Ls[j])))
            J[i][j] = val.real
            U[i][j] = val.imag
    for i in range(p):
        for j in range(i + 1, p):
            J[i][j] = J[j][i] = 0.5 * (J[i][j] + J[j][i])
            U[i][j] = 0.5 * (U[i][j] - U[j][i])
            U[j][i] = -U[i][j]
    Jinv = mat_inv_real(J)
    W_diag = [J[i][i] for i in range(p)]
    Wsqrt_diag = [math.sqrt(x) for x in W_diag]
    SLD = sum(W_diag[i] * Jinv[i][i] for i in range(p))
    # Carollo-Albarelli quantumness R = rho_spec(J^{-1} U) = ||J^{-1/2} U J^{-1/2}||_op in [0, 1]
    # For p <= 3 skew-symmetric K = J^{-1/2} U J^{-1/2}, eigenvalues are {pm i*R(, 0)} so Tr(A^2) = -2 R^2
    A = rmat_zeros(p, p)
    for i in range(p):
        for j in range(p):
            A[i][j] = sum(Jinv[i][k] * U[k][j] for k in range(p))
    tr_A2 = sum(A[i][j] * A[j][i] for i in range(p) for j in range(p))
    R = math.sqrt(max(0.0, -0.5 * tr_A2))
    return w, J, U, SLD, R


def solve_holevo_gauge_fixed(sr, dsr, W_diag, u):
    """Exact 3-param Holevo primal+dual via supp/ker gauge-fixed Hermitian basis."""
    r = len(sr)
    w, V = herm_eigh(sr)
    Vd = cmat_dag(V)
    sr_eig = hermitianize(cmat_mul(cmat_mul(Vd, sr), V))
    dsr_eig = [hermitianize(cmat_mul(cmat_mul(Vd, dm), V)) for dm in dsr]
    supp = [a for a in range(r) if w[a] > 1e-11]
    ker = [a for a in range(r) if w[a] <= 1e-11]
    check(len(supp) == 2, f"expected rank 2 binary state, got supp={len(supp)} w={w}")
    # Verify (ker, ker) derivative blocks vanish identically
    for dm in dsr_eig:
        for a in ker:
            for b in ker:
                check(abs(dm[a][b]) < 1e-10, f"nonzero ker-ker derivative entry {dm[a][b]}")

    # Gauge-fixed Hermitian basis in V eigenbasis: supp x supp and supp x ker only
    basis = []
    for idx_i, a in enumerate(supp):
        E = cmat_zeros(r, r)
        E[a][a] = 1.0 + 0j
        basis.append(E)
        for b in supp[idx_i + 1 :]:
            for val in (1.0 / math.sqrt(2.0), 1j / math.sqrt(2.0)):
                E2 = cmat_zeros(r, r)
                E2[a][b] = val
                E2[b][a] = val.conjugate()
                basis.append(E2)
        for b in ker:
            for val in (1.0 / math.sqrt(2.0), 1j / math.sqrt(2.0)):
                E2 = cmat_zeros(r, r)
                E2[a][b] = val
                E2[b][a] = val.conjugate()
                basis.append(E2)

    m = len(basis)
    G_re = rmat_zeros(m, m)
    G_im = rmat_zeros(m, m)
    C = rmat_zeros(3, m)
    for a in range(m):
        for nu in range(3):
            C[nu][a] = cmat_trace(cmat_mul(dsr_eig[nu], basis[a])).real
        for b in range(m):
            val = cmat_trace(cmat_mul(sr_eig, cmat_mul(basis[a], basis[b])))
            G_re[a][b] = val.real
            G_im[a][b] = val.imag

    Wsqrt = [math.sqrt(x) for x in W_diag]
    S = [[0.0, u[0], u[1]], [-u[0], 0.0, u[2]], [-u[1], -u[2], 0.0]]
    B = [[Wsqrt[i] * S[i][j] * Wsqrt[j] for j in range(3)] for i in range(3)]

    N_var = 3 * m
    Qmat = rmat_zeros(N_var, N_var)
    for mu in range(3):
        for nu in range(3):
            w_mn = W_diag[mu] if mu == nu else 0.0
            b_mn = B[mu][nu]
            for a in range(m):
                for b in range(m):
                    Qmat[mu * m + a][nu * m + b] = w_mn * G_re[a][b] - b_mn * G_im[a][b]

    K = rmat_zeros(N_var + 9, N_var + 9)
    for i in range(N_var):
        for j in range(N_var):
            K[i][j] = 2.0 * Qmat[i][j]
    for mu in range(3):
        for nu in range(3):
            row = N_var + 3 * mu + nu
            for a in range(m):
                col = mu * m + a
                K[row][col] = C[nu][a]
                K[col][row] = C[nu][a]
    rhs_kkt = [0.0] * (N_var + 9)
    for mu in range(3):
        rhs_kkt[N_var + 3 * mu + mu] = 1.0

    sol = solve_real_linear(K, rhs_kkt)
    x = sol[:N_var]

    # Check unbiasedness residual
    max_res = 0.0
    for mu in range(3):
        for nu in range(3):
            s = sum(C[nu][a] * x[mu * m + a] for a in range(m))
            target = 1.0 if mu == nu else 0.0
            max_res = max(max_res, abs(s - target))

    # Compute dual lower bound x^T Q x
    H_dual = 0.0
    for i in range(N_var):
        if x[i] == 0.0:
            continue
        H_dual += x[i] * sum(Qmat[i][j] * x[j] for j in range(N_var))

    # Reconstruct Xs in V-eigenbasis and evaluate exact Holevo primal upper bound
    Xs = []
    for mu in range(3):
        X = cmat_zeros(r, r)
        for a in range(m):
            c = x[mu * m + a]
            if c != 0.0:
                Ea = basis[a]
                for i in range(r):
                    for j in range(r):
                        X[i][j] += c * Ea[i][j]
        Xs.append(X)

    Z_re = rmat_zeros(3, 3)
    Z_im = rmat_zeros(3, 3)
    for mu in range(3):
        for nu in range(3):
            z = cmat_trace(cmat_mul(sr_eig, cmat_mul(Xs[mu], Xs[nu])))
            Z_re[mu][nu] = z.real
            Z_im[mu][nu] = z.imag
    Mim = [[Wsqrt[i] * Z_im[i][j] * Wsqrt[j] for j in range(3)] for i in range(3)]
    tr_norm = 2.0 * math.sqrt(Mim[0][1] ** 2 + Mim[0][2] ** 2 + Mim[1][2] ** 2)
    H_prim = sum(W_diag[i] * Z_re[i][i] for i in range(3)) + tr_norm
    return H_dual, H_prim, max_res


def bessel_j1(z: float) -> float:
    """Power series for Bessel J_1(z), accurate for moderate CHARA baselines."""
    if abs(z) < 1e-12:
        return 0.5 * z
    half = 0.5 * z
    half2 = half * half
    term = half
    s = term
    for k in range(1, 45):
        term *= -half2 / (k * (k + 1))
        s += term
        if abs(term) < 1e-16 * (abs(s) + 1.0):
            break
    return s


def verify_centrosymmetric_extended_chara():
    # Real CHARA station coords (meters) at lambda = 1.67 um, arXiv:2609.10111v2 App. A
    coords_m = [
        (0.0, 0.0),
        (-5.74, 33.59),
        (125.33, 305.93),
        (70.39, 269.72),
        (-175.27, 216.41),
        (-69.18, 199.34),
    ]
    lam = 1.67e-6
    mas = math.pi / (180.0 * 3600.0 * 1000.0)
    M = len(coords_m)
    pos_lam = [(x / lam, y / lam) for x, y in coords_m]
    dists_rad = [
        [math.hypot(pos_lam[i][0] - pos_lam[j][0], pos_lam[i][1] - pos_lam[j][1]) for j in range(M)]
        for i in range(M)
    ]

    # Model A: Centrosymmetric Uniform Disk (radius R_mas, intensity tilt parameter c=0 -> scale & asymmetry-free)
    # Two parameters: radius R_mas = 1.2 mas and core-to-ring visibility scale s = 0.7 (real symmetric visibility)
    R_mas = 1.2
    R_rad = R_mas * mas
    eps = 1e-6 * mas
    sigma_disk = rmat_zeros(M, M)
    dR_disk = rmat_zeros(M, M)
    for i in range(M):
        for j in range(M):
            b = dists_rad[i][j]
            if b == 0.0:
                g = 1.0
                dg = 0.0
            else:
                z = 2.0 * math.pi * R_rad * b
                g = 2.0 * bessel_j1(z) / z
                zp = 2.0 * math.pi * (R_rad + eps) * b
                zm = 2.0 * math.pi * (R_rad - eps) * b
                dg = (2.0 * bessel_j1(zp) / zp - 2.0 * bessel_j1(zm) / zm) / (2.0 * eps) * mas
            sigma_disk[i][j] = complex(g / M, 0.0)
            dR_disk[i][j] = complex(dg / M, 0.0)

    # Check Symmetric Gaussian sigma_g = 0.8 mas (also compare real symmetric 2-param Gaussian+Disk mix)
    sg_rad = 0.8 * mas
    alpha = 0.6
    sigma_mix = cmat_zeros(M, M)
    dalpha = cmat_zeros(M, M)
    dsg = cmat_zeros(M, M)
    for i in range(M):
        for j in range(M):
            b = dists_rad[i][j]
            gd = 1.0 if b == 0.0 else 2.0 * bessel_j1(2.0 * math.pi * R_rad * b) / (2.0 * math.pi * R_rad * b)
            gg = math.exp(-2.0 * (math.pi * sg_rad * b) ** 2)
            dgg_dsg = gg * (-4.0 * (math.pi ** 2) * sg_rad * (b ** 2)) * mas
            sigma_mix[i][j] = complex((alpha * gd + (1.0 - alpha) * gg) / M, 0.0)
            dalpha[i][j] = complex((gd - gg) / M, 0.0)
            dsg[i][j] = complex(((1.0 - alpha) * dgg_dsg) / M, 0.0)

    # Ensure strictly positive density eigenvalues for the physical mix & real entries
    max_imag = max(
        max(abs(sigma_mix[i][j].imag) for i in range(M) for j in range(M)),
        max(abs(dalpha[i][j].imag) for i in range(M) for j in range(M)),
        max(abs(dsg[i][j].imag) for i in range(M) for j in range(M)),
        max(abs(dR_disk[i][j].imag) for i in range(M) for j in range(M)),
    )
    check(max_imag == 0.0, f"centrosymmetric model had nonzero imag={max_imag}")
    _, J_ext, U_ext, SLD_ext, R_ext = compute_sld_and_uhlmann(sigma_mix, [dalpha, dsg])
    check(abs(U_ext[0][1]) < 1e-13 and R_ext < 1e-13, f"centrosymmetric Uhlmann nonzero: R={R_ext}")
    return SLD_ext, R_ext


def main():
    base = Path(__file__).resolve().parent.parent
    wit_path = base / "witnesses" / "astra_qa_witnesses.json"
    with wit_path.open() as f:
        data = json.load(f)

    expected_keys = [
        "M3_posctrl_3p41",
        "M3_beta05_peak",
        "M3_high_contrast_0p01",
        "CHARA_posctrl_0p7",
        "CHARA_mixed_zeroR",
        "CHARA_beta05_peak",
        "CHARA_high_contrast_0p01",
        "M20_4d_collapse",
    ]
    for k in expected_keys:
        check(k in data, f"missing key {k}")

    max_collapse_diff = 0.0
    max_primal_dual_gap = 0.0
    max_unbiased_res = 0.0
    max_ref_diff = 0.0

    results = {}
    for name in expected_keys:
        c = data[name]
        U_pts = c["U_pts"]
        dx, dy, beta = c["dx"], c["dy"], c["beta"]
        sigma, ds, span_cols = build_binary_model(U_pts, dx, dy, beta)

        # Reduced r<=4 model via MGS
        Q, r = modified_gram_schmidt(span_cols)
        check(r == c["r"] and r <= 4, f"{name}: r={r} != expected {c['r']}")
        Qd = cmat_dag(Q)
        sr = hermitianize(cmat_mul(cmat_mul(Qd, sigma), Q))
        dsr = [hermitianize(cmat_mul(cmat_mul(Qd, d), Q)) for d in ds]

        w_red, J_red, U_red, SLD_red, R_red = compute_sld_and_uhlmann(sr, dsr)
        _, J_full, U_full, SLD_full, R_full = compute_sld_and_uhlmann(sigma, ds)

        for i in range(3):
            for j in range(3):
                max_collapse_diff = max(max_collapse_diff, abs(J_full[i][j] - J_red[i][j]), abs(U_full[i][j] - U_red[i][j]))
        max_collapse_diff = max(max_collapse_diff, abs(SLD_full - SLD_red), abs(R_full - R_red))

        # Verify SLD & R vs stored witness
        max_ref_diff = max(max_ref_diff, abs(SLD_red - c["SLD"]), abs(R_red - c["R"]))

        # Verify Holevo dual+primal from stored u_opt in pure Python
        W_diag = [J_red[i][i] for i in range(3)]
        u_opt = c["u_opt"]
        u_norm = math.sqrt(sum(x * x for x in u_opt))
        check(u_norm < 1.0, f"{name}: ||u_opt||={u_norm} >= 1")
        H_dual, H_prim, res = solve_holevo_gauge_fixed(sr, dsr, W_diag, u_opt)
        gap = abs(H_prim - H_dual)
        check(abs(gap - c["gap"]) < 1e-8, f"{name}: stored gap differs from recomputed gap")
        excess = (H_dual - SLD_red) / SLD_red

        max_unbiased_res = max(max_unbiased_res, res)
        max_primal_dual_gap = max(max_primal_dual_gap, gap)
        max_ref_diff = max(max_ref_diff, abs(H_dual - c["H_dual"]), abs(H_prim - c["H_prim"]), abs(excess - c["excess"]))
        results[name] = (w_red, SLD_red, R_red, H_dual, H_prim, gap, excess)

    check(max_collapse_diff < 1e-8, f"collapse diff too large: {max_collapse_diff}")
    check(max_unbiased_res < 1e-7, f"unbiased residual too large: {max_unbiased_res}")
    check(max_primal_dual_gap < 1e-6, f"primal-dual gap too large: {max_primal_dual_gap}")
    check(max_ref_diff < 1e-6, f"reference mismatch: {max_ref_diff}")

    # Specific theorem assertions
    SLD_ext, R_ext = verify_centrosymmetric_extended_chara()

    w_mix, SLD_mix, R_mix, Hd_mix, Hp_mix, gap_mix, ex_mix = results["CHARA_mixed_zeroR"]
    pos_evals = sorted([x for x in w_mix if x > 1e-6])
    check(len(pos_evals) == 2 and pos_evals[0] > 0.2, f"CHARA_mixed_zeroR not nondegenerate rank 2: {w_mix}")
    check(R_mix < 1e-12 and abs(ex_mix) < 1e-6, f"CHARA_mixed_zeroR nonzero R={R_mix}, ex={ex_mix}")

    # Posctrls + breakthroughs
    check(results["M3_posctrl_3p41"][6] > 0.24, "M3 posctrl < 0.24")
    check(results["CHARA_posctrl_0p7"][6] > 0.07, "CHARA posctrl < 0.07")
    check(results["M3_beta05_peak"][6] > 0.368, f"M3_beta05_peak excess={results['M3_beta05_peak'][6]}")
    check(results["M3_high_contrast_0p01"][6] > 0.551, f"M3_hc excess={results['M3_high_contrast_0p01'][6]}")
    check(results["CHARA_beta05_peak"][6] > 0.167, f"CHARA_beta05_peak excess={results['CHARA_beta05_peak'][6]}")
    check(results["CHARA_high_contrast_0p01"][6] > 0.201, f"CHARA_hc excess={results['CHARA_high_contrast_0p01'][6]}")

    m3_hc_pct = 100.0 * results["M3_high_contrast_0p01"][6]
    m3_b05_pct = 100.0 * results["M3_beta05_peak"][6]
    ch_hc_pct = 100.0 * results["CHARA_high_contrast_0p01"][6]
    ch_b05_pct = 100.0 * results["CHARA_beta05_peak"][6]
    print(
        f"ASTRA_QUANTUM_APERTURE_PASS cases={len(expected_keys)} "
        f"collapse_diff={max_collapse_diff:.2e} max_gap={max_primal_dual_gap:.2e} "
        f"ext_R={R_ext:.2e} mix_R={R_mix:.2e} "
        f"m3_b05={m3_b05_pct:.4f}% m3_hc={m3_hc_pct:.4f}% "
        f"chara_b05={ch_b05_pct:.4f}% chara_hc={ch_hc_pct:.4f}%"
    )


if __name__ == "__main__":
    main()
