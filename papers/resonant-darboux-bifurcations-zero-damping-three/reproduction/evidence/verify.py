#!/usr/bin/env python3
"""Pure-rational verifier for Darboux degeneracies in the nonsmooth Stommel two-box model."""

from fractions import Fraction
import json
from pathlib import Path


def f_int(n):
    return Fraction(n, 1)


def q(num, den):
    return Fraction(num, den)


def poly_mul(a, b, deg):
    out = [f_int(0)] * (deg + 1)
    for i in range(deg + 1):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(deg + 1 - i):
            out[i + j] += ai * b[j]
    return out


def series_integrate(th1, th2, th3, th4, kp, km, T0, V0, s, deg):
    """Taylor coefficients T[0..deg], V[0..deg] on smooth branch s in {-1, +1}."""
    ks = kp if s == 1 else -km
    T = [f_int(0)] * (deg + 1)
    V = [f_int(0)] * (deg + 1)
    T[0] = T0
    V[0] = V0
    for n in range(deg):
        diff = [T[k] - V[k] for k in range(n + 1)] + [f_int(0)] * (deg - n)
        Tp = T[: n + 1] + [f_int(0)] * (deg - n)
        Vp = V[: n + 1] + [f_int(0)] * (deg - n)
        TD = poly_mul(Tp, diff, n)
        VD = poly_mul(Vp, diff, n)
        cT = (th1 if n == 0 else f_int(0)) - th4 * T[n] - ks * TD[n]
        cV = (th2 if n == 0 else f_int(0)) - th3 * V[n] - ks * VD[n]
        T[n + 1] = cT * q(1, n + 1)
        V[n + 1] = cV * q(1, n + 1)
    return T, V


def first_diff(a, b):
    for k, (ak, bk) in enumerate(zip(a, b)):
        if ak != bk:
            return k, bk - ak
    return None, f_int(0)


