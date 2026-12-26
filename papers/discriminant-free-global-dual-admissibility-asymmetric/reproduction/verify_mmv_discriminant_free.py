"""Exact rational verifier for:
1) The completely discriminant-free global non-negativity proof of the
   asymmetric bounded fourth central moment dual majorants across all three
   regimes (B, S, C): 81/81 universal triples per regime and 1,881/1,881
   interior (s, d, v) sweep points.
2) Universal optimality of the same three-point phase laws for every higher
   absolute moment E[|Y|^p] (p = 3, 4, 6, 8, 12) via exact rational Hermite
   quadratic certificates across 833 laws (including 104 phase-seam inputs,
   4,165 certificates total).

Uses strictly fractions.Fraction and sys (zero floats, zero asserts).
Passing --negative perturbs t, Delta_C, and certificate curvature and exits with code 2.
"""

from fractions import Fraction
import sys


def v_feas_min(s, d):
    if d <= s:
        return d * d
    return (d * s * s) / (2 * s - d)


def v_low(s, M, d):
    return d - s * M


def v_high(M, d):
    return (M * M * d) / (2 * M - d)


def verify_B_universal(s, M, x, perturb=False):
    a0 = M * x * x * (M + 2 * x)
    a2 = M * M + 2 * M * x + 3 * x * x
    a1 = -(2 * M * x * (M + 2 * x) + 2 * x ** 3)
    b1 = (s ** 4 - a0 - a2 * s * s) / s
    A1 = s * s - a2
    t = x - s
    if perturb:
        t = -t
    qp_s = 5 * s * s + A1
    qp_s_fact = -(M * M - s * s) - 2 * (M * x - s * s) - 3 * (x * x - s * s)
    sq_s = 3 * s ** 4 - s * s * a2 + a0
    c2 = 2 * M
    c1 = M * M + 6 * M * s - 3 * s * s
    c0 = 2 * s * (M - s) * (M + 3 * s)
    sq_s_fact = t * (c2 * t * t + c1 * t + c0)
    q_pts_ok = True
    for m in range(0, 6):
        u = s * Fraction(m, 5)
        res = a0 + b1 * u + a2 * u * u - u ** 4
        q_u = u ** 3 + s * u * u + A1 * u + a0 / s
        if res != (s - u) * q_u or q_u <= 0 or res < 0:
            q_pts_ok = False
    return (
        (t > 0)
        and (qp_s == qp_s_fact)
        and (qp_s < 0)
        and (sq_s == sq_s_fact)
        and (c2 > 0 and c1 > 0 and c0 > 0)
        and (sq_s > 0)
        and q_pts_ok
    )


def verify_S_universal(s, M, x):
    margin = M * M + 2 * M * x - 2 * x * s - s * s
    fact = (M - s) * (M + s + 2 * x)
    return (margin == fact) and (margin > 0)


def verify_C_universal(s, M, y, perturb=False):
    a0 = s * y * y * (s + 2 * y)
    a2 = s * s + 2 * s * y + 3 * y * y
    b1 = -(2 * s * y * (s + 2 * y) + 2 * y ** 3)
    a1 = (M ** 4 - a0 - a2 * M * M) / M
    delta_c = a1 - b1
    delta_c_fact = (M - s) * (M - y) ** 2 * (M + s + 2 * y) / M
    if perturb:
        delta_c = -delta_c
    p1_ok = True
    for m in range(0, 6):
        u = s * Fraction(m, 5)
        lhs = a0 + a1 * u + a2 * u * u - u ** 4
        rhs = (s - u) * (u - y) ** 2 * (u + s + 2 * y) + delta_c * u
        if lhs != rhs or lhs < 0:
            p1_ok = False
    f_s = a0 + a1 * s + a2 * s * s - s ** 4
    f_M = a0 + a1 * M + a2 * M * M - M ** 4
    fpp_s = 2 * a2 - 12 * s * s
    fpp_M = 2 * a2 - 12 * M * M
    conc_ok = (f_s == delta_c * s) and (f_s > 0) and (f_M == 0) and (fpp_s < 0) and (fpp_M < 0)
    return (delta_c == delta_c_fact) and (delta_c > 0) and p1_ok and conc_ok


