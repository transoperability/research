import sys


def ceil_div_pure(num, den):
    q = 0
    acc = 0
    while acc < num:
        acc += den
        q += 1
    return q


def floor_div_pure(num, den):
    q = 0
    acc = den
    while acc <= num:
        acc += den
        q += 1
    return q


def mu_max_for_d(d):
    if d < 1:
        return 0
    if d == 1:
        return 1
    return 2 * d - 3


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
        q = 0
        while rem >= n:
            rem -= n
            q += 1
        coord[pos] = rem
        rem = q
        pos -= 1
    return tuple(coord)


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


def valid_partners(v, dims):
    k = len(dims)
    partners = []
    for b in range(k - 1):
        if v[b] - 1 >= 0:
            partners.append((b, -1))
        if v[b] + 1 < dims[b]:
            partners.append((b, 1))
    return partners


def shift_coord(v, axis, delta):
    lst = list(v)
    lst[axis] += delta
    return tuple(lst)


def count_edge_uses_and_repeats(dims, v, mu_k, schedule):
    k = len(dims)
    last_axis = k - 1
    total_verts = 1
    for n in dims:
        total_verts *= n

    partners = valid_partners(v, dims)
    partner_set = set(partners)

    a_idx = encode_coord(v, dims)
    b_idx = encode_coord(shift_coord(v, last_axis, 1), dims)

    target_state = list(range(total_verts))
    actual_state = list(range(total_verts))

    all_edge_loads = {}

    def record_edge(u, w):
        key = (u, w) if u < w else (w, u)
        all_edge_loads[key] = all_edge_loads.get(key, 0) + 1

    # Enumerate all active Stage-k lines sharing the edge slot v[last_axis] -> v[last_axis]+1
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

    consec_plaquette_repeats = 0
    consec_axis_repeats = 0
    prev_p = None

    detour_layers = 0
    detour_swaps = 0
    native_layers = 0
    native_swaps = 0

    for hit in range(mu_k):
        p = schedule[hit]
        if p not in partner_set:
            return None

        if prev_p is not None:
            if p == prev_p:
                consec_plaquette_repeats += 1
            if p[0] == prev_p[0]:
                consec_axis_repeats += 1
        prev_p = p

        # Native parallel layer: (A,B) + all other active lines
        native_layer = [(a_idx, b_idx)] + other_lines
        target_state, ok_t = apply_layer(target_state, native_layer)
        if not ok_t:
            return None
        native_layers += 1
        native_swaps += len(native_layer)

        # Detour 4-layer word for partner p = (b, sigma):
        # tau_{C,D} * pi * tau_{C,D} * pi = tau_{A,B} * tau_{C,D}
        b_axis, sigma = p
        c_coord = shift_coord(v, b_axis, sigma)
        d_coord = shift_coord(c_coord, last_axis, 1)
        c_idx = encode_coord(c_coord, dims)
        d_idx = encode_coord(d_coord, dims)

        non_p_lines = []
        for u_o, w_o in other_lines:
            if (u_o == c_idx and w_o == d_idx) or (u_o == d_idx and w_o == c_idx):
                continue
            non_p_lines.append((u_o, w_o))

        word_layers = [
            [(a_idx, c_idx), (b_idx, d_idx)] + non_p_lines,
            [(c_idx, d_idx)],
            [(a_idx, c_idx), (b_idx, d_idx)],
            [(c_idx, d_idx)],
        ]
        for lyr in word_layers:
            actual_state, ok_a = apply_layer(actual_state, lyr)
            if not ok_a:
                return None
            detour_layers += 1
            detour_swaps += len(lyr)
            for u_e, w_e in lyr:
                record_edge(u_e, w_e)

    perm_match = (actual_state == target_state)

    bridge_loads = []
    par_loads = []
    for p_item in partners:
        b_axis, sigma = p_item
        c_coord = shift_coord(v, b_axis, sigma)
        d_coord = shift_coord(c_coord, last_axis, 1)
        c_idx = encode_coord(c_coord, dims)
        d_idx = encode_coord(d_coord, dims)
        ac_key = (a_idx, c_idx) if a_idx < c_idx else (c_idx, a_idx)
        bd_key = (b_idx, d_idx) if b_idx < d_idx else (d_idx, b_idx)
        cd_key = (c_idx, d_idx) if c_idx < d_idx else (d_idx, c_idx)
        bridge_loads.append(all_edge_loads.get(ac_key, 0))
        bridge_loads.append(all_edge_loads.get(bd_key, 0))
        par_loads.append(all_edge_loads.get(cd_key, 0))

    return {
        "perm_match": perm_match,
        "delta_d": detour_layers - native_layers,
        "delta_g": detour_swaps - native_swaps,
        "bridge_max": max(bridge_loads) if bridge_loads else 0,
        "bridge_sum": sum(bridge_loads),
        "par_max": max(par_loads) if par_loads else 0,
        "par_sum": sum(par_loads),
        "consec_plaquette_repeats": consec_plaquette_repeats,
        "consec_axis_repeats": consec_axis_repeats,
        "num_partners": len(partners),
    }


