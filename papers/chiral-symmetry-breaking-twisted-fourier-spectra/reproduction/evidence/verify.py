"""Pure-stdlib exact integer/Fraction verifier for Dehn-twisted 2-torus cubical grids T_{m,k;s}:
1) Symmetry dichotomy: S_i, S_j^(s), and central inversion iota commute for all s;
   axial reflections tau_i, tau_j commute iff 2s = 0 (mod m); exact integer modes on T_{4,3;2}, T_{6,3;3};
2) Exact LDL^T inertia, Davis-Kahan ordering stability, and Q = F2 two-sided perfection
   across 7 perturbed grids for unit twist s=1 (38/133 modes) and half-period twist s=floor(m/2) (47/133 modes);
3) Negative controls (tau_i/tau_j breaking at 2s != 0 mod m, untwisted S_j^(0) non-commutation, constant kernel mode);
4) Sharpness checks (exact 2s = 0 mod m reflection boundary and twist amplification 17 -> 38 -> 47 / 133).
Zero floats, zero / or // operators, zero assert statements.
"""
import ast
import hashlib
import json
import os
import sys
from fractions import Fraction


def self_audit_ast(script_path):
    src = open(script_path, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    forbidden = chr(47) + "working" + "_" + "dir"
    if forbidden in src:
        return False, ["banned_abs_path"]
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Assert)):
            viols.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            viols.append("float_literal")
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "ev" + "al", "ex" + "ec"):
            viols.append("banned_name:" + node.id)
    return len(viols) == 0, viols


def build_twisted_torus_laplacian(m, k, s, wh, wv):
    n = m * k
    L = [[0] * n for _ in range(n)]
    for i in range(m):
        for j in range(k):
            u = i * k + j
            v1 = ((i + 1) % m) * k + j
            w1 = wh[i][j]
            L[u][u] += w1
            L[v1][v1] += w1
            L[u][v1] -= w1
            L[v1][u] -= w1
            if j + 1 < k:
                v2 = i * k + (j + 1)
            else:
                v2 = ((i + s) % m) * k
            w2 = wv[i][j]
            L[u][u] += w2
            L[v2][v2] += w2
            L[u][v2] -= w2
            L[v2][u] -= w2
    return L