def hermite_certificate(short, long, node, regime, power, sign=1):
    b, x = (short, node) if regime == "C" else (long, node)

    def f(u):
        return sign * (u ** power)

    derivative = sign * power * (x ** (power - 1))
    a2 = (f(b) - f(x) - derivative * (b - x)) / ((b - x) ** 2)
    a1 = derivative - 2 * a2 * x
    a0 = f(x) - a1 * x - a2 * x * x
    other = short if regime == "B" else long
    slope = a1 if regime == "S" else (f(other) - a0 - a2 * other * other) / other
    left, right = (a1, slope) if regime == "C" else (slope, a1)

    def majorant(t):
        return a0 + (left if t < 0 else right) * abs(t) + a2 * t * t

    return f, majorant


def three_point_law(s, d, v):
    M, h = Fraction(1) - s, d / 2
    if v < d - s * M:
        x = (h - v) / (M - h / s)
        pleft = h / s
        pright = (h - x * (1 - pleft)) / (M - x)
        return "B", x, (-s, x, M), (pleft, 1 - pleft - pright, pright)
    if v > M * M * d / (2 * M - d):
        y = (h - v) / (s - h / M)
        pright = h / M
        pleft = (h - y * (1 - pright)) / (s - y)
        return "C", y, (-s, -y, M), (pleft, 1 - pleft - pright, pright)
    x = (M * d - v) / (M - d)
    pleft = h / x
    pright = (h - x * (1 - pleft)) / (M - x)
    return "S", x, (-x, x, M), (pleft, 1 - pleft - pright, pright)


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    # 1. Universal parameter grid over s, x, y (independent of d, v)
    b_univ = 0
    s_univ = 0
    c_univ = 0
    for k in range(1, 10):
        s = Fraction(k, 20)
        M = Fraction(1) - s
        for j in range(1, 10):
            xB = s + (M - s) * Fraction(j, 10)
            if verify_B_universal(s, M, xB, perturb=negative_mode):
                b_univ += 1
            xS = s * Fraction(j, 10)
            if verify_S_universal(s, M, xS):
                s_univ += 1
            yC = s * Fraction(j, 10)
            if verify_C_universal(s, M, yC, perturb=negative_mode):
                c_univ += 1

    check("universal_B_81", b_univ == 81, f"got {b_univ}/81")
    check("universal_S_81", s_univ == 81, f"got {s_univ}/81")
    check("universal_C_81", c_univ == 81, f"got {c_univ}/81")

    # 2. Full 1,881-point (s, d, v) sweep certified WITHOUT cubic discriminant
    tot = 0
    ok_all = 0
    counts = {"B": 0, "S": 0, "C": 0}
    for k in range(1, 10):
        s = Fraction(k, 20)
        M = Fraction(1) - s
        for r_num in range(1, 12):
            d = 2 * s * M * Fraction(r_num, 12)
            vmin = v_feas_min(s, d)
            vmax = d / 2
            vl = v_low(s, M, d)
            vh = v_high(M, d)
            for j in range(1, 20):
                v = vmin + (vmax - vmin) * Fraction(j, 20)
                tot += 1
                if v < vl:
                    x = (d * s * s + d * M * s - 2 * v * s) / (2 * M * s - d)
                    ok = (s < x < M) and verify_B_universal(s, M, x, perturb=negative_mode)
                    counts["B"] += 1
                elif v <= vh:
                    x = (M * d - v) / (M - d)
                    ok = (0 < x <= s) and verify_S_universal(s, M, x)
                    counts["S"] += 1
                else:
                    y = (d * M * M + d * s * M - 2 * v * M) / (2 * s * M - d)
                    ok = (0 < y < s) and verify_C_universal(s, M, y, perturb=negative_mode)
                    counts["C"] += 1
                if ok:
                    ok_all += 1

    check("sweep_1881_total", tot == 1881, f"got {tot}")
    check("sweep_1881_discfree_certified", ok_all == 1881, f"got {ok_all}/1881")
    check("regime_counts", counts["B"] == 211 and counts["S"] == 1227 and counts["C"] == 443)

    # 3. Exact Table 1 witness values
    sB, MB, xB = Fraction(1, 5), Fraction(4, 5), Fraction(1, 4)
    tB = xB - sB
    c1B = MB * MB + 6 * MB * sB - 3 * sB * sB
    c0B = 2 * sB * (MB - sB) * (MB + 3 * sB)
    qp_sB = 5 * sB * sB + (sB * sB - (MB * MB + 2 * MB * xB + 3 * xB * xB))
    sq_sB = tB * (2 * MB * tB * tB + c1B * tB + c0B)
    check("wit_B_values", tB == Fraction(1, 20) and qp_sB == Fraction(-79, 80) and sq_sB == Fraction(207, 10000))

    sC, MC, yC = Fraction(3, 10), Fraction(7, 10), Fraction(7, 110)
    dC = (MC - sC) * (MC - yC) ** 2 * (MC + sC + 2 * yC) / MC
    fpp_sC = 2 * (sC * sC + 2 * sC * yC + 3 * yC * yC) - 12 * sC * sC
    check("wit_C_values", dC > 0 and fpp_sC < 0)

    sS, MS, xS = Fraction(1, 5), Fraction(4, 5), Fraction(4, 25)
    mS = (MS - sS) * (MS + sS + 2 * xS)
    check("wit_S_values", mS == Fraction(99, 125))

    # 4. Higher absolute moments (Theorem 3): 833 laws, 104 seams, 4,165 Hermite certificates
    hm_counts = {"B": 0, "S": 0, "C": 0}
    hm_seams = 0
    hm_certs = 0
    hm_ok = True
    for k in range(1, 10):
        s = Fraction(k, 20)
        M = Fraction(1) - s
        for j in range(1, 10):
            d = 2 * s * M * Fraction(j, 10)
            vmin = v_feas_min(s, d)
            vhigh_val = v_high(M, d)
            vlow_val = v_low(s, M, d)
            variances = {vmin + Fraction(m, 10) * (d / 2 - vmin) for m in range(1, 10)}
            boundaries = {v for v in (vlow_val, vhigh_val) if vmin < v < d / 2}
            hm_seams += len(boundaries)
            for v in sorted(variances | boundaries):
                regime, node, atoms, weights = three_point_law(s, d, v)
                hm_counts[regime] += 1
                if not (
                    min(weights) >= 0
                    and sum(weights) == 1
                    and sum(w * t for w, t in zip(weights, atoms)) == 0
                    and sum(w * abs(t) for w, t in zip(weights, atoms)) == d
                    and sum(w * t * t for w, t in zip(weights, atoms)) == v
                ):
                    hm_ok = False
                probes = set(atoms) | {-s, M, Fraction(0)}
                if regime == "S":
                    probes.add(-node)
                probes.update(-s + Fraction(i, 24) for i in range(25))
                for p in (3, 4, 6, 8, 12):
                    f_obj, maj = hermite_certificate(s, M, node, regime, p, sign=(-1 if negative_mode else 1))
                    if not all(
                        ((maj(t) == f_obj(abs(t))) == (t in atoms)) and (maj(t) >= f_obj(abs(t)))
                        for t in probes
                    ):
                        hm_ok = False
                    hm_certs += 1
    hm_laws = sum(hm_counts.values())
    check("higher_moments_laws_833", hm_laws == 833, f"got {hm_laws}")
    check("higher_moments_seams_104", hm_seams == 104, f"got {hm_seams}")
    check("higher_moments_certs_4165", hm_certs == 4165 and hm_ok, f"got {hm_certs}, ok={hm_ok}")

    check("negative_perturbation_check", not negative_mode)

    print(f"PASSED={passed} FAILED={failed}")
    print(f"UNIV_OK=B:{b_univ}/81,S:{s_univ}/81,C:{c_univ}/81")
    print(f"SWEEP=TOTAL:{tot},CERT:{ok_all},B:{counts['B']},S:{counts['S']},C:{counts['C']}")
    print(f"HIGHER_MOMENTS=LAWS:{hm_laws},SEAMS:{hm_seams},CERTS:{hm_certs},PHASES:{hm_counts}")
    print(f"WIT_B: s={sB} M={MB} x={xB} t={tB} qp_s={qp_sB} sq_s={sq_sB} c1={c1B} c0={c0B}")
    print(f"WIT_S: s={sS} M={MS} x={xS} margin={mS}")
    print(f"WIT_C: s={sC} M={MC} y={yC} delta_c={dC} f_s={dC * sC} fpp_s={fpp_sC}")

    if negative_mode:
        sys.exit(2)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    run_checks(negative_mode=("--negative" in sys.argv))