def check_edge_disjointness(dims, v):
    k = len(dims)
    last_axis = k - 1
    partners = valid_partners(v, dims)
    a_idx = encode_coord(v, dims)
    b_idx = encode_coord(shift_coord(v, last_axis, 1), dims)
    seen_edges = set()
    seen_partner_verts = set()
    for b_axis, sigma in partners:
        c_coord = shift_coord(v, b_axis, sigma)
        d_coord = shift_coord(c_coord, last_axis, 1)
        c_idx = encode_coord(c_coord, dims)
        d_idx = encode_coord(d_coord, dims)
        if c_idx in seen_partner_verts or d_idx in seen_partner_verts:
            return False, len(partners)
        if c_idx in (a_idx, b_idx) or d_idx in (a_idx, b_idx):
            return False, len(partners)
        seen_partner_verts.add(c_idx)
        seen_partner_verts.add(d_idx)
        for u, w in ((a_idx, c_idx), (b_idx, d_idx), (c_idx, d_idx)):
            key = (u, w) if u < w else (w, u)
            if key in seen_edges:
                return False, len(partners)
            seen_edges.add(key)
    return True, len(partners)


def axis_interleaved_schedule(partners, mu_k, r):
    by_axis = {}
    for p in partners:
        by_axis.setdefault(p[0], []).append(p)
    axes = sorted(by_axis.keys())
    pool = []
    idx = 0
    while len(pool) < r:
        added = False
        for ax in axes:
            lst = by_axis[ax]
            if idx < len(lst):
                pool.append(lst[idx])
                added = True
                if len(pool) == r:
                    break
        if not added:
            break
        idx += 1
    sched = []
    pos = 0
    for _ in range(mu_k):
        sched.append(pool[pos])
        pos += 1
        if pos == len(pool):
            pos = 0
    return pool, sched


def closed_form_axis_repeats(pool, mu_k, r):
    distinct_axes = len(set(p[0] for p in pool))
    if distinct_axes == 1:
        return mu_k - 1
    if r == 1:
        return mu_k - 1
    if mu_k <= r:
        return 0
    # In the axis-interleaved pool, the wrap-around transition pool[r-1] -> pool[0]
    # repeats axis 0 iff pool[r-1] has axis 0 (i.e. r - 1 is divisible by distinct_axes).
    rem = r - 1
    while rem >= distinct_axes:
        rem -= distinct_axes
    if rem == 0:
        return floor_div_pure(mu_k - 1, r)
    return 0


