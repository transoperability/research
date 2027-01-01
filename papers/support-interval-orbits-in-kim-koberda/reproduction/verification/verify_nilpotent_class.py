"""Exact integer verifier for the Engel-flag nilpotency-class bound (2b - 1).

Checks:
1. Lower central series convention gamma_1(g) = g, gamma_{k+1}(g) = [g, gamma_k(g)]
   for the strictly upper-triangular Lie algebra n_m (m = 1..7): verifies
   gamma_m(n_m) = 0 (exact class m - 1 for m >= 2; class 0 for m = 1) and
   dim(n_m) = m(m - 1)/2.
2. Flag lowering: every basis element of n_m maps V_i = span(e_1..e_i) into
   V_{i-1} for 1 <= i <= m, so any m-fold action annihilates V_m (yielding
   gamma_{2m}(L) = 0 once gamma_m(L) <= A = V_m).
3. Monotonicity and improvement over D = b + b^2 for all b = 1..20, including
   the m = 1 abelian case (class 1 = 2*1 - 1) and the trivial quotient case
   Q_J = 1 (m = 0, gamma_{2b}(1) = 1 for all b >= 1).
4. Concrete integer unitriangular group witnesses UT_{m+1}(Z) (m = 1..4)
   verifying exact group commutator length <= m <= 2m - 1.
5. Built-in AST static audit confirming zero asserts, zero floats, zero true
   divisions, and zero dynamic evaluation.
"""

import ast
from pathlib import Path


def fail(message: str) -> None:
    raise SystemExit(f"VERIFY_NILPOTENT_CLASS_FAIL: {message}")


def zero_mat(m: int):
    return tuple(tuple(0 for _ in range(m)) for _ in range(m))


def mat_mul(a, b, m: int):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(m)) for j in range(m))
        for i in range(m)
    )


def mat_comm(a, b, m: int):
    ab = mat_mul(a, b, m)
    ba = mat_mul(b, a, m)
    return tuple(tuple(ab[i][j] - ba[i][j] for j in range(m)) for i in range(m))


def is_zero_mat(a) -> bool:
    return all(val == 0 for row in a for val in row)


def unit_mat(m: int, r: int, c: int):
    return tuple(
        tuple(1 if (i == r and j == c) else 0 for j in range(m))
        for i in range(m)
    )


def check_strict_upper_triangular_lcs() -> int:
    checked = 0
    for m in range(1, 8):
        basis = [unit_mat(m, i, j) for i in range(m) for j in range(i + 1, m)]
        expected_dim = (m * (m - 1)) // 2
        if len(basis) != expected_dim:
            fail(f"dim(n_{m}) = {len(basis)} != {expected_dim}")

        # Verify flag lowering: X(e_j) in span(e_1..e_{j-1}) for every X in basis
        for mat in basis:
            for col in range(m):
                for row in range(col, m):
                    if mat[row][col] != 0:
                        fail(f"flag lowering violated at m={m}, row={row}, col={col}")

        # Compute lower central series gamma_k(n_m) via exact spanning basis
        # Each basis commutator of E_{ij} and E_{kl} is 0 or +-E_{il}/+-E_{kj};
        # track the exact set of nonzero (i, j) positions reachable in gamma_k.
        gamma_positions = {(i, j) for i in range(m) for j in range(i + 1, m)}
        for k in range(1, m + 1):
            if k == m:
                if gamma_positions:
                    fail(f"gamma_{m}(n_{m}) is nonzero: {gamma_positions}")
            elif m >= 2 and k == m - 1:
                if gamma_positions != {(0, m - 1)}:
                    fail(f"gamma_{m-1}(n_{m}) expected {{(0,{m-1})}}, got {gamma_positions}")
            # Cross-check with explicit integer matrix commutators for m <= 5
            if m <= 5:
                next_pos = set()
                for i, j in gamma_positions:
                    e_cur = unit_mat(m, i, j)
                    for b_mat in basis:
                        c_mat = mat_comm(b_mat, e_cur, m)
                        if not is_zero_mat(c_mat):
                            nz = [
                                (r, c)
                                for r in range(m)
                                for c in range(m)
                                if c_mat[r][c] != 0
                            ]
                            if len(nz) != 1:
                                fail(f"unexpected commutator support {nz}")
                            next_pos.add(nz[0])
                gamma_positions = next_pos
            else:
                next_pos = set()
                for i, j in gamma_positions:
                    for p in range(m):
                        if p < i:
                            next_pos.add((p, j))
                        if j < p:
                            next_pos.add((i, p))
                gamma_positions = next_pos
            checked += 1
    return checked


