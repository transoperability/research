import json
from fractions import Fraction
from itertools import product
from pathlib import Path

def det_mat(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = [row[:] for row in M]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        det *= A[col][col]
        pv = A[col][col]
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] / pv
                for c in range(col, n):
                    A[r][c] -= fac * A[col][c]
    return det

def mixed_minor_signs(block, column, row):
    """Test all mixed principal minors for a cycle block with zero diagonal."""
    return all(det_mat([[block[i][i], column[i]], [row[i], 1]]) >= 0
               for i in range(len(block)))


def check_4cycle_k4():
    positions = range(4)
    cycle = [[Fraction(j == (i + 1) % 4) for j in positions] for i in positions]
    inverse = list(zip(*cycle))
    determinant = det_mat(cycle)
    passed = int(determinant == -1)
    total = 1

    for mask in range(1, 1 << len(positions)):
        negative = [i for i in positions if mask & (1 << i)]
        allowed = [u for u in positions if all((u - i) % 4 in (0, 2, 3) for i in negative)]
        row = [-int(i in negative) for i in positions]
        pivot_row = [sum(row[j] * inverse[j][i] for j in positions) for i in positions]
        for signs in product((-1, 0, 1), repeat=len(allowed)):
            if not any(signs):
                continue
            column = [0] * len(positions)
            for i, sign in zip(allowed, signs):
                column[i] = sign
            pivot_column = [-sum(inverse[i][j] * column[j] for j in positions) for i in positions]
            if mixed_minor_signs(cycle, column, row) and mixed_minor_signs(inverse, pivot_column, pivot_row):
                has_assignment = True
                break
        else:
            has_assignment = False

        opposite = len(negative) == 2 and negative[1] - negative[0] == 2
        expected_assignment = len(negative) <= 2 and not opposite
        passed += int(has_assignment == expected_assignment)
        total += 1

    summary = f"{passed}/{total} PASS"
    computed = {"m": 4, "k_plus": 4, "subsets_checked": total - 1, "det_B": int(determinant), "summary": summary}
    witness = Path(__file__).resolve().parents[1] / "witnesses" / "stone_m4_witnesses.json"
    with witness.open(encoding="utf-8") as file:
        recorded = json.load(file)
    if computed != recorded:
        print(f"FAIL: computed values differ from {witness.name}")
    if passed != total or computed != recorded:
        print(f"SUMMARY: {passed}/{total} checks passed; verification failed")
        return 1
    print(f"SUMMARY: {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(check_4cycle_k4())
