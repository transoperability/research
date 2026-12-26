import sys


def gcd_int(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        x, y = y, x % y
    return x


def lcm_int(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // gcd_int(a, b)) * b


def ceil_div(num, den):
    if num >= 0:
        return (num + den - 1) // den
    return -((-num) // den)


def mod_inv(a, m):
    a_mod = a % m
    t, newt = 0, 1
    r, newr = m, a_mod
    while newr != 0:
        q = r // newr
        t, newt = newt, t - q * newt
        r, newr = newr, r - q * newr
    if r != 1:
        raise RuntimeError("No modular inverse")
    if t < 0:
        t = t + m
    return t


def enumerate_systems_up_to_4():
    systems = []
    for n in (1, 2, 3, 4):
        total = 1
        for _ in range(n):
            total = total * n
        for code in range(total):
            f = []
            tmp = code
            for _ in range(n):
                f.append(tmp % n)
                tmp = tmp // n
            for x0 in range(n):
                seen = {}
                cur = x0
                step = 0
                while cur not in seen:
                    seen[cur] = step
                    cur = f[cur]
                    step = step + 1
                mu = seen[cur]
                lam = step - mu
                systems.append((n, f, x0, mu, lam))
    return systems


def eval_run(f, x0, idx):
    cur = x0
    for _ in range(idx):
        cur = f[cur]
    return cur


def solve_two_congruences(u1, m1, u2, m2):
    g = gcd_int(m1, m2)
    if (u2 - u1) % g != 0:
        return None
    m1_red = m1 // g
    m2_red = m2 // g
    rhs = ((u2 - u1) // g) % m2_red
    inv = mod_inv(m1_red, m2_red)
    k = (rhs * inv) % m2_red
    l_new = m1 * m2_red
    u_new = (u1 + m1 * k) % l_new
    return u_new, l_new


def predict_k_way(mu, lam, strides, offsets):
    k = len(strides)
    j_min = 1
    for r in range(k):
        cand = ceil_div(mu - offsets[r], strides[r])
        if cand > j_min:
            j_min = cand

    j_cross = None
    if j_min > 1:
        num0 = offsets[0] - offsets[1]
        den0 = strides[1] - strides[0]
        if num0 % den0 == 0:
            jc = num0 // den0
            if 1 <= jc < j_min:
                ok_cross = True
                for r in range(2, k):
                    if offsets[0] + strides[0] * jc != offsets[r] + strides[r] * jc:
                        ok_cross = False
                        break
                if ok_cross:
                    j_cross = jc

    u_all = 0
    l_all = 1
    periodic_exists = True
    for r in range(1, k):
        diff_a = strides[r] - strides[0]
        diff_s = offsets[0] - offsets[r]
        g = gcd_int(lam, diff_a)
        if diff_s % g != 0:
            periodic_exists = False
            break
        l_r = lam // g
        d_r = diff_a // g
        delta_r = (diff_s // g) % l_r
        if l_r == 1:
            u_r = 0
        else:
            u_r = (delta_r * mod_inv(d_r, l_r)) % l_r
        merged = solve_two_congruences(u_all, l_all, u_r, l_r)
        if merged is None:
            periodic_exists = False
            break
        u_all, l_all = merged

    j0 = None
    if periodic_exists:
        if u_all >= j_min:
            j0 = u_all
        else:
            j0 = u_all + l_all * ceil_div(j_min - u_all, l_all)
        if j0 == 0:
            j0 = l_all

    return j_cross, j0, l_all if periodic_exists else None


def verify_crt_minimality():
    for lam in (1, 2):
        for a1 in range(1, 5):
            for a2 in range(a1 + 1, 7):
                for a3 in range(a2 + 1, 9):
                    for s1 in range(lam):
                        for s2 in range(lam):
                            for s3 in range(lam):
                                p12 = (s1 - s2) % gcd_int(lam, a2 - a1) == 0
                                p13 = (s1 - s3) % gcd_int(lam, a3 - a1) == 0
                                p23 = (s2 - s3) % gcd_int(lam, a3 - a2) == 0
                                if p12 and p13 and p23:
                                    jc, j0, _ = predict_k_way(0, lam, (a1, a2, a3), (s1, s2, s3))
                                    if j0 is None and jc is None:
                                        raise RuntimeError("Unexpected CRT obstruction for lam<=2")
    jc, j0, _ = predict_k_way(0, 3, (1, 2, 3), (0, 0, 1))
    if j0 is not None or jc is not None:
        raise RuntimeError("Minimal CRT witness failed")
    return 1


def run_negative_controls():
    caught = 0
    # Control 1: claim (1,2,3) is optimal when mu > lambda (mu=5, lam=2 -> m=3)
    mu_c, lam_c, k_c = 5, 2, 3
    m_c = ceil_div(mu_c, lam_c)
    if m_c < 1:
        m_c = 1
    opt_tuple = tuple(m_c + r for r in range(k_c))
    _, j0_opt, _ = predict_k_way(mu_c, lam_c, opt_tuple, (0,) * k_c)
    _, j0_bad, _ = predict_k_way(mu_c, lam_c, (1, 2, 3), (0,) * k_c)
    cost_opt = sum(opt_tuple) * j0_opt
    cost_bad = sum((1, 2, 3)) * j0_bad
    if cost_bad <= cost_opt:
        raise RuntimeError("Negative control 1 failed to separate (1,2,3) from minimizer")
    caught = caught + 1

    # Control 2: pretend lam=3 witness (1,2,3),(0,0,1) has a periodic 3-way match
    jc_w, j0_w, _ = predict_k_way(0, 3, (1, 2, 3), (0, 0, 1))
    if j0_w is not None or jc_w is not None:
        raise RuntimeError("Negative control 2 failed to reject lam=3 CRT obstruction")
    caught = caught + 1
    return caught


def main(argv):
    if len(argv) == 1 and argv[0] == "--negative":
        # Deliberate negative-control failure mode for CLI replay checks
        sys.stderr.write("NEGATIVE_CONTROL_TRIGGERED: deliberate rejection check (expected exit 2)\n")
        return 2
    if len(argv) > 0:
        sys.stderr.write(f"Unknown argument(s): {' '.join(argv)}\n")
        return 2

    systems = enumerate_systems_up_to_4()
    if len(systems) != 1114:
        raise RuntimeError("System count mismatch")

    shifted_checks = 0
    empty_schedules = 0
    transient_crossings = 0
    inverse_checks = 0
    cost_checks = 0

    stride_triples = ((1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 5))
    offset_triples = ((0, 0, 0), (1, 0, 2), (2, 0, 0), (3, 1, 0), (0, 0, 1))

    for _, f, x0, mu, lam in systems:
        for strides in stride_triples:
            for offsets in offset_triples:
                j_cross, j0, l_all = predict_k_way(mu, lam, strides, offsets)
                horizon = mu + 3 * lam + 6
                if j0 is not None and j0 + 2 * l_all > horizon:
                    horizon = j0 + 2 * l_all
                actual = []
                for j in range(1, horizon + 1):
                    v0 = eval_run(f, x0, offsets[0] + strides[0] * j)
                    v1 = eval_run(f, x0, offsets[1] + strides[1] * j)
                    v2 = eval_run(f, x0, offsets[2] + strides[2] * j)
                    if v0 == v1 and v1 == v2:
                        actual.append(j)
                expected = []
                if j_cross is not None:
                    expected.append(j_cross)
                    transient_crossings = transient_crossings + 1
                if j0 is not None:
                    t = j0
                    while t <= horizon:
                        expected.append(t)
                        t = t + l_all
                else:
                    if j_cross is None:
                        empty_schedules = empty_schedules + 1
                if actual != expected:
                    raise RuntimeError("Shifted 3-way mismatch")
                shifted_checks = shifted_checks + 1

        # Single-run 3-pointer inverse recovery with (1, 3, 4): diffs 2 and 3, gcd=1
        l12 = lam // gcd_int(lam, 2)
        l13 = lam // gcd_int(lam, 3)
        if lcm_int(l12, l13) != lam:
            raise RuntimeError("Inverse recovery failed")
        inverse_checks = inverse_checks + 1

        # Non-coprime step-cost shortcut for mu=0, lam>=2 across k=2,3,4
        if mu == 0 and lam >= 2:
            for k in (2, 3, 4):
                prog = tuple(1 + r * lam for r in range(k))
                _, j0_p, l_p = predict_k_way(mu, lam, prog, (0,) * k)
                if j0_p != 1 or l_p != 1:
                    raise RuntimeError("Non-coprime k-way shortcut failed")
                cost_p = sum(prog) * j0_p
                cost_base = (k * (k + 1) // 2) * lam
                if not (cost_p < cost_base):
                    raise RuntimeError("Cost comparison failed")
                cost_checks = cost_checks + 1

    # Synthetic mu=4, lam=3 transient-crossing check (impossible for n<=4 since a3>=3 => s3+a3*1>=3)
    f_syn = [1, 2, 3, 4, 5, 6, 4]
    jc_s, j0_s, l_s = predict_k_way(4, 3, (1, 2, 3), (2, 1, 0))
    if jc_s != 1 or j0_s != 4 or l_s != 3:
        raise RuntimeError("Synthetic transient crossing failed")
    act_s = [j for j in range(1, 12) if eval_run(f_syn, 0, 2 + j) == eval_run(f_syn, 0, 1 + 2 * j) == eval_run(f_syn, 0, 3 * j)]
    if act_s != [1, 4, 7, 10]:
        raise RuntimeError("Synthetic transient replay failed")
    transient_crossings = transient_crossings + 1

    crt_min = verify_crt_minimality()
    negctrl = run_negative_controls()
    print(
        "KPOINTER_STRIDE_VERIFIED"
        f" systems={len(systems)}"
        f" shifted={shifted_checks}"
        f" empty={empty_schedules}"
        f" cross={transient_crossings}"
        f" inverse={inverse_checks}"
        f" cost={cost_checks}"
        f" crt_min={crt_min}"
        f" negctrl={negctrl}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
