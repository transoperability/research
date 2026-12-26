#!/usr/bin/env python3
"""
Pure stdlib exact rational verification for Target #39:
MATHEMATICA_THREE_SOLITON_HYPERBOLA_D10 (arXiv:2611.22194v1).

Zero assert statements, zero float pass/fail comparisons, zero third-party deps.
Designed to pass identically under `/usr/bin/python3 -I -B -O`.
"""

import json
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def poly_add(A, B, c=1):
    res = defaultdict(Fraction, A)
    for k, v in B.items():
        nv = res[k] + c * v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return dict(res)


def poly_mul(A, B):
    res = defaultdict(Fraction)
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            res[k] += v1 * v2
    return {k: v for k, v in res.items() if v != 0}


def bareiss_det(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    sign = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            sign = -sign
        for r in range(i + 1, n):
            fac = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= fac * A[i][c]
    det = Fraction(sign)
    for i in range(n):
        det *= A[i][i]
    return det


def poly_gcd_1d(p, q):
    p = list(p)
    q = list(q)
    while p and p[-1] == 0:
        p.pop()
    while q and q[-1] == 0:
        q.pop()
    while q:
        dq = len(q) - 1
        rem = p[:]
        while len(rem) - 1 >= dq and any(x != 0 for x in rem):
            dr = len(rem) - 1
            while dr >= 0 and rem[dr] == 0:
                dr -= 1
            rem = rem[: dr + 1]
            if dr < dq:
                break
            c = rem[dr] / q[dq]
            for i in range(dq + 1):
                rem[dr - dq + i] -= c * q[i]
            while rem and rem[-1] == 0:
                rem.pop()
        p, q = q, rem
        while p and p[-1] == 0:
            p.pop()
        while q and q[-1] == 0:
            q.pop()
    return p


def pmul_1d(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    while res and res[-1] == 0:
        res.pop()
    return res


def psub_1d(a, b):
    L = max(len(a), len(b))
    res = [
        (a[i] if i < len(a) else Fraction(0)) - (b[i] if i < len(b) else Fraction(0))
        for i in range(L)
    ]
    while res and res[-1] == 0:
        res.pop()
    return res


def S3_scalar(P_fn, p1, p2, p3):
    pts = [p1, p2, p3]
    total = Fraction(0)
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            for s3 in (-1, 1):
                sig = (s1, s2, s3)
                su = s1 * p1[0] + s2 * p2[0] + s3 * p3[0]
                sv = s1 * p1[1] + s2 * p2[1] + s3 * p3[1]
                prod = P_fn(su, sv)
                for i in range(3):
                    for j in range(i + 1, 3):
                        du = sig[i] * pts[i][0] - sig[j] * pts[j][0]
                        dv = sig[i] * pts[i][1] - sig[j] * pts[j][1]
                        prod *= sig[i] * sig[j] * P_fn(du, dv)
                total += prod
    return total


def verify_all_degree_leading_formula(witness_data):
    lo, hi = witness_data["all_degree_K_range"]
    cnt = 0
    for K in range(lo, hi + 1):
        val = S3_scalar(lambda u, v, K=K: (u ** (2 * K + 2)) * (v * v - 1), (1, -1), (2, -1), (3, -1))
        expected = Fraction(-2304) * (Fraction(144) ** K)
        require(val == expected and val != 0, f"K={K} mismatch {val} != {expected}")
        cnt += 1
    return cnt


def run_S3_laurent(r_tuple, nv, H_builder, keep_offset):
    def v_var(i, p=1):
        t = [0] * nv
        t[i] = p
        return {tuple(t): Fraction(1)}

    def c_val(c):
        return {} if c == 0 else {(0,) * nv: Fraction(c)}

    def eval_pt(u, vp):
        hp = poly_add(c_val(1), v_var(1), -1)
        uvh = poly_add(poly_mul(u, vp), hp)
        upv = poly_add(u, vp)
        F = poly_add(poly_mul(uvh, uvh), poly_mul(upv, upv), -1)
        H = H_builder(u, vp, v_var, c_val)
        res = poly_mul(F, H)
        me = max(k[0] for k in res)
        return {k: val for k, val in res.items() if k[0] >= me - keep_offset}

    pts = [
        (
            poly_add(poly_mul(c_val(r), v_var(0, 1)), c_val(-1)),
            poly_add(poly_mul(c_val(Fraction(1, r)), poly_mul(v_var(1), v_var(0, -1))), c_val(-1)),
        )
        for r in r_tuple
    ]
    tot = {}
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            for s3 in (-1, 1):
                sig = (s1, s2, s3)
                su = poly_add(
                    poly_mul(c_val(s1), pts[0][0]),
                    poly_add(poly_mul(c_val(s2), pts[1][0]), poly_mul(c_val(s3), pts[2][0])),
                )
                sv = poly_add(
                    poly_mul(c_val(s1), pts[0][1]),
                    poly_add(poly_mul(c_val(s2), pts[1][1]), poly_mul(c_val(s3), pts[2][1])),
                )
                prod = eval_pt(su, sv)
                for i in range(3):
                    for j in range(i + 1, 3):
                        du = poly_add(poly_mul(c_val(sig[i]), pts[i][0]), poly_mul(c_val(-sig[j]), pts[j][0]))
                        dv = poly_add(poly_mul(c_val(sig[i]), pts[i][1]), poly_mul(c_val(-sig[j]), pts[j][1]))
                        fac = eval_pt(du, dv)
                        prod = poly_mul(prod, fac)
                        if not prod:
                            break
                        me = max(k[0] for k in prod)
                        prod = {k: val for k, val in prod.items() if k[0] >= me - keep_offset}
                        if sig[i] * sig[j] < 0:
                            prod = {k: -val for k, val in prod.items()}
                tot = poly_add(tot, prod)
    by_E = defaultdict(dict)
    for k, val in tot.items():
        by_E[k[0]][k[1:]] = val
    return by_E


def verify_step2_e26(witness_data):
    # Vars: 0:E, 1:l, 2:a51, 3:a42, 4:a40
    def H_step2(u, vp, vv, cc):
        u2 = poly_mul(u, u)
        u4 = poly_mul(u2, u2)
        u5 = poly_mul(u4, u)
        v2 = poly_mul(vp, vp)
        return poly_add(
            poly_mul(vv(2), poly_mul(u5, vp)),
            poly_add(poly_mul(vv(3), poly_mul(u4, v2)), poly_mul(vv(4), u4)),
        )

    rows = []
    for rt in witness_data["triples_e26"]:
        e26 = run_S3_laurent(rt, 5, H_step2, 4)[26]
        require(set(e26.keys()) == {(2, 4, 0, 0), (1, 3, 0, 1)}, f"unexpected E^26 monomials {e26.keys()}")
        rows.append([e26[(2, 4, 0, 0)], e26[(1, 3, 0, 1)]])
    det = bareiss_det(rows)
    require(det != 0, "E^26 2x2 det vanished")
    return det


def verify_step3_a42(witness_data):
    # Branch a42=1, a40 in {0, -9}:
    # Verify E^24 = -47775744 * a40^3 * (a40 + 9*a42) first using var 2=a42, 3=a40
    def H_e24(u, vp, vv, cc):
        u2 = poly_mul(u, u)
        u4 = poly_mul(u2, u2)
        v2 = poly_mul(vp, vp)
        return poly_add(poly_mul(vv(2), poly_mul(u4, v2)), poly_mul(vv(3), u4))

    e24 = run_S3_laurent([1, 2, 3], 4, H_e24, 3)[24]
    require(
        e24 == {(0, 1, 3): Fraction(-429981696), (0, 0, 4): Fraction(-47775744)},
        f"E^24 factor mismatch {e24}",
    )

    # Branch A: a42=1, a40=0 -> E^21 3x3 over (l^3, l^2 a31, l a20)
    # Vars: 0:E, 1:l, 2:a33, 3:a31, 4:a24, 5:a22, 6:a20
    def H_a42_builder(a40_c):
        def _build(u, vp, vv, cc):
            u2 = poly_mul(u, u)
            u3 = poly_mul(u2, u)
            u4 = poly_mul(u2, u2)
            v2 = poly_mul(vp, vp)
            v3 = poly_mul(v2, vp)
            v4 = poly_mul(v2, v2)
            return poly_add(
                poly_mul(u4, poly_add(v2, cc(a40_c))),
                poly_add(
                    poly_mul(vv(2), poly_mul(u3, v3)),
                    poly_add(
                        poly_mul(vv(3), poly_mul(u3, vp)),
                        poly_add(
                            poly_mul(vv(4), poly_mul(u2, v4)),
                            poly_add(poly_mul(vv(5), poly_mul(u2, v2)), poly_mul(vv(6), u2)),
                        ),
                    ),
                ),
            )
        return _build

    rows_e21 = []
    for rt in witness_data["triples_e21"]:
        e21 = run_S3_laurent(rt, 7, H_a42_builder(0), 5)[21]
        require(
            set(e21.keys()) == {(3, 0, 0, 0, 0, 0), (2, 0, 1, 0, 0, 0), (1, 0, 0, 0, 0, 1)},
            f"E^21 keys {e21.keys()}",
        )
        rows_e21.append([e21[(3, 0, 0, 0, 0, 0)], e21[(2, 0, 1, 0, 0, 0)], e21[(1, 0, 0, 0, 0, 1)]])
    det_e21 = bareiss_det(rows_e21)
    require(det_e21 != 0, "E^21 3x3 det vanished")

    # Branch B: a42=1, a40=-9 -> E^23 2x2 over (l, 9*a33 + a31)
    rows_e23 = []
    for rt in witness_data["triples_e23"]:
        e23 = run_S3_laurent(rt, 7, H_a42_builder(-9), 4)[23]
        require(
            set(e23.keys()) == {(1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0)},
            f"E^23 keys {e23.keys()}",
        )
        require(e23[(0, 1, 0, 0, 0, 0)] == 9 * e23[(0, 0, 1, 0, 0, 0)], "E^23 ratio 9:1 fail")
        rows_e23.append([e23[(1, 0, 0, 0, 0, 0)], e23[(0, 0, 1, 0, 0, 0)]])
    det_e23 = bareiss_det(rows_e23)
    require(det_e23 != 0, "E^23 2x2 det vanished")
    return det_e21, det_e23


def verify_step4_a33(witness_data):
    # Vars: 0:E, 1:l, 2:a31, 3:a22, 4:a20, 5:a13, 6:a11, 7:a02, 8:e0
    def H_a33_builder(fix_a31=None, fix_zeros=()):
        def _build(u, vp, vv, cc):
            u2 = poly_mul(u, u)
            u3 = poly_mul(u2, u)
            v2 = poly_mul(vp, vp)
            v3 = poly_mul(v2, vp)
            terms = [
                poly_mul(u3, v3),
                poly_mul(cc(fix_a31) if fix_a31 is not None else (cc(0) if 2 in fix_zeros else vv(2)), poly_mul(u3, vp)),
                poly_mul(cc(0) if 3 in fix_zeros else vv(3), poly_mul(u2, v2)),
                poly_mul(cc(0) if 4 in fix_zeros else vv(4), u2),
                poly_mul(cc(0) if 5 in fix_zeros else vv(5), poly_mul(u, v3)),
                poly_mul(cc(0) if 6 in fix_zeros else vv(6), poly_mul(u, vp)),
                poly_mul(cc(0) if 7 in fix_zeros else vv(7), v2),
                cc(0) if 8 in fix_zeros else vv(8),
            ]
            H = {}
            for tm in terms:
                H = poly_add(H, tm)
            return H
        return _build

    # Check E^18 factorization on (1,2,3) & (1,2,4)
    e18_123 = run_S3_laurent([1, 2, 3], 9, H_a33_builder(), 4)[18]
    e18_124 = run_S3_laurent([1, 2, 4], 9, H_a33_builder(), 4)[18]
    # Note (a31+4)^2*(a31+1) vanishes at a31 in {-4, -1}, and outside those roots linear coeffs in (l*a31, a20) conflict:
    c123_num = e18_123[(2, 1, 0, 0, 0, 0, 0, 0)]
    c123_den = e18_123[(1, 0, 0, 1, 0, 0, 0, 0)]
    c124_num = e18_124[(2, 1, 0, 0, 0, 0, 0, 0)]
    c124_den = e18_124[(1, 0, 0, 1, 0, 0, 0, 0)]
    require(c123_num * c124_den != c124_num * c123_den, "E^18 linear branch ratios coincide")

    # Branch (i): a31 = -4
    cubics = []
    for rt in [(1, 2, 3), (1, 2, 4)]:
        e17 = run_S3_laurent(rt, 9, H_a33_builder(fix_a31=-4), 5)[17]
        c_vec = [Fraction(0)] * 4
        for k, val in e17.items():
            c_vec[k[3]] += val
        cubics.append(c_vec)
    g_m4 = poly_gcd_1d(cubics[0], cubics[1])
    require(len(g_m4) == 2 and (-g_m4[0] / g_m4[1]) == Fraction(-2), f"a31=-4 GCD mismatch {g_m4}")
    e17_134 = run_S3_laurent([1, 3, 4], 9, H_a33_builder(fix_a31=-4), 5)[17]
    val_m2 = sum(val * (Fraction(-2) ** k[3]) for k, val in e17_134.items())
    require(val_m2 != 0, "a31=-4, z=-2 vanished at (1,3,4)")

    # Branch (ii): a31 = -1
    eqs_m1 = []
    for rt in witness_data["triples_e21"]:
        e17 = run_S3_laurent(rt, 9, H_a33_builder(fix_a31=-1), 5)[17]
        C0 = [Fraction(0)] * 4
        C1 = [Fraction(0)] * 2
        for k, val in e17.items():
            if k[2] == 0:
                C0[k[3]] += val
            elif k[2] == 1:
                C1[k[3]] += val
            else:
                raise RuntimeError(f"unexpected y deg {k}")
        eqs_m1.append((C0, C1))
    # Verify C1_0 = 0 corner root is not a root of C0_0
    z_corner = -eqs_m1[0][1][0] / eqs_m1[0][1][1]
    require(z_corner == Fraction(witness_data["corner_z_a31_m1"]), f"corner root mismatch {z_corner}")
    val_corner = sum(eqs_m1[0][0][i] * (z_corner ** i) for i in range(4))
    require(val_corner != 0, "C0_0 vanished at C1_0 root")
    R01 = psub_1d(pmul_1d(eqs_m1[0][0], eqs_m1[1][1]), pmul_1d(eqs_m1[1][0], eqs_m1[0][1]))
    R02 = psub_1d(pmul_1d(eqs_m1[0][0], eqs_m1[2][1]), pmul_1d(eqs_m1[2][0], eqs_m1[0][1]))
    g_m1 = poly_gcd_1d(R01, R02)
    require(len(g_m1) == 1 and g_m1[0] != 0, f"a31=-1 GCD non-unit {g_m1}")

    # Branch (iii): H = u^3 v^3 + a22 u^2 v^2 + a11 u v + e0 -> E^16 4x4 full rank
    mat4 = []
    for rt in witness_data["triples_e16"]:
        e16 = run_S3_laurent(rt, 9, H_a33_builder(fix_zeros=(2, 4, 5, 7)), 4)[16]
        mat4.append([
            e16.get((4, 0, 0, 0, 0, 0, 0, 0), Fraction(0)),
            e16.get((3, 0, 1, 0, 0, 0, 0, 0), Fraction(0)),
            e16.get((2, 0, 0, 0, 0, 1, 0, 0), Fraction(0)),
            e16.get((1, 0, 0, 0, 0, 0, 0, 1), Fraction(0)),
        ])
    det4 = bareiss_det(mat4)
    require(det4 != 0, "E^16 4x4 det vanished")
    return det4


def verify_controls(witness_data):
    # POSCTRL: KdV polynomial P(u,v) = u^4 - u*v satisfies S_3[P] == 0 identically on v = u^3
    # plus Prop 8.5 K=2 reproduction at r=(1,2,3) equals -47775744.
    for t1, t2, t3 in [(1, 2, 3), (2, -3, 5), (3, 7, -11)]:
        val = S3_scalar(lambda u, v: u ** 4 - u * v, (t1, t1 ** 3), (t2, t2 ** 3), (t3, t3 ** 3))
        require(val == 0, f"POSCTRL KdV failed at ({t1},{t2},{t3})")
    repro = S3_scalar(lambda u, v: (u ** 6) * (v * v - 1), (1, -1), (2, -1), (3, -1))
    require(repro == Fraction(witness_data["prop85_repro"]["expected_leading"]), "Prop 8.5 K=2 repro mismatch")

    # NEGCTRL-1: degenerate h = 1 (l = 0) kills E^26 obstruction identically
    # Substitute l=0 into E^26 polynomial from step 2
    def H_step2(u, vp, vv, cc):
        u2 = poly_mul(u, u)
        u4 = poly_mul(u2, u2)
        u5 = poly_mul(u4, u)
        return poly_add(poly_mul(vv(2), poly_mul(u5, vp)), poly_mul(vv(4), u4))

    e26 = run_S3_laurent([1, 2, 3], 5, H_step2, 4)[26]
    at_l0 = {k: v for k, v in e26.items() if k[0] == 0}
    require(len(at_l0) == 0, "NEGCTRL-1 h=1 (l=0) failed to degenerate E^26")

    # NEGCTRL-2: critical root a40 = -9*a42 kills E^24 identically (confirming necessity of E^23 descent)
    def H_m9(u, vp, vv, cc):
        u2 = poly_mul(u, u)
        u4 = poly_mul(u2, u2)
        v2 = poly_mul(vp, vp)
        return poly_add(poly_mul(u4, v2), poly_mul(cc(-9), u4))

    b_m9 = run_S3_laurent([1, 2, 3], 4, H_m9, 3)
    require(24 not in b_m9, "NEGCTRL-2 a40=-9 E^24 should vanish")

    # NEGCTRL-3: at special root a31 = -4, E^18 vanishes identically (confirming necessity of E^17 GCD check)
    def H_m4(u, vp, vv, cc):
        u2 = poly_mul(u, u)
        u3 = poly_mul(u2, u)
        v2 = poly_mul(vp, vp)
        return poly_add(poly_mul(u3, poly_mul(v2, vp)), poly_mul(cc(-4), poly_mul(u3, vp)))

    b_m4 = run_S3_laurent([1, 2, 3], 4, H_m4, 3)
    require(18 not in b_m4, "NEGCTRL-3 a31=-4 E^18 should vanish")
    return 1, 3


def main():
    t0 = time.monotonic()
    root = Path(__file__).resolve().parents[1]
    witness_path = root / "witnesses" / "hyperbola_d10_witnesses_20261202.json"
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    k_cnt = verify_all_degree_leading_formula(witness_data)
    det_e26 = verify_step2_e26(witness_data)
    det_e21, det_e23 = verify_step3_a42(witness_data)
    det4 = verify_step4_a33(witness_data)
    pos_c, neg_c = verify_controls(witness_data)

    elapsed = time.monotonic() - t0
    print(
        f"MATHEMATICA_HYPERBOLA_D10_PASS all_deg_K={k_cnt} e26_det_nz={det_e26 != 0} "
        f"e21_det_nz={det_e21 != 0} e23_det_nz={det_e23 != 0} e16_det4_nz={det4 != 0} "
        f"posctrl={pos_c} negctrl={neg_c} time={elapsed:.2f}s"
    )


if __name__ == "__main__":
    main()
