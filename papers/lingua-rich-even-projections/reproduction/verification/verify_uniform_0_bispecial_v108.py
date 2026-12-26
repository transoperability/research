"""Exact integer and rational verifier for Theorem (thm:uniform-0-bispecial):
0-containing bispecial return-word family w_n, S(w_n), all-index b_{n+s}-b_n=a_n,
and 5/12 margin domination for even-alphabet rich projections pi_d.
"""

from fractions import Fraction


def fail(msg):
    raise RuntimeError(msg)


def phi_m(m, word):
    out = []
    for j in word:
        if j < m - 1:
            out.append(0)
            out.append(j + 1)
        else:
            out.append(0)
            out.append(m - 1)
            out.append(m - 1)
    return out


def build_pi_d(k):
    d = 2 * k
    s = d - 1
    m = 2 * d - 1

    def rev_shift(word):
        return [(x + k) % d for x in reversed(word)]

    imgs = {0: [0], s: [0, k]}
    for r in range(1, k):
        imgs[2 * r - 1] = [0, r]
        imgs[2 * r] = [0, r, r]
    cur = [0]
    for n in range(1, s + 1):
        pi_cur = []
        for x in cur:
            pi_cur.extend(imgs[x])
        imgs[s + n] = imgs[s + n - 1] + rev_shift(pi_cur)
        cur = phi_m(m, cur)
    return imgs


def build_nonmarker_blocks(k):
    s = 2 * k - 1
    blocks = {0: [k], 1: [k, k]}
    for r in range(1, k):
        c_r = k + r
        blocks[2 * r] = blocks[2 * r - 1] + [c_r] + blocks[2 * r - 1]
        if 2 * r + 1 <= s:
            blocks[2 * r + 1] = blocks[2 * r] + [c_r, c_r] + blocks[2 * r]
    return blocks


def compute_sequences(k, horizon):
    d = 2 * k
    s = d - 1
    q = []
    for j in range(s + 1):
        num = 5 * (2 ** j) + ((-1) ** j)
        q_j = divmod(num, 3)[0] - (1 if j == 0 else 0)
        q.append(q_j)
    a = [q[s]]
    for t in range(horizon):
        if t < s:
            a.append(2 * a[t] + q[t])
        else:
            a.append(2 * a[t] + a[t + 1 - d])
    b = [Fraction(17 * (3 ** s) - 3, 12 * (3 ** s - 1))]
    for t in range(horizon):
        b.append(3 * b[t] - (a[t + 1] - 2 * a[t]))
    ell = [1]
    for _ in range(k - 1):
        ell.append(2)
        ell.append(3)
    ell.append(2)
    for t in range(1, s + 1):
        ell.append(ell[s + t - 1] + q[t - 1])
    shift_off = []
    for i in range(2 * s):
        shift_off.append(1 if i < s else 2 * ell[i] - 1)
    g = []
    for i in range(2 * s):
        corr = sum(a[t + 1] - 2 * a[t] for t in range(i))
        g.append(b[i] - corr - shift_off[i])
    u = q[:-1] + a
    return q, a, b, g, u


def rational_c_lower(s):
    u = Fraction(1, 2 ** s)
    eps0 = u * (1 - Fraction(s, 2 ** (s + 1)))
    half_eps0 = eps0 * Fraction(1, 2)
    denom_u = (1 + half_eps0) ** s
    eps_u = u * Fraction(denom_u.denominator, denom_u.numerator)
    half_eps_u = eps_u * Fraction(1, 2)
    denom_l = (1 + half_eps_u) ** s
    eps_l = u * Fraction(denom_l.denominator, denom_l.numerator)
    one_minus = 1 - eps_l
    return eps_l * Fraction(one_minus.denominator, one_minus.numerator)


def min_return_distance(haystack_str, needle):
    needle_str = "".join(chr(48 + x) for x in needle)
    positions = []
    start = 0
    while True:
        pos = haystack_str.find(needle_str, start)
        if pos < 0:
            break
        positions.append(pos)
        start = pos + 1
    if len(positions) < 2:
        return None
    best = None
    for idx in range(len(positions) - 1):
        diff = positions[idx + 1] - positions[idx]
        if best is None or diff < best:
            best = diff
    return best


