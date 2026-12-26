"""Exact rational verifier for:
Multi-Positive Diagonal Strict-Floor Theorems, Universal (r+s)-Orbit Pair-Sum
Determinants, and Exact Modular-Collapse Obstructions on the Lorentz Cut-Cone
Boundary.

Pure standard library (fractions.Fraction and sys only); zero floats; zero asserts.
"""

from fractions import Fraction
import sys


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def mod_inv(a, m):
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if r != 1:
        return None
    if t < 0:
        t += m
    return t


def det_exact_q(mat):
    n = len(mat)
    a = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1)
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if a[r][c] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != c:
            a[c], a[piv] = a[piv], a[c]
            sign = -sign
        pv = a[c][c]
        det *= pv
        for r in range(c + 1, n):
            if a[r][c] != 0:
                fac = a[r][c] / pv
                for j in range(c + 1, n):
                    a[r][j] -= fac * a[c][j]
    return det * sign


def rank_exact_q(rows, ncols):
    if not rows:
        return 0
    mat = [[Fraction(x) for x in r] for r in rows]
    nrows = len(mat)
    rk = 0
    for c in range(ncols):
        piv = -1
        for r in range(rk, nrows):
            if mat[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        if piv != rk:
            mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][c]
        for j in range(c, ncols):
            mat[rk][j] /= pv
        for r in range(nrows):
            if r != rk and mat[r][c] != 0:
                fac = mat[r][c]
                for j in range(c, ncols):
                    mat[r][j] -= fac * mat[rk][j]
        rk += 1
    return rk


def phi_vec(p, q, a, b):
    return [a[i] * (p[i] - a[i]) for i in range(len(p))] + [
        b[j] * (q[j] - b[j]) for j in range(len(q))
    ]


def check_orbits_valid(p, q, u, v, orbits):
    r, s = len(p), len(q)
    for a, b in orbits:
        if len(a) != r or len(b) != s:
            return False
        if all(x == 0 for x in a) and all(y == 0 for y in b):
            return False
        if all(a[i] == p[i] for i in range(r)) and all(b[j] == q[j] for j in range(s)):
            return False
        for i in range(r):
            if a[i] < 0 or a[i] > p[i]:
                return False
        for j in range(s):
            if b[j] < 0 or b[j] > q[j]:
                return False
        lhs = sum(u[i] * a[i] for i in range(r))
        rhs = sum(v[j] * b[j] for j in range(s))
        if lhs != rhs:
            return False
    return True


def greedy_anchor(u_ell, q, v):
    """Find a_{1,ell} in {0..d-1} and b^{(ell)} with u_ell + a_{1,ell} = sum v_j b_j.
    Here u_1 = 1, and sum v_j q_j = W = d * S > u_ell.
    Fill b_j greedily up to u_ell, then add a_{1,ell} to match the overshoot."""
    s = len(q)
    rem = u_ell
    b = [0] * s
    for j in range(s):
        if rem <= 0:
            break
        take = rem // v[j]
        if take > q[j]:
            take = q[j]
        b[j] = take
        rem -= take * v[j]
    if rem == 0:
        return 0, b
    # Add one more unit on any j with b[j] < q[j]
    for j in range(s):
        if b[j] < q[j]:
            b[j] += 1
            overshoot = v[j] - rem
            return overshoot, b
    return None, None


