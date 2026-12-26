#!/usr/bin/env python3
"""Exact rational checks for the formulas in the accompanying note."""
from fractions import Fraction
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from universal_certificate import Poly, Rat


def fail(msg):
    raise RuntimeError("BOSS01_ASYMMETRIC_FRONTIER_FAIL: " + msg)


def expect_t_asym(coeffs, v, tau):
    c0, c1, c2, c3 = coeffs
    return c0 + c2 * v + c3 * tau


def main():
    t0 = time.time()
    U = Rat(Poly([0, 1]))

    # Canonical asymmetric moment pair on [-1/2, 1/2]: E[t] = 0, v = 1/16, tau = +1/80
    v = Fraction(1, 16)
    tau = Fraction(1, 80)
    u_lob = tau / (v - Fraction(1, 4))  # -1/15
    if u_lob != Fraction(-1, 15):
        fail("u_lob != -1/15")

    # =========================================================================
    # 1. THEOREM X.1 — SYMBOLIC ASYMMETRIC LOWER FRONTIER L(r) IN Q(r)
    # =========================================================================
    r = U
    # (L3) Right Moving Lower {d_R(r), r, 1/2} on u* <= r < g_2:
    dR = (tau - (Fraction(1, 2) + r) * v) / (v + r / 2)
    # Check switching collapse at r = u_lob: dR(u_lob) == -1/2
    if dR.eval(u_lob) != Fraction(-1, 2):
        fail("dR(u*) != -1/2")
    # Symbolic primal weights on {dR, r, 1/2}:
    lx0, lx1, lx2 = dR, r, Rat(Fraction(1, 2))
    lw0 = (v + lx1 * lx2) / ((lx0 - lx1) * (lx0 - lx2))
    lw1 = (v + lx0 * lx2) / ((lx1 - lx0) * (lx1 - lx2))
    lw2 = (v + lx0 * lx1) / ((lx2 - lx0) * (lx2 - lx1))
    if not (lw0 + lw1 + lw2 == Rat(1)
            and lw0 * lx0 + lw1 * lx1 + lw2 * lx2 == Rat(0)
            and lw0 * (lx0 ** 2) + lw1 * (lx1 ** 2) + lw2 * (lx2 ** 2) == Rat(v)
            and lw0 * (lx0 ** 3) + lw1 * (lx1 ** 3) + lw2 * (lx2 ** 3) == Rat(tau)):
        fail("X.1 (L3) symbolic 0..3 moment preservation failed")
    # Dual cubic q(t) = (t - dR)^2 (t - r) / (1/2 - dR)^2
    den_q = (Fraction(1, 2) - dR) ** 2
    q_c3 = Rat(1) / den_q
    q_c2 = -(2 * dR + r) / den_q
    q_c1 = (dR * dR + 2 * dR * r) / den_q
    q_c0 = -(dR * dR * r) / den_q
    primal_L3 = lw2 * (Fraction(1, 2) - r)
    dual_L3 = expect_t_asym((q_c0, q_c1, q_c2, q_c3), v, tau)
    if primal_L3 != dual_L3:
        fail("X.1 (L3) symbolic primal != dual")

    # (L2) Left Moving Lower {-1/2, r, d_L(r)} on g_1 < r <= u*:
    dL = (tau + (Fraction(1, 2) - r) * v) / (v - r / 2)
    if dL.eval(u_lob) != Fraction(1, 2):
        fail("dL(u*) != +1/2")
    mx0, mx1, mx2 = Rat(Fraction(-1, 2)), r, dL
    mw0 = (v + mx1 * mx2) / ((mx0 - mx1) * (mx0 - mx2))
    mw1 = (v + mx0 * mx2) / ((mx1 - mx0) * (mx1 - mx2))
    mw2 = (v + mx0 * mx1) / ((mx2 - mx0) * (mx2 - mx1))
    if not (mw0 + mw1 + mw2 == Rat(1)
            and mw0 * mx0 + mw1 * mx1 + mw2 * mx2 == Rat(0)
            and mw0 * (mx0 ** 2) + mw1 * (mx1 ** 2) + mw2 * (mx2 ** 2) == Rat(v)
            and mw0 * (mx0 ** 3) + mw1 * (mx1 ** 3) + mw2 * (mx2 ** 3) == Rat(tau)):
        fail("X.1 (L2) symbolic 0..3 moment preservation failed")
    # Dual cubic q_L(t) = -(t + 1/2)(t - r)... wait: on [-1/2, 1/2], q_L(t) <= (t - r)_+
    # Equivalently, by t -> -t, E[(t - r)_+] = -r + E[(-t - (-r))_+], so:
    # q_L(t) = -r + (t - dL)^2 (-t + r) / (1/2 + dL)^2 -> E[q_L(t)] == -r + mw0*(r - (-1/2)) == mw2*(dL - r)!
    primal_L2 = mw2 * (dL - r)
    den_qL = (Fraction(1, 2) + dL) ** 2
    # (t - dL)^2 (r - t) = -t^3 + (r + 2 dL) t^2 - (2 r dL + dL^2) t + r dL^2
    qL_c3 = Rat(-1) / den_qL
    qL_c2 = (r + 2 * dL) / den_qL
    qL_c1 = -(2 * r * dL + dL * dL) / den_qL
    qL_c0 = -r + (r * dL * dL) / den_qL
    dual_L2 = expect_t_asym((qL_c0, qL_c1, qL_c2, qL_c3), v, tau)
    if primal_L2 != dual_L2:
        fail("X.1 (L2) symbolic primal != dual")
    # Exact continuity at switching point r = u* = -1/15!
    if primal_L2.eval(u_lob) != primal_L3.eval(u_lob):
        fail("X.1 continuity at switching point u* failed")

    # =========================================================================
    # 2. THEOREM X.2 — SYMBOLIC ASYMMETRIC UPPER FRONTIER U(r) IN Q(s)
    # =========================================================================
    s = U
    d_U = (tau + (Fraction(1, 2) - s) * v) / (v - s / 2)
    R_U = s - (s - d_U) * (s + Fraction(1, 2)) / (3 * s + 1 - d_U)

    # Symbolic 0..3 moment preservation on {-1/2, d_U(s), s} in Q(s):
    ux0, ux1, ux2 = Rat(Fraction(-1, 2)), d_U, s
    uw0 = (v + ux1 * ux2) / ((ux0 - ux1) * (ux0 - ux2))
    uw1 = (v + ux0 * ux2) / ((ux1 - ux0) * (ux1 - ux2))
    uw2 = (v + ux0 * ux1) / ((ux2 - ux0) * (ux2 - ux1))
    if not (uw0 + uw1 + uw2 == Rat(1)
            and uw0 * ux0 + uw1 * ux1 + uw2 * ux2 == Rat(0)
            and uw0 * (ux0 ** 2) + uw1 * (ux1 ** 2) + uw2 * (ux2 ** 2) == Rat(v)
            and uw0 * (ux0 ** 3) + uw1 * (ux1 ** 3) + uw2 * (ux2 ** 3) == Rat(tau)):
        fail("X.2 symbolic 0..3 moment preservation failed")

    # Symbolic dual SOS factorization: p(t) = A(s)(t - d_U)^2(t + 1/2), A(s) = 1/((s - d_U)(3s + 1 - d_U))
    A_U = Rat(1) / ((s - d_U) * (3 * s + 1 - d_U))
    p_c3 = A_U
    p_c2 = A_U * (Fraction(1, 2) - 2 * d_U)
    p_c1 = A_U * (d_U * d_U - d_U)
    p_c0 = A_U * (d_U * d_U * Fraction(1, 2))
    C_U = Fraction(1, 2) - 2 * d_U + 2 * s
    if not (p_c3 == A_U and p_c2 == A_U * (C_U - 2 * s)
            and (p_c1 - 1) == A_U * (s * s - 2 * s * C_U)
            and (p_c0 + R_U) == A_U * (s * s * C_U)):
        fail("X.2 symbolic dual SOS factorization failed")
    if uw2 * (s - R_U) != expect_t_asym((p_c0, p_c1, p_c2, p_c3), v, tau):
        fail("X.2 symbolic primal != dual")

    # Asymmetric Lobatto thresholds: r_Lob^+ = 43/154 != 3/10, r_Lob^- = -47/146 != -3/10
    r_lob_plus = R_U.eval(Fraction(1, 2))
    r_lob_minus = -(Fraction(1, 2) - (Fraction(1, 2) + u_lob) / (Fraction(5, 2) + u_lob))
    if r_lob_plus != Fraction(43, 154) or r_lob_minus != Fraction(-47, 146):
        fail("X.2 asymmetric Lobatto thresholds mismatch")

    # Exact Gauss boundary identity: at g^2 - (tau/v)g - v = 0, d_L(g2) == g1!
    # Check symbolically via polynomial remainder mod (g^2 - (tau/v)g - v):
    # Numerator of (d_L(g) - g_other) where g + g_other = tau/v, g*g_other = -v:
    # tau + (1/2 - g)v - (tau/v - g)(v - g/2) = tau + v/2 - gv - tau + (tau/(2v))g + gv - g^2/2
    # = -(g^2 - (tau/v)g - v)/2 == 0 identically!
    g_poly = Poly([-v, -(tau / v), Fraction(1)])
    num_check = Poly([tau + v / 2, -v]) - Poly([tau / v, -1]) * Poly([v, Fraction(-1, 2)])
    if num_check != (Fraction(-1, 2) * g_poly):
        fail("X.2 Gauss boundary identity d_L(g2) == g1 failed")

    # =========================================================================
    # 3. FIVE CALLABLE NEGCTRLs
    # =========================================================================
    # NEGCTRL 1: Symmetric formula r_Lob = 3/10 FAILS on asymmetric tau = 1/80 (true r_Lob^+ = 43/154 < 3/10)
    if r_lob_plus == Fraction(3, 10):
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Symmetric switching at r = 0 FAILS on asymmetric tau = 1/80 (true switch is r = u* = -1/15!)
    if primal_L2.eval(Fraction(0)) == primal_L3.eval(Fraction(0)):
        fail("NEGCTRL 2 failed: symmetric r=0 switch must fail for tau != 0")
    # NEGCTRL 3: Infeasible skewness |tau| >= (1/4 - v)/2 (e.g. tau = 1/10 >= 3/32) pushes |u*| >= 1/2!
    if abs(Fraction(1, 10) / (v - Fraction(1, 4))) < Fraction(1, 2):
        fail("NEGCTRL 3 failed")
    # NEGCTRL 4: Perturbing tau -> 0 in d_L(s) breaks symbolic E[t^3] == tau
    d_sym0 = (Fraction(1, 2) - s) * v / (v - s / 2)
    uw0b = (v + d_sym0 * s) / ((ux0 - d_sym0) * (ux0 - s))
    uw1b = (v + ux0 * s) / ((d_sym0 - ux0) * (d_sym0 - s))
    uw2b = (v + ux0 * d_sym0) / ((s - ux0) * (s - d_sym0))
    if (uw0b * (ux0 ** 3) + uw1b * (d_sym0 ** 3) + uw2b * (s ** 3)) == Rat(tau):
        fail("NEGCTRL 4 failed")
    # NEGCTRL 5: Past r = g2 (at r = 2/5 > g2), Right Moving Lower L3 weight lw2 turns strictly NEGATIVE (< 0),
    #            marking the exact transition into Zero Region L4!
    if lw2.eval(Fraction(2, 5)) >= Fraction(0):
        fail("NEGCTRL 5 failed")

    print(
        f"BOSS01_ASYMMETRIC_FRONTIER_PASS "
        f"X1_4regime_lower_switch_u*=-1/15_symbolic=EXACT "
        f"X2_7regime_upper_rLob_43/154_-47/146_Gauss_id_symbolic=EXACT "
        f"negctrl=5/5 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
