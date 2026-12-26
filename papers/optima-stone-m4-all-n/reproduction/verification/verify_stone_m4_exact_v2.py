"""Pure-integer verifier for signed cycle 2x2-minor sign laws and m=4 classification."""

from itertools import product
import sys


def det_bareiss_int(matrix):
    """Exact integer determinant via Bareiss algorithm (no division needed for signed permutations,
    but uses exact integer floor division // only when pivot divides; for general matrices we use
    exact cofactor expansion for small n <= 8 to avoid any division operator)."""
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    total = 0
    for c in range(n):
        val = matrix[0][c]
        if val == 0:
            continue
        sub = [row[:c] + row[c + 1:] for row in matrix[1:]]
        if (c & 1) == 0:
            total += val * det_bareiss_int(sub)
        else:
            total -= val * det_bareiss_int(sub)
    return total


def build_signed_cycle(edge_signs):
    m = len(edge_signs)
    mat = [[0] * m for _ in range(m)]
    for i in range(m):
        mat[i][(i + 1) % m] = edge_signs[i]
    return mat


def mat_mul(A, B):
    m = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(m)] for i in range(m)]


def mat_transpose(A):
    m = len(A)
    return [[A[j][i] for j in range(m)] for i in range(m)]


def minor_signs_pass(B_inv, c, r):
    """Check -c_i r_i >= 0 and (-B^{-1}c)_j (r B^{-1})_j >= 0 for all i, j in Z_m."""
    m = len(B_inv)
    c_piv = [-sum(B_inv[i][j] * c[j] for j in range(m)) for i in range(m)]
    r_piv = [sum(r[j] * B_inv[j][i] for j in range(m)) for i in range(m)]
    pre_ok = all(-c[i] * r[i] >= 0 for i in range(m))
    post_ok = all(-c_piv[j] * r_piv[j] >= 0 for j in range(m))
    return pre_ok and post_ok


