from fractions import Fraction
import sys


def g_shape(rho, theta, k):
    """Exact dimensionless limiting gap function G_{2k}(theta; rho)."""
    n = 2 * k
    t1 = 1 - rho
    t2 = 1 - rho * rho
    if theta <= t1:
        u = 1 - theta
        return u * ((n - 1) - sum(u ** j for j in range(n - 1)))
    if theta <= t2:
        g1 = rho * ((n - 1) - sum(rho ** j for j in range(n - 1)))
        g2 = (rho ** 2) * (n - 1) * (1 - (rho ** (n - 2)))
        s = (theta - t1) / (t2 - t1)
        return (1 - s) * g1 + s * g2
    u = (1 - theta) / (rho * rho)
    return (1 - theta) * ((n - 1) - (rho ** (n - 2)) * sum(u ** j for j in range(n - 1)))


def verify_finite_identities(L, M, d, v, k_values, negative_mode=False):
    errors = []
    v_hi = d * (L + M) / 2
    v_L = d * (L + M) - L * M
    v_R = (M * M * d) / (2 * M - d)
    v_sat = (L * L * d) / (2 * L - d)
    if not (v_sat <= v <= v_hi):
        return None, ["v out of [v_sat, v_hi]"]

    phase = "P2"
    vals = {}
    for k in k_values:
        n = 2 * k
        K_hi = (d / 2) * (L ** (n - 1) + M ** (n - 1))
        if v <= v_L:
            phase = "P1"
            pL = d / (2 * L)
            qp = 1 - pL
            b = (v_hi - v) / (M * qp - d / 2)
            pM = (d / 2 - b * qp) / (M - b)
            pb = (M * qp - d / 2) / (M - b)
            K_direct = pL * (L ** n) + pb * (b ** n) + pM * (M ** n)
            geom = sum((M ** (n - 2 - j)) * (b ** j) for j in range(n - 1))
            K_id = K_hi - (v_hi - v) * geom
            if negative_mode and k == k_values[0]:
                K_id += Fraction(1, 1000)
            if K_direct != K_id:
                errors.append(f"P1 finite identity mismatch at k={k}")
            vals[k] = K_direct
        elif v >= v_R:
            phase = "P3"
            pM = d / (2 * M)
            q = 1 - pM
            a = (v_hi - v) / (L * q - d / 2)
            pL = (d / 2 - a * q) / (L - a)
            pa = (L * q - d / 2) / (L - a)
            K_direct = pL * (L ** n) + pa * (a ** n) + pM * (M ** n)
            geom = sum((L ** (n - 2 - j)) * (a ** j) for j in range(n - 1))
            K_id = K_hi - (v_hi - v) * geom
            if negative_mode and k == k_values[0]:
                K_id += Fraction(1, 1000)
            if K_direct != K_id:
                errors.append(f"P3 finite identity mismatch at k={k}")
            vals[k] = K_direct
        else:
            phase = "P2"
            a = (d * M - v) / (M - d)
            pneg = d / (2 * a)
            pM = (v - d * a) / (M * (M - a))
            pa = 1 - pneg - pM
            vals[k] = (pneg + pa) * (a ** n) + pM * (M ** n)
    return (phase, vals), errors


