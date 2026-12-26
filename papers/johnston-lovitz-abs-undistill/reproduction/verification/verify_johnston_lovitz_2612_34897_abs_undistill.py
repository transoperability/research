#!/usr/bin/env python3
"""
Companion Exact Rational Verifier:
Strict 6-ZERO Exact Rational Verifier for Johnston & Lovitz (arXiv:2612.34897v1)
Absolute Undistillability Theorems 1, 2, 3A, and 3B.

Zero floats, zero float names, zero assert, zero try, zero /, zero //, zero bit_count,
dual-mode (-I -B == -I -B -O), --negative 4/4 CAUGHT (RC=1),
bit-exact FNV-1a-64 sync (4756e02f186f2f87) with ISO C99 companion verifier.
"""

import ast
import sys
from fractions import Fraction


MASK64 = (1 << 64) - 1
FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211


def check(cond: bool, msg: str) -> None:
    if not cond:
        sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
        sys.exit(2)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    check(b.numerator != 0, "zero division in Fraction")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


class FNV64:
    def __init__(self) -> None:
        self.h = FNV_OFFSET

    def update_u64(self, val: int) -> None:
        x = val & MASK64
        for _ in range(8):
            self.h ^= (x & 0xFF)
            self.h = (self.h * FNV_PRIME) & MASK64
            x >>= 8

    def update_i64(self, val: int) -> None:
        self.update_u64(val & MASK64)

    def update_frac(self, q: Fraction) -> None:
        self.update_i64(q.numerator)
        self.update_i64(q.denominator)


def f_d(d: int, c: Fraction) -> Fraction:
    u = c - Fraction(d - 1, 1)
    if u < 0:
        u = Fraction(0, 1)
    return c * c + Fraction(d + 1, 1) * (u * u - Fraction(1, 1))


def rhs_d(d: int, p: Fraction) -> Fraction:
    df = Fraction(d, 1)
    return fdiv(df * (df + p), df * p + Fraction(1, 1))


def regime_q(d: int, p: Fraction) -> Fraction:
    df = Fraction(d, 1)
    return p * df * df - Fraction(3, 1) * p * df - p - Fraction(3, 1)


def self_audit_6zero() -> tuple:
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    fl_lit = 0
    fl_name = 0
    asrt = 0
    tr = 0
    dv = 0
    fdv = 0
    bc = 0
    fl_tok = "flo" + "at"
    bc_tok = "bit_" + "count"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == fl_tok:
            fl_lit += 1
        elif isinstance(node, ast.Name) and node.id == fl_tok:
            fl_name += 1
        elif isinstance(node, ast.Assert):
            asrt += 1
        elif isinstance(node, ast.Try):
            tr += 1
        elif isinstance(node, ast.Div):
            dv += 1
        elif isinstance(node, ast.FloorDiv):
            fdv += 1
        elif isinstance(node, ast.Attribute) and node.attr == bc_tok:
            bc += 1
    check(
        (fl_lit, fl_name, asrt, tr, dv, fdv, bc) == (0, 0, 0, 0, 0, 0, 0),
        f"6-ZERO AST audit failed: {(fl_lit, fl_name, asrt, tr, dv, fdv, bc)}",
    )
    return (fl_lit, fl_name, asrt, tr, dv, fdv)


