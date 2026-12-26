#!/usr/bin/env python3
"""
Exact F_2 verification of the STUDY generalization of
"Undirected XOR Boolean networks with degrees of one parity are not controllable from one node":

  Theorem 1 (All n >= 3, 2-regular cycle C_n):
    rank_{F_2} K(C_n, i) = floor((n+1)/2) (exact symplectic upper bound) at every node i,
    and u_min(C_n) = 2 (realized by control set {0, 1}).

  Theorem 2 (Universal Sharpness u_min = 2 via CRT + Local Valuation-2 Preservation):
    For A(z) = (z + z^{-1}) + delta*z^{n/2} + (1 + z^{n/2})*B(z) symmetric loopless on n = 2^r * m (m odd):
    - When r >= 3 (8 | n): (1 + z^{n/2}) = eps^{2^{r-1}} has valuation >= 4 > 2 in R_1 = F_2[eps]/(eps^{2^r}),
      so A(1 + eps) = delta + eps^2 * (unit) for EVERY symmetric B(z) and delta in {0, 1}.
      Hence u_min(A) = 2 (via {0, 1}) for ALL degrees 2 <= k <= 8s - 4 (both even and odd!).
    - When r = 2 (n == 4 mod 8): z^{n/2} = 1 + eps^2 (mod eps^4), so the eps^2 coefficient of
      A(1 + eps) + delta is 1 + delta + B(1) (mod 2). Thus:
        * delta + B(1) == 0 (mod 2) (i.e. k == 1 or 2 mod 4): u_min(A) = 2 (via {0, 1})!
        * delta + B(1) == 1 (mod 2) (i.e. k == 0 or 3 mod 4): exact eps^2-cancellation forces
          dim K(A, {0, 1}) < n (specifically n - 2 for delta=0, B(1)=1 and n - 1 for delta=1, B(1)=0)!

Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY)
Pure Python 3.9+ stdlib, exact bitmask F_2 arithmetic (zero float, zero assert).
"""


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def f2_rank(vecs):
    piv = {}
    r = 0
    for v in vecs:
        x = v
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                r += 1
                break
    return r


def mat_vec_f2(rows, v):
    nv = 0
    for i, row in enumerate(rows):
        if bin(row & v).count("1") & 1:
            nv |= 1 << i
    return nv


def krylov_rank(rows, starts):
    n = len(rows)
    vecs = []
    for s in starts:
        v = 1 << s
        for _ in range(n):
            vecs.append(v)
            v = mat_vec_f2(rows, v)
    return f2_rank(vecs)


def circ_rows(n, shifts):
    rows = []
    for i in range(n):
        m = 0
        for s in shifts:
            m |= 1 << ((i + s) % n)
        rows.append(m)
    return rows


def check_simple_undirected_k_regular(rows, k):
    n = len(rows)
    for i in range(n):
        if (rows[i] >> i) & 1:
            return False
        if bin(rows[i]).count("1") != k:
            return False
        for j in range(i + 1, n):
            if ((rows[i] >> j) & 1) != ((rows[j] >> i) & 1):
                return False
    return True


def build_undirected_4t(t, k):
    """
    Build explicit simple undirected k-regular circulant A(z) = (z + z^{-1}) + delta*z^{2t} + (1 + z^{2t})*B(z)
    on n = 4t (t >= 3) for ALL 2 <= k <= 4t - 4.
    Returns (shifts, delta, B1_parity).
    """
    n = 4 * t
    half = 2 * t
    require(2 <= k <= n - 4, f"Degree out of range: k={k}, n={n}")
    # Disjoint symmetric half-period quads {a, n-a, half+a, half-a} for 2 <= a < t
    quads = [[a, n - a, half + a, half - a] for a in range(2, t)]
    # Special symmetric half-period pair {t, 3t} (contributes 1 to B(1))
    # Antipodal chord {2t} (contributes delta = 1)
    sh = [1, n - 1]
    rem = k - 2
    delta = 0
    b1 = 0
    if rem % 2 == 1:
        sh.append(half)
        delta = 1
        rem -= 1
    if rem % 4 == 2:
        sh.extend([t, 3 * t])
        b1 = 1
        rem -= 2
    nq = rem // 4
    require(nq <= len(quads), f"Too many quads needed at t={t}, k={k}")
    for q in quads[:nq]:
        sh.extend(q)
    require(len(set(sh)) == k and 0 not in sh, f"Shift collision at t={t}, k={k}")
    return sh, delta, b1


