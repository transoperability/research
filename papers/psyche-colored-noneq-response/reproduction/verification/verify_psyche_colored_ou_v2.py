#!/usr/bin/env python3
"""Standalone verification v2 for PSYCHE_COLORED_NONEQ_RESPONSE (symbolic R_flux/R_J/R_Omega + Lyapunov/expm)."""
import json, pathlib
import numpy as np
import sympy as sp
from scipy.linalg import solve_continuous_lyapunov, expm

np.seterr(all="ignore")
ROOT = pathlib.Path(__file__).resolve().parent.parent


def check_symbolic():
    li, lj, tau = sp.symbols("lambda_i lambda_j tau", positive=True)
    gamma = 1 / tau
    S_xx = gamma * (1 / (li + gamma) + 1 / (lj + gamma)) / (li + lj)
    S_ex_ij = gamma / (lj + gamma)
    S_ex_ji = gamma / (li + gamma)
    a_i = sp.simplify(S_xx + S_ex_ij / (gamma - li))
    a_j = sp.simplify(-S_xx - S_ex_ji / (gamma - lj))
    a_g = sp.simplify(-S_ex_ij / (gamma - li) + S_ex_ji / (gamma - lj))
    assert sp.simplify(a_i + a_j + a_g) == 0

    flux_ou = sp.simplify(-(li * a_i + lj * a_j + gamma * a_g))
    flux_w = sp.simplify(sp.limit(flux_ou, tau, 0))
    assert sp.simplify(flux_ou / flux_w - 1 / ((1 + li * tau) * (1 + lj * tau))) == 0

    terms = [(a_i, li), (a_j, lj), (a_g, gamma)]
    J_ou = sum(c1 * c2 / (r1 + r2) for c1, r1 in terms for c2, r2 in terms)
    J_w = sp.simplify(sp.limit(J_ou, tau, 0))
    assert sp.simplify(J_w - 2 * (li - lj) ** 2 / (li * lj * (li + lj) ** 3)) == 0
    R_J = sp.factor(sp.simplify(J_ou / J_w))
    expected_j_num = (li + lj) ** 3 * tau ** 3 + (3 * li ** 2 + 7 * li * lj + 3 * lj ** 2) * tau ** 2 + 3 * (li + lj) * tau + 1
    assert sp.simplify(R_J - expected_j_num / ((1 + li * tau) ** 3 * (1 + lj * tau) ** 3)) == 0

    Om_ou = sum(2 * c1 * c2 / (r1 + r2) ** 2 for c1, r1 in terms for c2, r2 in terms)
    Om_w = sp.simplify(sp.limit(Om_ou, tau, 0))
    K = li ** 2 + 4 * li * lj + lj ** 2
    assert sp.simplify(Om_w - 2 * (li - lj) ** 2 * K / (li ** 2 * lj ** 2 * (li + lj) ** 4)) == 0
    R_Om = sp.factor(sp.simplify(Om_ou / Om_w))
    N6 = (
        K
        + 4 * K * (li + lj) * tau
        + 2 * (3 * li ** 4 + 20 * li ** 3 * lj + 36 * li ** 2 * lj ** 2 + 20 * li * lj ** 3 + 3 * lj ** 4) * tau ** 2
        + 4 * (li + lj) * (li ** 4 + 9 * li ** 3 * lj + 18 * li ** 2 * lj ** 2 + 9 * li * lj ** 3 + lj ** 4) * tau ** 3
        + (li ** 6 + 20 * li ** 5 * lj + 72 * li ** 4 * lj ** 2 + 108 * li ** 3 * lj ** 3 + 72 * li ** 2 * lj ** 4 + 20 * li * lj ** 5 + lj ** 6) * tau ** 4
        + 4 * li * lj * (li + lj) ** 5 * tau ** 5
        + (li ** 2) * (lj ** 2) * (li + lj) ** 4 * tau ** 6
    )
    assert sp.simplify(R_Om - N6 / ((1 + li * tau) ** 4 * (1 + lj * tau) ** 4 * K)) == 0
    assert sp.simplify(R_Om.subs(tau, 0) - 1) == 0


