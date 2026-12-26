import ast
import json
import sys
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path


def audit_ast(source_text: str):
    tree = ast.parse(source_text)
    divs = 0
    fdivs = 0
    mods = 0
    floats = 0
    rounds = 0
    asserts = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                divs += 1
            elif isinstance(node.op, ast.FloorDiv):
                fdivs += 1
            elif isinstance(node.op, ast.Mod):
                mods += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "round":
                rounds += 1
            elif node.func.id in ("eval", "exec"):
                evals += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
    return (divs, fdivs, mods, floats, rounds, asserts, evals)


def det_exact(mat):
    n = len(mat)
    a = [[Fraction(x) for x in row] for row in mat]
    res = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if a[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            res = -res
        res *= a[i][i]
        inv = Fraction(1, a[i][i].numerator) * Fraction(a[i][i].denominator, 1)
        for r in range(i + 1, n):
            if a[r][i] != 0:
                fac = a[r][i] * inv
                for col in range(i, n):
                    a[r][col] -= fac * a[i][col]
    return res


def wrap_idx(x: int, m: int) -> int:
    while x < 0:
        x += m
    while x >= m:
        x -= m
    return x


def build_M_and_Ma(m: int, sigma, c_vec, r_vec, d: int):
    b = [[0] * m for _ in range(m)]
    binv = [[0] * m for _ in range(m)]
    for i in range(m):
        nxt = wrap_idx(i + 1, m)
        b[i][nxt] = sigma[i]
        binv[nxt][i] = sigma[i]

    mat_m = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(m):
            mat_m[i][j] = b[i][j]
        mat_m[i][m] = c_vec[i]
        mat_m[m][i] = r_vec[i]
    mat_m[m][m] = d

    mat_ma = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(m):
            mat_ma[i][j] = binv[i][j]
        mat_ma[i][m] = -sum(binv[i][u] * c_vec[u] for u in range(m))
        mat_ma[m][i] = sum(r_vec[u] * binv[u][i] for u in range(m))
    mat_ma[m][m] = d - sum(
        r_vec[u] * binv[u][v] * c_vec[v] for u in range(m) for v in range(m)
    )
    return b, mat_m, mat_ma


def is_contiguous_arc(comb, m: int) -> bool:
    t = len(comb)
    s_comb = set(comb)
    for start in range(m):
        arc = set(wrap_idx(start + u, m) for u in range(t))
        if arc == s_comb:
            return True
    return False


def is_p0(mat) -> bool:
    n = len(mat)
    for k in range(1, n + 1):
        for comb in combinations(range(n), k):
            sub = [[mat[i][j] for j in comb] for i in comb]
            if det_exact(sub) < 0:
                return False
    return True


def check_2x2_mixed_survivors_m4():
    """Verify exact 2x2 mixed-minor survivor counts across all 16 sign vectors at m=4."""
    nonzero_rows = [list(r) for r in product((-1, 0, 1), repeat=4) if any(x != 0 for x in r)]
    all_cols = [list(c) for c in product((-1, 0, 1), repeat=4) if any(x != 0 for x in c)]

    for sigma in product((-1, 1), repeat=4):
        det_b = 1
        for s in sigma:
            det_b *= s
        det_b = -det_b  # (-1)^(4-1) = -1

        # Single-entry column at fixed position j = 0 (either sign c_0 in {-1, +1})
        unit_count = 0
        for r_vec in nonzero_rows:
            found_unit = False
            for cs in (-1, 1):
                c_unit = [cs, 0, 0, 0]
                ok = True
                for i in range(4):
                    if -c_unit[i] * r_vec[i] < 0:
                        ok = False
                        break
                    im1 = wrap_idx(i - 1, 4)
                    ip1 = wrap_idx(i + 1, 4)
                    if sigma[im1] * c_unit[im1] * sigma[i] * r_vec[ip1] < 0:
                        ok = False
                        break
                if ok:
                    found_unit = True
                    break
            if found_unit:
                unit_count += 1
        if unit_count != 62:
            raise SystemExit("UNIT_2X2_COUNT_MISMATCH")

        # Arbitrary nonzero column C in {-1, 0, 1}^4
        any_count = 0
        for r_vec in nonzero_rows:
            found = False
            for c_vec in all_cols:
                ok = True
                for i in range(4):
                    if -c_vec[i] * r_vec[i] < 0:
                        ok = False
                        break
                    im1 = wrap_idx(i - 1, 4)
                    ip1 = wrap_idx(i + 1, 4)
                    if sigma[im1] * c_vec[im1] * sigma[i] * r_vec[ip1] < 0:
                        ok = False
                        break
                if ok:
                    found = True
                    break
            if found:
                any_count += 1
        expected_any = 80 if det_b == 1 else 76
        if any_count != expected_any:
            raise SystemExit("ANY_2X2_COUNT_MISMATCH")

    return (62, 76, 80)


def main():
    neg_mode = len(sys.argv) > 1 and sys.argv[1] == "--negative"
    if len(sys.argv) > 1 and not neg_mode:
        raise SystemExit("UNKNOWN_ARGUMENT")

    root = Path(__file__).resolve().parent.parent
    self_src = Path(__file__).resolve().read_text(encoding="utf-8")
    if audit_ast(self_src) != (0, 0, 0, 0, 0, 0, 0):
        raise SystemExit("AST_AUDIT_FAILED")

    witnesses = json.loads(
        root.joinpath("witnesses").joinpath("arc_witnesses.json").read_text(encoding="utf-8")
    )

    non_contig_checks = 0
    arc_law_checks = 0
    dual_pivot_checks = 0
    collapse_checks_m3 = 0
    collapse_checks_m4 = 0
    witness_checks = 0

    # 1. Verify Contiguous-Arc Law, Non-Contiguous Vanishing, and Dual-Pivot Product Identity
    for m in (4, 5, 6):
        sig_patterns = (
            [1] * m,
            [1] * (m - 1) + [-1],
            [-1, 1] + [1] * (m - 2),
        )
        for sigma in sig_patterns:
            c_sample = [i + 1 for i in range(m)]
            r_sample = [(-1 if (i + 1) in (1, 3) else 1) * (i + 2) for i in range(m)]
            b, mat_m, mat_ma = build_M_and_Ma(m, sigma, c_sample, r_sample, 7)
            det_b = det_exact(b)

            for t in range(2, m):
                for comb in combinations(range(m), t):
                    if not is_contiguous_arc(comb, m):
                        idx = list(comb) + [m]
                        sub_m = [[mat_m[p][q] for q in idx] for p in idx]
                        sub_ma = [[mat_ma[p][q] for q in idx] for p in idx]
                        if det_exact(sub_m) != 0 or det_exact(sub_ma) != 0:
                            raise SystemExit("NON_CONTIG_NONZERO")
                        non_contig_checks += 1

            for j in range(m):
                for a in range(m):
                    if a == wrap_idx(j + 1, m):
                        continue
                    t1 = wrap_idx(j - a, m) + 1
                    arc1 = [wrap_idx(a + u, m) for u in range(t1)] + [m]
                    sub1 = [[mat_m[p][q] for q in arc1] for p in arc1]
                    d1 = det_exact(sub1)

                    sign1 = -1 if t1 in (1, 3, 5) else 1
                    if neg_mode and m == 4 and j == 0 and a == 0:
                        sign1 = -sign1
                    prod_sig1 = 1
                    for u in range(t1 - 1):
                        prod_sig1 *= sigma[wrap_idx(a + u, m)]
                    exp1 = Fraction(sign1 * prod_sig1 * c_sample[j] * r_sample[a])
                    if d1 != exp1:
                        raise SystemExit("ARC_M_MISMATCH")
                    arc_law_checks += 1

                    t2 = m - t1
                    arc2 = [wrap_idx(j + 1 + u, m) for u in range(t2)] + [m]
                    sub2 = [[mat_ma[p][q] for q in arc2] for p in arc2]
                    d2 = det_exact(sub2)

                    sign2 = 1 if (t2 - 1) in (0, 2, 4) else -1
                    prod_sig2 = sigma[j]
                    for u in range(t2):
                        prod_sig2 *= sigma[wrap_idx(j + 1 + u, m)]
                    exp2 = Fraction(sign2 * prod_sig2 * c_sample[j] * r_sample[a])
                    if d2 != exp2:
                        raise SystemExit("ARC_MA_MISMATCH")
                    arc_law_checks += 1

                    if d1 * d2 != det_b * Fraction(c_sample[j] * r_sample[a]) * Fraction(c_sample[j] * r_sample[a]):
                        raise SystemExit("DUAL_PIVOT_MISMATCH")
                    dual_pivot_checks += 1

    # 2a. Verify Jacobi-free total collapse at m=3 for all det(B)=-1 sign vectors (240 cases)
    for sigma in product((-1, 1), repeat=3):
        prod_s = 1
        for s in sigma:
            prod_s *= s
        if prod_s != -1:  # (-1)^(3-1) = +1 so det(B) = prod_s
            continue
        for r_vec in product((-1, 0, 1), repeat=3):
            if sum(1 for v in r_vec if v != 0) < 2:
                continue
            for j in range(3):
                c_vec = [0, 0, 0]
                c_vec[j] = 1
                _, mat_m, mat_ma = build_M_and_Ma(3, list(sigma), c_vec, list(r_vec), 0)
                ok = True
                for t in range(1, 3):
                    for start in range(3):
                        arc = [wrap_idx(start + u, 3) for u in range(t)] + [3]
                        d_m = det_exact([[mat_m[p][q] for q in arc] for p in arc])
                        d_ma = det_exact([[mat_ma[p][q] for q in arc] for p in arc])
                        if d_m < 0 or d_ma < 0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    raise SystemExit("COLLAPSE_M3_FAILED")
                collapse_checks_m3 += 1

    # 2b. Verify Jacobi-free total collapse at m=4 for four det(B)=-1 sign vectors (1152 cases)
    for sigma in ([1, 1, 1, 1], [-1, -1, 1, 1], [-1, 1, -1, 1], [-1, -1, -1, -1]):
        for r_vec in product((-1, 0, 1), repeat=4):
            if sum(1 for v in r_vec if v != 0) < 2:
                continue
            for j in range(4):
                c_vec = [0, 0, 0, 0]
                c_vec[j] = 1
                _, mat_m, mat_ma = build_M_and_Ma(4, sigma, c_vec, list(r_vec), 0)
                ok = True
                for t in range(1, 4):
                    for start in range(4):
                        arc = [wrap_idx(start + u, 4) for u in range(t)] + [4]
                        d_m = det_exact([[mat_m[p][q] for q in arc] for p in arc])
                        d_ma = det_exact([[mat_ma[p][q] for q in arc] for p in arc])
                        if d_m < 0 or d_ma < 0:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    raise SystemExit("COLLAPSE_M4_FAILED")
                collapse_checks_m4 += 1

    # 2c. Exact 2x2 mixed-minor survivor counts at m=4 across all 16 sign vectors
    u2, d_m1, d_p1 = check_2x2_mixed_survivors_m4()

    # 3. Verify positive P0 witnesses (det(B)=+1) and singleton control uniqueness (det(B)=-1)
    for key in ("m4_det_plus1_witness", "m5_det_plus1_witness"):
        w = witnesses[key]
        b, mat_m, mat_ma = build_M_and_Ma(w["m"], w["sigma"], w["c"], w["r"], w["d"])
        if det_exact(b) != w["det_B"]:
            raise SystemExit("WITNESS_DETB_MISMATCH")
        if det_exact(mat_m) != w["det_M"] or det_exact(mat_ma) != w["det_Ma"]:
            raise SystemExit("WITNESS_DET_MISMATCH")
        if not is_p0(mat_m) or not is_p0(mat_ma):
            raise SystemExit("WITNESS_NOT_P0")
        witness_checks += 1

    neg = witnesses["m4_det_minus1_singleton_control"]
    b_neg, mat_m_neg, mat_ma_neg = build_M_and_Ma(
        neg["m"], neg["sigma"], neg["c"], neg["r"], neg["d"]
    )
    if det_exact(b_neg) != neg["det_B"] or det_exact(mat_m_neg) != neg["det_M"] or det_exact(mat_ma_neg) != neg["det_Ma"]:
        raise SystemExit("NEG_CONTROL_MISMATCH")
    if is_p0(mat_ma_neg):
        raise SystemExit("NEG_CONTROL_SHOULD_FAIL_P0")

    neg_through_k_m = 0
    neg_through_k_ma = []
    m_neg = neg["m"]
    for t in range(m_neg + 1):
        for comb in combinations(range(m_neg), t):
            idx = list(comb) + [m_neg]
            dm = det_exact([[mat_m_neg[p][q] for q in idx] for p in idx])
            dma = det_exact([[mat_ma_neg[p][q] for q in idx] for p in idx])
            if dm < 0:
                neg_through_k_m += 1
            if dma < 0:
                neg_through_k_ma.append((list(comb), int(dma)))
    if neg_through_k_m != 0 or neg_through_k_ma != [([0, 1, 2, 3], -1)]:
        raise SystemExit("NEG_CONTROL_UNIQUENESS_MISMATCH")
    witness_checks += 1

    print(
        f"CYCLE_ARC_PASS non_contig={non_contig_checks} arc_law={arc_law_checks} "
        f"dual_pivot={dual_pivot_checks} collapse_m3={collapse_checks_m3} "
        f"collapse_m4={collapse_checks_m4} surv2x2={u2}/{d_m1}/{d_p1} "
        f"witness={witness_checks} singleton_unique=1"
    )


if __name__ == "__main__":
    main()