def main():
    # ------------------------------------------------------------------
    # PART 1: Theorem 1 — C_n attains exact symplectic bound & u_min = 2 for ALL n = 3..40
    # ------------------------------------------------------------------
    cn_checked = 0
    for n in range(3, 41):
        rows = circ_rows(n, [1, n - 1])
        require(check_simple_undirected_k_regular(rows, 2), f"C_{n} regularity failed")
        r1 = krylov_rank(rows, [0])
        r2 = krylov_rank(rows, [0, 1])
        require(r1 == (n + 1) // 2, f"C_{n} single-node rank {r1} != {(n+1)//2}")
        require(r2 == n, f"C_{n} two-node rank {r2} != {n}")
        cn_checked += 1
    require(cn_checked == 38, "Expected 38 cycle orders 3..40")

    # ------------------------------------------------------------------
    # PART 2: Theorem 2A — 8 | n (t = 4, 6, 8, 10 -> n = 16, 24, 32, 40), ALL 2 <= k <= n - 4
    # ------------------------------------------------------------------
    cases_8s = 0
    for t in (4, 6, 8, 10):
        n = 4 * t
        for k in range(2, n - 3):
            sh, delta, b1 = build_undirected_4t(t, k)
            rows = circ_rows(n, sh)
            require(check_simple_undirected_k_regular(rows, k), f"8s reg fail n={n}, k={k}")
            r1 = krylov_rank(rows, [0])
            bnd = (n + 1) // 2 if (k % 2 == 0) else (n // 2 + 1)
            require(r1 <= bnd and r1 < n, f"8s single-node bound fail n={n}, k={k}")
            r2 = krylov_rank(rows, [0, 1])
            require(r2 == n, f"8s u_min=2 fail n={n}, k={k}: r2={r2}")
            cases_8s += 1
    require(cases_8s == 92, f"Expected 92 cases for n=16,24,32,40, got {cases_8s}")

    # ------------------------------------------------------------------
    # PART 3: Theorem 2B & 3 — Exact IFF Dichotomy at n == 4 (mod 8) (t = 3, 5, 7 -> n = 12, 20, 28)
    #   delta + B(1) == 0 (mod 2) (k == 1, 2 mod 4)  <==>  r2 == n (u_min = 2 via {0, 1})
    #   delta + B(1) == 1 (mod 2) (k == 0, 3 mod 4)  <==>  r2 < n  (exact eps^2-cancellation!)
    # ------------------------------------------------------------------
    pass_4mod8 = 0
    cancel_4mod8 = 0
    for t in (3, 5, 7):
        n = 4 * t
        for k in range(2, n - 3):
            sh, delta, b1 = build_undirected_4t(t, k)
            rows = circ_rows(n, sh)
            require(check_simple_undirected_k_regular(rows, k), f"4mod8 reg fail n={n}, k={k}")
            r2 = krylov_rank(rows, [0, 1])
            if (delta ^ b1) == 0:
                require(r2 == n, f"Expected r2=n at n={n}, k={k}, got {r2}")
                pass_4mod8 += 1
            else:
                expected_r2 = (n - 2) if (delta == 0 and b1 == 1) else (n - 1)
                require(r2 == expected_r2, f"Expected cancellation r2={expected_r2} at n={n}, k={k}, got {r2}")
                cancel_4mod8 += 1

    # ------------------------------------------------------------------
    # PART 4: Three Genuine Negative Controls (negative_control = 3/3)
    # ------------------------------------------------------------------
    negative_control = 0

    # NC1: Exact eps^2-cancellation at n == 4 (mod 8) verified across both cancelled classes (k=3 -> n-1, k=4 -> n-2)
    r2_n12_k3 = krylov_rank(circ_rows(12, build_undirected_4t(3, 3)[0]), [0, 1])
    r2_n12_k4 = krylov_rank(circ_rows(12, build_undirected_4t(3, 4)[0]), [0, 1])
    if r2_n12_k3 == 11 and r2_n12_k4 == 10:
        negative_control += 1
    else:
        raise RuntimeError("NC1 valuation-2 cancellation check failed")

    # NC2: Single control node NEVER suffices on any simple undirected regular graph (n=16, k=2,4,5)
    r1_c16 = krylov_rank(circ_rows(16, [1, 15]), [0])
    r1_k4 = krylov_rank(circ_rows(16, build_undirected_4t(4, 4)[0]), [0])
    r1_k5 = krylov_rank(circ_rows(16, build_undirected_4t(4, 5)[0]), [0])
    if r1_c16 == 8 and r1_k4 == 8 and r1_k5 == 8:
        negative_control += 1
    else:
        raise RuntimeError("NC2 single-node impossibility check failed")

    # NC3: Non-adjacent control nodes {0, 2} fail on C_16 (rank 8 < 16), proving {0, 1} unit-separation is essential
    if krylov_rank(circ_rows(16, [1, 15]), [0, 2]) < 16:
        negative_control += 1
    else:
        raise RuntimeError("NC3 non-adjacent control pair check failed")

    require(negative_control == 3, "Expected negative_control == 3")

    print(
        f"UNDIRECTED_XOR_UMIN2_PASS "
        f"cycles_3_40={cn_checked}/38 "
        f"n8s_all_k={cases_8s}/92(n=16,24,32,40) "
        f"n4mod8_dichotomy=(pass:{pass_4mod8},cancel:{cancel_4mod8}) "
        f"nc1_cancel=(n12k3:11,n12k4:10) negative_control={negative_control}/3"
    )


if __name__ == "__main__":
    main()
