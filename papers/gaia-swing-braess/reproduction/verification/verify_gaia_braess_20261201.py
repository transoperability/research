"""Independent pure-Python stdlib verifier for GAIA Target #28
(arXiv:2606.20060v1 Brandner-Hellmann swing-failure bounds, D/I law, U-curve cutoff, and G5 Braess witness).
Runs cleanly under `/usr/bin/python3 -I -B -O` without third-party packages or `assert`.
"""

import json
import math
import pathlib
import sys


def check(cond, msg):
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def swing_nl_rk4(P, I_val, D_val, dt=0.002, t_max=30.0):
    th, om = 0.0, 0.0
    max_th, max_om, max_S = 0.0, 0.0, 0.0
    steps = int(round(t_max / dt))
    for _ in range(steps):
        def rhs(t_, o_):
            return o_, (P - D_val * o_ - math.sin(t_)) / I_val
        k1t, k1o = rhs(th, om)
        k2t, k2o = rhs(th + 0.5 * dt * k1t, om + 0.5 * dt * k1o)
        k3t, k3o = rhs(th + 0.5 * dt * k2t, om + 0.5 * dt * k2o)
        k4t, k4o = rhs(th + dt * k3t, om + dt * k3o)
        th += (dt / 6.0) * (k1t + 2.0 * k2t + 2.0 * k3t + k4t)
        om += (dt / 6.0) * (k1o + 2.0 * k2o + 2.0 * k3o + k4o)
        if abs(th) > max_th:
            max_th = abs(th)
        if abs(om) > max_om:
            max_om = abs(om)
        S = 2.0 * abs(math.sin(th / 2.0))
        if S > max_S:
            max_S = S
    return max_th, max_om / (2.0 * math.pi), max_S


def lin_rk4(P, I_val, D_val, dt=0.001, t_max=20.0):
    th, om = 0.0, 0.0
    max_th, max_om = 0.0, 0.0
    steps = int(round(t_max / dt))
    for _ in range(steps):
        k1t, k1o = om, (P - D_val * om - th) / I_val
        k2t, k2o = om + 0.5 * dt * k1o, (P - D_val * (om + 0.5 * dt * k1o) - (th + 0.5 * dt * k1t)) / I_val
        k3t, k3o = om + 0.5 * dt * k2o, (P - D_val * (om + 0.5 * dt * k2o) - (th + 0.5 * dt * k2t)) / I_val
        k4t, k4o = om + dt * k3o, (P - D_val * (om + dt * k3o) - (th + dt * k3t)) / I_val
        th += (dt / 6.0) * (k1t + 2.0 * k2t + 2.0 * k3t + k4t)
        om += (dt / 6.0) * (k1o + 2.0 * k2o + 2.0 * k3o + k4o)
        if abs(th) > max_th:
            max_th = abs(th)
        if abs(om) > max_om:
            max_om = abs(om)
    return max_th, max_om / (2.0 * math.pi)


