#!/usr/bin/env python3
"""Pure-integer, division-free verifier for Bordered Hadamard Sign Matrices (1.0.3).

Verifies bordered Hadamard sign matrices in orders n = m + 1 == 1 (mod 4):
  - Hadamard orthogonality for Sylvester H_4, H_8, H_16, Paley Type I H_12,
    and order-16 non-bent counterexample [[H_8, H_8], [B, -B]]
  - Universal mod-4 congruence, parity, L2 norm, and L1-norm bounds
    (exhaustive over all 2^m sign vectors for m = 4, 8, 12, 16)
  - Exhaustive one-step sign fixed-point counts T(v) = sgn(R^T sgn(R v)) = v
    for Sylvester H_4 (16/16), H_8 (256/256), and H_16 (51,200/65,536)
  - Exact Bareiss integer determinants vs Barba's squared bound (2n - 1) * m^m
    on canonical maximizing witnesses for all four primary cores and the
    order-16 non-bent counterexample (|det| = 19,327,352,832, det^2/B^2 = 27/44)
  - Two negative controls (mutated bent expectation on non-bent core; flipped
    sign in optimal border column u on H_4); CLI --negative exits with code 1
  - Read-and-print check against witnesses/bordered_hadamard_witnesses.json
    (no disk writes)
"""

import json
from pathlib import Path
import sys


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def exact_div(num: int, den: int) -> int:
    q, r = divmod(num, den)
    require(r == 0, f"non-exact division {num} / {den}")
    return q


def sylvester_hadamard(k: int) -> list[list[int]]:
    h = [[1]]
    size = 1
    while size < k:
        top = [row + row for row in h]
        bot = [row + [-x for x in row] for row in h]
        h = top + bot
        size *= 2
    return h


def paley_type1_h12() -> list[list[int]]:
    p = 11
    quad_res = {divmod(x * x, p)[1] for x in range(1, p)}
    chi = [0] * p
    for x in range(1, p):
        chi[x] = 1 if x in quad_res else -1
    h = [[1] * 12]
    for i in range(p):
        row = [1]
        for j in range(p):
            if i == j:
                row.append(-1)
            else:
                row.append(chi[divmod(i - j, p)[1]])
        h.append(row)
    return h


def order16_non_bent_counterexample() -> list[list[int]]:
    h8 = sylvester_hadamard(8)
    perm = [6, 1, 4, 5, 3, 0, 2, 7]
    b = [[row[j] for j in perm] for row in h8]
    top = [h8[i] + h8[i] for i in range(8)]
    bot = [b[i] + [-x for x in b[i]] for i in range(8)]
    return top + bot


def is_hadamard(h: list[list[int]]) -> bool:
    m = len(h)
    for r1 in range(m):
        if len(h[r1]) != m:
            return False
        for c in range(m):
            if h[r1][c] not in (-1, 1):
                return False
        for r2 in range(m):
            dot = sum(h[r1][c] * h[r2][c] for c in range(m))
            expected = m if r1 == r2 else 0
            if dot != expected:
                return False
    return True


def mat_vec(mat: list[list[int]], vec: list[int]) -> list[int]:
    return [sum(row[j] * vec[j] for j in range(len(vec))) for row in mat]


def transpose(mat: list[list[int]]) -> list[list[int]]:
    m = len(mat)
    return [[mat[j][i] for j in range(m)] for i in range(m)]


def sgn_strict(vec: list[int]) -> list[int]:
    out = []
    for x in vec:
        if x > 0:
            out.append(1)
        elif x < 0:
            out.append(-1)
        else:
            out.append(0)
    return out


def bareiss_det(mat: list[list[int]]) -> int:
    n = len(mat)
    a = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_idx = -1
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    swap_idx = i
                    break
            if swap_idx == -1:
                return 0
            a[k], a[swap_idx] = a[swap_idx], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = exact_div(a[i][j] * pivot - a[i][k] * a[k][j], prev_pivot)
        prev_pivot = pivot
    return sign * a[n - 1][n - 1]


def build_bordered_matrix(r: list[list[int]], u: list[int], v: list[int]) -> list[list[int]]:
    m = len(r)
    mat = [[1] + v[:]]
    for i in range(m):
        mat.append([u[i]] + r[i][:])
    return mat