def check_all():
    checks = 0
    fails = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    # 1. Signed 4-cycle classification (all 4 det(B)=-1 sign classes across all 15 nonempty N_k)
    four_cycles = [
        ("k4_all_pos", (1, 1, 1, 1)),
        ("k0_all_neg", (-1, -1, -1, -1)),
        ("k2_adj", (1, 1, -1, -1)),
        ("k2_opp", (1, -1, 1, -1)),
    ]

    eye4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for name, sig in four_cycles:
        B = build_signed_cycle(sig)
        B_inv = mat_transpose(B)
        record(det_bareiss_int(B) == -1, f"{name}_det")
        record(mat_mul(B, B_inv) == eye4, f"{name}_inv")

        forced_zero_no_supp = []
        forced_zero_with_supp = []
        for mask in range(1, 16):
            neg = tuple(i for i in range(4) if (mask >> i) & 1)
            r = [-1 if i in neg else 0 for i in range(4)]
            allowed = [u for u in range(4) if all((u - i) % 4 in (0, 2, 3) for i in neg)]

            ex_no_supp = False
            for c in product((-1, 0, 1), repeat=4):
                if any(c) and minor_signs_pass(B_inv, c, r):
                    ex_no_supp = True
                    break
            if not ex_no_supp:
                forced_zero_no_supp.append(neg)

            ex_with_supp = False
            for signs in product((-1, 0, 1), repeat=len(allowed)):
                if not any(signs):
                    continue
                c = [0] * 4
                for idx, val in zip(allowed, signs):
                    c[idx] = val
                if minor_signs_pass(B_inv, c, r):
                    ex_with_supp = True
                    break
            if not ex_with_supp:
                forced_zero_with_supp.append(neg)

        if name in ("k4_all_pos", "k0_all_neg"):
            record(forced_zero_no_supp == [(0, 1, 2, 3)], f"{name}_no_supp_forced")
            # With Jacobi support {i, i-1, i-2}: opposite pairs (2) + triples (4) + full (1) = 7
            record(len(forced_zero_with_supp) == 7, f"{name}_with_supp_count")
        elif name == "k2_adj":
            # Adjacent (+,+,-,-) has sigma_0*sigma_1 = +1, sigma_2*sigma_3 = +1, others -1;
            # thus even for N_k={0,1,2,3}, c=(0,1,0,1) survives 2x2 minors alone
            record(forced_zero_no_supp == [], f"{name}_no_supp_forced")
            record(minor_signs_pass(B_inv, (0, 1, 0, 1), (-1, -1, -1, -1)), f"{name}_c0101_witness")
        elif name == "k2_opp":
            # Opposite (+,-,+,-) has sigma_i*sigma_{i+1} = -1 everywhere; c=(1,1,1,1) survives N_k={0,1,2,3}
            record(forced_zero_no_supp == [], f"{name}_no_supp_forced")
            record(minor_signs_pass(B_inv, (1, 1, 1, 1), (-1, -1, -1, -1)), f"{name}_c1111_witness")

    # 2. Higher even cycles m=6, m=8 (all-positive, det(B)=-1, step-2 vanishing law)
    for m in (6, 8):
        sig = (1,) * m
        B = build_signed_cycle(sig)
        B_inv = mat_transpose(B)
        eyem = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
        record(det_bareiss_int(B) == -1, f"m{m}_det")
        record(mat_mul(B, B_inv) == eyem, f"m{m}_inv")

        # For N_k = Z_m, no nonzero c in {-1,0,1}^m can survive 2x2 minors
        all_neg = (-1,) * m
        any_survives = False
        for i in range(m):
            # Test each unit coordinate e_i and -e_i (since 2x2 minors are coordinatewise decoupled)
            for sgn in (-1, 1):
                c = [0] * m
                c[i] = sgn
                if minor_signs_pass(B_inv, c, all_neg):
                    any_survives = True
        record(not any_survives, f"m{m}_all_neg_forces_zero")

        # Step-2 pair {0, 2}: c_0 must be 0, while c_1 = 1 survives (when r_1 = 0)
        r_02 = [-1 if i in (0, 2) else 0 for i in range(m)]
        c_pos0 = [1 if i == 0 else 0 for i in range(m)]
        c_neg0 = [-1 if i == 0 else 0 for i in range(m)]
        c_pos1 = [1 if i == 1 else 0 for i in range(m)]
        record(
            (not minor_signs_pass(B_inv, c_pos0, r_02))
            and (not minor_signs_pass(B_inv, c_neg0, r_02))
            and minor_signs_pass(B_inv, c_pos1, r_02),
            f"m{m}_step2_pair_0_2",
        )

    # 3. Baseline & obstruction checks (m=4, k_+=4)
    B4_inv = mat_transpose(build_signed_cycle((1, 1, 1, 1)))
    # Baseline: N_k={0,1} allows c=(1,0,0,0)
    record(minor_signs_pass(B4_inv, (1, 0, 0, 0), (-1, -1, 0, 0)), "baseline_adj_01")
    # Obstruction: N_k={0,2} rejects c=(1,0,0,0) and (-1,0,0,0)
    record(not minor_signs_pass(B4_inv, (1, 0, 0, 0), (-1, 0, -1, 0)), "obstruction_opp_pos")
    record(not minor_signs_pass(B4_inv, (-1, 0, 0, 0), (-1, 0, -1, 0)), "obstruction_opp_neg")
    # Obstruction: k+=2 opp (+,-,+,-) allows c=(1,1,1,1) on N_k={0,1,2,3}
    B4_opp_inv = mat_transpose(build_signed_cycle((1, -1, 1, -1)))
    record(minor_signs_pass(B4_opp_inv, (1, 1, 1, 1), (-1, -1, -1, -1)), "k2_opp_full_witness")

    print(
        f"STONE_M4_EXACT_V2_PASS checks={checks} fails={fails} "
        f"four_cycles=4 even_higher_orders=2"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(check_all())