def run_checks(negative_mode):
    passed = 0
    failed = 0
    cases_checked = 0

    def record(ok, label):
        nonlocal passed, failed
        if ok:
            passed += 1
        else:
            failed += 1
            print("FAIL:", label)

    # 1. Plaquette count and strict edge disjointness across 2D, 3D, 4D grids
    disjoint_configs = [
        ((4, 4), (0, 1), 1),
        ((4, 4), (1, 1), 2),
        ((4, 4), (3, 1), 1),
        ((4, 4, 4), (0, 0, 1), 2),
        ((4, 4, 4), (1, 0, 1), 3),
        ((4, 4, 4), (1, 1, 1), 4),
        ((4, 2, 4), (1, 0, 1), 3),
        ((4, 4, 4, 4), (1, 1, 1, 1), 6),
        ((4, 4, 4, 4), (0, 1, 2, 1), 5),
        ((2, 2, 2), (0, 0, 0), 2),
    ]
    for dims, v, exp_p in disjoint_configs:
        ok_disj, count_p = check_edge_disjointness(dims, v)
        record(ok_disj and count_p == exp_p, "disjoint_" + str(dims) + "_" + str(v))
        cases_checked += 1

    # 2. Exact grid permutation, penalty invariance, minimax loads, conservation, and crosstalk
    sim_configs = [
        ((4, 4), (1, 0), 1),
        ((4, 4), (1, 0), 3),
        ((4, 4), (1, 0), 5),
        ((4, 4, 4), (1, 1, 0), 1),
        ((4, 4, 4), (1, 1, 0), 3),
        ((4, 4, 4), (1, 1, 0), 4),
        ((4, 4, 4), (1, 1, 0), 5),
        ((4, 4, 4), (1, 1, 0), 7),
        ((4, 4, 4, 4), (1, 1, 1, 0), 5),
    ]
    for dims, v, mu_k in sim_configs:
        partners = valid_partners(v, dims)
        max_r = len(partners)
        for r in range(1, max_r + 1):
            pool, sched = axis_interleaved_schedule(partners, mu_k, r)
            res = count_edge_uses_and_repeats(dims, v, mu_k, sched)
            if res is None:
                record(False, "sim_none_" + str(dims) + "_r" + str(r))
                continue

            q_ceil = ceil_div_pure(mu_k, r)
            exp_bridge_max = 2 * q_ceil
            exp_par_max = mu_k + q_ceil
            exp_consec_p = (mu_k - 1) if r == 1 else 0
            exp_consec_ax = closed_form_axis_repeats(pool, mu_k, r)

            if negative_mode and dims == (4, 4, 4) and mu_k == 3 and r == 2:
                # Intentional negative control: corrupt expected bridge_max by -2
                exp_bridge_max -= 2

            ok_all = (
                res["perm_match"]
                and res["delta_d"] == 3 * mu_k
                and res["delta_g"] == 4 * mu_k
                and res["bridge_max"] == exp_bridge_max
                and res["bridge_sum"] == 4 * mu_k
                and res["par_max"] == exp_par_max
                and res["par_sum"] == (len(partners) + 1) * mu_k
                and res["consec_plaquette_repeats"] == exp_consec_p
                and res["consec_axis_repeats"] == exp_consec_ax
            )
            record(ok_all, "sim_" + str(dims) + "_mu" + str(mu_k) + "_r" + str(r))
            cases_checked += 1

    # 3. Verify Table 1 values (n_k = 4, 8, 16, 32 with mu_max = 1, 3, 5, 7) for r = 1..4
    table_rows = []
    for d_k in (2, 3, 4, 5):
        n_k = 1 << d_k
        mu_k = mu_max_for_d(d_k)
        for r in (1, 2, 3, 4):
            q_ceil = ceil_div_pure(mu_k, r)
            b_max = 2 * q_ceil
            p_max = mu_k + q_ceil
            c_rep = (mu_k - 1) if r == 1 else 0
            table_rows.append((n_k, mu_k, r, 3 * mu_k, 4 * mu_k, b_max, p_max, c_rep))

    for row in table_rows:
        n_k, mu_k, r, d_d, d_g, b_max, p_max, c_rep = row
        if r == 1:
            ok_t = (b_max == 2 * mu_k and p_max == 2 * mu_k and c_rep == mu_k - 1)
        else:
            if negative_mode and n_k == 16 and r == 4:
                ok_t = (c_rep == 1)
            else:
                ok_t = (c_rep == 0 and b_max <= 2 * mu_k and p_max <= 2 * mu_k)
        record(ok_t, "table_" + str(n_k) + "_r" + str(r))

    print("PASSED=" + str(passed) + " FAILED=" + str(failed) + " CASES=" + str(cases_checked))
    for row in table_rows:
        n_k, mu_k, r, d_d, d_g, b_max, p_max, c_rep = row
        print(
            "TBL nk=" + str(n_k)
            + " mu=" + str(mu_k)
            + " r=" + str(r)
            + " dD=" + str(d_d)
            + " dG=" + str(d_g)
            + " bmax=" + str(b_max)
            + " pmax=" + str(p_max)
            + " consec=" + str(c_rep)
        )
    return 0 if failed == 0 else 1


def main():
    neg = ("--negative" in sys.argv)
    rc = run_checks(neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