def check_numerical_connectome():
    rng = np.random.default_rng(7)
    N = 16
    W = np.zeros((N, N))
    for i in range(N):
        for j in range(i + 1, N):
            same_sub = (i // 4 == j // 4)
            same_half = (i // 8 == j // 8)
            p = 0.8 if same_sub else (0.3 if same_half else 0.08)
            if rng.random() < p:
                w = rng.uniform(0.4, 1.2) if same_sub else (0.2 if same_half else 0.05)
                W[i, j] = W[j, i] = w
    A = np.eye(N) * 0.5 + (np.diag(W.sum(axis=1)) - W)
    evals, Q = np.linalg.eigh(A)
    D = np.diag(rng.uniform(0.2, 2.5, size=N))
    D_hat = Q.T @ D @ Q

    wjson = json.loads((ROOT / "witnesses" / "psyche_lyapunov_n16.json").read_text(encoding="utf-8"))
    expected_om = wjson["n16_hierarchical_modular_seed7"]["Om_OU_values_monotone_decreasing"]
    taus = tuple(wjson["n16_hierarchical_modular_seed7"]["tau_c_samples"])

    max_flux_err = 0.0
    max_j_rel = 0.0
    max_om_rel = 0.0
    prev_om_pred = float("inf")
    prev_om_meas = float("inf")
    for idx, tau in enumerate(taus):
        gamma = 1.0 / tau
        M = np.zeros((2 * N, 2 * N))
        M[:N, :N] = -A
        M[:N, N:] = np.eye(N)
        M[N:, N:] = -gamma * np.eye(N)
        B_lyap = np.zeros((2 * N, 2 * N))
        B_lyap[N:, N:] = -2.0 * (gamma ** 2) * D
        Sigma = solve_continuous_lyapunov(M, B_lyap)
        MS = M @ Sigma
        C_asym0 = MS[:N, :N] - MS[:N, :N].T

        flux_pred = np.zeros((N, N))
        J_pred = 0.0
        Om_pred = 0.0
        for i in range(N):
            for j in range(N):
                if i == j:
                    continue
                li, lj = evals[i], evals[j]
                fl = -2.0 * (li - lj) / ((li + lj) * (1 + li * tau) * (1 + lj * tau))
                flux_pred[i, j] = D_hat[i, j] * fl
                S_xx = gamma * (1 / (li + gamma) + 1 / (lj + gamma)) / (li + lj)
                ai = S_xx + gamma / ((lj + gamma) * (gamma - li))
                aj = -S_xx - gamma / ((li + gamma) * (gamma - lj))
                ag = -gamma / ((lj + gamma) * (gamma - li)) + gamma / ((li + gamma) * (gamma - lj))
                ts_pair = [(ai, li), (aj, lj), (ag, gamma)]
                jv = sum(c1 * c2 / (r1 + r2) for c1, r1 in ts_pair for c2, r2 in ts_pair)
                omv = sum(2 * c1 * c2 / (r1 + r2) ** 2 for c1, r1 in ts_pair for c2, r2 in ts_pair)
                J_pred += (D_hat[i, j] ** 2) * jv
                Om_pred += (D_hat[i, j] ** 2) * omv
        assert Om_pred < prev_om_pred
        prev_om_pred = Om_pred
        assert abs(Om_pred - expected_om[idx]) / expected_om[idx] < 1e-5
        max_flux_err = max(max_flux_err, float(np.max(np.abs(C_asym0 - Q @ flux_pred @ Q.T))))

        ts = np.linspace(0, 80.0 / min(evals.min(), gamma), 6000)
        E = expm(M * (ts[1] - ts[0]))
        cur = Sigma.copy()
        vals_j = []
        for _ in ts:
            Cx = cur[:N, :N]
            vals_j.append(np.sum((Cx - Cx.T) ** 2))
            cur = E @ cur
        vals_j = np.array(vals_j)
        J_meas = float(np.trapezoid(vals_j, ts))
        Om_meas = float(np.trapezoid(2.0 * ts * vals_j, ts))
        assert Om_meas < prev_om_meas
        prev_om_meas = Om_meas
        max_j_rel = max(max_j_rel, abs(J_pred - J_meas) / J_pred)
        max_om_rel = max(max_om_rel, abs(Om_pred - Om_meas) / Om_pred)

    assert max_flux_err <= 1e-13 and max_j_rel < 1e-6 and max_om_rel < 1e-6
    print(f"PSYCHE_COLORED_NONEQ_RESPONSE_V2_PASS r_omega_sym=OK om_meas_monotone=True flux_err={max_flux_err:.2e} j_rel={max_j_rel:.2e} om_rel={max_om_rel:.2e}")


if __name__ == "__main__":
    check_symbolic()
    check_numerical_connectome()
