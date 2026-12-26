import sys


def divmod_pure(num, den):
    q = 0
    rem = num
    while rem >= den:
        rem -= den
        q += 1
    return q, rem


def quad_cost(h, alpha, beta):
    total = 0
    for hp, ap, bp in zip(h, alpha, beta):
        total += ap * hp + bp * hp * hp
    return total


def marginal_gain(hp, ap, bp):
    return ap + bp * (2 * hp + 1)


def greedy_optimal_allocation(mu, alpha, beta):
    p = len(alpha)
    h = [0] * p
    for _ in range(mu):
        best_idx = 0
        best_gain = marginal_gain(h[0], alpha[0], beta[0])
        for j in range(1, p):
            g = marginal_gain(h[j], alpha[j], beta[j])
            if g < best_gain:
                best_gain = g
                best_idx = j
        h[best_idx] += 1
    return tuple(h)


def check_kkt_condition(h, alpha, beta):
    p = len(h)
    max_dec = None
    min_inc = None
    for j in range(p):
        inc = marginal_gain(h[j], alpha[j], beta[j])
        if min_inc is None or inc < min_inc:
            min_inc = inc
        if h[j] > 0:
            dec = marginal_gain(h[j] - 1, alpha[j], beta[j])
            if max_dec is None or dec > max_dec:
                max_dec = dec
    if max_dec is None:
        return True
    return max_dec <= min_inc


def all_compositions(mu, p):
    if p == 1:
        yield (mu,)
        return
    for x in range(mu + 1):
        for rest in all_compositions(mu - x, p - 1):
            yield (x,) + rest


def linear_capped_optimal(mu, weights, caps):
    p = len(weights)
    order = sorted(range(p), key=lambda i: (weights[i], i))
    h = [0] * p
    rem = mu
    for i in order:
        take = caps[i] if caps[i] < rem else rem
        h[i] = take
        rem -= take
        if rem == 0:
            break
    if rem != 0:
        return None
    return tuple(h)


def encode_coord(coord, dims):
    idx = 0
    for c, n in zip(coord, dims):
        idx = idx * n + c
    return idx


def decode_coord(idx, dims):
    coord = [0] * len(dims)
    rem = idx
    pos = len(dims) - 1
    while pos >= 0:
        n = dims[pos]
        q, r = divmod_pure(rem, n)
        coord[pos] = r
        rem = q
        pos -= 1
    return tuple(coord)


def shift_coord(v, axis, delta):
    lst = list(v)
    lst[axis] += delta
    return tuple(lst)


def apply_layer(state, layer):
    out = list(state)
    used = set()
    for u, v in layer:
        if u in used or v in used or u == v:
            return None, False
        used.add(u)
        used.add(v)
        out[u], out[v] = out[v], out[u]
    return out, True


def simulate_allocation_on_grid(dims, v, partners, h):
    k = len(dims)
    last_axis = k - 1
    total_verts = 1
    for n in dims:
        total_verts *= n

    seq = []
    for pid, count in enumerate(h):
        for _ in range(count):
            seq.append(pid)
    mu = len(seq)

    a_idx = encode_coord(v, dims)
    b_idx = encode_coord(shift_coord(v, last_axis, 1), dims)

    other_lines = []
    prefix_total = 1
    for j in range(k - 1):
        prefix_total *= dims[j]
    for p_idx in range(prefix_total):
        p_coord = decode_coord(p_idx, dims[:k - 1])
        if p_coord == v[:k - 1]:
            continue
        u_c = p_coord + (v[last_axis],)
        w_c = p_coord + (v[last_axis] + 1,)
        other_lines.append((encode_coord(u_c, dims), encode_coord(w_c, dims)))

    target_state = list(range(total_verts))
    actual_state = list(range(total_verts))
    detour_layers = 0
    detour_swaps = 0
    native_layers = 0
    native_swaps = 0

    for pid in seq:
        native_layer = [(a_idx, b_idx)] + other_lines
        target_state, ok_t = apply_layer(target_state, native_layer)
        if not ok_t:
            return None
        native_layers += 1
        native_swaps += len(native_layer)

        b_ax, sigma = partners[pid]
        c_coord = shift_coord(v, b_ax, sigma)
        d_coord = shift_coord(c_coord, last_axis, 1)
        c_idx = encode_coord(c_coord, dims)
        d_idx = encode_coord(d_coord, dims)

        non_p = []
        for u_o, w_o in other_lines:
            if (u_o == c_idx and w_o == d_idx) or (u_o == d_idx and w_o == c_idx):
                continue
            non_p.append((u_o, w_o))

        word = [
            [(a_idx, c_idx), (b_idx, d_idx)] + non_p,
            [(c_idx, d_idx)],
            [(a_idx, c_idx), (b_idx, d_idx)],
            [(c_idx, d_idx)],
        ]
        for lyr in word:
            actual_state, ok_a = apply_layer(actual_state, lyr)
            if not ok_a:
                return None
            detour_layers += 1
            detour_swaps += len(lyr)

    return (
        actual_state == target_state
        and detour_layers - native_layers == 3 * mu
        and detour_swaps - native_swaps == 4 * mu
    )