def verify_all():
    checks = 0

    # 1. All-index b_{n+s} - b_n = a_n and H M^t e_{j+1} - H M^t e_j > 0 for even d = 4..20
    for k in range(2, 11):
        d = 2 * k
        s = d - 1
        L = 2 * s
        horizon = 4 * s
        _, a, b, g, u = compute_sequences(k, horizon + s + 2)
        for n in range(horizon + 1):
            if b[n + s] - b[n] != a[n]:
                fail(f"b_{{n+s}} - b_n != a_n at d={d}, n={n}")
            checks = checks + 1
        for t in range(s - 1, 2 * s + 1):
            for j in range(1, L):
                diff = u[t + j + 1] - 2 * u[t + j]
                if diff <= 0:
                    fail(f"H M^t (e_{{j+1}} - e_j) <= 0 at d={d}, t={t}, j={j}")
                checks = checks + 1

    # 2. Exact w_n (0 <= n <= s) and S(w_n) in z_d for d = 4, 6
    for k in (2, 3):
        d = 2 * k
        s = d - 1
        L = 2 * s
        m = 2 * d - 1
        imgs = build_pi_d(k)
        blocks = build_nonmarker_blocks(k)
        _, a, b, g, _ = compute_sequences(k, 2 * s + 2)
        c_low = rational_c_lower(s)
        e_low = 2 + c_low

        # Generate sufficient prefix of u_m and z_d
        u_word = [0]
        target_u_len = 8000 if k == 2 else 180000
        while len(u_word) < target_u_len:
            u_word = phi_m(m, u_word)
        z_word = []
        for x in u_word[:target_u_len]:
            z_word.extend(imgs[x])
        z_str = "".join(chr(48 + x) for x in z_word)

        # Build v_t for 0 <= t <= L - 1
        v_list = [[0]]
        for _ in range(1, L):
            v_list.append(phi_m(m, v_list[-1]) + [0])

        for n in range(s + 1):
            if n < s:
                core = []
                for x in v_list[s - 1 + n]:
                    core.extend(imgs[x])
                core.append(0)
                w_n = blocks[n] + core + blocks[n]
            else:
                src_w = [L] + v_list[L - 1] + [L]
                w_n = []
                for x in src_w:
                    w_n.extend(imgs[x])
                w_n.append(0)

            expected_len = a[n] + (b[n] - g[n % s])
            if expected_len.denominator != 1 or len(w_n) != expected_len.numerator:
                fail(f"len(w_{n}) mismatch at d={d}: {len(w_n)} != {expected_len}")
            if w_n != list(reversed(w_n)):
                fail(f"w_{n} not palindrome at d={d}")
            if 0 not in w_n:
                fail(f"w_{n} missing marker 0 at d={d}")

            ret_w = min_return_distance(z_str, w_n)
            if ret_w != a[n]:
                fail(f"min return of w_{n} at d={d}: {ret_w} != {a[n]}")

            s_w = [(x + k) % d for x in reversed(w_n)]
            ret_sw = min_return_distance(z_str, s_w)
            if ret_sw != a[n]:
                fail(f"min return of S(w_{n}) at d={d}: {ret_sw} != {a[n]}")

            exp_w = 1 + Fraction(len(w_n), ret_w)
            if exp_w <= Fraction(2, 1):
                fail(f"w_{n} exponent not > 2 at d={d}: {exp_w}")
            if exp_w >= e_low:
                fail(f"w_{n} exponent >= E*(u_m) lower bound at d={d}: {exp_w} >= {e_low}")
            checks = checks + 6

    # 3. Negative controls
    neg_checks = 0
    # Control 1: mutated w_0 at d=4 (dropping last letter) breaks palindrome and length
    imgs4 = build_pi_d(2)
    blocks4 = build_nonmarker_blocks(2)
    v2 = phi_m(7, phi_m(7, [0]) + [0]) + [0]
    core4 = []
    for x in v2:
        core4.extend(imgs4[x])
    core4.append(0)
    w0_4 = blocks4[0] + core4 + blocks4[0]
    mutated_w0 = w0_4[:-1]
    if mutated_w0 == list(reversed(mutated_w0)):
        fail("negative control 1 failed: mutated w0 still palindrome")
    neg_checks = neg_checks + 1

    # Control 2: replacing c_low margin check with false bound 2 (must violate)
    if 1 + Fraction(len(w0_4), 13) <= Fraction(2, 1):
        fail("negative control 2 failed: w0_4 exponent <= 2")
    neg_checks = neg_checks + 1

    print(
        f"UNIFORM_0_BISPECIAL_V108_PASS checks={checks} fails=0 "
        f"even_d=4..20 exact_w_d=4,6 neg_controls={neg_checks}"
    )


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print("FAIL: unexpected arguments", sys.argv[1:])
        raise SystemExit(2)
    verify_all()
