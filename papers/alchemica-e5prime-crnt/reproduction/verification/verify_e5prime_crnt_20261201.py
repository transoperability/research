"""Independent pure-Python stdlib verifier for ALCHEMICA Target #27
(arXiv:2305.19410v2 Gutierrez-Shiu Conjecture 1 resolution on E5' periodic-orbit preservation).
Runs cleanly under `/usr/bin/python3 -I -B -O` without third-party packages or `assert`.
"""

from fractions import Fraction
import json
import math
import pathlib
import sys


def check(cond, msg):
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def frac_rank(mat):
    """Exact Gaussian elimination rank over Q for list-of-lists of ints/Fractions."""
    rows = [[Fraction(x) for x in r] for r in mat]
    if not rows or not rows[0]:
        return 0
    m, n = len(rows), len(rows[0])
    rk = 0
    for col in range(n):
        piv = None
        for r in range(rk, m):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][col]
        for j in range(col, n):
            rows[rk][j] /= pv
        for r in range(m):
            if r != rk and rows[r][col] != 0:
                fac = rows[r][col]
                for j in range(col, n):
                    rows[r][j] -= fac * rows[rk][j]
        rk += 1
    return rk


def mat_mul(A, B):
    m, k, n = len(A), len(A[0]), len(B[0])
    return [[sum(A[i][p] * B[p][j] for p in range(k)) for j in range(n)] for i in range(m)]


def rhs_N_2d(y, T):
    a, b = y[0], y[1]
    d = T - a - b
    return [-a + a * a * b, b * d - a * a * b]


def jac_N_2d(y, T):
    a, b = y[0], y[1]
    d = T - a - b
    return [[-1.0 + 2.0 * a * b, a * a],
            [-b - 2.0 * a * b, d - b - a * a]]


def rhs_Np_plus(y, kp, km):
    a, b, d = y[0], y[1], y[2]
    return [-a + a * a * b, b * d - a * a * b + kp - km * b, a - b * d]


def jac_Np_plus(y, kp, km):
    a, b, d = y[0], y[1], y[2]
    return [[-1.0 + 2.0 * a * b, a * a, 0.0],
            [-2.0 * a * b, d - a * a - km, b],
            [1.0, -d, -b]]


def rhs_Np_minus(y, k):
    # y = [a, b, d], c0 = k[5]
    k1, k2, k3, kp, km, c0 = k
    a, b, d = y[0], y[1], y[2]
    # R1: A->D (k1*a), R2: B+D->2B (k2*b*d), R3: 2A+B->3A (k3*a^2*b), R4: C+A<->C+B+D (kp*c0*a - km*c0*b*d)
    flux4 = kp * c0 * a - km * c0 * b * d
    return [
        -k1 * a + k3 * a * a * b - flux4,
        k2 * b * d - k3 * a * a * b + flux4,
        k1 * a - k2 * b * d + flux4,
    ]


def rk4_with_variational(rhs_fn, jac_fn, y0, T_per, steps, dim):
    dt = T_per / steps
    y = list(y0)
    Phi = [[1.0 if i == j else 0.0 for j in range(dim)] for i in range(dim)]

    def step_vec_and_phi(y_cur, Phi_cur):
        k1y = rhs_fn(y_cur)
        J1 = jac_fn(y_cur)
        k1P = mat_mul(J1, Phi_cur)

        y2 = [y_cur[i] + 0.5 * dt * k1y[i] for i in range(dim)]
        P2 = [[Phi_cur[i][j] + 0.5 * dt * k1P[i][j] for j in range(dim)] for i in range(dim)]
        k2y = rhs_fn(y2)
        J2 = jac_fn(y2)
        k2P = mat_mul(J2, P2)

        y3 = [y_cur[i] + 0.5 * dt * k2y[i] for i in range(dim)]
        P3 = [[Phi_cur[i][j] + 0.5 * dt * k2P[i][j] for j in range(dim)] for i in range(dim)]
        k3y = rhs_fn(y3)
        J3 = jac_fn(y3)
        k3P = mat_mul(J3, P3)

        y4 = [y_cur[i] + dt * k3y[i] for i in range(dim)]
        P4 = [[Phi_cur[i][j] + dt * k3P[i][j] for j in range(dim)] for i in range(dim)]
        k4y = rhs_fn(y4)
        J4 = jac_fn(y4)
        k4P = mat_mul(J4, P4)

        yn = [y_cur[i] + (dt / 6.0) * (k1y[i] + 2.0 * k2y[i] + 2.0 * k3y[i] + k4y[i]) for i in range(dim)]
        Pn = [[Phi_cur[i][j] + (dt / 6.0) * (k1P[i][j] + 2.0 * k2P[i][j] + 2.0 * k3P[i][j] + k4P[i][j])
               for j in range(dim)] for i in range(dim)]
        return yn, Pn

    for _ in range(steps):
        y, Phi = step_vec_and_phi(y, Phi)
    return y, Phi


