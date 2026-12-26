from fractions import Fraction

def solve_linear_fraction(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if M[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            raise ValueError("Singular matrix")
        M[col], M[pivot] = M[pivot], M[col]
        piv_val = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= piv_val
        for r in range(n):
            if r != col and M[r][col] != 0:
                factor = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= factor * M[col][j]
    return [M[i][n] for i in range(n)]

def exact_2d_switch_exit(b1, c1, b2, c2, b12, b21, N_cap, eps):
    """
    2-species (n1, n2) in {0..N_cap}^2, 2-state switch s in {A=0, B=1}, depth k=2:
      A -> B at rate eps*1, B -> A at rate 1 (at all (n1, n2))
      B -> exit at rate eps*1 from (0, 0)
      In B (s=1), expression transitions:
        n1 -> n1+1: rate 1 + b1*n1*(n1-1) + b12*n1*n2
        n1 -> n1-1: rate n1 + c1*n1*(n1-1) + eps*n1*(n1-1)*(n1-2)
        n2 -> n2+1: rate 1 + b2*n2*(n2-1) + b21*n1*n2
        n2 -> n2-1: rate n2 + c2*n2*(n2-1) + eps*n2*(n2-1)*(n2-2)
    """
    states = [(s, n1, n2) for s in (0, 1) for n1 in range(N_cap + 1) for n2 in range(N_cap + 1)]
    idx = {st: i for i, st in enumerate(states)}
    n = len(states)
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    b = [Fraction(-1) for _ in range(n)]

    for i, (s, n1, n2) in enumerate(states):
        diag = Fraction(0)
        if s == 0:
            r = eps * Fraction(1)
            A[i][idx[(1, n1, n2)]] += r
            diag -= r
        else:
            r_ba = Fraction(1)
            A[i][idx[(0, n1, n2)]] += r_ba
            diag -= r_ba
            if n1 == 0 and n2 == 0:
                r_ex = eps * Fraction(1)
                diag -= r_ex
            if n1 < N_cap:
                r = Fraction(1) + b1 * n1 * (n1 - 1) + b12 * n1 * n2
                A[i][idx[(1, n1 + 1, n2)]] += r
                diag -= r
            if n1 >= 1:
                r = Fraction(n1) + c1 * n1 * (n1 - 1) + eps * n1 * max(0, n1 - 1) * max(0, n1 - 2)
                A[i][idx[(1, n1 - 1, n2)]] += r
                diag -= r
            if n2 < N_cap:
                r = Fraction(1) + b2 * n2 * (n2 - 1) + b21 * n1 * n2
                A[i][idx[(1, n1, n2 + 1)]] += r
                diag -= r
            if n2 >= 1:
                r = Fraction(n2) + c2 * n2 * (n2 - 1) + eps * n2 * max(0, n2 - 1) * max(0, n2 - 2)
                A[i][idx[(1, n1, n2 - 1)]] += r
                diag -= r
        A[i][i] = diag
    h = solve_linear_fraction(A, b)
    return h[idx[(0, 0, 0)]]

def float_free_str(q):
    whole = q.numerator // q.denominator
    rem = (q.numerator % q.denominator) * 1000000 // q.denominator
    return f"{whole}.{rem:06d}"

def main():
    passed = 0
    total = 0
    # 1. Check algebraic identities across grid
    for d1 in (1, 2, 3):
        for d2 in (1, 2, 3):
            for b12 in (1, 2, 3):
                for b21 in (1, 2, 3):
                    det = d1 * d2 - b12 * b21
                    if det > 0:
                        w1, w2 = b21, b12
                        A_c, B_c, C_c = d1 * w1, d2 * w2, b12 * w1 + b21 * w2
                        for n1 in range(5):
                            for n2 in range(5):
                                lhs = 4 * A_c * (A_c * n1 * n1 + B_c * n2 * n2 - C_c * n1 * n2)
                                rhs = (2 * A_c * n1 - C_c * n2) ** 2 + (4 * A_c * B_c - C_c ** 2) * (n2 ** 2)
                                total += 1
                                if lhs == rhs and (A_c * n1 * n1 + B_c * n2 * n2 - C_c * n1 * n2) >= 0:
                                    passed += 1
                    elif det < 0:
                        for t in (1, 2):
                            n1 = 2 * b12 * d2 * t
                            n2 = (d1 * d2 + b12 * b21) * t
                            drift1 = b12 * n2 - d1 * n1
                            drift2 = b21 * n1 - d2 * n2
                            total += 1
                            if drift1 > 0 and drift2 > 0:
                                passed += 1

    # 2. Exact 2D backward equations on N_cap=2 (9x2=18 states):
    # Regime A (M-matrix): c1=c2=2, b1=b2=1 -> d1=d2=1, b12=b21=1/2 -> det = 3/4 > 0
    # Regime B (Cooperative blowup, individually subcritical d1=d2=1>0!): b12=b21=2 -> det = -3 < 0
    for denom in (8, 16, 32):
        eps = Fraction(1, denom)
        et_mmat = exact_2d_switch_exit(Fraction(1), Fraction(2), Fraction(1), Fraction(2),
                                       Fraction(1, 2), Fraction(1, 2), 2, eps)
        et_blow = exact_2d_switch_exit(Fraction(1), Fraction(2), Fraction(1), Fraction(2),
                                       Fraction(2), Fraction(2), 2, eps)
        total += 1
        if et_blow > et_mmat:
            passed += 1
        print(f"2D N=2 eps=1/{denom}: M-matrix eps^2*E[T]={float_free_str(et_mmat*(eps**2))}, "
              f"Blowup eps^2*E[T]={float_free_str(et_blow*(eps**2))}")

    print(f"SUMMARY: {passed}/{total} PASS")

if __name__ == "__main__":
    main()