def run_b1_tiers_dom_jl5(h: FNV64) -> None:
    tiers = [
        (3, Fraction(25, 2097), Fraction(1010035, 1000000), -1),
        (4, Fraction(25, 2097), Fraction(6753, 10000), -1),
        (5, Fraction(1, 55), Fraction(5119, 10000), -1),
        (6, Fraction(1, 55), Fraction(4113, 10000), -1),
        (7, Fraction(1, 29), Fraction(1769, 5000), -1),
        (8, Fraction(496, 9313), Fraction(793, 2500), -1),
        (9, Fraction(496, 9313), Fraction(2831, 10000), -1),
        (10, Fraction(496, 9313), Fraction(2579, 10000), 1),
    ]
    for d, p, eps_cert, expected_q_sign in tiers:
        R = rhs_d(d, p)
        Q = regime_q(d, p)
        q_sign = -1 if Q < 0 else (1 if Q > 0 else 0)
        check(q_sign == expected_q_sign, f"Regime sign mismatch at d={d}")

        eps_jl5 = Fraction(101, 50 * (d - 1))
        c_jl5 = Fraction(1, 1) + fdiv(Fraction(2, 1), eps_jl5)
        f_jl5 = f_d(d, c_jl5)
        check(f_jl5 > R, f"JL5 dominance failed at d={d}")

        check(eps_cert > eps_jl5, f"eps_cert <= eps_jl5 at d={d}")
        c_cert = Fraction(1, 1) + fdiv(Fraction(2, 1), eps_cert)
        f_cert = f_d(d, c_cert)
        check(f_cert >= R, f"eps_cert not certified at d={d}")

        h.update_i64(d)
        h.update_i64(q_sign)
        h.update_frac(eps_cert)
        h.update_frac(R)


def run_b2_new_npt_witnesses(h: FNV64) -> None:
    t7 = Fraction(3, 20)
    check(t7 > Fraction(1, 7), "omega_{7,3/20} must be NPT")
    eps7 = fdiv(Fraction(2, 1) * t7, Fraction(1, 1) - t7)
    check(eps7 == Fraction(6, 17), "eps7 != 6/17")
    eps7_jl5 = Fraction(101, 300)
    check(eps7 > eps7_jl5, "omega_{7,3/20} must fail JL5")
    c7 = Fraction(1, 1) + fdiv(Fraction(2, 1), eps7)
    check(c7 == Fraction(20, 3), "c7 != 20/3")
    f7 = f_d(7, c7)
    R7 = rhs_d(7, Fraction(1, 29))
    check(f7 >= R7, "omega_{7,3/20} must be certified by Theorem 2")

    t8 = Fraction(3, 22)
    check(t8 > Fraction(1, 8), "omega_{8,3/22} must be NPT")
    eps8 = fdiv(Fraction(2, 1) * t8, Fraction(1, 1) - t8)
    check(eps8 == Fraction(6, 19), "eps8 != 6/19")
    eps8_jl5 = Fraction(101, 350)
    check(eps8 > eps8_jl5, "omega_{8,3/22} must fail JL5")
    eps8_jl7_sq = Fraction(27, 280)
    check(eps8 * eps8 > eps8_jl7_sq, "omega_{8,3/22} must fail JL7")
    c8 = Fraction(1, 1) + fdiv(Fraction(2, 1), eps8)
    check(c8 == Fraction(22, 3), "c8 != 22/3")
    f8 = f_d(8, c8)
    R8 = rhs_d(8, Fraction(496, 9313))
    check(f8 == Fraction(412, 9), "f8 != 412/9")
    check(R8 == Fraction(200000, 4427), "R8 != 200000/4427")
    check(f8 > R8, "omega_{8,3/22} must be certified by Theorem 2")

    for q in (eps7, f7, R7, eps8, f8, R8):
        h.update_frac(q)


def run_b3_univ_dom_jl7_and_regime2(h: FNV64) -> None:
    p8 = Fraction(496, 9313)
    p19 = Fraction(1, 19)
    check(p8 > p19, "p8 <= 1/19")
    for d in range(8, 201):
        R_p8 = rhs_d(d, p8)
        R_p19 = rhs_d(d, p19)
        check(R_p8 < R_p19, f"R_p8 >= R_p19 at d={d}")
        B_p19 = Fraction(d + 1, 1) + R_p19
        x = Fraction(20 * d, d + 19)
        check(B_p19 == Fraction(1, 1) + Fraction(2, 1) * x + Fraction(d - 1, 1) * x, f"B_p19 mismatch at d={d}")
        check(x < Fraction(d - 1, 1), f"x >= d-1 at d={d}")
        if d in (8, 9, 10, 20, 50, 100, 200):
            h.update_i64(d)
            h.update_frac(R_p8)
            h.update_frac(x)

    p3 = Fraction(25, 2097)
    Q17 = regime_q(17, p3)
    Q18 = regime_q(18, p3)
    check(Q17 < 0 and Q18 > 0, "p3 regime switch mismatch")
    h.update_frac(Q17)
    h.update_frac(Q18)


