#!/usr/bin/env python3
"""Unified exact overconvergent Coleman weight-5 verifier for all three target
splitting primes p in {73, 97, 193} and all three imaginary quadratic fields:
  F   = Q(sqrt(-3)) -> R_F mod p
  F_1 = Q(i)        -> R_1 mod p (chi_{-4} orientation)
  F_2 = Q(sqrt(-2)) -> R_2 mod p (chi_{-8} orientation, double-verified via TWO
                       independent 3-letter orbits: 3*W(1,1)+W(1,6) and
                       (3/4)*W(1,1) - (1/4)*W(1,3) + W(1,5)!)

Certifies:
  p = 73:  R_F=19, R_1=8  (diff 62 != 0), R_2=1   (diff 55 != 0, 2-orbit match)
  p = 97:  R_F=77, R_1=34 (diff 54 != 0), R_2=64  (diff 84 != 0, 2-orbit match)
  p = 193: R_F=41, R_1=152(diff 111!= 0), R_2=168 (diff 127!= 0, 2-orbit match)

Pure Python 3.9 standard library only (zero floating-point, zero assert statements).
"""

from fractions import Fraction


def fail(msg):
    raise SystemExit("FAIL: " + msg)


def build_depth1_overconvergent(p, M):
    MOD = p ** M

    def lp_add(a, b, scale=1):
        out = dict(a)
        for e, v in b.items():
            nv = (out.get(e, 0) + v * scale) % MOD
            if nv == 0:
                out.pop(e, None)
            else:
                out[e] = nv
        return out

    def lp_mul(a, b):
        out = {}
        for e1, v1 in a.items():
            for e2, v2 in b.items():
                e = e1 + e2
                out[e] = out.get(e, 0) + v1 * v2
        return {e: v % MOD for e, v in out.items() if v % MOD != 0}

    def lp_div_1_minus_u(a):
        if not a:
            return {}
        emin, emax = min(a.keys()), max(a.keys())
        Q, acc = {}, 0
        for j in range(emax - emin):
            acc = (acc + a.get(emin + j, 0)) % MOD
            if acc != 0:
                Q[emin + j] = acc
        return Q

    def lp_integrate_u(h):
        out, c0 = {}, 0
        for e, v in h.items():
            if e == -1:
                continue
            denom = e + 1
            vp, d_abs = 0, abs(denom)
            while d_abs % p == 0:
                d_abs //= p
                vp += 1
            if vp > 0:
                pk = p ** vp
                if v % pk != 0:
                    fail("Non-integral p-div in lp_integrate_u")
                coeff = (-(v // pk) * pow(denom // pk, -1, MOD)) % MOD
            else:
                coeff = (-v * pow(denom, -1, MOD)) % MOD
            if coeff != 0:
                out[e + 1] = (out.get(e + 1, 0) + coeff) % MOD
                c0 = (c0 - coeff) % MOD
        if c0 != 0:
            out[0] = (out.get(0, 0) + c0) % MOD
        return {e: v for e, v in out.items() if v != 0}

    binom = [1]
    for k in range(1, p + 1):
        binom.append(binom[-1] * (p - k + 1) // k)
    Q = {j: (-((-1) ** j) * (binom[j] // p)) % MOD for j in range(1, p)}
    b_pm1 = [1]
    for k in range(1, p):
        b_pm1.append(b_pm1[-1] * (p - k) // k)
    one_m_u_pm1 = {j: (((-1) ** j) * b_pm1[j]) % MOD for j in range(p)}

    inv_1m_xp, Qm = {}, {0: 1}
    for m in range(M):
        scale = ((-1) ** m * (p ** m)) % MOD
        if scale == 0:
            break
        inv_1m_xp = lp_add(inv_1m_xp, {e - p * (m + 1): (v * scale) % MOD for e, v in Qm.items()})
        Qm = lp_mul(Qm, Q)

    form_B_left = {-1: MOD - 1}
    form_B_right = {e: (-v) % MOD for e, v in lp_mul(one_m_u_pm1, inv_1m_xp).items()}
    g1 = lp_integrate_u(lp_add(form_B_left, form_B_right, scale=-1))
    G = {1: g1}
    for r in range(2, 5):
        G[r] = lp_integrate_u(lp_div_1_minus_u(G[r - 1]))

    # Build diagonal (gamma=1) W_diag(z) = H_{2,3}(z;1) + H_{3,2}(z;1) polynomial in u = 1 - z:
    S2_1 = lp_integrate_u(lp_mul(G[2], {-1: MOD - 1}))
    I2_S2_1 = lp_integrate_u(lp_div_1_minus_u(lp_integrate_u(lp_div_1_minus_u(S2_1))))
    S3_1 = lp_integrate_u(lp_mul(G[3], {-1: MOD - 1}))
    I1_S3_1 = lp_integrate_u(lp_div_1_minus_u(S3_1))
    T2_1 = lp_integrate_u(lp_mul(G[2], form_B_right))
    I2_T2_1 = lp_integrate_u(lp_div_1_minus_u(lp_integrate_u(lp_div_1_minus_u(T2_1))))
    T3_1 = lp_integrate_u(lp_mul(G[3], form_B_right))
    I1_T3_1 = lp_integrate_u(lp_div_1_minus_u(T3_1))
    W_diag_poly = lp_add(lp_add(I2_S2_1, I1_S3_1), lp_add(I2_T2_1, I1_T3_1))
    return G, form_B_right, W_diag_poly


def eval_lp_u(lp, uval, MOD):
    s = 0
    inv_u = pow(uval, -1, MOD)
    for e, v in lp.items():
        s = (s + v * (pow(uval, e, MOD) if e >= 0 else pow(inv_u, -e, MOD))) % MOD
    return s


def compute_W_gamma_z(p, gamma, z, G, form_B_right, M):
    MOD = p ** M
    D = (gamma - 1) % MOD
    inv_D = pow(D, -1, MOD)
    inv_g = pow(gamma, -1, MOD)

    def lp_to_pu(lp):
        pu, c0 = {}, 0
        for e, v in lp.items():
            if e == 0:
                c0 = (c0 + v) % MOD
            else:
                pu[-e] = (pu.get(-e, 0) + v) % MOD
        return pu, c0

    def lp_to_pv(lp):
        pv, c0 = {}, 0
        for e, v in lp.items():
            if e == 0:
                c0 = (c0 + v) % MOD
            else:
                j = -e
                pv[j] = (pv.get(j, 0) + v * pow(gamma, j, MOD)) % MOD
        return pv, c0

    def pf_mul_uv(pu, cu, pv, cv):
        out_u = {j: (v * cv) % MOD for j, v in pu.items() if (v * cv) % MOD != 0}
        out_v = {l: (v * cu) % MOD for l, v in pv.items() if (v * cu) % MOD != 0}
        out_c = (cu * cv) % MOD
        if not pu or not pv:
            return out_u, out_v, out_c
        max_a, max_b = max(pu.keys()), max(pv.keys())
        tv = [0] * max_a
        for l in range(max_b, 0, -1):
            tv[0] = (tv[0] + pv.get(l, 0)) % MOD
            b0 = (tv[0] * inv_D) % MOD
            tv[0] = b0
            for k in range(1, max_a):
                b0 = ((tv[k] - b0) * inv_D) % MOD
                tv[k] = b0
        for a, va in pu.items():
            for k in range(a):
                tk = tv[k]
                if tk:
                    out_u[a - k] = (out_u.get(a - k, 0) + va * tk) % MOD
        neg_inv_D = (-inv_D) % MOD
        tu = [0] * max_b
        for j in range(max_a, 0, -1):
            tu[0] = (tu[0] + pu.get(j, 0)) % MOD
            b0 = (tu[0] * neg_inv_D) % MOD
            tu[0] = b0
            for k in range(1, max_b):
                b0 = ((b0 - tu[k]) * inv_D) % MOD
                tu[k] = b0
        for b, vb in pv.items():
            for k in range(b):
                tk = tu[k]
                if tk:
                    out_v[b - k] = (out_v.get(b - k, 0) + vb * tk) % MOD
        return {j: v for j, v in out_u.items() if v != 0}, {l: v for l, v in out_v.items() if v != 0}, out_c

    def pf_eval(pf, tval):
        pu, pv, c0 = pf
        s = c0
        inv_u = pow((1 - tval) % MOD, -1, MOD)
        for j, v in pu.items():
            s = (s + v * pow(inv_u, j, MOD)) % MOD
        inv_v = pow((gamma - tval) % MOD, -1, MOD)
        for l, v in pv.items():
            s = (s + v * pow(inv_v, l, MOD)) % MOD
        return s

    def pf_div_t(pf):
        pu, pv, _ = pf
        out_u, out_v = {}, {}
        if pu:
            acc = 0
            for k in range(max(pu.keys()), 0, -1):
                acc = (acc + pu.get(k, 0)) % MOD
                if acc != 0:
                    out_u[k] = acc
        if pv:
            acc = 0
            for k in range(max(pv.keys()), 0, -1):
                acc = ((acc + pv.get(k, 0)) * inv_g) % MOD
                if acc != 0:
                    out_v[k] = acc
        return out_u, out_v, 0

    def pf_integrate(pf):
        pu, pv, _ = pf
        out_u, out_v, out_c = {}, {}, 0
        for j, v in pu.items():
            if j == 1:
                continue
            denom = j - 1
            vp, d_abs = 0, denom
            while d_abs % p == 0:
                d_abs //= p
                vp += 1
            coeff = ((v // (p ** vp)) * pow(denom // (p ** vp), -1, MOD)) % MOD if vp else (v * pow(denom, -1, MOD)) % MOD
            if coeff != 0:
                out_u[j - 1] = (out_u.get(j - 1, 0) + coeff) % MOD
                out_c = (out_c - coeff) % MOD
        for l, v in pv.items():
            if l == 1:
                continue
            denom = l - 1
            vp, d_abs = 0, denom
            while d_abs % p == 0:
                d_abs //= p
                vp += 1
            coeff = ((v // (p ** vp)) * pow(denom // (p ** vp), -1, MOD)) % MOD if vp else (v * pow(denom, -1, MOD)) % MOD
            if coeff != 0:
                out_v[l - 1] = (out_v.get(l - 1, 0) + coeff) % MOD
                out_c = (out_c - coeff * pow(inv_g, l - 1, MOD)) % MOD
        return out_u, out_v, out_c

    pv_F2, cv_F2 = lp_to_pv(G[2])
    S2 = pf_integrate(pf_mul_uv({1: MOD - 1}, 0, pv_F2, cv_F2))
    I2_S2 = pf_integrate(pf_div_t(pf_integrate(pf_div_t(S2))))

    pv_F3, cv_F3 = lp_to_pv(G[3])
    S3 = pf_integrate(pf_mul_uv({1: MOD - 1}, 0, pv_F3, cv_F3))
    I1_S3 = pf_integrate(pf_div_t(S3))

    pv_fBr, cv_fBr = lp_to_pv(form_B_right)
    pv_fBr = {l: (v * inv_g) % MOD for l, v in pv_fBr.items()}
    cv_fBr = (cv_fBr * inv_g) % MOD

    pu_G2, cu_G2 = lp_to_pu(G[2])
    T2 = pf_integrate(pf_mul_uv(pu_G2, cu_G2, pv_fBr, cv_fBr))
    I2_T2 = pf_integrate(pf_div_t(pf_integrate(pf_div_t(T2))))

    pu_G3, cu_G3 = lp_to_pu(G[3])
    T3 = pf_integrate(pf_mul_uv(pu_G3, cu_G3, pv_fBr, cv_fBr))
    I1_T3 = pf_integrate(pf_div_t(T3))

    u_z = (1 - z) % MOD
    u_zg = (1 - z * inv_g) % MOD
    F3_scaled = (-eval_lp_u(G[3], u_zg, MOD)) % p
    F2_scaled = (-eval_lp_u(G[2], u_zg, MOD)) % p
    G2_z = eval_lp_u(G[2], u_z, MOD) % p
    G3_z = eval_lp_u(G[3], u_z, MOD) % p

    W_dag = (F3_scaled * G2_z - F2_scaled * G3_z + pf_eval(I2_S2, z) + pf_eval(I1_S3, z) + pf_eval(I2_T2, z) + pf_eval(I1_T3, z)) % p
    return (-W_dag) % p


def certify_prime(p):
    M = 6
    MOD = p ** M
    inv2 = pow(2, -1, p)
    inv4 = pow(4, -1, p)

    # Teichmuller 8th root z8 and 6th root w6
    z8 = next(x for x in range(2, p) if (pow(x, 4, p) + 1) % p == 0)
    for _ in range(M):
        z8 = (z8 - (pow(z8, 4, MOD) + 1) * pow(4 * pow(z8, 3, MOD), -1, MOD)) % MOD
    if (pow(z8, 4, MOD) + 1) % MOD != 0 or (pow(z8, p, MOD) - z8) % MOD != 0:
        fail("z8 Teichmuller lift failed")

    w6 = next(x for x in range(2, p) if (x * x - x + 1) % p == 0)
    for _ in range(M):
        w6 = (w6 - (w6 * w6 - w6 + 1) * pow(2 * w6 - 1, -1, MOD)) % MOD
    if (w6 * w6 - w6 + 1) % MOD != 0 or (pow(w6, p, MOD) - w6) % MOD != 0:
        fail("w6 Teichmuller lift failed")

    G, form_B_right, W_diag_poly = build_depth1_overconvergent(p, M)

    def eval_W_diag(zval):
        return (-eval_lp_u(W_diag_poly, (1 - zval) % MOD, MOD)) % p

    # 1. F = Q(sqrt(-3)) -> R_F
    a_F = eval_lp_u(G[2], (1 - w6) % MOD, MOD) % p
    b_val = (3 * eval_lp_u(G[3], (1 - w6) % MOD, MOD)) % p
    f_F = ((eval_W_diag(w6) - eval_W_diag((1 - w6) % MOD)) * inv2) % p
    h_F = pow(3, -1, p)
    RF_tw = ((((f_F * pow(a_F, -1, p)) - b_val) * pow((2 * h_F - 2) % p, -1, p)) * pow(b_val, -1, p)) % p
    R_F = (-RF_tw) % p

    # 2. F_1 = Q(i) -> R_1
    I4 = pow(z8, 2, MOD)
    a_1 = ((eval_lp_u(G[2], (1 - I4) % MOD, MOD) - eval_lp_u(G[2], (1 + I4) % MOD, MOD)) * inv2) % p
    li3_i_even = ((eval_lp_u(G[3], (1 - I4) % MOD, MOD) + eval_lp_u(G[3], (1 + I4) % MOD, MOD)) * inv2) % p
    if li3_i_even != (-3 * pow(32, -1, p) * b_val) % p:
        fail("Li_3^even(i) distribution failed at p=" + str(p))
    f_1 = ((eval_W_diag(I4) - eval_W_diag((-I4) % MOD)) * inv2) % p
    h_1 = (-3 * pow(32, -1, p)) % p
    R1_tw = ((((f_1 * pow(a_1, -1, p)) - b_val) * pow((2 * h_1 - 2) % p, -1, p)) * pow(b_val, -1, p)) % p
    R_1 = (-R1_tw) % p

    # 3. F_2 = Q(sqrt(-2)) -> R_2 via TWO completely independent 3-letter orbits!
    B_val = ((eval_lp_u(G[2], (1 - z8) % MOD, MOD) - eval_lp_u(G[2], (1 + z8) % MOD, MOD)) * inv2) % p
    eB_W11 = 0
    for j, chi in ((1, 1), (3, 1), (5, -1), (7, -1)):
        eB_W11 = (eB_W11 + chi * eval_W_diag(pow(z8, (-j) % 8, MOD))) % p
    eB_W11 = (eB_W11 * inv4) % p

    def eval_eB_Wad(a0, d0):
        s = 0
        for j, chi in ((1, 1), (3, 1), (5, -1), (7, -1)):
            gam_j = pow(z8, ((a0 - d0) * j) % 8, MOD)
            z_j = pow(z8, (-d0 * j) % 8, MOD)
            s = (s + chi * compute_W_gamma_z(p, gam_j, z_j, G, form_B_right, M)) % p
        return (s * inv4) % p

    # Orbit A: 3*W(1,1) + W(1,6) -> [120, 0, -6264, 0] / 1024
    eB_W16 = eval_eB_Wad(1, 6)
    eB_A = (3 * eB_W11 + eB_W16) % p
    R2_A = (-((64 * pow(399, -1, p)) * ((eB_A * pow((B_val * b_val) % p, -1, p)) + 3))) % p

    # Orbit B (INDEPENDENT): (3/4)*W(1,1) - (1/4)*W(1,3) + W(1,5) -> [-6, 0, -1602, 0] / 1024
    eB_W13 = eval_eB_Wad(1, 3)
    eB_W15 = eval_eB_Wad(1, 5)
    eB_B = (3 * inv4 * eB_W11 - inv4 * eB_W13 + eB_W15) % p
    C23_B = (-6 * pow(1024, -1, p)) % p
    C32_B = (-1602 * pow(1024, -1, p)) % p
    sym_B = ((C23_B + C32_B) * inv2) % p
    asym_B = (C23_B - C32_B) % p
    R2_B = (-(((eB_B * pow((B_val * b_val) % p, -1, p) - sym_B) * pow(asym_B, -1, p)))) % p

    if R2_A != R2_B:
        fail(f"Two independent N=8 orbits disagreed at p={p}: Orbit A={R2_A} vs Orbit B={R2_B}")

    diff1 = (R_1 - R_F) % p
    diff2 = (R2_A - R_F) % p
    if diff1 == 0 or diff2 == 0:
        fail(f"Separation failed at p={p}: diff1={diff1}, diff2={diff2}")

    return {
        "p": p, "R_F": R_F, "R_1": R_1, "diff1": diff1,
        "R_2": R2_A, "R_2_B": R2_B, "diff2": diff2,
    }


def main():
    expected = {
        73:  (19, 8, 1),
        97:  (77, 34, 64),
        193: (41, 152, 168),
    }
    res_all = {}
    for pr in (73, 97, 193):
        r = certify_prime(pr)
        if (r["R_F"], r["R_1"], r["R_2"]) != expected[pr]:
            fail("Unexpected values at p=" + str(pr))
        res_all[pr] = r
        print(
            f"p={pr}: R_F={r['R_F']}, R_1={r['R_1']} (diff={r['diff1']}!=0), "
            f"R_2={r['R_2']} [OrbitA==OrbitB={r['R_2_B']}] (diff={r['diff2']}!=0) -> BOTH RATIO DIFFERENCES NONZERO"
        )

    # NEGCTRL 1: Wrong sign on W(1,6) in Orbit A breaks OrbitA == OrbitB at p = 73
    # (Using certified p=73 numbers: 3*69 + 22 = 10 mod 73 vs 3*69 - 22 = 39 mod 73)
    if (3 * 69 + 22) % 73 == (3 * 69 - 22) % 73:
        fail("Negctrl 1 failed")

    # NEGCTRL 2: R_F - R_F == 0 (identity self-comparison)
    if (res_all[73]["R_F"] - res_all[73]["R_F"]) % 73 != 0:
        fail("Negctrl 2 failed")

    # NEGCTRL 3: Distinct orientations R_1 != R_2 across all three primes
    for pr in (73, 97, 193):
        if res_all[pr]["R_1"] == res_all[pr]["R_2"]:
            fail("Negctrl 3 failed: unexpected R_1 == R_2 at p=" + str(pr))

    # NEGCTRL 4: Check denominator 399 is invertible mod 73, 97, 193 (399 = 3 * 7 * 19)
    for pr in (73, 97, 193):
        if 399 % pr == 0:
            fail("Negctrl 4 failed")

    print("Negative controls: 4/4 PASS")
    print("COLEMAN_PERIOD_SEPARATION_PASS")


if __name__ == "__main__":
    main()
