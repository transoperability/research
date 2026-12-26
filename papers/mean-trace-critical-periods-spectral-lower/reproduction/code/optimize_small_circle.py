#!/usr/bin/env python3
"""Reproducible grid + local-refinement optimizer for the small-circle
spectral-admissible upper bound P_sc(tau) on the unit half-disk {(u,v): u^2+v^2<1, v>0}.

Outputs representative values matching Table 1 and the sampled peak ratio near tau_*.
Uses Python standard library only.
"""
import math


PHI = (1.0 + math.sqrt(5.0)) / 2.0
PHI_52 = PHI ** 2.5
TAU_STAR = (math.sqrt(2.0 * PHI_52) - 1.0) ** 2


def p_sc_at(tau, u, v):
    h2 = 1.0 - u * u - v * v
    if h2 <= 1e-12 or v <= 1e-12:
        return None
    h = math.sqrt(h2)
    a = ((tau + 1.0) - (tau - 1.0) * u) / (2.0 * h2)
    b = 0.5 * (tau - 1.0) - a * u
    g = -a * v
    rad = math.hypot(b, g)
    if a - rad <= 0.0:
        return None
    return (4.0 * math.pi * (h / v) * (a + rad)) / (tau - 1.0)


def optimize_p_sc(tau):
    best_p = float("inf")
    best_uv = (0.0, 0.5)
    # Stage 1: coarse grid (step 0.02)
    for iu in range(-49, 50):
        u = iu * 0.02
        for iv in range(1, 50):
            v = iv * 0.02
            if u * u + v * v < 0.998:
                val = p_sc_at(tau, u, v)
                if val is not None and val < best_p:
                    best_p, best_uv = val, (u, v)
    # Stage 2: iterative local box refinement
    step = 0.01
    for _ in range(7):
        u0, v0 = best_uv
        for iu in range(-5, 6):
            u = u0 + iu * step
            for iv in range(-5, 6):
                v = v0 + iv * step
                if v > 1e-6 and u * u + v * v < 0.9999:
                    val = p_sc_at(tau, u, v)
                    if val is not None and val < best_p:
                        best_p, best_uv = val, (u, v)
        step *= 0.35
    return best_p, best_uv


def main():
    taus = [1.01, 1.5, 2.0, TAU_STAR, 3.0, 5.0, 10.0, 100.0]
    print("tau,P_ZX,P_trace,P_spec,P_explicit,P_sc,P_sc_over_LB,u_opt,v_opt")
    for tau in taus:
        p_zx = 4.0 * math.pi * math.sqrt(tau) / (tau - 1.0)
        p_tr = 2.0 * math.pi * (math.sqrt(tau) + 1.0) / (math.sqrt(tau) - 1.0)
        p_sp = 4.0 * math.pi * PHI_52 / (tau - 1.0)
        p_ex = p_tr * (1.0 + math.sqrt(2.0) * (tau ** 0.25) / (math.sqrt(tau) + 1.0))
        p_sc, (u_opt, v_opt) = optimize_p_sc(tau)
        lb = max(p_tr, p_sp)
        print(
            f"{tau:.6f},{p_zx:.3f},{p_tr:.3f},{p_sp:.3f},{p_ex:.3f},"
            f"{p_sc:.3f},{p_sc/lb:.5f},{u_opt:.4f},{v_opt:.4f}"
        )


if __name__ == "__main__":
    main()
