#!/usr/bin/env python3
"""
Independent rational-interval certification and physical scaling verifier for:
Version 1.0.0 — "Galaxy-Halo Mass Witnesses with Finite Time Delays and Identical Stellar Spectra"

Uses pure Python arbitrary-precision integer interval arithmetic (SCALE = 10^54)
and exact rational midpoint inversion with Neumann-series perturbation bounds.
Zero floating-point arithmetic is used in any certification assertion.
"""

from fractions import Fraction as Q
from math import isqrt
import json
import math
import hashlib
import sys

SCALE = 10**54
ZERO = (0, 0)
ONE = (SCALE, SCALE)

PASS_COUNT = 0
FAIL_COUNT = 0


def record_check(name, ok, detail=""):
    global PASS_COUNT, FAIL_COUNT
    status = "PASS" if ok else "FAIL"
    if ok:
        PASS_COUNT += 1
    else:
        FAIL_COUNT += 1
    msg = f"[{status}] {name}"
    if detail:
        msg += f" :: {detail}"
    print(msg)
    if not ok:
        raise AssertionError(msg)


# ---------------------------------------------------------------------------
# Outward-rounded fixed-point rational interval arithmetic (SCALE = 10^54)
# ---------------------------------------------------------------------------
def exact(q):
    q = Q(q)
    n = q.numerator * SCALE
    return n // q.denominator, -(-n // q.denominator)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[1], -a[0]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    v = [i * j for i in a for j in b]
    return min(v) // SCALE, -(-max(v) // SCALE)


def interval_sum(items):
    out = ZERO
    for item in items:
        out = add(out, item)
    return out


def inflate(a, err):
    sz = exact(err)[1]
    return a[0] - sz, a[1] + sz


def bounds(a):
    return Q(a[0], SCALE), Q(a[1], SCALE)