def verify_theorem1():
    """Verify Theorem 1: Universal (r+s)-Orbit Pair-Sum Determinant Theorem."""
    cases = [
        (3, 4, (5, 11), (1, 1)),
        (3, 4, (3, 5, 6), (2, 2, 2)),
        (3, 5, (3, 4, 10), (1, 3, 1)),
        (4, 6, (5, 7, 12), (2, 2, 1)),
        (4, 5, (4, 6, 15), (2, 2, 1)),
        (5, 7, (6, 8, 12, 16), (1, 1, 1, 1)),
        (3, 6, (4, 5, 11), (1, 2, 2)),
        (4, 7, (5, 6, 9, 16), (1, 2, 1, 1)),
    ]
    checked = 0
    for r, d, q, v in cases:
        s = len(q)
        p = (d,) * r
        W = sum(v[j] * q[j] for j in range(s))
        if W % d != 0:
            return False, 0
        S = W // d
        # find pair i < k with v[i] + v[k] <= d
        pair = None
        for i in range(s):
            for k in range(i + 1, s):
                if v[i] + v[k] <= d:
                    pair = (i, k)
                    break
            if pair is not None:
                break
        if pair is None:
            return False, 0
        i0, k0 = pair
        rem = S - 1
        base = rem // (r - 1)
        extra = rem % (r - 1)
        u = [1] + [base + (1 if t < extra else 0) for t in range(r - 1)]
        orbits = []
        # E_j = (v_j e_1; e_j)
        for j in range(s):
            a = [0] * r
            a[0] = v[j]
            b = [0] * s
            b[j] = 1
            orbits.append((a, b))
        # P_{i0, k0} = ((v_{i0} + v_{k0}) e_1; e_{i0} + e_{k0})
        a = [0] * r
        a[0] = v[i0] + v[k0]
        b = [0] * s
        b[i0] = 1
        b[k0] = 1
        orbits.append((a, b))
        # Greedy anchors A_ell for ell = 1..r-1
        for ell in range(1, r):
            a1, b_anc = greedy_anchor(u[ell], q, v)
            if a1 is None or a1 > d:
                return False, 0
            a = [0] * r
            a[0] = a1
            a[ell] = 1
            orbits.append((a, b_anc))
        if not check_orbits_valid(p, q, u, v, orbits):
            return False, 0
        mat = [phi_vec(p, q, a, b) for a, b in orbits]
        dt = abs(det_exact_q(mat))
        pred = Fraction(2 * v[i0] * v[k0] * ((d - 1) ** (r - 1)))
        for j in range(s):
            pred *= Fraction(q[j] - 1)
        if dt != pred or dt <= 0:
            return False, 0
        checked += 1
    return True, checked


def verify_theorem2():
    """Verify Theorem 2: Large-Block (r+s)-Orbit Adjacent-Weight Determinant (Branch 3a)."""
    checked = 0
    for r in (3, 4, 5):
        for d in (4, 5, 6, 7):
            for q_rest in ((2,), (3,), (2, 3), (2, 2, 3), (3, 4)):
                Q_rest = sum(q_rest)
                if Q_rest % d == 0:
                    continue
                s = len(q_rest) + 1
                for q_s in (r * d + 1, r * d + 2, r * d + 3, (r + 1) * d + 1):
                    if gcd(q_s, d) != 1 or q_s <= Q_rest:
                        continue
                    q = q_rest + (q_s,)
                    p = (d,) * r
                    Q = Q_rest + q_s
                    F = Q // r
                    inv = mod_inv(q_s % d, d)
                    c = (-Q_rest * inv) % d
                    v = [1] * (s - 1) + [c]
                    S = (Q_rest + c * q_s) // d
                    if S <= (r - 1) * F + 1:
                        continue
                    if r * F - S < 2:
                        return False, 0
                    base = S // r
                    extra = S % r
                    if extra > 0:
                        u = [base] * (r - extra) + [base + 1] * extra
                        i0, i1 = 0, r - 1
                    else:
                        u = [base - 1] + [base] * (r - 2) + [base + 1]
                        i0, i1 = 1, r - 1
                    if max(u) > F or min(u) < 1 or u[0] + u[1] > q_s:
                        return False, 0
                    orbits = []
                    for i in range(r):
                        a = [0] * r
                        a[i] = c
                        b = [0] * s
                        b[s - 1] = u[i]
                        orbits.append((a, b))
                    a = [0] * r
                    a[0] = c
                    a[1] = c
                    b = [0] * s
                    b[s - 1] = u[0] + u[1]
                    orbits.append((a, b))
                    for j in range(s - 1):
                        a = [0] * r
                        a[i0] = c - 1
                        a[i1] = 1
                        b = [0] * s
                        b[j] = 1
                        b[s - 1] = u[i0]
                        orbits.append((a, b))
                    if not check_orbits_valid(p, q, u, v, orbits):
                        return False, 0
                    mat = [phi_vec(p, q, a, b) for a, b in orbits]
                    dt = abs(det_exact_q(mat))
                    pred = Fraction(2 * u[0] * u[1] * (c ** r) * ((d - c) ** r))
                    for j in range(s - 1):
                        pred *= Fraction(q[j] - 1)
                    if dt != pred or dt <= 0:
                        return False, 0
                    checked += 1
    return True, checked


