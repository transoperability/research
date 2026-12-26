import sys


def ceil_div_pure(num, den):
    q = 0
    acc = 0
    while acc < num:
        acc += den
        q += 1
    return q


def divmod_pure(num, den):
    q = 0
    rem = num
    while rem >= den:
        rem -= den
        q += 1
    return q, rem


def closed_form_min_axis_repeats_3_2(mu):
    q, rem = divmod_pure(mu, 3)
    if rem == 0:
        val = q - 1
    elif rem == 1:
        val = q - 2
    else:
        val = q - 1
    return val if val > 0 else 0


def exact_dp_min_axis_repeats_3_2(mu):
    # Plaquette 0: axis 0, offset -1
    # Plaquette 1: axis 1, offset +1 (singleton axis)
    # Plaquette 2: axis 0, offset +1
    cap = ceil_div_pure(mu, 3)
    inf = mu + 5
    # state: (h0, h1, h2, last_p) -> min axis repeats
    dp = {
        (1, 0, 0, 0): 0,
        (0, 1, 0, 1): 0,
        (0, 0, 1, 2): 0,
    }
    axis_of = (0, 1, 0)
    for _step in range(1, mu):
        ndp = {}
        for state, cost in dp.items():
            h0, h1, h2, last_p = state
            counts = (h0, h1, h2)
            for nxt in (0, 1, 2):
                if nxt == last_p:
                    continue
                if counts[nxt] + 1 > cap:
                    continue
                nc = [h0, h1, h2]
                nc[nxt] += 1
                nstate = (nc[0], nc[1], nc[2], nxt)
                ncost = cost + (1 if axis_of[nxt] == axis_of[last_p] else 0)
                prev = ndp.get(nstate)
                if prev is None or ncost < prev:
                    ndp[nstate] = ncost
        dp = ndp
    best = inf
    for cost in dp.values():
        if cost < best:
            best = cost
    return best, cap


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


def simulate_grid_schedule(dims, v, partners, seq):
    k = len(dims)
    last_axis = k - 1
    mu = len(seq)
    total_verts = 1
    for n in dims:
        total_verts *= n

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
    edge_loads = {}

    def rec_edge(u, w):
        key = (u, w) if u < w else (w, u)
        edge_loads[key] = edge_loads.get(key, 0) + 1

    detour_layers = 0
    detour_swaps = 0
    native_layers = 0
    native_swaps = 0
    plaq_rep = 0
    axis_rep = 0

    for t in range(mu):
        pid = seq[t]
        if t > 0:
            if pid == seq[t - 1]:
                plaq_rep += 1
            if partners[pid][0] == partners[seq[t - 1]][0]:
                axis_rep += 1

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
            for u_e, w_e in lyr:
                rec_edge(u_e, w_e)

    bridge_loads = []
    for b_ax, sigma in partners:
        c_coord = shift_coord(v, b_ax, sigma)
        d_coord = shift_coord(c_coord, last_axis, 1)
        c_idx = encode_coord(c_coord, dims)
        d_idx = encode_coord(d_coord, dims)
        ac = (a_idx, c_idx) if a_idx < c_idx else (c_idx, a_idx)
        bd = (b_idx, d_idx) if b_idx < d_idx else (d_idx, b_idx)
        bridge_loads.append(edge_loads.get(ac, 0))
        bridge_loads.append(edge_loads.get(bd, 0))

    return {
        "perm_match": actual_state == target_state,
        "delta_d": detour_layers - native_layers,
        "delta_g": detour_swaps - native_swaps,
        "bridge_max": max(bridge_loads),
        "plaq_rep": plaq_rep,
        "axis_rep": axis_rep,
    }


def run_checks(negative_mode):
    passed = 0
    failed = 0

    def record(ok, label):
        nonlocal passed, failed
        if ok:
            passed += 1
        else:
            failed += 1
            print("FAIL:", label)

    # 1. Exact DP vs closed-form theorem for all mu = 1..15 at (P, A) = (3, 2)
    dp_rows = []
    for mu in range(1, 16):
        dp_val, cap = exact_dp_min_axis_repeats_3_2(mu)
        cf_val = closed_form_min_axis_repeats_3_2(mu)
        if negative_mode and mu == 7:
            # Intentional negative control: corrupt isolated zero mu=7
            cf_val = 1
        record(dp_val == cf_val, "dp_vs_cf_mu" + str(mu))
        dp_rows.append((mu, cap, dp_val))

    # 2. Verify exact zero-set is {1, 2, 3, 4, 5, 7}
    zero_set = tuple(mu for (mu, _cap, val) in dp_rows if val == 0)
    record(zero_set == (1, 2, 3, 4, 5, 7), "zero_set_exact")

    # 3. Verify explicit non-periodic witness schedules on G_{4 x 2 x 4} (v=(1,0,0))
    # Partners: 0=(0,-1), 1=(1,+1), 2=(0,+1) -> P(v)=3, A=2
    dims = (4, 2, 4)
    v = (1, 0, 0)
    partners = [(0, -1), (1, 1), (0, 1)]
    witnesses = {
        1: [0],
        2: [0, 1],
        3: [0, 1, 2],
        4: [0, 1, 2, 1],
        5: [0, 1, 2, 1, 0],
        7: [0, 1, 2, 1, 0, 1, 2],
    }
    for mu, seq in witnesses.items():
        cap = ceil_div_pure(mu, 3)
        res = simulate_grid_schedule(dims, v, partners, seq)
        if res is None:
            record(False, "sim_none_mu" + str(mu))
            continue
        exp_bmax = 2 * cap
        if negative_mode and mu == 4:
            exp_bmax -= 2
        ok_w = (
            res["perm_match"]
            and res["delta_d"] == 3 * mu
            and res["delta_g"] == 4 * mu
            and res["bridge_max"] == exp_bmax
            and res["plaq_rep"] == 0
            and res["axis_rep"] == 0
        )
        record(ok_w, "witness_mu" + str(mu))

    # 4. Also verify a forced-repeat witness at mu=6 and mu=9 (n_k=64 worst case)
    forced_witnesses = {
        6: ([0, 1, 2, 1, 0, 2], 1),
        9: ([0, 1, 2, 1, 0, 2, 1, 0, 2], 2),
    }
    for mu, (seq, exp_ax_rep) in forced_witnesses.items():
        cap = ceil_div_pure(mu, 3)
        res = simulate_grid_schedule(dims, v, partners, seq)
        ok_f = (
            res is not None
            and res["perm_match"]
            and res["delta_d"] == 3 * mu
            and res["delta_g"] == 4 * mu
            and res["bridge_max"] == 2 * cap
            and res["plaq_rep"] == 0
            and res["axis_rep"] == exp_ax_rep
        )
        record(ok_f, "forced_witness_mu" + str(mu))

    print("PASSED=" + str(passed) + " FAILED=" + str(failed) + " ZERO_SET=" + str(zero_set))
    for mu, cap, val in dp_rows:
        print("DP mu=" + str(mu) + " cap=" + str(cap) + " bmax=" + str(2 * cap) + " min_axis_rep=" + str(val))
    return 0 if failed == 0 else 1


def main():
    neg = ("--negative" in sys.argv)
    rc = run_checks(neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