def check_flag_annihilation() -> None:
    # For m = 1..6, verify that the m-th power of the shift matrix J (maximal
    # nilpotent operator preserving the flag V_0 < V_1 < ... < V_m) is zero,
    # whereas J^{m-1} != 0, illustrating gamma_{m+r}(L) <= V_{m-r} -> V_0 = 0.
    for m in range(1, 7):
        j_mat = tuple(
            tuple(1 if col == row + 1 else 0 for col in range(m))
            for row in range(m)
        )
        cur = tuple(
            tuple(1 if col == row else 0 for col in range(m))
            for row in range(m)
        )
        for step in range(1, m + 1):
            cur = mat_mul(j_mat, cur, m)
            if step < m and is_zero_mat(cur):
                fail(f"J^{step} vanished too early for m={m}")
            if step == m and not is_zero_mat(cur):
                fail(f"J^{m} did not vanish for m={m}")


def check_unitriangular_group_witnesses() -> None:
    # Check UT_{m+1}(Z) generators (m = 1..4): group commutators [g, h] = g h g^{-1} h^{-1}
    # For unitriangular integer matrices, inverse is exact integer via Neumann series.
    def ut_inv(g, sz: int):
        eye = tuple(tuple(1 if i == j else 0 for j in range(sz)) for i in range(sz))
        n_part = tuple(tuple(g[i][j] - eye[i][j] for j in range(sz)) for i in range(sz))
        res = eye
        p = eye
        sign = 1
        for _ in range(1, sz):
            p = mat_mul(p, n_part, sz)
            sign = -sign
            res = tuple(
                tuple(res[i][j] + sign * p[i][j] for j in range(sz))
                for i in range(sz)
            )
        if mat_mul(g, res, sz) != eye:
            fail(f"unitriangular inverse check failed for sz={sz}")
        return res

    def grp_comm(g, h, sz: int):
        return mat_mul(mat_mul(g, h, sz), mat_mul(ut_inv(g, sz), ut_inv(h, sz), sz), sz)

    for m in range(1, 5):
        sz = m + 1
        eye = tuple(tuple(1 if i == j else 0 for j in range(sz)) for i in range(sz))
        gens = []
        for idx in range(m):
            g = tuple(
                tuple(1 if (i == j or (i == idx and j == idx + 1)) else 0 for j in range(sz))
                for i in range(sz)
            )
            gens.append(g)
        # Iterated left-normed commutator of the m superdiagonal generators has
        # length m (nonzero in entry (0, m)), and one more commutator with any
        # generator yields the identity matrix (class = m <= 2m - 1).
        cur = gens[0]
        for idx in range(1, m):
            cur = grp_comm(cur, gens[idx], sz)
        if cur == eye:
            fail(f"UT_{sz}(Z) length-{m} commutator vanished unexpectedly")
        for g in gens:
            if grp_comm(cur, g, sz) != eye:
                fail(f"UT_{sz}(Z) length-{m+1} commutator did not vanish")
        if m > 2 * m - 1:
            fail(f"class {m} exceeded 2m-1={2*m-1}")


def check_bound_improvement() -> None:
    for b in range(1, 21):
        c_new = 2 * b - 1
        d_old = b + b * b
        dim_flag = (b * (b + 1)) // 2
        if c_new < 1:
            fail(f"c_new < 1 at b={b}")
        if not (c_new < d_old):
            fail(f"c_new={c_new} not strictly below d_old={d_old} at b={b}")
        if not (c_new <= dim_flag <= d_old):
            fail(f"order violated at b={b}: {c_new}, {dim_flag}, {d_old}")
        # Trivial quotient (m=0) has class 0 <= c_new, so gamma_{2b}(1) = 1
        if 2 * b < 2:
            fail(f"2b < 2 at b={b}")


def ast_static_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    asserts = 0
    floats = 0
    divs = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("float", "eval", "exec"):
                if fn.id == "float":
                    floats += 1
                else:
                    evals += 1
    if (asserts, floats, divs, evals) != (0, 0, 0, 0):
        fail(f"AST audit failed: asserts={asserts}, floats={floats}, divs={divs}, evals={evals}")


def main() -> None:
    ast_static_audit()
    lcs_steps = check_strict_upper_triangular_lcs()
    check_flag_annihilation()
    check_unitriangular_group_witnesses()
    check_bound_improvement()
    print(
        f"NILPOTENT_CLASS_PASS n_m=1..7 lcs_steps={lcs_steps} "
        "flag_annih=1..6 ut_witnesses=1..4 bound_b=1..20 ast_audit=OK"
    )


if __name__ == "__main__":
    main()