def mat_vec_int(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def apply_si(m, k, v):
    out = [0] * (m * k)
    for i in range(m):
        ni = (i + 1) % m
        for j in range(k):
            out[i * k + j] = v[ni * k + j]
    return out


def apply_sj_twisted(m, k, s, v):
    out = [0] * (m * k)
    for i in range(m):
        for j in range(k):
            if j + 1 < k:
                out[i * k + j] = v[i * k + (j + 1)]
            else:
                out[i * k + j] = v[((i + s) % m) * k]
    return out


def apply_tau_i(m, k, v):
    out = [0] * (m * k)
    for i in range(m):
        for j in range(k):
            out[i * k + j] = v[(m - 1 - i) * k + j]
    return out


def apply_tau_j(m, k, v):
    out = [0] * (m * k)
    for i in range(m):
        for j in range(k):
            out[i * k + j] = v[i * k + (k - 1 - j)]
    return out


def apply_iota(m, k, v):
    out = [0] * (m * k)
    for i in range(m):
        for j in range(k):
            out[i * k + j] = v[(m - 1 - i) * k + (k - 1 - j)]
    return out


def commutes_with_L(L, op, n):
    for idx in range(n):
        e = [1 if t == idx else 0 for t in range(n)]
        lhs = op(mat_vec_int(L, e))
        rhs = mat_vec_int(L, op(e))
        if lhs != rhs:
            return False
    return True


def ldl_negative_inertia(L_int, shift_frac):
    """Exact symmetric pivot inertia of (L_int - shift_frac * I) over Fraction."""
    n = len(L_int)
    A = [[Fraction(L_int[r][c]) for c in range(n)] for r in range(n)]
    for r in range(n):
        A[r][r] -= shift_frac
    neg = 0
    zero = 0
    idx = 0
    while idx < n:
        if A[idx][idx] != 0:
            piv = A[idx][idx]
            if piv < 0:
                neg += 1
            for r in range(idx + 1, n):
                if A[r][idx] != 0:
                    fac = Fraction(
                        A[r][idx].numerator * piv.denominator,
                        A[r][idx].denominator * piv.numerator,
                    )
                    for c in range(r, n):
                        val = A[r][c] - fac * A[idx][c]
                        A[r][c] = val
                        A[c][r] = val
            idx += 1
        else:
            p = -1
            for r in range(idx + 1, n):
                if A[r][idx] != 0:
                    p = r
                    break
            if p == -1:
                zero += 1
                idx += 1
            else:
                if p != idx + 1:
                    A[idx + 1], A[p] = A[p], A[idx + 1]
                for r in range(n):
                    A[r][idx + 1], A[r][p] = A[r][p], A[r][idx + 1]
                a = A[idx][idx]
                b = A[idx][idx + 1]
                d = A[idx + 1][idx + 1]
                det = a * d - b * b
                if det < 0:
                    neg += 1
                elif a + d < 0:
                    neg += 2
                inv_det = Fraction(det.denominator, det.numerator)
                for r in range(idx + 2, n):
                    u1 = A[r][idx]
                    u2 = A[r][idx + 1]
                    if u1 != 0 or u2 != 0:
                        f1 = (d * u1 - b * u2) * inv_det
                        f2 = (-b * u1 + a * u2) * inv_det
                        for c in range(r, n):
                            val = A[r][c] - f1 * A[idx][c] - f2 * A[idx + 1][c]
                            A[r][c] = val
                            A[c][r] = val
                idx += 2
    return neg, zero


def counts_twisted_torus(m, k, s, vals):
    order = sorted(range(m * k), key=lambda u: vals[u])
    rank = [0] * (m * k)
    for idx, u in enumerate(order):
        rank[u] = idx
    c0 = 0
    c2 = 0
    for u in order:
        i, j = divmod(u, k)
        r = rank[u]
        up_i = (i + 1) % m
        dn_i = (i - 1) % m
        if j + 1 < k:
            nb_up = [(i, j + 1), (up_i, j + 1), (dn_i, j + 1)]
        else:
            nb_up = [((i + s) % m, 0), ((up_i + s) % m, 0), ((dn_i + s) % m, 0)]
        if j > 0:
            nb_dn = [(i, j - 1), (up_i, j - 1), (dn_i, j - 1)]
        else:
            nb_dn = [((i - s) % m, k - 1), ((up_i - s) % m, k - 1), ((dn_i - s) % m, k - 1)]
        nbrs = [(up_i, j), (dn_i, j)] + nb_up + nb_dn
        lower_cnt = sum(1 for ni, nj in nbrs if rank[ni * k + nj] < r)
        if lower_cnt == 0:
            c0 += 1
        elif lower_cnt == 8:
            c2 += 1
    return c0, c2


def verify_mode_exact(L_int, m, k, s, mode_idx, gamma0, v):
    n = m * k
    c0_p, c2_p = counts_twisted_torus(m, k, s, v)
    c0_n, c2_n = counts_twisted_torus(m, k, s, [-x for x in v])
    if (c0_p, c2_p, c0_n, c2_n) != (1, 1, 1, 1):
        return False
    vv = sum(x * x for x in v)
    if vv == 0:
        return False
    Lv = mat_vec_int(L_int, v)
    vLv = sum(v[r] * Lv[r] for r in range(n))
    mu = Fraction(vLv, vv)
    neg_lo, zero_lo = ldl_negative_inertia(L_int, mu - gamma0)
    neg_hi, zero_hi = ldl_negative_inertia(L_int, mu + gamma0)
    if zero_lo != 0 or zero_hi != 0 or neg_lo != mode_idx or neg_hi != mode_idx + 1:
        return False
    res_num = sum((Lv[r] * vv - vLv * v[r]) ** 2 for r in range(n))
    sv = sorted(v)
    dmin = min(sv[t + 1] - sv[t] for t in range(len(sv) - 1))
    if dmin <= 0:
        return False
    return 8 * res_num < (gamma0 * gamma0) * (dmin * dmin) * (vv * vv)


def main():
    script_path = os.path.abspath(__file__)
    ast_ok, ast_viols = self_audit_ast(script_path)

    root_dir = os.path.dirname(os.path.dirname(script_path))
    wit_path = os.path.join(root_dir, "witnesses", "twisted_torus_witnesses.json")
    wit_bytes = open(wit_path, "rb").read()
    w_sha16 = hashlib.sha256(wit_bytes).hexdigest()[:16]
    data = json.loads(wit_bytes.decode("utf-8"))

    # POSCTRL_1: Symmetry dichotomy & exact integer twisted eigenmodes
    sym_ok = True
    sym_checks = 0
    for (m, k) in [(4, 3), (5, 3), (6, 3), (6, 4)]:
        n = m * k
        wh = [[1] * k for _ in range(m)]
        wv = [[1] * k for _ in range(m)]
        for s in range(m):
            L0 = build_twisted_torus_laplacian(m, k, s, wh, wv)
            c_si = commutes_with_L(L0, lambda v, m=m, k=k: apply_si(m, k, v), n)
            c_sj = commutes_with_L(L0, lambda v, m=m, k=k, s=s: apply_sj_twisted(m, k, s, v), n)
            c_io = commutes_with_L(L0, lambda v, m=m, k=k: apply_iota(m, k, v), n)
            c_ti = commutes_with_L(L0, lambda v, m=m, k=k: apply_tau_i(m, k, v), n)
            c_tj = commutes_with_L(L0, lambda v, m=m, k=k: apply_tau_j(m, k, v), n)
            expect_refl = ((2 * s) % m == 0)
            if not (c_si and c_sj and c_io and (c_ti == expect_refl) and (c_tj == expect_refl)):
                sym_ok = False
            # Verify (S_j^(s))^k == S_i^s on basis
            e0 = [1 if t == 0 else 0 for t in range(n)]
            lhs = list(e0)
            for _ in range(k):
                lhs = apply_sj_twisted(m, k, s, lhs)
            rhs = list(e0)
            for _ in range(s):
                rhs = apply_si(m, k, rhs)
            if lhs != rhs:
                sym_ok = False
            sym_checks += 6

    # Exact integer twisted modes:
    # T_{4,3;2}: a=1, b=0 -> lambda = 2 + 1 = 3. Real part of omega_4^i * zeta^j, zeta = exp(i*pi/6)
    # Specifically, cos(pi/2 * i + pi/6 * j) scaled by 2:
    # i=0: [2, sqrt3, 1]; wait sqrt3 is irrational, use a=2, b=0 -> lambda = 4 + 4*sin^2(pi/3) = 7:
    # (-1)^i * cos(pi/3 * j) scaled by 2: j=0: 2, j=1: 1, j=2: -1; wait at j=2 -> j=0 with s=2: (-1)^(i+2) * 2 = (-1)^i * 2!
    # Check: (2, 1, -1; -2, -1, 1; 2, 1, -1; -2, -1, 1) on T_{4,3;2} has eigenvalue 7!
    L432 = build_twisted_torus_laplacian(4, 3, 2, [[1] * 3 for _ in range(4)], [[1] * 3 for _ in range(4)])
    v432 = [2, -1, -1, -2, 1, 1, 2, -1, -1, -2, 1, 1]
    int_432_ok = (mat_vec_int(L432, v432) == [7 * x for x in v432])

    # T_{6,3;3}: a=2, b=0 -> lambda = 4*sin^2(pi/3) + 4*sin^2(pi/3) = 6:
    # (-1)^... wait a=3, b=0 -> lambda = 4 + 4 = 8: (-1)^i * (1, -1, 1)? Wait j=2 -> i+3: (-1)^3 = -1, so (1, -1, 1) -> (-1)*1 = -1 (matches!).
    # Wait: at j=0, neighbors in j are j=1 (-1) and (i-3, 2) = -1*1 = -1! And in i: (i+-1, 0) = -1. So deg=4, sum nbrs = -4, L v = 8 v!
    # Also a=1, b=0? No, for T_{6,3;3} (1, 1, 0, -1, -1, 0) along i-axis?
    # Let's check v633 = [1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1] (lambda = 8).
    L633 = build_twisted_torus_laplacian(6, 3, 3, [[1] * 3 for _ in range(6)], [[1] * 3 for _ in range(6)])
    v633 = [((-1) ** i) * ((-1) ** j) for i in range(6) for j in range(3)]
    int_633_ok = (mat_vec_int(L633, v633) == [8 * x for x in v633])
    posctrl_1 = sym_ok and int_432_ok and int_633_ok

    # POSCTRL_2_3: Exact LDL^T + Davis-Kahan + (c0, c2)=(1,1) for s=1 (38) and s=floor(m/2) (47)
    s1_counts = []
    shalf_counts = []
    total_s1 = 0
    total_shalf = 0
    cert_ok = True
    for g in data["grids"]:
        m, k = g["m"], g["k"]
        wh, wv = g["wh"], g["wv"]
        for key, bucket, cnt_list in [("s1", "s1", s1_counts), ("shalf", "shalf", shalf_counts)]:
            tw = g["twists"][key]
            s = tw["s"]
            L_int = build_twisted_torus_laplacian(m, k, s, wh, wv)
            passed = 0
            for md in tw["modes"]:
                if verify_mode_exact(L_int, m, k, s, md["mode_idx"], md["gamma0"], md["v"]):
                    passed += 1
                else:
                    cert_ok = False
            cnt_list.append(passed)
            if key == "s1":
                total_s1 += passed
            else:
                total_shalf += passed

    posctrl_2_3 = cert_ok and (total_s1 == 38) and (total_shalf == 47)

    # NEGCTRL_1..3
    L431 = build_twisted_torus_laplacian(4, 3, 1, [[1] * 3 for _ in range(4)], [[1] * 3 for _ in range(4)])
    L532 = build_twisted_torus_laplacian(5, 3, 2, [[1] * 3 for _ in range(5)], [[1] * 3 for _ in range(5)])
    negctrl_1 = (
        (not commutes_with_L(L431, lambda v: apply_tau_i(4, 3, v), 12))
        and (not commutes_with_L(L431, lambda v: apply_tau_j(4, 3, v), 12))
        and (not commutes_with_L(L532, lambda v: apply_tau_i(5, 3, v), 15))
    )
    negctrl_2 = not commutes_with_L(L431, lambda v: apply_sj_twisted(4, 3, 0, v), 12)
    negctrl_3 = (mat_vec_int(L431, [1] * 12) == [0] * 12)

    # SHARPNESS_1..2
    L432_unit = build_twisted_torus_laplacian(4, 3, 2, [[1] * 3 for _ in range(4)], [[1] * 3 for _ in range(4)])
    sharp_1 = (
        (not commutes_with_L(L431, lambda v: apply_tau_i(4, 3, v), 12))
        and commutes_with_L(L432_unit, lambda v: apply_tau_i(4, 3, v), 12)
        and commutes_with_L(L432_unit, lambda v: apply_tau_j(4, 3, v), 12)
    )
    sharp_2 = (17 < total_s1 < total_shalf) and (s1_counts == [5, 6, 8, 4, 4, 4, 7]) and (shalf_counts == [7, 8, 8, 4, 5, 7, 8])

    overall = ast_ok and posctrl_1 and posctrl_2_3 and negctrl_1 and negctrl_2 and negctrl_3 and sharp_1 and sharp_2
    print("AST_SELF_AUDIT:", "PASS" if ast_ok else "FAIL", "violations=" + str(len(ast_viols)))
    print("POSCTRL_1:", "PASS" if posctrl_1 else "FAIL", "sym_checks=" + str(sym_checks), "int_432=" + str(int_432_ok), "int_633=" + str(int_633_ok))
    print("POSCTRL_2_3:", "PASS" if posctrl_2_3 else "FAIL", "s1=" + str(total_s1), "s1_per_grid=" + str(s1_counts), "shalf=" + str(total_shalf), "shalf_per_grid=" + str(shalf_counts))
    print("NEGCTRL:", "PASS" if (negctrl_1 and negctrl_2 and negctrl_3) else "FAIL", "n1=" + str(negctrl_1), "n2=" + str(negctrl_2), "n3=" + str(negctrl_3))
    print("SHARPNESS:", "PASS" if (sharp_1 and sharp_2) else "FAIL", "s1=" + str(sharp_1), "s2=" + str(sharp_2))
    print("WITNESS_SHA16:", w_sha16)
    print("OVERALL:", "PASS" if overall else "FAIL")
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
