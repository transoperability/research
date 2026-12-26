#!/usr/bin/env python3
"""Pure-Python stdlib verifier for EI_CTLN_BIFURCATIONS (arXiv:2506.06234v1)."""

import cmath
import json
import math
from pathlib import Path
import sys


def fail(msg: str) -> None:
    print(f"EI_FAIL {msg}")
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def cdet(M):
    n = len(M)
    A = [[complex(M[i][j]) for j in range(n)] for i in range(n)]
    det = 1.0 + 0j
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(A[r][col]))
        if abs(A[piv][col]) < 1e-30:
            return 0j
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
    return det


def csolve(A, b):
    n = len(A)
    M = [[complex(A[i][j]) for j in range(n)] + [complex(b[i])] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        check(abs(M[piv][col]) > 1e-14, f"singular complex linear system col={col}")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0j:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def rsolve(A, b):
    n = len(A)
    M = [[float(A[i][j]) for j in range(n)] + [float(b[i])] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        check(abs(M[piv][col]) > 1e-14, f"singular real linear system col={col}")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def schur_dispersion(Jsig, J_EI: float, J_IE: float, J_II: float, tauE: float, tauI: float, lam: complex) -> complex:
    """Rank-1 Schur dispersion D(lam) = (tauI*lam + 1 - J_II) - J_EI*J_IE * 1^T ((tauE*lam + 1)I - Jsig)^{-1} 1."""
    k = len(Jsig)
    z = tauE * lam + 1.0
    mat = [[-Jsig[i][j] + (z if i == j else 0j) for j in range(k)] for i in range(k)]
    ones = [1.0 + 0j] * k
    sol = csolve(mat, ones)
    return (tauI * lam + 1.0 - J_II) - (J_EI * J_IE) * sum(sol)


def full_jacobian(Jsig, J_EI: float, J_IE: float, J_II: float, tauE: float, tauI: float):
    k = len(Jsig)
    M = [[0.0] * (k + 1) for _ in range(k + 1)]
    for i in range(k):
        for j in range(k):
            M[i][j] = (Jsig[i][j] - (1.0 if i == j else 0.0)) / tauE
        M[i][k] = J_EI / tauE
        M[k][i] = J_IE / tauI
    M[k][k] = (J_II - 1.0) / tauI
    return M


def check_hopf_bracket(Jsig, J_EI: float, J_IE: float, J_II: float, tauE: float, tauI_H: float):
    """Verify purely imaginary root i*omega at tauI_H on both full Jacobian and Schur dispersion, and crossing sign."""
    k = len(Jsig)
    # Find omega > 0 where Im(schur(i*w)) == 0 -> solve Re(schur(i*w)) == 0 gives tauI_H!
    # Wait: for tauI = tauI_H, both Re(D(i*w)) = 0 and Im(D(i*w)) = 0!
    # Wait: Im(D(i*w)) = tauI*w - J_EI*J_IE * Im(sum((1+i*w - Jsig)^{-1} 1)) = 0 fixes tauI(w),
    # and Re(D(i*w)) = (1 - J_II) - J_EI*J_IE * Re(sum((1+i*w - Jsig)^{-1} 1)) == 0 fixes w INDEPENDENT OF tauI!!
    def re_part(w: float) -> float:
        return schur_dispersion(Jsig, J_EI, J_IE, J_II, tauE, 0.0, 1j * w).real

    # Scan w in (0.01, 5.0) for sign change of re_part(w)
    ws = [0.01 + i * (4.99 / 400.0) for i in range(401)]
    roots_w = []
    for i in range(len(ws) - 1):
        fa, fb = re_part(ws[i]), re_part(ws[i + 1])
        if fa * fb <= 0.0:
            lo, hi = ws[i], ws[i + 1]
            flo = fa
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                fm = re_part(mid)
                if flo * fm <= 0.0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            w0 = 0.5 * (lo + hi)
            # tauI at w0: Im(D) = tauI*w0 + Im(-J_EI*J_IE*sum) = 0 => tauI = (J_EI*J_IE * Im(sum)) / w0
            z = tauE * (1j * w0) + 1.0
            mat = [[-Jsig[r][c] + (z if r == c else 0j) for c in range(k)] for r in range(k)]
            s_val = sum(csolve(mat, [1.0 + 0j] * k))
            ti_cand = (J_EI * J_IE * s_val.imag) / w0
            if ti_cand > 0.0:
                roots_w.append((ti_cand, w0))
    check(len(roots_w) >= 1, "no Hopf frequency found")
    ti_best, w_best = min(roots_w, key=lambda x: abs(x[0] - tauI_H))
    check(abs(ti_best - tauI_H) < 1e-8, f"Hopf mismatch: computed={ti_best}, ref={tauI_H}")

    # Verify det(i*w_best*I - M_full(ti_best)) == 0 and Schur == 0
    lam = 1j * w_best
    d_schur = abs(schur_dispersion(Jsig, J_EI, J_IE, J_II, tauE, ti_best, lam))
    Mfull = full_jacobian(Jsig, J_EI, J_IE, J_II, tauE, ti_best)
    Lm = [[-Mfull[i][j] + (lam if i == j else 0j) for j in range(k + 1)] for i in range(k + 1)]
    d_full = abs(cdet(Lm))
    check(d_schur < 1e-11 and d_full < 1e-11, f"Hopf det residual too large: schur={d_schur}, full={d_full}")
    return max(d_schur, d_full), w_best


# Exact pure-stdlib piecewise-linear Poincare flow for Fig. 5 (tauE=1):
JEE = 1.5
JEI = -1.5
JIE = 2.0
JII = -1.0
bE = 0.1
bI = 0.0


def uE(xE: float, xI: float) -> float:
    return JEE * xE + JEI * xI + bE


def uI(xE: float, xI: float) -> float:
    return JIE * xE + JII * xI + bI


def step_chamber(xE0: float, xI0: float, sE: int, sI: int, tauI: float, t: float):
    if sE == 1 and sI == 1:
        dE0, dI0 = xE0 - 0.1, xI0 - 0.1
        a, b = 0.5, -1.5
        c, d = 2.0 / tauI, -2.0 / tauI
        alpha = 0.5 * (a + d)
        det = a * d - b * c
        w = math.sqrt(det - alpha * alpha)
        exp_a = math.exp(alpha * t)
        cw, sw = math.cos(w * t), math.sin(w * t)
        k = sw / w
        dE = exp_a * ((cw + k * (a - alpha)) * dE0 + (k * b) * dI0)
        dI = exp_a * ((k * c) * dE0 + (cw + k * (d - alpha)) * dI0)
        return 0.1 + dE, 0.1 + dI
    if sE == 1 and sI == 0:
        xI = xI0 * math.exp(-t / tauI)
        c_I = 1.5 / (0.5 + 1.0 / tauI)
        C = xE0 + 0.2 - c_I * xI0
        xE = -0.2 + c_I * xI + C * math.exp(0.5 * t)
        return xE, xI
    if sE == 0 and sI == 0:
        return xE0 * math.exp(-t), xI0 * math.exp(-t / tauI)
    xE = xE0 * math.exp(-t)
    d_E = 2.0 / (2.0 - tauI)
    C = xI0 - d_E * xE0
    return xE, d_E * xE + C * math.exp(-2.0 * t / tauI)


def cross_time(xE0: float, xI0: float, sE: int, sI: int, tauI: float, target_fn, t_max: float = 12.0):
    N = 280
    dt = t_max / N
    t_prev = 1e-7
    v_prev = target_fn(*step_chamber(xE0, xI0, sE, sI, tauI, t_prev))
    for k in range(1, N + 1):
        t_cur = k * dt
        v_cur = target_fn(*step_chamber(xE0, xI0, sE, sI, tauI, t_cur))
        if v_prev * v_cur <= 0.0:
            lo, hi = t_prev, t_cur
            flo = v_prev
            for _ in range(55):
                mid = 0.5 * (lo + hi)
                fm = target_fn(*step_chamber(xE0, xI0, sE, sI, tauI, mid))
                if flo * fm <= 0.0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            return 0.5 * (lo + hi)
        t_prev, v_prev = t_cur, v_cur
    return None


def poincare_exact(tauI: float, xE0: float):
    xE, xI = xE0, 0.1
    t_tot = 0.0
    t_uI = cross_time(xE, xI, 1, 1, tauI, uI, 12.0)
    t_uE = cross_time(xE, xI, 1, 1, tauI, uE, 12.0)
    check(t_uI is not None and (t_uE is None or t_uI <= t_uE), f"unexpected first exit at tauI={tauI}, xE0={xE0}")
    xE, xI = step_chamber(xE, xI, 1, 1, tauI, t_uI)
    t_tot += t_uI
    t1 = cross_time(xE, xI, 1, 0, tauI, uE, 10.0)
    t2 = cross_time(xE, xI, 1, 0, tauI, uI, 10.0)
    if t1 is not None and (t2 is None or t1 < t2):
        xE, xI = step_chamber(xE, xI, 1, 0, tauI, t1)
        t_tot += t1
        t3 = cross_time(xE, xI, 0, 0, tauI, uE, 10.0)
        check(t3 is not None, "missed uE=0 from (0,0)")
        xE, xI = step_chamber(xE, xI, 0, 0, tauI, t3)
        t_tot += t3
        t5 = cross_time(xE, xI, 1, 0, tauI, uI, 10.0)
        check(t5 is not None, "missed uI=0 from (1,0)")
        xE, xI = step_chamber(xE, xI, 1, 0, tauI, t5)
        t_tot += t5
        kind = "4seg"
    else:
        check(t2 is not None, "missed uI=0 on 2-seg")
        xE, xI = step_chamber(xE, xI, 1, 0, tauI, t2)
        t_tot += t2
        kind = "2seg"
    t_ret = cross_time(xE, xI, 1, 1, tauI, lambda e, i: i - 0.1, 10.0)
    check(t_ret is not None, "missed section return")
    xE, xI = step_chamber(xE, xI, 1, 1, tauI, t_ret)
    t_tot += t_ret
    return xE, t_tot, kind


def find_root_poincare(tauI: float, lo: float, hi: float):
    flo = poincare_exact(tauI, lo)[0] - lo
    fhi = poincare_exact(tauI, hi)[0] - hi
    check(flo * fhi <= 0.0, f"no bracket at tauI={tauI}: {flo}, {fhi}")
    for _ in range(52):
        mid = 0.5 * (lo + hi)
        fm = poincare_exact(tauI, mid)[0] - mid
        if flo * fm <= 0.0:
            hi = mid
        else:
            lo, flo = mid, fm
    xm = 0.5 * (lo + hi)
    xr, T, kind = poincare_exact(tauI, xm)
    # Floquet multiplier dP/dx_0
    eps = 1e-6
    dp = (poincare_exact(tauI, xm + eps)[0] - poincare_exact(tauI, xm - eps)[0]) / (2.0 * eps)
    return xm, T, abs(xr - xm), dp, kind


def main():
    wit_path = Path(__file__).resolve().parent.parent / "witnesses" / "psyche_ei_ctln_witnesses.json"
    with wit_path.open() as fh:
        wit = json.load(fh)

    # 1. Theorem 1: Multi-cluster k=1..4 clique scaling & transverse invariance + Fig 6 3-cycle + M1,M2,M3 n=6 non-cliques
    f5 = wit["fig5_params"]
    max_det_res = 0.0
    for idx, k in enumerate((1, 2, 3, 4)):
        Jsig = [[f5["J_EE_self"] if i == j else f5["J_EE_to"] for j in range(k)] for i in range(k)]
        ti_ref = f5["tau_I_Hopf_k1_to_4"][idx]
        dres, _ = check_hopf_bracket(Jsig, f5["J_EI"], f5["J_IE"], f5["J_II"], f5["tau_E"], ti_ref)
        max_det_res = max(max_det_res, dres)
        # Verify exact transverse mode eigenvalues (orthogonal to 1_k) = (J_self - J_to - 1)/tauE = -0.25 invariant!
        if k >= 2:
            lam_perp = (f5["J_EE_self"] - f5["J_EE_to"] - 1.0) / f5["tau_E"]
            for ti_test in (0.1, 1.0, 5.0):
                Mfull = full_jacobian(Jsig, f5["J_EI"], f5["J_IE"], f5["J_II"], f5["tau_E"], ti_test)
                Lm = [[-Mfull[i][j] + (lam_perp if i == j else 0j) for j in range(k + 1)] for i in range(k + 1)]
                check(abs(cdet(Lm)) < 1e-12, f"transverse eigenvalue failed invariance at k={k}, tauI={ti_test}")

    # Fig 6 3-cycle
    f6 = wit["fig6_3cycle_params"]
    A3 = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    J3 = [[f6["J_EE_self"] if i == j else (f6["J_EE_to"] if A3[i][j] else f6["J_EE_no"]) for j in range(3)] for i in range(3)]
    dres3, _ = check_hopf_bracket(J3, f6["J_EI"], f6["J_IE"], f6["J_II"], f6["tau_E"], f6["tau_I_Hopf_sync"])
    max_det_res = max(max_det_res, dres3)
    # Verify tauI-invariant CTLN oscillatory eigenvalues +0.125 +- i*sqrt(3)/2*0.75 on full 4x4 matrix
    lam_ctln = complex(0.125, math.sqrt(3.0) * 0.375)
    for ti_test in (0.05, 2.1, 2.4, 5.0):
        M4 = full_jacobian(J3, f6["J_EI"], f6["J_IE"], f6["J_II"], f6["tau_E"], ti_test)
        Lm4 = [[-M4[i][j] + (lam_ctln if i == j else 0j) for j in range(4)] for i in range(4)]
        check(abs(cdet(Lm4)) < 1e-11, f"3-cycle CTLN eigenvalue not invariant at tauI={ti_test}")

    # Floating-point cross-check of three non-clique EI-TLN motifs.
    n6 = wit["n6_motifs_ei"]
    for mid in ("M1", "M2", "M3"):
        Nmat = n6[f"{mid}_N"]
        j_self = n6.get(f"{mid}_J_EE_self", n6["J_EE_self"])
        j_to = n6.get(f"{mid}_J_EE_to", n6["J_EE_to"])
        j_ei = n6.get(f"{mid}_J_EI", n6["J_EI"])
        J6 = [
            [
                j_self if i == j else (n6["J_EE_no"] if Nmat[i][j] else j_to)
                for j in range(6)
            ]
            for i in range(6)
        ]
        # Reproduce the numerical fixed point before the separate exact replay.
        M_ss = [[(1.0 if i == j else 0.0) - J6[i][j] for j in range(6)] + [-j_ei] for i in range(6)]
        M_ss.append([-n6["J_IE"]] * 6 + [1.0 - n6["J_II"]])
        x_ss = rsolve(M_ss, [0.1] * 6 + [0.0])
        check(all(v > 0.0 for v in x_ss), f"{mid} steady state not strictly positive: {x_ss}")
        ti_h = n6[f"{mid}_tauI_Hopf"]
        dres6, _ = check_hopf_bracket(J6, j_ei, n6["J_IE"], n6["J_II"], n6["tau_E"], ti_h)
        max_det_res = max(max_det_res, dres6)

    # Numerical chamber returns and the trial endpoint residual.
    tau_sn = f5["tau_I_endpoint_trial"]
    x_sn = f5["xE_endpoint_trial"]
    xr_sn, T_sn, kind_sn = poincare_exact(tau_sn, x_sn)
    sn_res = abs(xr_sn - x_sn)
    check(sn_res < 1e-7, f"endpoint residual too large: {sn_res}")

    # Verify bistable pair at tauI = 3.85 (unstable 2-seg multiplier > 1, stable 4-seg multiplier < 1)
    xu, Tu, ru, mu_u, ku = find_root_poincare(3.85, 0.160, 0.164)
    xs, Ts, rs, mu_s, ks = find_root_poincare(3.85, 0.167, 0.172)
    check(ku == "2seg" and mu_u > 1.0 and ru < 1e-9, f"bad unstable branch: {xu}, {mu_u}, {ku}")
    check(ks == "4seg" and abs(mu_s) < 1.0 and rs < 1e-9, f"bad stable branch: {xs}, {mu_s}, {ks}")

    print(
        f"EI_PASS det_res={max_det_res:.2e} endpoint_tau={tau_sn:.8f} endpoint_res={sn_res:.2e} "
        f"floquet_u={mu_u:.4f} floquet_s={mu_s:.4f} m1_imag_pair={n6['M1_tauI_Hopf']:.4f} "
        f"m3_imag_pair={n6['M3_tauI_Hopf']:.4f}"
    )


if __name__ == "__main__":
    main()