def verify_exhaustive_mod4_and_max_l1(r: list[list[int]], expected_max_l1: int, check_fixed_points: bool = False) -> dict:
    m = len(r)
    r_t = transpose(r) if check_fixed_points else None
    max_l1 = -1
    best_v = None
    best_y = None
    mod4_violations = 0
    parity_violations = 0
    l2_violations = 0
    bent_count = 0
    fixed_point_count = 0

    for mask in range(1 << m):
        v = [1 if ((mask >> j) & 1) else -1 for j in range(m)]
        y = mat_vec(r, v)
        y0_mod4 = divmod(y[0], 4)[1]
        l1 = 0
        l2 = 0
        is_bent = (m == 16)
        for val in y:
            if divmod(val, 2)[1] != 0:
                parity_violations += 1
            if divmod(val, 4)[1] != y0_mod4:
                mod4_violations += 1
            aval = -val if val < 0 else val
            if m == 16 and aval != 4:
                is_bent = False
            l1 += aval
            l2 += val * val
        if is_bent:
            bent_count += 1
        if l2 != m * m:
            l2_violations += 1
        if l1 > max_l1:
            max_l1 = l1
            best_v = v
            best_y = y
        if check_fixed_points and r_t is not None:
            s_vec = sgn_strict(y)
            z_vec = mat_vec(r_t, s_vec)
            if sgn_strict(z_vec) == v:
                fixed_point_count += 1

    require(parity_violations == 0, "parity violation")
    require(mod4_violations == 0, "mod4 violation")
    require(l2_violations == 0, "l2 violation")
    require(max_l1 == expected_max_l1, "max_l1 mismatch")
    return {
        "m": m,
        "exhaustive_count": 1 << m,
        "max_l1": max_l1,
        "bent_count": bent_count,
        "fixed_point_count": fixed_point_count,
        "sample_best_v": best_v,
        "sample_best_y": best_y,
    }


def check_negative_control_bent(bent_count: int) -> None:
    require(bent_count > 0, "negative control 1: non-bent core has zero bent vectors")


def check_negative_control_flipped_u(r_mat: list[list[int]], u_bad: list[int], v_can: list[int], expected_abs_det: int) -> None:
    x_bad = build_bordered_matrix(r_mat, u_bad, v_can)
    abs_det_bad = abs(bareiss_det(x_bad))
    require(abs_det_bad == expected_abs_det, "negative control 2: flipped u border sign mismatches max |det|")


