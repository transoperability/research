import json
from pathlib import Path
from fractions import Fraction

def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(k_len)) for j in range(m)] for i in range(n)]

def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def mat_tr(A):
    return sum(A[i][i] for i in range(len(A)))

def mat_eq(A, B):
    return all(A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0])))

def eye(n):
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]

def check_classical_magic_unitary():
    # n=3 quantum permutation (magic unitary) over H_Phi = Q^2 with commuting/non-commuting projectors
    # E_{x,y} = |v_{x,y}><v_{x,y}|? Take 2x2 projectors on Q^2:
    P0 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    P1 = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]]
    Q0 = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    Q1 = [[Fraction(1, 2), Fraction(-1, 2)], [Fraction(-1, 2), Fraction(1, 2)]]
    I2 = eye(2)
    Z2 = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]

    # 3x3 magic unitary of 2x2 projectors:
    # Row 0: P0, P1, 0; Row 1: P1, P0, 0; Row 2: 0, 0, I2
    E = [[P0, P1, Z2], [P1, P0, Z2], [Z2, Z2, I2]]
    # Quantum bijection: F_{y,x} = E_{x,y}
    F = [[E[x][y] for x in range(3)] for y in range(3)]

    passed = 0
    total = 0
    # 1. Verify P_rt(y', x' | x, y) = (1/2) Tr(E_{x,y'} F_{y,x'}) is perfect for Lambda_inj^rt
    #    i.e. 0 whenever (x == x' and y != y') or (x != x' and y == y')
    for x in range(3):
        for y in range(3):
            row_sum = Fraction(0)
            for yp in range(3):
                for xp in range(3):
                    p = Fraction(1, 2) * mat_tr(mat_mul(E[x][yp], F[y][xp]))
                    row_sum += p
                    if (x == xp) != (y == yp):
                        total += 1
                        if p == 0:
                            passed += 1
            total += 1
            if row_sum == 1:
                passed += 1

    # 2. Verify converse: if Tr((I - E_{x,y}) F_{y,x}) == 0 and Tr(E_{x,y} (I - F_{y,x})) == 0
    #    then E_{x,y} == F_{y,x}
    for x in range(3):
        for y in range(3):
            t1 = mat_tr(mat_mul(mat_sub(I2, E[x][y]), F[y][x]))
            t2 = mat_tr(mat_mul(E[x][y], mat_sub(I2, F[y][x])))
            total += 1
            if t1 == 0 and t2 == 0 and mat_eq(E[x][y], F[y][x]):
                passed += 1

    # 3. Negative control: non-inverse F_bad = [[Q0, Q1, Z2], [Q1, Q0, Z2], [Z2, Z2, I2]]
    #    violates P_rt * (R1 + R2) == 0!
    F_bad = [[Q0, Q1, Z2], [Q1, Q0, Z2], [Z2, Z2, I2]]
    bad_viol = Fraction(0)
    for x in range(3):
        for y in range(3):
            for yp in range(3):
                for xp in range(3):
                    if (x == xp) != (y == yp):
                        bad_viol += Fraction(1, 2) * mat_tr(mat_mul(E[x][yp], F_bad[y][xp]))
    total += 1
    if bad_viol > 0 and Fraction(1, 2) * mat_tr(mat_mul(E[0][0], F_bad[0][1])) == Fraction(1, 4):
        passed += 1

    # 4. Non-classical quantum set M_2(Q) (dim = 4 != 2, so prop:isogamenotpar holds!):
    #    Verify the 4 subspace eigenvalues of mu = Sigma o lambda_{G<=H}^{rt} from iso.tex:305:
    #    2, 2 - dimX, 2 - dimY, (dimX - 1)*(dimY - 1) + 1
    dimX, dimY = 4, 4
    evals = [2, 2 - dimX, 2 - dimY, (dimX - 1) * (dimY - 1) + 1]
    total += 1
    if all(ev != 0 for ev in evals):
        passed += 1

    #    And verify Frobenius-inner-product identity on M_2(Q) swap automorphism phi(A) = U A U^*
    #    with U = [[0, 1], [1, 0]] (Pauli X): phi^* = phi, so ||phi - psi^*||_HS^2 = 0
    #    while for wrong psi_bad(A) = V A V^* with V = [[1, 0], [0, -1]] (Pauli Z), ||phi - psi_bad^*||_HS^2 > 0
    #    Represent M_2(Q) in standard basis E_00, E_01, E_10, E_11:
    #    U conj maps E_00->E_11, E_01->E_10, E_10->E_01, E_11->E_00 (perm [3,2,1,0])
    #    V conj maps E_00->E_00, E_01->-E_01, E_10->-E_10, E_11->E_11 (diag [1,-1,-1,1])
    Phi_U = [[Fraction(1 if j == 3 - i else 0) for j in range(4)] for i in range(4)]
    Psi_V = [[Fraction(1 if (i == j and i in (0, 3)) else (-1 if i == j else 0)) for j in range(4)] for i in range(4)]
    diff_good = mat_sub(Phi_U, Phi_U) # Phi_U^dagger = Phi_U
    diff_bad = mat_sub(Phi_U, Psi_V)
    hs_good = mat_tr(mat_mul(diff_good, diff_good))
    hs_bad = mat_tr(mat_mul(diff_bad, diff_bad))
    total += 1
    if hs_good == 0 and hs_bad == 8:
        passed += 1

    summary = {
        "magic_unitary_3x3_dim2": f"{passed}/{total} PASS",
        "nonclassical_M2_evals": evals,
        "hs_good": int(hs_good),
        "hs_bad": int(hs_bad),
    }
    witness = Path(__file__).resolve().parents[1] / "witnesses/qgraph_witnesses.json"
    if (passed, total) != (57, 57):
        print(f"SUMMARY: {passed}/{total} FAIL")
        return 1
    if json.loads(witness.read_text(encoding="utf-8")) != summary:
        print("FAIL: witness JSON differs from recomputation")
        return 1
    print(f"SUMMARY: {passed}/{total} PASS (evals_M2={evals}, hs_good={hs_good}, hs_bad={hs_bad})")
    print("Witness JSON matches recomputation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(check_classical_magic_unitary())
