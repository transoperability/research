import ast
import hashlib
import sys
from math import gcd
from pathlib import Path


def v2(val):
    if val == 0:
        return 999
    cnt = 0
    while (val & 1) == 0:
        val >>= 1
        cnt += 1
    return cnt


def popcount(x):
    return bin(x).count("1")


def gf2_rank(rows, ncols):
    work = [r for r in rows if r != 0]
    rank = 0
    for col in range(ncols):
        piv = -1
        for i in range(rank, len(work)):
            if (work[i] >> col) & 1:
                piv = i
                break
        if piv < 0:
            continue
        work[rank], work[piv] = work[piv], work[rank]
        p = work[rank]
        for i in range(len(work)):
            if i != rank and ((work[i] >> col) & 1):
                work[i] ^= p
        rank += 1
    return rank


def build_rotated_twisted_toric(d1, d2, s):
    n = d1 * d2

    def idx(r, c):
        q, r0 = divmod(r, d1)
        c0 = (c - q * s) % d2
        return r0 * d2 + c0

    x_gens = []
    z_gens = []
    for r in range(d1):
        for c in range(d2):
            m = (
                (1 << idx(r, c))
                ^ (1 << idx(r + 1, c))
                ^ (1 << idx(r, c + 1))
                ^ (1 << idx(r + 1, c + 1))
            )
            if ((r + c) & 1) == 0:
                x_gens.append(m)
            else:
                z_gens.append(m)
    return n, x_gens, z_gens, idx


def analyze_basis(n, x_gens, z_gens, q_type):
    s_rows = [xm for xm in x_gens] + [zm << n for zm in z_gens]
    dim_s = gf2_rank(s_rows, 2 * n)

    qx = 0
    qz = 0
    for i, ch in enumerate(q_type):
        if ch == "X" or ch == "Y":
            qx |= 1 << i
        if ch == "Z" or ch == "Y":
            qz |= 1 << i
    q_symp = qx | (qz << n)
    q_in_s = gf2_rank(s_rows + [q_symp], 2 * n) == dim_s

    phi_rows = []
    l_in_n = True
    for g in s_rows:
        gx = g & ((1 << n) - 1)
        gz = g >> n
        phi = 0
        for i in range(n):
            xi = (gx >> i) & 1
            zi = (gz >> i) & 1
            if q_type[i] == "X":
                bit = zi
            elif q_type[i] == "Z":
                bit = xi
            else:
                bit = xi ^ zi
            if bit:
                phi |= 1 << i
        if (popcount(phi) & 1) != 0:
            l_in_n = False
        phi_rows.append(phi)

    rk_phi = gf2_rank(phi_rows, n)
    dim_s_cap = dim_s - rk_phi
    return dim_s, dim_s_cap, l_in_n, q_in_s


def enumerate_normalizer_cap(d1, d2, s, q_type):
    n, x_gens, z_gens, _ = build_rotated_twisted_toric(d1, d2, s)
    s_rows = [xm for xm in x_gens] + [zm << n for zm in z_gens]
    fq_vecs = []
    for i, ch in enumerate(q_type):
        if ch == "X":
            fq_vecs.append(1 << i)
        elif ch == "Z":
            fq_vecs.append(1 << (n + i))
        else:
            fq_vecs.append((1 << i) | (1 << (n + i)))
    n_cap_count = 0
    for mask in range(1 << n):
        px = 0
        pz = 0
        for i in range(n):
            if (mask >> i) & 1:
                v = fq_vecs[i]
                px ^= v & ((1 << n) - 1)
                pz ^= v >> n
        commutes = True
        for g in s_rows:
            gx = g & ((1 << n) - 1)
            gz = g >> n
            symp = popcount(px & gz) ^ popcount(pz & gx)
            if (symp & 1) != 0:
                commutes = False
                break
        if commutes:
            n_cap_count += 1
    return n_cap_count


def basis_diag_y(d1, d2):
    return ["Y" if ((r + c) & 1) == 0 else "X" for r in range(d1) for c in range(d2)]


def basis_diag_y_xor_rows(d1, d2, rows):
    row_set = set(rows)
    return [
        "Y" if (((r + c) & 1) == 0) ^ (r in row_set) else "X"
        for r in range(d1)
        for c in range(d2)
    ]


def basis_col_y_xor_r0(d1, d2):
    return [
        "Y" if ((c & 1) == 0) ^ (r == 0) else "X"
        for r in range(d1)
        for c in range(d2)
    ]