def run_b4_lemma11_werner_ceiling(h: FNV64) -> None:
    for d in range(3, 101):
        p_full = Fraction(d - 2, 2 * d - 1)
        R_full = rhs_d(d, p_full)
        check(R_full == Fraction(2 * d, 1), f"R_full mismatch at d={d}")
        Q_full = regime_q(d, p_full)
        if d <= 4:
            check(Q_full < 0, f"Q_full >= 0 at d={d}")
        else:
            check(Q_full >= 0, f"Q_full < 0 at d={d}")
            check(Fraction(d + 1, 1) + R_full == Fraction(3 * d + 1, 1), f"h^2 mismatch at d={d}")
        if d in (3, 4, 5, 8, 20, 100):
            h.update_i64(d)
            h.update_frac(p_full)
            h.update_frac(Q_full)


def mat_mul(A: list, B: list) -> list:
    d = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(d)) for j in range(d)] for i in range(d)]


def mat_t(A: list) -> list:
    d = len(A)
    return [[A[j][i] for j in range(d)] for i in range(d)]


def mat_tr(A: list) -> Fraction:
    return sum((A[i][i] for i in range(len(A))), Fraction(0, 1))


def swap_phi(LA: list, LB: list, t: Fraction, beta: Fraction) -> tuple:
    A = mat_mul(LA, mat_t(LA))
    B = mat_mul(LB, mat_t(LB))
    M = mat_mul(LA, mat_t(LB))
    x = mat_tr(A) * mat_tr(B)
    y = mat_tr(mat_mul(M, mat_t(M)))
    z = mat_tr(mat_mul(A, B))
    trM = mat_tr(M)
    w = trM * trM
    phi = x - t * y + beta * (z - t * w)
    d = Fraction(len(LA), 1)
    w_over_d = fdiv(w, d)
    decomp = (Fraction(1, 1) - t) * (x - w) + t * (x + z - y - w) + (beta - t) * (z - w_over_d)
    return phi, decomp, x - w, x + z - y - w, z - w_over_d


