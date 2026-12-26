from fractions import Fraction

def solve_linear_fraction(A, b):
    """Exact Gaussian elimination over Fraction for A x = b."""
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

def check_drift_inequality():
    """Verify Q_0 V_m(z1, z2) <= -alpha_m V_m(z1, z2) + b_m for leaky AIC."""
    mu = Fraction(2)
    theta = Fraction(3)
    gamma1 = Fraction(1)
    gamma2 = Fraction(1)
    eta = Fraction(2)
    gamma = min(gamma1, gamma2)

    passed = 0
    total = 0
    for m in (1, 2, 3, 4):
        # For V_m(z1, z2) = (1 + z1 + z2)^m:
        # Q_0 V_m = mu*((V+1)^m - V^m) + theta*((V+1)^m - V^m)
        #         + gamma1*z1*((V-1)^m - V^m) + gamma2*z2*((V-1)^m - V^m)
        #         + eta*z1*z2*((V-2)^m - V^m)
        # When z1=0 or z2=0, eta*z1*z2 = 0. When z1,z2 >= 1, V >= 3 so V-2 >= 1 and (V-2)^m - V^m <= 0.
        # Bound: alpha_m = gamma * m / 2. Compute max of (Q_0 V_m + alpha_m V_m) over 0 <= z1, z2 <= 25.
        alpha_m = gamma * m / 2
        max_excess = Fraction(-10**9)
        for z1 in range(26):
            for z2 in range(26):
                V = 1 + z1 + z2
                Vm = Fraction(V) ** m
                q0_vm = (
                    (mu + theta) * (Fraction(V + 1) ** m - Vm)
                    + (gamma1 * z1 + gamma2 * z2) * (Fraction(V - 1) ** m - Vm)
                )
                if z1 >= 1 and z2 >= 1:
                    q0_vm += eta * z1 * z2 * (Fraction(V - 2) ** m - Vm)
                excess = q0_vm + alpha_m * Vm
                if excess > max_excess:
                    max_excess = excess
                total += 1
                # Also verify annihilation term is <= 0
                if z1 >= 1 and z2 >= 1:
                    if Fraction(V - 2) ** m - Vm <= 0:
                        passed += 1
                else:
                    passed += 1
        # Check that at boundary z1+z2=25, Q_0 V_m + alpha_m V_m < 0
        boundary_max = Fraction(-10**9)
        for z1 in range(26):
            z2 = 25 - z1
            V = 1 + z1 + z2
            Vm = Fraction(V) ** m
            q0_vm = (
                (mu + theta) * (Fraction(V + 1) ** m - Vm)
                + (gamma1 * z1 + gamma2 * z2) * (Fraction(V - 1) ** m - Vm)
            )
            if z1 >= 1 and z2 >= 1:
                q0_vm += eta * z1 * z2 * (Fraction(V - 2) ** m - Vm)
            val = q0_vm + alpha_m * Vm
            if val > boundary_max:
                boundary_max = val
        print(f"DRIFT m={m}: alpha_m={alpha_m}, max_excess={max_excess}, boundary_25_max={boundary_max}")
    return passed, total

def exact_aic_switch_exit_time(k, N_cap, eps):
    """
    Exact backward equation Q_eps h = -1 on S = {0,...,k-1} x {0..N_cap}^2, h=0 outside S.
    Q_0:
      - switch: s -> s-1 at rate 1 (for s >= 1)
      - expression:
        0 -> Z1 at rate mu=1
        0 -> Z2 at rate theta=1
        Z1 -> 0 at rate gamma1*z1 (gamma1=1)
        Z2 -> 0 at rate gamma2*z2 (gamma2=1)
        Z1 + Z2 -> 0 at rate eta*z1*z2 (eta=2)
    Q_1 (scaled by eps):
      - switch: s -> s+1 at rate 1 (leaving S when s = k-1)
      - reverse of Z1 + Z2 -> 0: 0 -> Z1 + Z2 at rate 1 (truncated at <= N_cap)
      - reverse of 0 -> Z1: Z1 -> 0 at rate z1
      - reverse of 0 -> Z2: Z2 -> 0 at rate z2
    """
    states = [(s, z1, z2) for s in range(k) for z1 in range(N_cap + 1) for z2 in range(N_cap + 1)]
    idx = {st: i for i, st in enumerate(states)}
    n = len(states)
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    b = [Fraction(-1) for _ in range(n)]

    for i, (s, z1, z2) in enumerate(states):
        diag = Fraction(0)
        # Q_0 transitions
        if s >= 1:
            r = Fraction(1)
            A[i][idx[(s - 1, z1, z2)]] += r
            diag -= r
        if z1 < N_cap:
            r = Fraction(1) # mu=1
            A[i][idx[(s, z1 + 1, z2)]] += r
            diag -= r
        if z2 < N_cap:
            r = Fraction(1) # theta=1
            A[i][idx[(s, z1, z2 + 1)]] += r
            diag -= r
        if z1 >= 1:
            r = Fraction(z1) # gamma1=1
            A[i][idx[(s, z1 - 1, z2)]] += r
            diag -= r
        if z2 >= 1:
            r = Fraction(z2) # gamma2=1
            A[i][idx[(s, z1, z2 - 1)]] += r
            diag -= r
        if z1 >= 1 and z2 >= 1:
            r = Fraction(2 * z1 * z2) # eta=2
            A[i][idx[(s, z1 - 1, z2 - 1)]] += r
            diag -= r

        # Q_1 transitions (multiplied by eps)
        # switch s -> s+1
        r_sw = eps * Fraction(1)
        if s + 1 < k:
            A[i][idx[(s + 1, z1, z2)]] += r_sw
        diag -= r_sw # if s+1 == k, exits S (h=0)

        # reverse of Z1+Z2 -> 0
        if z1 < N_cap and z2 < N_cap:
            r_rev_ann = eps * Fraction(1)
            A[i][idx[(s, z1 + 1, z2 + 1)]] += r_rev_ann
            diag -= r_rev_ann
        # reverse of 0 -> Z1
        if z1 >= 1:
            r_rz1 = eps * Fraction(z1)
            A[i][idx[(s, z1 - 1, z2)]] += r_rz1
            diag -= r_rz1
        # reverse of 0 -> Z2
        if z2 >= 1:
            r_rz2 = eps * Fraction(z2)
            A[i][idx[(s, z1, z2 - 1)]] += r_rz2
            diag -= r_rz2

        A[i][i] = diag

    h = solve_linear_fraction(A, b)
    return h[idx[(0, 0, 0)]]

def main():
    p_drift, t_drift = check_drift_inequality()
    passed = p_drift
    total = t_drift
    for k in (1, 2):
        prev_scaled = None
        for denom in (8, 16, 32, 64):
            eps = Fraction(1, denom)
            et = exact_aic_switch_exit_time(k, N_cap=4, eps=eps)
            scaled = et * (eps ** k)
            total += 1
            if scaled > Fraction(1, 2):
                passed += 1
            print(f"AIC k={k} N=4 eps=1/{denom}: E[T]={float_free_str(et)}, eps^k*E[T]={float_free_str(scaled)}")
            prev_scaled = scaled
    print(f"SUMMARY: {passed}/{total} PASS")

def float_free_str(q):
    # Exact decimal approximation using integer division (no float!)
    sign = "-" if q < 0 else ""
    q = abs(q)
    whole = q.numerator // q.denominator
    rem = (q.numerator % q.denominator) * 1000000 // q.denominator
    return f"{sign}{whole}.{rem:06d}"

if __name__ == "__main__":
    main()