def basis_diag_y_xor_r0_d0(d1, d2, s):
    gm = gcd(d2, d1 - s)
    return [
        "Y" if (((r + c) & 1) == 0) ^ (r == 0) ^ (((c - r) % gm) == 0) else "X"
        for r in range(d1)
        for c in range(d2)
    ]


def run_ast_audit(path):
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = 0
    divs = 0
    asserts = 0
    trys = 0
    dyn_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Try):
            trys += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec", "__import__"):
                dyn_calls += 1
    script_sha16 = hashlib.sha256(src.encode("utf-8")).hexdigest()[:16]
    return floats, divs, asserts, trys, dyn_calls, script_sha16


def main():
    script_path = Path(__file__).resolve()
    floats, divs, asserts, trys, dyn_calls, script_sha16 = run_ast_audit(script_path)

    total_lattices = 0
    comm_ok = 0
    x_ok = 0
    y_ok = 0
    diag_ok = 0
    d10_tot = 0
    d10_ok = 0
    univ_ok = 0
    failures = 0

    for d1 in range(2, 13):
        for d2 in range(2, 13, 2):
            for s in range(d2):
                if ((d1 + s) & 1) != 0:
                    continue
                total_lattices += 1
                n, x_gens, z_gens, _ = build_rotated_twisted_toric(d1, d2, s)

                all_comm = True
                for xm in x_gens:
                    for zm in z_gens:
                        if (popcount(xm & zm) & 1) != 0:
                            all_comm = False
                            break
                    if not all_comm:
                        break
                if all_comm:
                    comm_ok += 1
                else:
                    failures += 1

                # Theorem 1(a): Pure-CSS X^n
                dim_s, cap_x, lin_x, qins_x = analyze_basis(n, x_gens, z_gens, ["X"] * n)
                half_n, rem_n = divmod(n, 2)
                pred_qins_x = (d1 & 1) == 0
                if (
                    rem_n == 0
                    and dim_s == n - 2
                    and lin_x
                    and cap_x == half_n - 1
                    and qins_x == pred_qins_x
                ):
                    x_ok += 1
                else:
                    failures += 1

                # Theorem 1(b): Uniform Y^n
                _, cap_y, lin_y, qins_y = analyze_basis(n, x_gens, z_gens, ["Y"] * n)
                v2_ge = 1 if v2(s) >= v2(d2) else 0
                pred_cap_y = d1 + gcd(d2, s) - 2 - v2_ge
                if lin_y and cap_y == pred_cap_y and qins_y == pred_qins_x:
                    y_ok += 1
                else:
                    failures += 1

                # Theorem 2: q_diag R*=1 iff gcd(d2, d1 - s) == 2
                q_diag = basis_diag_y(d1, d2)
                _, cap_d, lin_d, qins_d = analyze_basis(n, x_gens, z_gens, q_diag)
                r1_diag = lin_d and not qins_d and cap_d == 0
                gm = gcd(d2, d1 - s)
                if lin_d and (r1_diag == (gm == 2)):
                    diag_ok += 1
                else:
                    failures += 1

                # Theorem 3(a): 2-basis {q_diag, q_diag^(0)} for d2 <= 10 (d1 <= 11)
                q_r0 = basis_diag_y_xor_rows(d1, d2, (0,))
                _, cap_r0, lin_r0, qins_r0 = analyze_basis(n, x_gens, z_gens, q_r0)
                r1_r0 = lin_r0 and not qins_r0 and cap_r0 == 0
                if d1 <= 11 and d2 <= 10:
                    d10_tot += 1
                    if r1_diag or r1_r0:
                        d10_ok += 1
                    else:
                        failures += 1

                # Theorem 3(b): 6-basis atlas across all 231 lattices (2 <= d1, d2 <= 12)
                found = r1_diag or r1_r0
                if not found:
                    cands = [
                        basis_diag_y_xor_rows(d1, d2, (0, 1)),
                        basis_diag_y_xor_rows(d1, d2, (0, 1, 2)),
                        basis_col_y_xor_r0(d1, d2),
                        basis_diag_y_xor_r0_d0(d1, d2, s),
                    ]
                    for qc in cands:
                        _, cap_c, lin_c, qins_c = analyze_basis(n, x_gens, z_gens, qc)
                        if lin_c and not qins_c and cap_c == 0:
                            found = True
                            break
                if found:
                    univ_ok += 1
                else:
                    failures += 1

    # Positive controls (POSCTRL >= 3)
    pos_controls = 0
    for (d1, d2, s) in [(2, 2, 0), (3, 4, 1), (4, 6, 2)]:
        n, xg, zg, _ = build_rotated_twisted_toric(d1, d2, s)
        _, cap, lin, qins = analyze_basis(n, xg, zg, basis_diag_y(d1, d2))
        if lin and not qins and cap == 0:
            pos_controls += 1
        else:
            failures += 1

    # Small normalizer enumeration exact check
    enum_220 = enumerate_normalizer_cap(2, 2, 0, basis_diag_y(2, 2))
    enum_321 = enumerate_normalizer_cap(3, 2, 1, basis_diag_y(3, 2))
    if enum_220 != 4 or enum_321 != 4:
        failures += 1

    # Negative controls (NEGATIVE_CONTROL >= 3)
    neg_rejected = 0
    # 1. Pure-CSS X^n fails on (2,2;0) with dim=1, q in S
    n1, xg1, zg1, _ = build_rotated_twisted_toric(2, 2, 0)
    _, cap1, lin1, qins1 = analyze_basis(n1, xg1, zg1, ["X"] * n1)
    if lin1 and qins1 and cap1 == 1:
        neg_rejected += 1
    else:
        failures += 1

    # 2. Pure-CSS X^n fails on (3,4;1) with dim=5, q not in S
    n2, xg2, zg2, _ = build_rotated_twisted_toric(3, 4, 1)
    _, cap2, lin2, qins2 = analyze_basis(n2, xg2, zg2, ["X"] * n2)
    if lin2 and not qins2 and cap2 == 5:
        neg_rejected += 1
    else:
        failures += 1

    # 3. Uniform Y^n fails on (3,4;1) with dim=2, q not in S
    _, cap3, lin3, qins3 = analyze_basis(n2, xg2, zg2, ["Y"] * n2)
    if lin3 and not qins3 and cap3 == 2:
        neg_rejected += 1
    else:
        failures += 1

    # 4. q_diag fails on (4,4;0) (g_-=4) with dim=2, q in S
    n4, xg4, zg4, _ = build_rotated_twisted_toric(4, 4, 0)
    _, cap4, lin4, qins4 = analyze_basis(n4, xg4, zg4, basis_diag_y(4, 4))
    if lin4 and qins4 and cap4 == 2:
        neg_rejected += 1
    else:
        failures += 1

    # Sharpness controls (SHARPNESS >= 2)
    sharpness_ok = 0
    # 1. 2-adic jump in Y^n: (4,8;0) [v2(s)>=v2(d2), dim=9] vs (4,8;2) [v2(s)<v2(d2), dim=4]
    n48, xg480, zg480, _ = build_rotated_twisted_toric(4, 8, 0)
    _, xg482, zg482, _ = build_rotated_twisted_toric(4, 8, 2)
    _, cap_480, _, qins_480 = analyze_basis(n48, xg480, zg480, ["Y"] * n48)
    _, cap_482, _, qins_482 = analyze_basis(n48, xg482, zg482, ["Y"] * n48)
    if qins_480 and cap_480 == 9 and qins_482 and cap_482 == 4:
        sharpness_ok += 1
    else:
        failures += 1

    # 2. d2=12 counterexample for 2-basis: (6,12;0) fails q_diag^(0) (dim=2, q in S) while q_col^(0) passes
    n612, xg612, zg612, _ = build_rotated_twisted_toric(6, 12, 0)
    _, cap_r0_612, _, qins_r0_612 = analyze_basis(n612, xg612, zg612, basis_diag_y_xor_rows(6, 12, (0,)))
    _, cap_c0_612, lin_c0_612, qins_c0_612 = analyze_basis(n612, xg612, zg612, basis_col_y_xor_r0(6, 12))
    if qins_r0_612 and cap_r0_612 == 2 and lin_c0_612 and not qins_c0_612 and cap_c0_612 == 0:
        sharpness_ok += 1
    else:
        failures += 1

    ast_ok = (floats == 0 and divs == 0 and asserts == 0 and trys == 0 and dyn_calls == 0)
    if not ast_ok:
        failures += 1

    print(
        f"ROTATED_TWISTED_TORIC_PASS lattices={total_lattices} comm={comm_ok}/{total_lattices} "
        f"x_css={x_ok}/{total_lattices} uniform_y={y_ok}/{total_lattices} "
        f"diag_iff={diag_ok}/{total_lattices} d10_2basis={d10_ok}/{d10_tot} "
        f"universal_r1={univ_ok}/{total_lattices} "
        f"enum=[220:{enum_220},321:{enum_321}] "
        f"pos_ctrl={pos_controls} neg_ctrl={neg_rejected} sharpness={sharpness_ok} "
        f"ast_zeros=({floats},{divs},{asserts},{trys},{dyn_calls}) "
        f"sha16={script_sha16} failures={failures}"
    )
    if failures != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