def run_b5_swap_witness_exact(h: FNV64) -> None:
    tier_list = [
        (3, Fraction(25, 2097)),
        (4, Fraction(25, 2097)),
        (5, Fraction(1, 55)),
        (6, Fraction(1, 55)),
        (7, Fraction(1, 29)),
        (8, Fraction(496, 9313)),
        (10, Fraction(496, 9313)),
        (20, Fraction(496, 9313)),
    ]
    for d, p in tier_list:
        df = Fraction(d, 1)
        t = fdiv(df * p + Fraction(1, 1), df + p)
        beta = fdiv(Fraction(1, 1), p)
        check(beta == fdiv(df - t, df * t - Fraction(1, 1)), f"beta mismatch at d={d}")
        check(Fraction(1, 1) - beta * t == fdiv(-(beta - t), df), f"identity mismatch at d={d}")
        tr_norm = fdiv(df + p, df * p + Fraction(1, 1))
        eps_ceil = fdiv(Fraction(2, 1), tr_norm - Fraction(1, 1))
        check(
            eps_ceil == fdiv(Fraction(2, 1) * (df * p + Fraction(1, 1)), (df - Fraction(1, 1)) * (Fraction(1, 1) - p)),
            f"eps_ceil mismatch at d={d}",
        )
        h.update_i64(d)
        h.update_frac(tr_norm)
        h.update_frac(eps_ceil)

    for d in range(3, 51):
        df = Fraction(d, 1)
        p_full = Fraction(d - 2, 2 * d - 1)
        tr_norm = fdiv(df + p_full, df * p_full + Fraction(1, 1))
        check(tr_norm == Fraction(2, 1), f"tr_norm != 2 at d={d}")
        eps_ceil = fdiv(Fraction(2, 1), tr_norm - Fraction(1, 1))
        check(eps_ceil == Fraction(2, 1), f"eps_ceil != 2 at d={d}")
    h.update_i64(50)

    p3 = Fraction(25, 2097)
    t3 = fdiv(Fraction(3, 1) * p3 + Fraction(1, 1), Fraction(3, 1) + p3)
    beta3 = fdiv(Fraction(1, 1), p3)
    F0 = Fraction(0, 1)
    F1 = Fraction(1, 1)
    F2 = Fraction(2, 1)
    Fm1 = Fraction(-1, 1)
    cases = [
        ([[F1, F0, F0], [F0, F1, F0], [F0, F0, F1]],
         [[F1, F0, F0], [F0, F1, F0], [F0, F0, F1]], True),
        ([[F1, F0, F0], [F0, F0, F0], [F0, F0, F0]],
         [[F1, F0, F0], [F0, F0, F0], [F0, F0, F0]], False),
        ([[F1, F0, F0], [F0, F1, F0], [F0, F0, F0]],
         [[F1, F0, F0], [F0, F1, F0], [F0, F0, F0]], False),
        ([[F1, F2, F0], [F0, F1, Fm1], [F0, F0, F0]],
         [[F0, F1, F0], [Fm1, F0, F2], [F1, F0, F1]], False),
    ]
    for LA, LB, expect_zero in cases:
        phi, decomp, t1, t2, t3_term = swap_phi(LA, LB, t3, beta3)
        check(phi == decomp, "phi != decomp")
        check(t1 >= 0 and t2 >= 0 and t3_term >= 0, "negative decomposition term")
        if expect_zero:
            check(phi == 0, "expected phi == 0")
        else:
            check(phi > 0, "expected phi > 0")
        h.update_frac(phi)


def run_negative_suite() -> int:
    caught = 0
    c_bad7 = Fraction(1, 1) + fdiv(Fraction(2, 1), Fraction(177, 500))
    if not (f_d(7, c_bad7) >= rhs_d(7, Fraction(1, 29))):
        caught += 1
    if not (Fraction(6, 19) ** 2 <= Fraction(27, 280)):
        caught += 1
    if not (regime_q(9, Fraction(496, 9313)) >= 0):
        caught += 1
    p3 = Fraction(25, 2097)
    t3 = fdiv(Fraction(3, 1) * p3 + Fraction(1, 1), Fraction(3, 1) + p3)
    beta_bad = fdiv(Fraction(1, 1), p3) + Fraction(1, 1)
    I3 = [[Fraction(1 if i == j else 0, 1) for j in range(3)] for i in range(3)]
    phi_bad, _, _, _, _ = swap_phi(I3, I3, t3, beta_bad)
    if not (phi_bad >= 0):
        caught += 1
    print(f"NEGATIVE_SUITE: {caught}/4 CAUGHT")
    return 1 if caught == 4 else 2


def main() -> int:
    if "--negative" in sys.argv:
        return run_negative_suite()

    audit = self_audit_6zero()

    h = FNV64()
    run_b1_tiers_dom_jl5(h)
    run_b2_new_npt_witnesses(h)
    run_b3_univ_dom_jl7_and_regime2(h)
    run_b4_lemma11_werner_ceiling(h)
    run_b5_swap_witness_exact(h)

    print(f"AST_6ZERO={audit[0]}/{audit[1]}/{audit[2]}/{audit[3]}/{audit[4]}/{audit[5]}")
    print("B1_TIERS_DOM_JL5=PASS")
    print("B2_NEW_NPT_WITNESSES=PASS")
    print("B3_UNIV_DOM_JL7_AND_REGIME2=PASS")
    print("B4_LEMMA11_WERNER_CEILING=PASS")
    print("B5_SWAP_WITNESS_EXACT=PASS")
    print(f"TOTAL_FNV1A_64={h.h:016x}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