def run_g5_braess(cfg, fb, dt):
    N = cfg["N"]
    edges = cfg["edges"]
    K = cfg["K"]
    C = cfg["alpha"] * K
    I_val = cfg["I"]
    D_val = cfg["D"]
    tau_val = cfg["tau"]
    P_gfm = cfg["P_gfm"]
    P_gfl = cfg["P_gfl"]
    steps = int(round(cfg["t_max"] / dt))

    # Verify initial state is balanced & strictly steady (dth=0, dom=0, all lines < C)
    coup0 = [0.0] * N
    for u, v in edges:
        S0 = 2.0 * K * abs(math.sin((cfg["th0"][u] - cfg["th0"][v]) / 2.0))
        check(S0 < C - 1e-6, f"Initial line {(u,v)} overloaded: {S0} >= {C}")
        flw = K * math.sin(cfg["th0"][u] - cfg["th0"][v])
        coup0[u] += flw
        coup0[v] -= flw
    for k in range(N):
        check(abs(P_gfm[k] + P_gfl[k] - coup0[k]) < 1e-12, f"Initial balance error at node {k}")

    active = [True] * len(edges)
    active[cfg["trigger_edge_idx"]] = False
    gfm = [True] * N
    th = list(cfg["th0"])
    om = [0.0] * N
    fn, fl = 0, 0
    events = []

    def deriv(th_v, om_v):
        c = [0.0] * N
        for idx, (u, v) in enumerate(edges):
            if active[idx]:
                flw = K * math.sin(th_v[u] - th_v[v])
                c[u] += flw
                c[v] -= flw
        dth = [0.0] * N
        dom = [0.0] * N
        for k in range(N):
            if gfm[k]:
                dth[k] = om_v[k]
                dom[k] = (P_gfm[k] + P_gfl[k] - D_val * om_v[k] - c[k]) / I_val
            else:
                dth[k] = (P_gfl[k] - c[k]) / tau_val
        return dth, dom

    for step in range(steps):
        for idx, (u, v) in enumerate(edges):
            if active[idx]:
                S = 2.0 * K * abs(math.sin((th[u] - th[v]) / 2.0))
                if S > C:
                    active[idx] = False
                    fl += 1
                    events.append([step, "line", [u, v]])
        for k in range(N):
            if gfm[k] and abs(om[k]) / (2.0 * math.pi) > fb:
                gfm[k] = False
                om[k] = 0.0
                fn += 1
                events.append([step, "node", k])
        k1t, k1o = deriv(th, om)
        k2t, k2o = deriv([th[i] + 0.5 * dt * k1t[i] for i in range(N)],
                         [om[i] + 0.5 * dt * k1o[i] for i in range(N)])
        k3t, k3o = deriv([th[i] + 0.5 * dt * k2t[i] for i in range(N)],
                         [om[i] + 0.5 * dt * k2o[i] for i in range(N)])
        k4t, k4o = deriv([th[i] + dt * k3t[i] for i in range(N)],
                         [om[i] + dt * k3o[i] for i in range(N)])
        th = [th[i] + (dt / 6.0) * (k1t[i] + 2.0 * k2t[i] + 2.0 * k3t[i] + k4t[i]) for i in range(N)]
        om = [om[i] + (dt / 6.0) * (k1o[i] + 2.0 * k2o[i] + 2.0 * k3o[i] + k4o[i]) for i in range(N)]
    return (fn, fl, fn + fl), events


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    wpath = root / "witnesses" / "gaia_braess_witnesses_20261201.json"
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 1. Theorem 1: P_crit conservative potential well escape + Eq.(10) breakdown at P=0.93
    t1 = data["theorem1_nonlinear_escape"]
    Pc = t1["P_crit_conservative"]
    well_res = abs(1.0 + math.sqrt(1.0 - Pc * Pc) - Pc * (math.pi - math.asin(Pc)))
    check(well_res < 1e-12, f"P_crit well equation residual too large: {well_res}")
    b = t1["benchmark_P093_I10_D01"]
    mth_93, _, mS_93 = swing_nl_rk4(b["P"], b["I"], b["D"])
    eta_93 = 4.0 * b["I"] / (b["D"] ** 2)
    S_lin_93 = 2.0 * math.sin(0.5 * b["P"] * (1.0 + math.exp(-math.pi / math.sqrt(eta_93 - 1.0))))
    check(mth_93 > math.pi and mS_93 > 1.9999 and S_lin_93 < 1.65,
          f"P=0.93 NL breakdown check failed: mth={mth_93}, S_NL={mS_93}, S_lin={S_lin_93}")
    rel_err_93 = (mS_93 - S_lin_93) / mS_93
    check(rel_err_93 > 0.20, "Eq.(10) relative underestimate should exceed 20%")

    # 2. Theorem 2: Overdamped continuation (eta <= 1) & D/I vs D^2/I scaling law
    t2 = data["theorem2_overdamped_and_scaling"]
    P2 = t2["P"]
    ov_max_err = 0.0
    for c in t2["cases"]:
        I_c, D_c, eta_c = c["I"], c["D"], c["eta"]
        check(abs(4.0 * I_c / (D_c * D_c) - eta_c) < 1e-12, "eta definition mismatch")
        mth_c, mf_c = lin_rk4(P2, I_c, D_c)
        if abs(eta_c - 1.0) < 1e-12:
            f_pred = P2 / (2.0 * math.pi * math.sqrt(I_c)) * math.exp(-1.0)
        else:
            f_pred = P2 / (2.0 * math.pi * math.sqrt(I_c)) * math.exp(-math.acosh(eta_c ** (-0.5)) / math.sqrt(1.0 - eta_c))
        err_c = abs(mf_c - f_pred)
        if err_c > ov_max_err:
            ov_max_err = err_c
        check(err_c < 1e-8 and mth_c <= P2 + 1e-9, f"Overdamped check failed at eta={eta_c}: err={err_c}, th={mth_c}")

    sc = t2["scaling_comparison_P050"]
    S_overI = []
    S_overI2 = []
    f_overI = []
    f_overI2 = []
    for I_v in sc["I_values"]:
        D_1 = sc["c_over_I"] * I_v
        _, mf_1, ms_1 = swing_nl_rk4(sc["P"], I_v, D_1, dt=0.002, t_max=20.0)
        S_overI.append(ms_1)
        f_overI.append(mf_1)
        D_2 = math.sqrt(I_v / sc["c_sq_over_I"])
        _, mf_2, ms_2 = swing_nl_rk4(sc["P"], I_v, D_2, dt=0.002, t_max=20.0)
        S_overI2.append(ms_2)
        f_overI2.append(mf_2)
    # D/I=const shrinks |S_max| and beats D^2/I=const in both |S_max| and |f_max| at I=50!
    check(S_overI[-1] < S_overI2[-1] and f_overI[-1] < f_overI2[-1],
          f"D/I vs D^2/I domination failed: S={S_overI[-1]} vs {S_overI2[-1]}, f={f_overI[-1]} vs {f_overI2[-1]}")

    # 3. Theorem 3: Exact line-trip cutoff formula for alpha=0.7
    t3 = data["theorem3_ucurve_cutoff"]
    th_trip = 2.0 * math.asin(t3["alpha"] / 2.0)
    eta_line = 1.0 + (math.pi / math.log(t3["P"] / (th_trip - t3["P"]))) ** 2
    I_line = (t3["D"] ** 2) * eta_line / 4.0
    check(abs(I_line - t3["I_line"]) < 1e-10, "I_line closed-form mismatch")
    # Verify linear swing crosses th_trip above I_line (5.5) and stays strictly below th_trip below I_line (2.5)
    analytic_peaks = []
    for inertia in (t3["test_I_below"], t3["test_I_above"]):
        eta = 4.0 * inertia / (t3["D"] ** 2)
        analytic_peaks.append(t3["P"] * (1.0 + math.exp(-math.pi / math.sqrt(eta - 1.0))))
    check(analytic_peaks[0] < th_trip < analytic_peaks[1], f"Analytic cutoff bracket: {analytic_peaks}")
    print(f"Analytic endpoint phases: {analytic_peaks[0]:.6f}, {analytic_peaks[1]:.6f}")
    mth_lo, _ = lin_rk4(t3["P"], t3["test_I_below"], t3["D"])
    mth_hi, _ = lin_rk4(t3["P"], t3["test_I_above"], t3["D"])
    check(mth_lo < th_trip < mth_hi, f"U-curve cutoff bracket failed: {mth_lo} < {th_trip} < {mth_hi}")

    # 4. Theorem 4: Deterministic 5-node Nodal Braess Paradox G5
    t4 = data["theorem4_deterministic_braess_G5"]
    res_map = {}
    for dt in (t4["dt"], t4["fine_dt"]):
        for reg in t4["regimes"]:
            res, events = run_g5_braess(t4, reg["fb"], dt)
            check(list(res) == reg["expected"],
                  f"Braess {reg['label']} at dt={dt}: expected {reg['expected']}, got {res}")
            if dt == t4["fine_dt"]:
                expected_events = reg["fine_first_events"]
                actual_events = events[:len(expected_events)]
                check(actual_events == expected_events,
                      f"Unexpected first relay events for {reg['label']}: {actual_events}")
                print(f"G5 dt={dt} tolerance={reg['fb']} first_events={actual_events}")
            res_map[reg["label"]] = res
    check(res_map["braess_peak"][2] > res_map["wide"][2] > res_map["narrow"][2],
          "Strict Braess ordering F(0.04)=8 > F(0.50)=3 > F(0.02)=2 violated")

    print(
        f"BRAESS_PASS P_crit={Pc:.9f} well_res={well_res:.2e} "
        f"S_NL_93={mS_93:.6f} S_lin_93={S_lin_93:.6f} ov_err={ov_max_err:.2e} "
        f"I_line={I_line:.6f} DI_S50={S_overI[-1]:.4f}<{S_overI2[-1]:.4f} "
        f"g5_narrow={res_map['narrow'][2]} g5_peak={res_map['braess_peak'][2]} g5_wide={res_map['wide'][2]}"
    )


if __name__ == "__main__":
    main()