def run_negative_cli() -> None:
    h4 = sylvester_hadamard(4)
    v4 = [-1, 1, 1, 1]
    y4 = mat_vec(h4, v4)
    u4_bad = [-x if x != 0 else 1 for x in sgn_strict(y4)]
    u4_bad[0] = -u4_bad[0]
    check_negative_control_flipped_u(h4, u4_bad, v4, 48)


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        run_negative_cli()
        return

    cores = {
        4: (sylvester_hadamard(4), 8, 9 * (4 ** 4), 48, 16),
        8: (sylvester_hadamard(8), 20, 17 * (8 ** 8), 14336, 256),
        12: (paley_type1_h12(), 36, 25 * (12 ** 12), 11943936, None),
        16: (sylvester_hadamard(16), 64, 33 * (16 ** 16), 21474836480, 51200),
    }

    canonical_witnesses = {
        4: [-1, 1, 1, 1],
        8: [-1, 1, 1, 1, 1, 1, 1, 1],
        12: [1, 1, 1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
        16: [-1, 1, 1, -1, 1, -1, 1, -1, 1, 1, -1, -1, -1, -1, -1, -1],
    }

    records = {}
    fixed16_count = 0
    for m, (r_mat, expected_l1, barba_sq, expected_abs_det, expected_fp_count) in cores.items():
        require(is_hadamard(r_mat), f"H_{m} failed orthogonality")
        check_fp = expected_fp_count is not None
        ex_res = verify_exhaustive_mod4_and_max_l1(r_mat, expected_l1, check_fixed_points=check_fp)
        if check_fp:
            require(ex_res["fixed_point_count"] == expected_fp_count, f"H_{m} fixed-point count mismatch")
        if m == 16:
            require(ex_res["bent_count"] == 896, "Sylvester H_16 bent count mismatch")
            fixed16_count = ex_res["fixed_point_count"]

        v_can = canonical_witnesses[m]
        y_can = mat_vec(r_mat, v_can)
        l1_can = sum(abs(x) for x in y_can)
        require(l1_can == expected_l1, "canonical l1 mismatch")

        u_can = [-x if x != 0 else 1 for x in sgn_strict(y_can)]
        x_mat = build_bordered_matrix(r_mat, u_can, v_can)
        det_val = bareiss_det(x_mat)
        abs_det = abs(det_val)
        require(abs_det == expected_abs_det, "abs_det mismatch")

        formula_abs_det = (m ** (exact_div(m, 2) - 1)) * (m + l1_can)
        require(abs_det == formula_abs_det, "formula_abs_det mismatch")
        det_sq = abs_det * abs_det
        if m == 4:
            require(det_sq == barba_sq, "m=4 barba_sq mismatch")
        else:
            require(det_sq < barba_sq, "barba gap mismatch")

        r_t = transpose(r_mat)
        s_vec = sgn_strict(y_can)
        z_vec = mat_vec(r_t, s_vec)
        t_vec = sgn_strict(z_vec)
        is_fixed_point = (t_vec == v_can)
        if m in (4, 8, 16):
            require(is_fixed_point, "expected fixed point")
        else:
            require(not is_fixed_point, "expected non-fixed point")
            require(0 in z_vec, "expected 0 in z_vec")

        if m == 16:
            require(y_can == [4 * x for x in v_can], "m=16 bent mismatch")

        records[str(m)] = {
            "order_n": m + 1,
            "exhaustive_vectors_checked": ex_res["exhaustive_count"],
            "max_l1": expected_l1,
            "canonical_v": v_can,
            "canonical_u": u_can,
            "canonical_y": y_can,
            "canonical_z": z_vec,
            "abs_det": abs_det,
            "det_sq": det_sq,
            "barba_bound_sq": barba_sq,
            "is_one_step_fixed_point": is_fixed_point,
        }

    # Verify the order-16 non-bent Hadamard counterexample exhaustively + Bareiss + T(v)
    ce16 = order16_non_bent_counterexample()
    require(is_hadamard(ce16), "counterexample H_16 failed orthogonality")
    ce_res = verify_exhaustive_mod4_and_max_l1(ce16, 56, check_fixed_points=False)
    require(ce_res["bent_count"] == 0, "counterexample H_16 unexpectedly admits bent vectors")

    ce_v = ce_res["sample_best_v"]
    ce_y = ce_res["sample_best_y"]
    ce_u = [-x if x != 0 else 1 for x in sgn_strict(ce_y)]
    ce_abs_det = abs(bareiss_det(build_bordered_matrix(ce16, ce_u, ce_v)))
    ce_expected_abs_det = 19327352832
    require(ce_abs_det == ce_expected_abs_det, "counterexample H_16 Bareiss |det| mismatch")
    ce_formula = (16 ** 7) * (16 + 56)
    require(ce_abs_det == ce_formula, "counterexample H_16 formula |det| mismatch")
    ce_det_sq = ce_abs_det * ce_abs_det
    ce_barba_sq = 33 * (16 ** 16)
    require(ce_det_sq * 44 == 27 * ce_barba_sq, "counterexample H_16 det^2/B^2 != 27/44")
    ce_z = mat_vec(transpose(ce16), sgn_strict(ce_y))
    ce_is_fp = (sgn_strict(ce_z) == ce_v)

    # Read-and-check packaged witness JSON (no disk writes)
    witness_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "bordered_hadamard_witnesses.json")
    loaded = json.loads(witness_path.read_text(encoding="utf-8"))
    require(loaded == records, "witness JSON mismatch")

    # Negative controls (must fail with RuntimeError)
    neg_ctrl_passed = 0
    try:
        check_negative_control_bent(ce_res["bent_count"])
    except RuntimeError:
        neg_ctrl_passed += 1

    h4 = sylvester_hadamard(4)
    v4 = canonical_witnesses[4]
    y4 = mat_vec(h4, v4)
    u4_bad = [-x if x != 0 else 1 for x in sgn_strict(y4)]
    u4_bad[0] = -u4_bad[0]
    try:
        check_negative_control_flipped_u(h4, u4_bad, v4, 48)
    except RuntimeError:
        neg_ctrl_passed += 1

    require(neg_ctrl_passed == 2, "expected 2 passed negative controls")

    print(
        f"VERIFICATION_OK: n in {{5, 9, 13, 17}} exhaustive mod-4, L1, Bareiss canonical witnesses, "
        f"fixed4=16 fixed8=256 fixed16={fixed16_count} neg_ctrl={neg_ctrl_passed} "
        f"ce16_abs_det={ce_abs_det} ce16_fp={ce_is_fp} passed."
    )


if __name__ == "__main__":
    main()