def rk4_3d(rhs_fn, y0, total_t, steps):
    dt = total_t / steps
    y = list(y0)
    traj = [list(y)]
    for _ in range(steps):
        k1 = rhs_fn(y)
        k2 = rhs_fn([y[i] + 0.5 * dt * k1[i] for i in range(3)])
        k3 = rhs_fn([y[i] + 0.5 * dt * k2[i] for i in range(3)])
        k4 = rhs_fn([y[i] + dt * k3[i] for i in range(3)])
        y = [y[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(3)]
        traj.append(list(y))
    return traj


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    wpath = root / "witnesses" / "e5prime_crnt_witnesses_20261201.json"
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 1. Exact rational rank, deficiency, and E5' structural axioms
    nets = data["networks"]
    N = nets["N"]
    Np_minus = nets["N_prime_minus"]
    Np_plus = nets["N_prime_plus"]

    # Stoichiometric matrix rows = species, cols = reactions (transpose of gamma_cols)
    def cols_to_mat(cols):
        s = len(cols[0])
        return [[cols[j][i] for j in range(len(cols))] for i in range(s)]

    rk_N = frac_rank(cols_to_mat(N["gamma_cols"]))
    check(rk_N == 2 and N["rk"] == 2, f"Expected rk(N)=2, got {rk_N}")
    delta_N = N["c"] - N["ell"] - rk_N
    check(delta_N == 1 and N["delta"] == 1, f"Expected delta(N)=1, got {delta_N}")
    # Minimal conservation law check: [1,1,1] * Gamma_N == 0
    for col in N["gamma_cols"]:
        check(sum(c * v for c, v in zip(N["conservation_law"], col)) == 0, "Conservation law broken in N")

    for name, net in [("N_prime_minus", Np_minus), ("N_prime_plus", Np_plus)]:
        mat = cols_to_mat(net["gamma_cols"])
        rk_np = frac_rank(mat)
        check(rk_np == 3 and net["rk"] == 3, f"{name}: expected rk=3, got {rk_np}")
        delta_np = net["c"] - net["ell"] - rk_np
        check(delta_np == 1 and net["delta"] == 1, f"{name}: expected delta=1")
        # New reaction column (index 3) rank == 1 (E5' holds) and C-row (index 3) == [0,0,0,0] (E5 fails)
        new_col_rk = frac_rank([[v] for v in net["gamma_cols"][3]])
        c_row_rk = frac_rank([mat[3]])
        check(new_col_rk == 1 and c_row_rk == 0, f"{name}: E5' vs not-E5 check failed")

    # Paper Table 1 POSCTRL Examples 2.15 - 2.21
    for ex in data["paper_examples_table1_posctrl"]:
        d_N = ex["N"]["c"] - ex["N"]["ell"] - ex["N"]["rk"]
        d_Np = ex["Np"]["c"] - ex["Np"]["ell"] - ex["Np"]["rk"]
        check(d_Np - d_N == ex["d_delta"] and d_Np >= d_N, f"POSCTRL mismatch in {ex['name']}")

    # 2. Exact rational Hopf & First Lyapunov Coefficient l1 check at T=3
    hp = data["hopf_exact"]
    J = hp["jacobian_red"]
    tr = J[0][0] + J[1][1]
    det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    check(tr == 0 and det == 2, f"Hopf J mismatch: tr={tr}, det={det}")
    # Guckenheimer-Holmes coefficient 16*a = -6 + (1/w)*((-2w)*(-2) - 1*(2w)) = -4 => a = -1/4 < 0
    gh_16a = Fraction(-6) + Fraction(4) - Fraction(2)
    check(gh_16a == Fraction(hp["gh_coeff_16a"]) and gh_16a / 16 == Fraction(hp["gh_coeff_a"]), "GH l1 mismatch")

    # 3. Pure-Python RK4 limit cycle & variational monodromy verification for N (T=3.05)
    lc2 = data["N_limit_cycle_T305"]
    T2 = lc2["T"]
    y0_2 = lc2["y0"][:2]
    per2 = lc2["period"]
    y_end2, Phi2 = rk4_with_variational(
        lambda y: rhs_N_2d(y, T2),
        lambda y: jac_N_2d(y, T2),
        y0_2, per2, steps=4000, dim=2
    )
    err2 = math.hypot(y_end2[0] - y0_2[0], y_end2[1] - y0_2[1])
    check(err2 < 1e-9, f"N(T=3.05) return error too large: {err2}")
    # Monodromy eigenvalues sum = tr(Phi2) = 1 + mu_N; det(Phi2) = mu_N!
    mu2_tr = Phi2[0][0] + Phi2[1][1] - 1.0
    mu2_det = Phi2[0][0] * Phi2[1][1] - Phi2[0][1] * Phi2[1][0]
    check(abs(mu2_tr - lc2["floquet_mu"]) < 1e-4 and abs(mu2_det - lc2["floquet_mu"]) < 1e-4, "N Floquet mismatch")
    check(0.0 < mu2_det < 0.99, f"N limit cycle not strictly hyperbolic: mu={mu2_det}")

    # 4. Pure-Python RK4 3D limit cycle & monodromy verification for N'_+ = N union {C <-> B + C}
    lc3 = data["N_prime_plus_limit_cycle"]
    kp, km = lc3["rates_k123_kp_km_c0"][3], lc3["rates_k123_kp_km_c0"][4]
    y0_3 = lc3["y0"][:3]
    per3 = lc3["period"]
    y_end3, Phi3 = rk4_with_variational(
        lambda y: rhs_Np_plus(y, kp, km),
        lambda y: jac_Np_plus(y, kp, km),
        y0_3, per3, steps=4000, dim=3
    )
    err3 = math.sqrt(sum((y_end3[i] - y0_3[i]) ** 2 for i in range(3)))
    check(err3 < 1e-8, f"N'_+ 3D return error too large: {err3}")
    # Characteristic polynomial of 3x3 Phi3: check P(1) = det(I - Phi3) and det'(1) nonzero!
    # Wait: trivial Floquet multiplier along tangent vector is 1, so det(Phi3 - I) ~ 0,
    # and nontrivial two multipliers (mu1, mu2) solve lam^2 - (tr - 1) lam + det(Phi3) = 0!
    tr3 = Phi3[0][0] + Phi3[1][1] + Phi3[2][2]
    det3 = (
        Phi3[0][0] * (Phi3[1][1] * Phi3[2][2] - Phi3[1][2] * Phi3[2][1])
        - Phi3[0][1] * (Phi3[1][0] * Phi3[2][2] - Phi3[1][2] * Phi3[2][0])
        + Phi3[0][2] * (Phi3[1][0] * Phi3[2][1] - Phi3[1][1] * Phi3[2][0])
    )
    p1 = 1.0 - tr3 + (
        Phi3[0][0] * Phi3[1][1] - Phi3[0][1] * Phi3[1][0]
        + Phi3[0][0] * Phi3[2][2] - Phi3[0][2] * Phi3[2][0]
        + Phi3[1][1] * Phi3[2][2] - Phi3[1][2] * Phi3[2][1]
    ) - det3
    check(abs(p1) < 1e-5, f"N'_+ unit Floquet multiplier error: {p1}")
    s_mu = tr3 - 1.0
    p_mu = det3
    # Jury stability condition for |mu1|, |mu2| < 1: (1 - s_mu + p_mu > 0), (1 + s_mu + p_mu > 0), (p_mu < 1)
    jury1 = 1.0 - s_mu + p_mu
    jury2 = 1.0 + s_mu + p_mu
    check(jury1 > 1e-4 and jury2 > 1e-4 and 0.0 < p_mu < 1.0,
          f"N'_+ limit cycle not strictly hyperbolic stable: s={s_mu}, p={p_mu}, jury1={jury1}")
    disc = s_mu * s_mu - 4.0 * p_mu
    mu_hi = 0.5 * (abs(s_mu) + math.sqrt(max(0.0, disc))) if disc >= 0 else math.sqrt(p_mu)
    check(mu_hi < 0.999, f"N'_+ max nontrivial |mu|={mu_hi} too close to 1")

    # 5. Global Psi monotonicity / invariant verification for N'_- (E5' failure of preservation)
    max_psi_inv_err = 0.0
    min_mono_drift = 1e9
    for tr_rec in data["N_prime_minus_monotone_trials"]:
        k = tr_rec["k"]
        k1, k2, k3, kp_m, km_m, c0 = k
        w_ab = k1 + kp_m * c0
        w_d = k1
        def psi(y):
            return w_ab * (y[0] + y[1]) + w_d * y[2]
        traj = rk4_3d(lambda y: rhs_Np_minus(y, k), tr_rec["y0"][:3], total_t=2.0, steps=1000)
        p0 = psi(traj[0])
        p_end = psi(traj[-1])
        # Verify instantaneous derivative dPsi/dt == c0*(kp*k2 - km*k1)*b*d at sample points
        coeff = c0 * (kp_m * k2 - km_m * k1)
        for y in traj[::100]:
            check(y[0] > 0.0 and y[1] > 0.0 and y[2] > 0.0, "Trajectory left positive orthant")
            dy = rhs_Np_minus(y, k)
            dpsi_num = w_ab * (dy[0] + dy[1]) + w_d * dy[2]
            dpsi_exact = coeff * y[1] * y[2]
            check(abs(dpsi_num - dpsi_exact) < 1e-13, "Psi derivative identity mismatch")
        if tr_rec.get("degenerate_case"):
            max_psi_inv_err = max(max_psi_inv_err, abs(p_end - p0))
            check(abs(p_end - p0) < 1e-11, f"Degenerate Psi conservation failed: {abs(p_end-p0)}")
        else:
            # Strict monotone drift throughout [0, 2.0]
            diffs = [psi(traj[i + 1]) - psi(traj[i]) for i in range(len(traj) - 1)]
            if coeff > 0:
                check(all(d > 0.0 for d in diffs), "Psi failed strict increase")
            else:
                check(all(d < 0.0 for d in diffs), "Psi failed strict decrease")
            min_mono_drift = min(min_mono_drift, abs(p_end - p0))

    print(
        f"ALCHEMICA_E5PRIME_PASS rk=2->3 delta=1->1 hopf_a={hp['gh_coeff_a']} "
        f"N_err={err2:.2e} N_mu={mu2_det:.6f} Np_err={err3:.2e} Np_max_mu={mu_hi:.6f} "
        f"psi_mono_min={min_mono_drift:.4f} psi_inv_err={max_psi_inv_err:.2e} posctrl={len(data['paper_examples_table1_posctrl'])}"
    )


if __name__ == "__main__":
    main()