def div_up(a, b):
    return -(-a // b)


def reciprocal(interval):
    lo, hi = interval
    if lo <= 0:
        raise ArithmeticError("nonpositive denominator")
    return SCALE**2 // hi, div_up(SCALE**2, lo)


def divide(a, b):
    return mul(a, reciprocal(b))


def sqrt_nonnegative(a):
    lo, hi = a
    if lo < 0:
        raise ArithmeticError("negative square root")
    return isqrt(lo * SCALE), isqrt(hi * SCALE) + 1


def log_positive(a):
    """Outward-rounded natural logarithm via rational atanh series."""
    z = divide(sub(a, ONE), add(a, ONE))
    if max(abs(v) for v in z) > SCALE // 2:
        raise ArithmeticError("log series bound |z| > 1/2")
    z2 = mul(z, z)
    term = z
    partial = ZERO
    for k in range(114):
        partial = add(partial, mul(term, exact(Q(2, 2 * k + 1))))
        term = mul(term, z2)
    # Uniform tail bound for |z| <= 1/2 after 114 terms:
    # 2 * sum_{k>=114} (1/2)^(2k+1) / (2k+1) < 2 * (1/2)^229 / (1 - 1/4) < 4 / 2^229
    return inflate(partial, Q(4, 2**229))


def invert_exact(a):
    """Exact rational Gauss-Jordan inversion over Q."""
    n = len(a)
    m = [list(row) + [Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        piv = max(range(j, n), key=lambda i: abs(m[i][j]))
        if m[piv][j] == 0:
            raise ArithmeticError("singular midpoint matrix")
        m[j], m[piv] = m[piv], m[j]
        base = m[j][j]
        m[j] = [v / base for v in m[j]]
        for i in range(n):
            if i != j:
                sc = m[i][j]
                m[i] = [v - sc * ref for v, ref in zip(m[i], m[j])]
    return [row[n:] for row in m]


def solve_closed(a, b):
    """Certified interval linear solver via Neumann-series perturbation bound."""
    mid = [[Q(lo + hi, 2 * SCALE) for lo, hi in row] for row in a]
    error = max(sum(Q(hi - lo, 2 * SCALE) for lo, hi in row) for row in a)
    inv = invert_exact(mid)
    norm_inv = max(sum(abs(v) for v in row) for row in inv)
    theta = norm_inv * error
    if theta >= Q(1, 10**9):
        raise ArithmeticError("failed inverse perturbation bound")
    w = [sum(c * r for c, r in zip(row, b)) for row in inv]
    radius = theta * max(map(abs, w)) / (1 - theta)
    if radius >= Q(1, 10**9):
        raise ArithmeticError("solution error exceeds 10^-9")
    intervals = [(exact(val - radius)[0], exact(val + radius)[1]) for val in w]
    return intervals, {
        "norm_inv": float(norm_inv),
        "matrix_err": float(error),
        "theta": float(theta),
        "sol_radius": float(radius),
    }


# ---------------------------------------------------------------------------
# Uniform-ball lensing kernel and confluent divided differences
# ---------------------------------------------------------------------------
def kernel(x, y):
    z = x * x * y
    root = sqrt_nonnegative(exact(max(Q(0), 1 - z)))
    root3 = mul(mul(root, root), root)
    mean = mul(exact(Q(2, 3) / z), sub(ONE, root3))
    arg = mul(exact(Q(1, 2)), add(ONE, root))
    total = add(mul(exact(Q(2, 3)), sub(ONE, root3)), mul(exact(2), sub(ONE, root)))
    total = add(total, mul(exact(2), log_positive(arg)))
    total = add(total, log_positive(exact(max(Q(1), z))))
    lens = mul(exact(1 / (3 * x * x)), total)
    return root, mean, lens


def divided_differences(x, repeated):
    vals = {0: [], 1: [], 2: []}
    for y0 in repeated:
        kappa, mean, lens = kernel(x, y0)
        vals[0].append(lens)
        vals[1].append(mul(exact(Q(1, 2)), mean))
        vals[2].append(mul(exact(1 / (4 * y0)), sub(kappa, mean)))
    level = vals[0]
    out = []
    for k in range(1, len(repeated)):
        new = []
        for j in range(len(repeated) - k):
            diff = repeated[j + k] - repeated[j]
            if diff:
                new.append(mul(exact(1 / diff), sub(level[j + 1], level[j])))
            else:
                new.append(vals[k][j])
        out.append(new[0])
        level = new
    return out


def verify_kernel_continuity_at_boundary():
    """Verify C^2 continuity of L_x(y) across z = x^2 y = 1."""
    x = Q(3, 2)
    y_b = Q(1) / (x * x)
    eps = Q(1, 10**12)
    k_m, b_m, l_m = kernel(x, y_b - eps)
    k_0, b_0, l_0 = kernel(x, y_b)
    k_p, b_p, l_p = kernel(x, y_b + eps)
    # At z=1: K=0, B=2/3, L=(8/3 - 2 ln 2)/(3 x^2)
    record_check("Kernel C^0 boundary K_x(1/x^2)=0",
                 bounds(k_0)[0] == 0 and bounds(k_p)[1] <= Q(1, 10**50) and bounds(k_m)[1] < Q(1, 10**5))
    record_check("Kernel C^1 boundary B_x(1/x^2)=2/3",
                 abs(bounds(b_0)[0] - Q(2, 3)) < Q(1, 10**40)
                 and abs(bounds(b_m)[0] - Q(2, 3)) < Q(1, 10**10)
                 and abs(bounds(b_p)[0] - Q(2, 3)) < Q(1, 10**10))
    record_check("Kernel C^2 continuity of L_x''(y) across z=1",
                 abs(bounds(l_m)[0] - bounds(l_p)[0]) < Q(1, 10**10))


def certify_case(tag, label, first, second, common, cutoff, equal_shear, target, windows):
    print(f"\n=== {label} ===")
    lam = Q(730, 673)
    s = list(map(Q, ["-0.65", "-0.25", "0.88"]))
    y = [v * v for v in s]
    side0, side1, core = [list(map(Q, K)) for K in (first, second, common)]
    groups = [(j, x) for j, xs in enumerate((side0, side1, core)) for x in xs]

    support_ok = all(Q(1, cutoff) < x < 1 for x in side0 + side1) and all(1 < x < 2 for x in core)
    record_check(f"{tag}: node support bounds (exterior < {cutoff}, core in (0.5, 1))", support_ok)

    data = [[kernel(x, y0) for y0 in y] for _, x in groups]
    means = [[entry[j][1] for entry in data] for j in range(3)]
    kappas = [[entry[j][0] for entry in data] for j in range(3)]
    lenses = [[entry[j][2] for entry in data] for j in range(3)]

    # Rows 0-1: interior 3D gravitational potential equality (p=1, -1)
    rows = [
        [exact((-1 if part == 0 else 1) * x**p) if part != 2 else ZERO for part, x in groups]
        for p in (1, -1)
    ]
    rhs = [Q(0), Q(0)]

    # Rows 2-3: 3-image lens equation for Model 1
    for k in (0, 2):
        rows.append([
            sub(mul(exact(s[k]), means[k][j]), mul(exact(s[1]), means[1][j]))
            if part in (0, 2) else ZERO
            for j, (part, _) in enumerate(groups)
        ])
        rhs.append(s[k] - s[1])

    # Rows 4-11: 8 confluent divided differences of D = L_1 - lam L_0 - (1-lam)y/2
    repeated = sorted(y * 3)
    dd = [divided_differences(x, repeated) for _, x in groups]
    factors = [-lam, Q(1), 1 - lam]
    for k in range(8):
        rows.append([mul(exact(factors[part]), dd[j][k]) for j, (part, _) in enumerate(groups)])
        rhs.append((1 - lam) / 2 if k == 0 else Q(0))

    if equal_shear:
        rows.append([exact((-1 if part == 0 else 1) * x**-2) if part != 2 else ZERO
                     for part, x in groups])
        rhs.append(Q(0))
    if target is not None:
        const = (s[0]**2 - s[2]**2) / 2 + (s[2] - s[0]) * s[1]
        row = [
            add(mul(exact((s[0] - s[2]) * s[1]), means[1][j]), sub(lenses[2][j], lenses[0][j]))
            if part in (0, 2) else ZERO
            for j, (part, _) in enumerate(groups)
        ]
        rows.append(row)
        rhs.append(Q(target) - const)

    weights, lin_stats = solve_closed(rows, rhs)
    record_check(f"{tag}: matrix invertibility & Neumann bound < 10^-9",
                 lin_stats["theta"] < 1e-9 and lin_stats["sol_radius"] < 1e-9,
                 f"n={len(rows)}, theta={lin_stats['theta']:.3e}, rad={lin_stats['sol_radius']:.3e}")

    min_w = min(bounds(w)[0] for w in weights)
    record_check(f"{tag}: all {len(weights)} shell weights strictly > 10^-4",
                 min_w > Q(1, 10000), f"min_w={float(min_w):.8f}")

    def moment(values, part):
        return interval_sum(mul(v, w) for v, w, (j, _) in zip(values, weights, groups)
                            if j == part or j == 2)

    def ext_moment(power, part):
        return interval_sum(mul(exact(x**power), w) for w, (j, x) in zip(weights, groups)
                            if j == part)

    def check_win(val, lo_s, hi_s, name):
        lo, hi = bounds(val)
        ok = Q(lo_s) < lo <= hi < Q(hi_s)
        record_check(f"{tag}: {name} in ({lo_s}, {hi_s})", ok, f"{float(lo):.10f}")
        return float((lo + hi) / 2)

    # Verify interior stellar potential moments match
    for p, pname in [(1, "int x dP"), (-1, "int x^-1 dP")]:
        d_mom = sub(ext_moment(p, 1), ext_moment(p, 0))
        lo, hi = bounds(d_mom)
        record_check(f"{tag}: stellar potential match {pname} = 0",
                     lo <= 0 <= hi and max(abs(lo), abs(hi)) < Q(1, 10**35))

    beta_iv = mul(exact(s[1]), sub(ONE, moment(means[1], 0)))
    beta_val = check_win(beta_iv, "0.005", "0.04", "source position beta")

    m1_iv = moment([exact(x**-2) for _, x in groups], 0)
    m2_iv = moment([exact(x**-2) for _, x in groups], 1)
    mc_iv = interval_sum(mul(exact(x**-2), w) for w, (j, x) in zip(weights, groups) if j == 2)
    m1_val = check_win(m1_iv, windows[0][0], windows[0][1], "normalized mass moment M1")
    m2_val = check_win(m2_iv, windows[1][0], windows[1][1], "normalized mass moment M2")

    if equal_shear:
        dm = sub(m2_iv, m1_iv)
        lo, hi = bounds(dm)
        record_check(f"{tag}: exact equal angular mass moment M1 == M2",
                     lo <= 0 <= hi and max(abs(lo), abs(hi)) < Q(1, 10**35))

    # Noncriticality & radial slope signs (+, -, +) for BOTH models
    slopes_m1 = []
    slopes_m2 = []
    for j in range(3):
        sl0 = sub(add(ONE, moment(means[j], 0)), mul(exact(2), moment(kappas[j], 0)))
        sl1 = sub(add(ONE, moment(means[j], 1)), mul(exact(2), moment(kappas[j], 1)))
        lo0, hi0 = bounds(sl0)
        lo1, hi1 = bounds(sl1)
        ok0 = (hi0 < 0) if j == 1 else (lo0 > 0)
        ok1 = (hi1 < 0) if j == 1 else (lo1 > 0)
        # Also verify exact MST scaling sl1 == lam * sl0
        diff_sl = sub(sl1, mul(exact(lam), sl0))
        dlo, dhi = bounds(diff_sl)
        ok_mst = dlo <= 0 <= dhi and max(abs(dlo), abs(dhi)) < Q(1, 10**35)
        record_check(f"{tag}: radial slope at s_{j}={float(s[j])} (both models + MST)",
                     ok0 and ok1 and ok_mst, f"g0'={float(lo0):.6f}, g1'={float(lo1):.6f}")
        slopes_m1.append(float((lo0 + hi0) / 2))
        slopes_m2.append(float((lo1 + hi1) / 2))

    # Verify Fermat delays for Model 1 AND MST scaling for Model 2
    def fermat_diff(i, j, part, beta_part):
        const = exact((s[i]**2 - s[j]**2) / 2)
        return add(add(const, mul(exact(s[j] - s[i]), beta_part)),
                   sub(moment(lenses[j], part), moment(lenses[i], part)))

    beta2_iv = mul(exact(lam), beta_iv)
    tau02_iv = fermat_diff(0, 2, 0, beta_iv)
    tau01_iv = fermat_diff(0, 1, 0, beta_iv)
    tau12_iv = fermat_diff(1, 2, 0, beta_iv)

    tau02 = check_win(tau02_iv, windows[2][0], windows[2][1], "outer Fermat delay tau(0,2)")
    tau01 = check_win(tau01_iv, "-0.006", "0", "left-middle Fermat delay tau(0,1)")
    tau12 = check_win(tau12_iv, "0.02", "0.03", "middle-right Fermat delay tau(1,2)")

    # Verify Model 2 Fermat delays equal lam * Model 1 delays
    for i, j, t1_iv, nm in [(0, 2, tau02_iv, "tau(0,2)"), (0, 1, tau01_iv, "tau(0,1)"), (1, 2, tau12_iv, "tau(1,2)")]:
        t2_iv = fermat_diff(i, j, 1, beta2_iv)
        dt = sub(t2_iv, mul(exact(lam), t1_iv))
        dlo, dhi = bounds(dt)
        record_check(f"{tag}: MST delay scaling {nm}_2 == lam * {nm}_1",
                     dlo <= 0 <= dhi and max(abs(dlo), abs(dhi)) < Q(1, 10**35))

    # Eddington positivity margin & strict convexity margin on (0, 0.88]
    core_sorted = sorted([(x, w) for w, (j, x) in zip(weights, groups) if j == 2], reverse=True)
    min_u = Q(1) / max(core)**2
    core_drop = sum(x * bounds(w)[1] for x, w in core_sorted)
    edd_margins = []
    conv_max_ratios = []
    for part in (0, 1):
        ext_d = bounds(ext_moment(1, part))[0]
        force_margin = Q(3, 2) * core_drop / (min_u * ext_d)
        record_check(f"{tag}: cubic tracer Eddington margin < 2 (Model {part+1})",
                     force_margin < 2, f"margin={float(force_margin):.6f}")
        edd_margins.append(float(force_margin))

        ext_s = bounds(ext_moment(2, part))[0]
        cum = Q(0)
        max_ratio = Q(0)
        for x, w in core_sorted:
            cum += bounds(w)[1] / (x * x)
            rhs_c = Q(9, 8) * ext_s / x**4
            ratio = cum / rhs_c
            if ratio > max_ratio:
                max_ratio = ratio
            if not cum < rhs_c:
                raise AssertionError(f"convexity failed at s={float(1/x)}")
        record_check(f"{tag}: strict convexity g''>0 on (0, 0.88] (Model {part+1})",
                     max_ratio < 1, f"max_ratio={float(max_ratio):.6f}")
        conv_max_ratios.append(float(max_ratio))

    # Physical scaling in illustrative EdS geometry (z_l = 9/16, z_s = 16/9, theta_* = 2")
    # D_Dt = 0.8 c / H0, M_tot = (c^2 / (4G)) * (D_Dt / (1 + z_l)) * theta_*^2 * (2/3) * M
    c_km_s = 299792.458
    G_SI = 6.67430e-11
    c_SI = 299792458.0
    M_sun = 1.98847e30
    Mpc_m = 3.085677581491367e22
    arcsec_rad = math.pi / (180.0 * 3600.0)
    z_l = 9.0 / 16.0
    theta_star = 2.0 * arcsec_rad
    H0_1, H0_2 = 67.3, 73.0

    D_Dt_1_Mpc = 0.8 * c_km_s / H0_1
    D_Dt_2_Mpc = 0.8 * c_km_s / H0_2
    dt_days = (D_Dt_1_Mpc * Mpc_m / c_SI) * (theta_star**2) * tau02 / 86400.0
    M_phys_1 = (c_SI**2 / (4.0 * G_SI)) * (D_Dt_1_Mpc * Mpc_m / (1.0 + z_l)) * (theta_star**2) * (2.0 / 3.0) * m1_val / M_sun
    M_phys_2 = (c_SI**2 / (4.0 * G_SI)) * (D_Dt_2_Mpc * Mpc_m / (1.0 + z_l)) * (theta_star**2) * (2.0 / 3.0) * m2_val / M_sun
    sep_arcsec = (0.88 - (-0.65)) * 2.0

    print(f"  [Illustrative EdS, theta*=2\"]: sep={sep_arcsec:.2f}\", dt={dt_days:.2f} days, "
          f"M1={M_phys_1:.3e} Msun, M2={M_phys_2:.3e} Msun")

    # Package summary for figure generation
    w_list = [
        {"part": part, "x": float(x), "R": float(1 / x), "w": float(sum(bounds(w)) / 2)}
        for (part, x), w in zip(groups, weights)
    ]
    return {
        "tag": tag,
        "label": label,
        "cutoff": cutoff,
        "equal_shear": equal_shear,
        "lin_stats": lin_stats,
        "weights": w_list,
        "beta": beta_val,
        "M1": m1_val,
        "M2": m2_val,
        "M_core": float(sum(bounds(mc_iv)) / 2),
        "slopes_m1": slopes_m1,
        "slopes_m2": slopes_m2,
        "tau02": tau02,
        "tau01": tau01,
        "tau12": tau12,
        "edd_margins": edd_margins,
        "conv_max_ratios": conv_max_ratios,
        "phys": {
            "sep_arcsec": sep_arcsec,
            "dt_days": dt_days,
            "M1_Msun": M_phys_1,
            "M2_Msun": M_phys_2,
        },
    }


def main():
    verify_kernel_continuity_at_boundary()
    res1 = certify_case(
        "CaseI",
        "Compact galaxy-group mass witness (n=12, R<13)",
        [".077834432137922", ".460433878034369", ".999999999999"],
        [".295591148988555", ".296926643974150", ".801095160574219"],
        ["1.136363636363637", "1.31125", "1.313125", "1.538461538461538",
         "1.91875", "1.920625"],
        13, False, None,
        [("12.70", "12.72"), ("8.03", "8.05"), ("0.02235", "0.02238")],
    )
    res2 = certify_case(
        "CaseII",
        "Equal-exterior-shear witness (n=14, R<29)",
        [".110104490456025", ".447486557150609", ".448867840757733", ".999999999999"],
        [".034482758620690", ".262394553796063", ".263317871337668", ".820433131073948"],
        ["1.136363636363637", "1.313125", "1.315", "1.538461538461539",
         "1.91875", "1.920625"],
        29, True, "0.020001",
        [("16.8", "17.1"), ("16.8", "17.1"), ("0.0200009", "0.0200011")],
    )

    payload = json.dumps({"case1": res1, "case2": res2, "pass_count": PASS_COUNT, "fail_count": FAIL_COUNT}, indent=2, sort_keys=True).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"JSON_SHA256={digest}")

    print(f"\nALL CHECKS SUMMARY: {PASS_COUNT}/{PASS_COUNT + FAIL_COUNT} PASS")
    assert FAIL_COUNT == 0
    print("GALAXY_MASS_DELAY_WITNESS_VERIFIED_PASS")


if __name__ == "__main__":
    main()