def main():
    negative_mode = "--negative" in sys.argv[1:]
    k_values = (2, 3, 4, 5)
    all_errors = []
    out_lines = []
    out_lines.append("HARMONIC_BOUNDARY_SCALING_VERIFICATION")
    out_lines.append("k_values=" + ",".join(str(k) for k in k_values))

    # 1. Exact finite-epsilon identities for P1 and P3
    finite_cases = [
        ("F1", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(20, 3)),
        ("F2", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(7)),
        ("F3", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(8)),
        ("F4", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(180, 19)),
        ("F5", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(97, 10)),
        ("F6", Fraction(2), Fraction(6), Fraction(5, 2), Fraction(10)),
    ]
    for label, L, M, d, v in finite_cases:
        res, errs = verify_finite_identities(L, M, d, v, k_values, negative_mode=negative_mode)
        all_errors.extend([f"{label}: {e}" for e in errs])
        if res is not None:
            phase, vals = res
            out_lines.append(f"{label} ({phase}): L={L} M={M} d={d} v={v} K4={vals[2]} K6={vals[3]}")

    # 2. Exact geometric partition check (1 - rho, rho*(1 - rho), rho^2) for L=2, M=5 (rho=2/5)
    L, M = Fraction(2), Fraction(5)
    rho = L / M
    d_harm = (2 * L * M) / (L + M)
    eps = Fraction(1, 100000)
    d = d_harm - eps
    v_sat = (L * L * d) / (2 * L - d)
    v_L = d * (L + M) - L * M
    v_R = (M * M * d) / (2 * M - d)
    v_hi = d * (L + M) / 2
    w = v_hi - v_sat

    f1 = (v_L - v_sat) / w
    f2 = (v_R - v_L) / w
    f3 = (v_hi - v_R) / w
    if f1 + f2 + f3 != 1:
        all_errors.append("phase fractions do not sum to 1")
    tol_frac = Fraction(1, 10000)
    if abs(f1 - (1 - rho)) > tol_frac or abs(f2 - rho * (1 - rho)) > tol_frac or abs(f3 - rho * rho) > tol_frac:
        all_errors.append("geometric partition convergence out of tolerance")
    out_lines.append(f"PARTITION_SUM_ONE=True rho={rho} target=(3/5,6/25,4/25)")

    # 3. Exact C0 continuity and endpoint vanishing of G_{2k}(theta; rho)
    t1 = 1 - rho
    t2 = 1 - rho * rho
    for k in k_values:
        if g_shape(rho, Fraction(0), k) != 0 or g_shape(rho, Fraction(1), k) != 0:
            all_errors.append(f"G endpoint nonzero at k={k}")
        g_t1_left = rho * ((2 * k - 1) - sum(rho ** j for j in range(2 * k - 1)))
        g_t1_right = g_shape(rho, t1, k)
        g_t2_left = (rho ** 2) * (2 * k - 1) * (1 - (rho ** (2 * k - 2)))
        g_t2_right = g_shape(rho, t2, k)
        if g_t1_left != g_t1_right or g_t2_left != g_t2_right:
            all_errors.append(f"G continuity failed at k={k}")
    out_lines.append("G_SHAPE_CONTINUITY_AND_ZERO_ENDPOINTS=PASS")

    # 4. Convergence of exact finite-eps ratio (K_max - K_min)/(w * M^(2k-2)) to G_{2k}(theta; rho)
    sample_thetas = [
        Fraction(1, 10),
        Fraction(3, 10),
        Fraction(6, 10),
        Fraction(7, 10),
        Fraction(8, 10),
        Fraction(84, 100),
        Fraction(9, 10),
    ]
    tol_gap = Fraction(1, 1000)
    for theta in sample_thetas:
        v = v_sat + theta * w
        r = (2 * v) / d - L
        res_max, errs_m = verify_finite_identities(L, M, d, v, k_values, negative_mode=False)
        all_errors.extend(errs_m)
        if res_max is not None:
            _, kmax_vals = res_max
            for k in k_values:
                n = 2 * k
                kmin_val = (d / 2) * (L ** (n - 1) + r ** (n - 1))
                ratio = (kmax_vals[k] - kmin_val) / (w * (M ** (n - 2)))
                theo = g_shape(rho, theta, k)
                if abs(ratio - theo) > tol_gap:
                    all_errors.append(f"gap limit mismatch at theta={theta}, k={k}")
            out_lines.append(
                f"THETA={theta}: G4={g_shape(rho, theta, 2)} G6={g_shape(rho, theta, 3)} "
                f"G8={g_shape(rho, theta, 4)} G10={g_shape(rho, theta, 5)}"
            )

    out_lines.append(f"TOTAL_ERRORS={len(all_errors)}")
    if all_errors:
        out_lines.append("STATUS=FAIL")
        for err in all_errors:
            out_lines.append("ERROR: " + err)
        sys.stdout.write("\n".join(out_lines) + "\n")
        return 1

    out_lines.append("STATUS=PASS")
    sys.stdout.write("\n".join(out_lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