def run():
    deg = 40
    checks = 0
    fails = 0
    witnesses = {}

    th1 = f_int(2)
    kp, km = q(3, 2), q(5, 4)
    rho = Fraction(kp, km)
    T0 = f_int(5)

    # 1. Case 1: 2:1 damping resonance (th3 = 2*th4 != 0) -> free-slope 2-way (V1, V3)
    th4_1 = f_int(1)
    th3_1 = f_int(2) * th4_1
    for a_val in (f_int(3), q(5, 2)):
        b_1 = (a_val * th4_1) * Fraction(f_int(1), kp * (a_val - f_int(1)))
        th2_1 = a_val * th1 + th3_1 * b_1 - kp * b_1 * b_1
        a3_1 = f_int(1) + rho * (f_int(1) - a_val)
        b3_1 = -rho * b_1
        th3_3 = th4_1 + km * b3_1 * (f_int(1) - a3_1) * Fraction(f_int(1), a3_1)
        th2_3 = a3_1 * th1 + th3_3 * b3_1 + km * b3_1 * b3_1
        T_1, _ = series_integrate(th1, th2_1, th3_1, th4_1, kp, km, T0, a_val * T0 + b_1, 1, deg)
        T_3, _ = series_integrate(th1, th2_3, th3_3, th4_1, kp, km, T0, a3_1 * T0 + b3_1, -1, deg)
        idx, _ = first_diff(T_1, T_3)
        checks += 1
        if idx is not None:
            fails += 1
        witnesses[f"case1_a_{a_val}"] = {"a3": str(a3_1), "th3_3": str(th3_3), "first_diff": idx}

    # 2. Case 2: Asymmetric-switching resonance (3*kp + 2*km)*th3 = (3*kp + 4*km)*th4 -> 2-way (V1, V2), a3 = 0
    th4_2 = f_int(1)
    th3_2 = (f_int(3) * kp + f_int(4) * km) * th4_2 * Fraction(f_int(1), f_int(3) * kp + f_int(2) * km)
    a_2 = -(th3_2 + th4_2) * Fraction(f_int(1), f_int(2) * (th3_2 - f_int(2) * th4_2))
    b_2 = (th3_2 + th4_2) * Fraction(f_int(1), f_int(3) * kp)
    a3_2 = f_int(1) + rho * (f_int(1) - a_2)
    th2_1_2 = a_2 * th1 + th3_2 * b_2 - kp * b_2 * b_2
    c_2 = -th1 * Fraction(f_int(1), kp)
    th2_2_2 = (f_int(4) * a_2 - f_int(2)) * th1 + th3_2 * b_2 - kp * b_2 * b_2
    T2_1, _ = series_integrate(th1, th2_1_2, th3_2, th4_2, kp, km, T0, a_2 * T0 + b_2, 1, deg)
    T2_2, _ = series_integrate(f_int(2) * th1, th2_2_2, th3_2, th4_2, kp, km, T0, a_2 * T0 + b_2 + c_2 * Fraction(f_int(1), T0), 1, deg)
    idx2, _ = first_diff(T2_1, T2_2)
    checks += 2
    if a3_2 != 0:
        fails += 1
    if idx2 is not None:
        fails += 1
    witnesses["case2_v3_collapse"] = {"th3_2": str(th3_2), "a_2": str(a_2), "a3_2": str(a3_2), "first_diff": idx2}

    # 3. Case 3: Double-degenerate zero-damping limit th3 = th4 = 0 -> free-slope 3-way (V1, V2, V3)
    for a_val in (f_int(3), q(7, 4)):
        a3_3 = f_int(1) + rho * (f_int(1) - a_val)
        T3_1, _ = series_integrate(th1, a_val * th1, f_int(0), f_int(0), kp, km, T0, a_val * T0, 1, deg)
        T3_2, _ = series_integrate(f_int(2) * th1, (f_int(4) * a_val - f_int(2)) * th1, f_int(0), f_int(0), kp, km, T0, a_val * T0 - th1 * Fraction(f_int(1), kp * T0), 1, deg)
        T3_3, _ = series_integrate(th1, a3_3 * th1, f_int(0), f_int(0), kp, km, T0, a3_3 * T0, -1, deg)
        idx12, _ = first_diff(T3_1, T3_2)
        idx13, _ = first_diff(T3_1, T3_3)
        checks += 2
        if idx12 is not None or idx13 is not None:
            fails += 1
        witnesses[f"case3_a_{a_val}"] = {"a3": str(a3_3), "idx12": idx12, "idx13": idx13}

    # 4. Negative controls (deliberate falsehoods must be rejected)
    neg_rejected = 0
    # NC1: Perturbing b in Case 1 breaks V1==V3
    T_nc1, _ = series_integrate(th1, a_val * th1, th3_1, th4_1, kp, km, T0, f_int(3) * T0, 1, deg)
    T_ref1, _ = series_integrate(th1, f_int(3) * th1 + th3_1 * q(1, 1) - kp, th3_1, th4_1, kp, km, T0, f_int(3) * T0 + q(1, 1), 1, deg)
    if first_diff(T_nc1, T_ref1)[0] is not None:
        neg_rejected += 1
    # NC2: Horizontal V3(T) = b3_2 fails invariance on s=-1 in Case 2
    b3_2 = -rho * b_2
    T_nc2, V_nc2 = series_integrate(th1, f_int(0), th3_2, th4_2, kp, km, T0, b3_2, -1, 4)
    if V_nc2[1] != 0 or V_nc2[2] != 0:
        neg_rejected += 1
    # NC3: Breaking th2_2 = (4a-2)*th1 in Case 3 breaks V1==V2
    T_nc3, _ = series_integrate(f_int(2) * th1, f_int(0), f_int(0), f_int(0), kp, km, T0, f_int(3) * T0 - th1 * Fraction(f_int(1), kp * T0), 1, 6)
    T_ref3, _ = series_integrate(th1, f_int(3) * th1, f_int(0), f_int(0), kp, km, T0, f_int(3) * T0, 1, 6)
    if first_diff(T_nc3, T_ref3)[0] is not None:
        neg_rejected += 1

    total_fails = fails + (3 - neg_rejected)
    witness_path = Path(__file__).resolve().parent.joinpath("witnesses.json")
    witness_path.write_text(json.dumps(witnesses, indent=2) + "\n", encoding="utf-8")
    print(
        f"pos_checks={checks} pos_fails={fails} "
        f"neg_rejected={neg_rejected}/3 total_fails={total_fails} "
        f"case2_th3={th3_2} case2_a3={a3_2}"
    )


if __name__ == "__main__":
    run()