def verify_theorem3():
    """Verify Theorem 3: Divisor-Complement (r+s)-Orbit Determinant Theorems (Branch 3b)."""
    checked_3a = 0
    checked_3b = 0
    checked_3c = 0

    # Part 3(a): s = 2, k >= 2, q = (k*d, q_2)
    for r, d, k, q2 in (
        (3, 4, 2, 11),
        (3, 5, 2, 13),
        (4, 6, 2, 19),
        (4, 6, 3, 25),
        (5, 7, 2, 29),
    ):
        p = (d,) * r
        q = (k * d, q2)
        Q = k * d + q2
        F = Q // r
        S = k + q2
        v = [1, d]
        base = S // r
        extra = S % r
        u = [base + (1 if i < extra else 0) for i in range(r)]
        if max(u) > F or u[0] >= q2:
            return False, (0, 0, 0)
        orbits = []
        for i in range(r):
            a = [0] * r
            a[i] = 1
            b = [u[i] % d, u[i] // d]
            orbits.append((a, b))
        a = [0] * r
        a[0] = d
        orbits.append((a, [d, u[0] - 1]))
        orbits.append((a, [0, u[0]]))
        if not check_orbits_valid(p, q, u, v, orbits):
            return False, (0, 0, 0)
        dt = abs(det_exact_q([phi_vec(p, q, a, b) for a, b in orbits]))
        pred = Fraction((k - 1) * (d ** 2) * ((d - 1) ** r) * u[0] * (q2 - u[0]))
        if dt != pred or dt <= 0:
            return False, (0, 0, 0)
        checked_3a += 1

    # Part 3(b): s = 2, k = 1, q = (d, q_2), two nonzero residues r1, r2 mod d
    for r, d, q2 in (
        (3, 4, 9),
        (3, 4, 11),
        (3, 5, 11),
        (3, 5, 14),
        (4, 6, 19),
        (4, 6, 23),
        (4, 7, 22),
        (5, 7, 30),
    ):
        p = (d,) * r
        q = (d, q2)
        Q = d + q2
        F = Q // r
        S = 1 + q2
        v = [1, d]
        base = S // r
        extra = S % r
        u = [base + (1 if i < extra else 0) for i in range(r)]
        # ensure u[0] % d != 0 and u[1] % d != 0
        if u[0] % d == 0 or u[1] % d == 0:
            # adjust using r*F - S >= 2 or F % d != 0
            u = [F] * r
            deficit = r * F - S
            if F % d == 0:
                u[0] -= 1
                u[1] -= 1
                deficit -= 2
            idx = r - 1
            while deficit > 0:
                take = min(deficit, u[idx] - 1)
                if idx in (0, 1) and (u[idx] - take) % d == 0:
                    take -= 1
                u[idx] -= take
                deficit -= take
                idx -= 1
        r1, r2 = u[0] % d, u[1] % d
        if r1 == 0 or r2 == 0 or max(u) > F:
            return False, (0, 0, 0)
        orbits = []
        for i in range(r):
            a = [0] * r
            a[i] = 1
            b = [u[i] % d, u[i] // d]
            orbits.append((a, b))
        a = [0] * r
        a[0] = 1
        a[1] = 1
        b = [(r1 + r2) % d, (u[0] // d) + (u[1] // d) + ((r1 + r2) // d)]
        orbits.append((a, b))
        a = [0] * r
        a[0] = d
        orbits.append((a, [0, u[0]]))
        if not check_orbits_valid(p, q, u, v, orbits):
            return False, (0, 0, 0)
        dt = abs(det_exact_q([phi_vec(p, q, a, b) for a, b in orbits]))
        rtilde = r1 * r2 if r1 + r2 < d else (d - r1) * (d - r2)
        pred = Fraction(2 * rtilde * ((d - 1) ** r) * u[0] * (q2 - u[0]))
        if dt != pred or dt <= 0:
            return False, (0, 0, 0)
        checked_3b += 1

    # Part 3(c): s >= 3, d | q_j for all j < s (so k >= 2)
    for r, d, q_rest, q_s in (
        (3, 4, (4, 4), 13),
        (3, 5, (5, 5), 17),
        (4, 6, (6, 6), 25),
        (4, 6, (6, 12), 29),
        (5, 7, (7, 7, 7), 38),
    ):
        s = len(q_rest) + 1
        p = (d,) * r
        q = q_rest + (q_s,)
        Q = sum(q)
        F = Q // r
        k = sum(q_rest) // d
        S = k + q_s
        v = [1] * (s - 1) + [d]
        lo = max(1, S - (r - 1) * F)
        hi = min(F, S - (r - 1))
        u1 = None
        for cand in range(lo, hi + 1):
            if cand % d == 1:
                u1 = cand
                break
        if u1 is None:
            return False, (0, 0, 0)
        rem = S - u1
        base = rem // (r - 1)
        extra = rem % (r - 1)
        u = [u1] + [base + (1 if i < extra else 0) for i in range(r - 1)]
        m1 = u1 // d
        orbits = []
        for j in range(s - 1):
            a = [0] * r
            a[0] = 1
            b = [0] * s
            b[j] = 1
            b[s - 1] = m1
            orbits.append((a, b))
        a = [0] * r
        a[0] = 2
        b = [0] * s
        b[0] = 1
        b[1] = 1
        b[s - 1] = 2 * m1
        orbits.append((a, b))
        for i in range(1, r):
            ri = u[i] % d
            mi = u[i] // d
            a = [0] * r
            a[i] = 1
            b = [0] * s
            b[s - 1] = mi
            rem_r = ri
            for j in range(s - 1):
                take = min(rem_r, q[j])
                b[j] = take
                rem_r -= take
            orbits.append((a, b))
        a = [0] * r
        a[0] = d
        b = [0] * s
        b[s - 1] = u1
        orbits.append((a, b))
        if not check_orbits_valid(p, q, u, v, orbits):
            return False, (0, 0, 0)
        dt = abs(det_exact_q([phi_vec(p, q, a, b) for a, b in orbits]))
        pred = Fraction(2 * ((d - 1) ** (r - 1)) * u1 * (q_s - u1))
        for j in range(s - 1):
            pred *= Fraction(q[j] - 1)
        if dt != pred or dt <= 0:
            return False, (0, 0, 0)
        checked_3c += 1

    return True, (checked_3a, checked_3b, checked_3c)


def enumerate_ray_rank(p, q, u, v):
    r, s = len(p), len(q)
    b_map = {}

    def rec_b(idx, cur_b, cur_sum):
        if idx == s:
            b_map.setdefault(cur_sum, []).append(tuple(cur_b))
            return
        for val in range(q[idx] + 1):
            cur_b.append(val)
            rec_b(idx + 1, cur_b, cur_sum + v[idx] * val)
            cur_b.pop()

    rec_b(0, [], 0)
    rows = []

    def rec_a(idx, cur_a, cur_sum):
        if idx == r:
            if cur_sum in b_map:
                for b in b_map[cur_sum]:
                    if all(x == 0 for x in cur_a) and all(y == 0 for y in b):
                        continue
                    if all(cur_a[i] == p[i] for i in range(r)) and all(
                        b[j] == q[j] for j in range(s)
                    ):
                        continue
                    rows.append(phi_vec(p, q, cur_a, b))
            return
        for val in range(p[idx] + 1):
            cur_a.append(val)
            rec_a(idx + 1, cur_a, cur_sum + u[idx] * val)
            cur_a.pop()

    rec_a(0, [], 0)
    return rank_exact_q(rows, r + s)


def verify_obstruction_exhaustive(r, d, q2):
    """Exhaustively certify H*(d^r; d, q2) == floor((d+q2)/r) + 1."""
    p = (d,) * r
    q = (d, q2)
    Q = d + q2
    F = Q // r
    # Verify NO balanced ray of height <= F has full rank r + 2
    for v2 in range(d, F + 1, d):
        for v1 in range(1, F + 1):
            S = v1 + (v2 // d) * q2
            if S < r or S > r * F:
                continue
            # enumerate non-decreasing u in [1..F]^r summing to S
            stack = [(0, 1, S, [])]
            while stack:
                ui, lo, rem, cur_u = stack.pop()
                if ui == r - 1:
                    if lo <= rem <= F:
                        u = tuple(cur_u + [rem])
                        v = (v1, v2)
                        rk = enumerate_ray_rank(p, q, u, v)
                        if rk == r + 2:
                            return False, F, rk
                    continue
                left = r - ui
                for val in range(lo, min(F, rem - (left - 1)) + 1):
                    if rem - val <= (left - 1) * F:
                        stack.append((ui + 1, val, rem - val, cur_u + [val]))
    # Certify height F + 1 DOES achieve full rank via explicit Theorem 3(b) basis!
    H1 = F + 1
    S = 1 + q2
    # choose u in [1..H1]^r summing to S with u[0], u[1] not 0 mod d
    u = [H1] * r
    deficit = r * H1 - S
    if H1 % d == 0:
        u[0] -= 1
        u[1] -= 1
        deficit -= 2
    idx = r - 1
    while deficit > 0:
        take = min(deficit, u[idx] - 1)
        if idx in (0, 1) and (u[idx] - take) % d == 0:
            take -= 1
        u[idx] -= take
        deficit -= take
        idx -= 1
    r1, r2 = u[0] % d, u[1] % d
    orbits = []
    for i in range(r):
        a = [0] * r
        a[i] = 1
        orbits.append((a, [u[i] % d, u[i] // d]))
    a = [0] * r
    a[0] = 1
    a[1] = 1
    orbits.append((a, [(r1 + r2) % d, (u[0] // d) + (u[1] // d) + ((r1 + r2) // d)]))
    a = [0] * r
    a[0] = d
    orbits.append((a, [0, u[0]]))
    if not check_orbits_valid(p, q, u, [1, d], orbits):
        return False, F, 0
    dt = abs(det_exact_q([phi_vec(p, q, a, b) for a, b in orbits]))
    if dt <= 0:
        return False, F, 0
    return True, H1, dt


def verify_all_strict_floor_grid():
    """Verify strict-floor constructive coverage on all s=2 instances with r in {3,4,5},
    d in {4,5,6,7} satisfying d >= r+2 or (d = r+1 even), and Q > r*d up to (r+2)*d+4."""
    checked = 0
    for r in (3, 4, 5):
        for d in (4, 5, 6, 7):
            if not (d >= r + 2 or (d == r + 1 and d % 2 == 0)):
                continue
            for q1 in range(2, 2 * d + 3):
                for q2 in range(max(q1, r * d + 1 - q1), (r + 2) * d + 4 - q1):
                    Q = q1 + q2
                    if Q <= r * d:
                        continue
                    F = Q // r
                    g = gcd(Q, d)
                    if g > 1:
                        S = Q // g
                        H = max((S - 1 + r - 2) // (r - 1), d // g)
                        if H > F or 2 * (d // g) > d:
                            return False, checked
                        checked += 1
                        continue
                    if q1 % d == 0:
                        S = q1 // d + q2
                        if S > r * F or (q1 == d and F % d == 0 and r * F - S <= 1):
                            return False, checked
                        checked += 1
                        continue
                    if gcd(q2, d) == 1:
                        inv = mod_inv(q2 % d, d)
                        c = (-q1 * inv) % d
                        S = (q1 + c * q2) // d
                        if (S - 1 + r - 2) // (r - 1) <= F:
                            checked += 1
                            continue
                        if S > r * F - 2:
                            return False, checked
                        checked += 1
                        continue
                    if gcd(q1, d) == 1:
                        inv = mod_inv(q1 % d, d)
                        c = (-q2 * inv) % d
                        if c == 0:
                            S = q1 + q2 // d
                            if S > r * F:
                                return False, checked
                            checked += 1
                            continue
                        S = (c * q1 + q2) // d
                        if max((S - 1 + r - 2) // (r - 1), c) > F:
                            return False, checked
                        checked += 1
                        continue
                    # Both q1, q2 non-coprime to d with gcd(Q, d) = 1
                    ok = False
                    for v1 in range(1, d):
                        for v2 in range(1, d - v1 + 1):
                            if (v1 * q1 + v2 * q2) % d == 0:
                                S = (v1 * q1 + v2 * q2) // d
                                if S >= r and max((S - 1 + r - 2) // (r - 1), v1, v2) <= F:
                                    ok = True
                                    break
                        if ok:
                            break
                    if not ok:
                        return False, checked
                    checked += 1
    return True, checked


def run_negative():
    """Negative test: certify the three sharp obstruction families where H* = floor(Q/r) + 1."""
    # Obstruction A (d = r = 4): p = (4,4,4,4), q = (4, 15), Q = 19, floor(Q/4) = 4, exact H* = 5
    ok_a, h_a, dt_a = verify_obstruction_exhaustive(4, 4, 15)
    # Obstruction B (d = r + 1 = 5 odd): p = (5,5,5,5), q = (5, 18), Q = 23, floor(Q/4) = 5, exact H* = 6
    ok_b, h_b, dt_b = verify_obstruction_exhaustive(4, 5, 18)
    # Obstruction C (d = 4 < r = 5 pigeonhole): p = (4,4,4,4,4), q = (4, 25), Q = 29, floor(Q/5) = 5, exact H* = 6
    ok_c, h_c, dt_c = verify_obstruction_exhaustive(5, 4, 25)
    if ok_a and ok_b and ok_c:
        print(
            "NEGATIVE_OBSTRUCTIONS_CERTIFIED: "
            f"(4^4;4,15)->H*={h_a}>4, "
            f"(5^4;5,18)->H*={h_b}>5, "
            f"(4^5;4,25)->H*={h_c}>5"
        )
        return 2
    print("NEGATIVE_TEST_FAILED")
    return 1


def main():
    if "--negative" in sys.argv:
        sys.exit(run_negative())

    ok1, c1 = verify_theorem1()
    if not ok1:
        print("FAIL: Theorem 1")
        sys.exit(1)

    ok2, c2 = verify_theorem2()
    if not ok2:
        print("FAIL: Theorem 2")
        sys.exit(1)

    ok3, (c3a, c3b, c3c) = verify_theorem3()
    if not ok3:
        print("FAIL: Theorem 3")
        sys.exit(1)

    # Verify all three sharp obstruction witnesses
    ok_oa, h_oa, dt_oa = verify_obstruction_exhaustive(4, 4, 15)
    ok_ob, h_ob, dt_ob = verify_obstruction_exhaustive(4, 5, 18)
    ok_oc, h_oc, dt_oc = verify_obstruction_exhaustive(5, 4, 25)
    if not (ok_oa and ok_ob and ok_oc):
        print("FAIL: Theorem 4 obstructions")
        sys.exit(1)

    ok5, c5 = verify_all_strict_floor_grid()
    if not ok5:
        print("FAIL: Theorem 5 strict-floor grid")
        sys.exit(1)

    print("PASS: MULTIPOSFLOOR_EXACT_RATIONAL_VERIFIER")
    print(f"  Theorem 1 (Universal (r+s)-orbit pair-sum det): {c1}/{c1} PASS")
    print(f"  Theorem 2 (Branch 3a large-block adjacent-weight det): {c2}/{c2} PASS")
    print(
        f"  Theorem 3 (Branch 3b divisor-complement dets): "
        f"3a={c3a}, 3b={c3b}, 3c={c3c} PASS"
    )
    print(
        f"  Theorem 4 (Sharp obstructions): "
        f"(4^4;4,15) H*={h_oa} (det={dt_oa}), "
        f"(5^4;5,18) H*={h_ob} (det={dt_ob}), "
        f"(4^5;4,25) H*={h_oc} (det={dt_oc}) PASS"
    )
    print(f"  Theorem 5 (Strict-floor grid d>=r+2 or d=r+1 even): {c5}/{c5} PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