def run_checks(negative_mode):
    passed = 0
    failed = 0
    comps_checked = 0

    def record(ok, label):
        nonlocal passed, failed
        if ok:
            passed += 1
        else:
            failed += 1
            print("FAIL:", label)

    # 1. Exhaustive verification of Theorem 1 (discrete-convex quadratic resource allocation)
    quad_cases = [
        # (name, mu, alpha, beta)
        ("homog_3_4", 3, (2, 2, 2, 2), (1, 1, 1, 1)),
        ("homog_5_4", 5, (3, 3, 3, 3), (1, 1, 1, 1)),
        ("hetero_a_5_4", 5, (1, 3, 6, 8), (1, 1, 1, 1)),
        ("hetero_ab_5_4", 5, (2, 1, 4, 3), (2, 3, 1, 4)),
        ("hetero_ab_7_4", 7, (0, 2, 5, 1), (3, 1, 1, 2)),
        ("hetero_ab_8_3", 8, (1, 4, 2), (2, 1, 3)),
        ("skew_7_4", 7, (1, 10, 12, 15), (1, 1, 1, 1)),
        ("steep_6_4", 6, (2, 2, 2, 2), (1, 2, 4, 8)),
    ]
    table_lines = []
    for name, mu, alpha, beta in quad_cases:
        h_g = greedy_optimal_allocation(mu, alpha, beta)
        c_g = quad_cost(h_g, alpha, beta)
        kkt_ok = check_kkt_condition(h_g, alpha, beta)

        min_c = None
        for h_cand in all_compositions(mu, len(alpha)):
            comps_checked += 1
            cc = quad_cost(h_cand, alpha, beta)
            if min_c is None or cc < min_c:
                min_c = cc

        if negative_mode and name == "hetero_ab_5_4":
            c_g += 1

        ok = (c_g == min_c) and kkt_ok
        record(ok, "quad_" + name)
        table_lines.append(
            "QUAD " + name
            + " mu=" + str(mu)
            + " alpha=" + str(alpha)
            + " beta=" + str(beta)
            + " h=" + str(h_g)
            + " cost=" + str(c_g)
        )

    # 2. Exhaustive check of capped linear model (Proposition 1)
    lin_cases = [
        ("lin_5_4_uncap", 5, (4, 1, 3, 2), (5, 5, 5, 5)),
        ("lin_5_4_cap2", 5, (4, 1, 3, 2), (2, 2, 2, 2)),
        ("lin_7_4_cap3", 7, (5, 2, 3, 8), (3, 2, 3, 3)),
    ]
    for name, mu, w, caps in lin_cases:
        h_l = linear_capped_optimal(mu, w, caps)
        c_l = sum(wp * hp for wp, hp in zip(w, h_l))
        min_lin = None
        for h_cand in all_compositions(mu, len(w)):
            comps_checked += 1
            if any(h_cand[i] > caps[i] for i in range(len(w))):
                continue
            cc = sum(wp * hp for wp, hp in zip(w, h_cand))
            if min_lin is None or cc < min_lin:
                min_lin = cc
        if negative_mode and name == "lin_5_4_cap2":
            c_l += 1
        record(c_l == min_lin, "lin_" + name)

    # 3. Concrete 3D grid simulation verifying (3*mu, 4*mu) penalty invariance for heterogeneous h
    dims = (4, 4, 4)
    v = (1, 1, 0)
    partners = [(0, -1), (0, 1), (1, -1), (1, 1)]
    for name, mu, alpha, beta in quad_cases:
        if len(alpha) != 4:
            continue
        h_g = greedy_optimal_allocation(mu, alpha, beta)
        ok_sim = simulate_allocation_on_grid(dims, v, partners, h_g)
        record(ok_sim, "sim_" + name)

    print("PASSED=" + str(passed) + " FAILED=" + str(failed) + " COMPOSITIONS=" + str(comps_checked))
    for ln in table_lines:
        print(ln)
    return 0 if failed == 0 else 1


def main():
    neg = ("--negative" in sys.argv)
    rc = run_checks(neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
