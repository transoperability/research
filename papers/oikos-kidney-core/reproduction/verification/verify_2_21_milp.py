from fractions import Fraction


def make_Ha(a):
    return [(1, 1, 1)] * (2 * a) + [(2, 2, 1)] * a + [(1, 2, 2)] * a + [(2, 1, 2)] * a


def clique_attainable_matched(c, d_cap):
    """Exact set of (m0, m1, m2, used_d) achievable in a single complete graph K_{c0+c1+c2}
    using a disjoint matching plus at most d_cap altruistic donors (each donor matches 1 vertex)."""
    n0, n1, n2 = c
    total_v = n0 + n1 + n2
    out = set()
    for m0 in range(n0 + 1):
        for m1 in range(n1 + 1):
            for m2 in range(n2 + 1):
                matched = m0 + m1 + m2
                # To match `matched` vertices in a clique using edges (2 each) and d_c donors (1 each),
                # we need 0 <= d_c <= matched and (matched - d_c) even.
                # Minimum donors needed is matched % 2.
                min_d = matched % 2
                if min_d <= d_cap:
                    # Also every single matched vertex can be given a donor, but any extra donors beyond min_d
                    # only relax the budget; keep Pareto-minimal donor count min_d for this (m0, m1, m2).
                    # Wait: check whether matching a subset of size `matched` in a complete graph always exists
                    # when (matched - d_c) is even: yes, complete graph K_v contains a matching of any even size <= v.
                    if matched <= total_v:
                        out.add((m0, m1, m2, min_d))
    return out


def exact_edge_check(cliques, d_budget):
    """Exact feasibility check replacing scipy.optimize.milp (pure integer DP over cliques)."""
    # Pairwise Pareto frontiers for blocking coalitions
    pair_frontiers = {}
    for p, q in ((0, 1), (0, 2), (1, 2)):
        ach = {(0, 0)}
        for c in cliques:
            step = {(ap, aq) for ap in range(c[p] + 1) for aq in range(c[q] + 1) if (ap + aq) % 2 == 0}
            pts = sorted({(x + dx, y + dy) for x, y in ach for dx, dy in step}, reverse=True)
            fr, my = [], -1
            for x, y in pts:
                if y > my:
                    fr.append((x, y))
                    my = y
            ach = set(fr)
        pair_frontiers[(p, q)] = sorted(ach)

    # Single-organization lower bounds
    s_lb = [sum(2 * (c[p] // 2) for c in cliques) for p in range(3)]

    # Exact DP of attainable (m0, m1, m2) with total donors <= d_budget
    # Store dict: (m0, m1, m2) -> minimum donors required
    dp = {(0, 0, 0): 0}
    for c in cliques:
        step = clique_attainable_matched(c, d_budget)
        ndp = {}
        for (m0, m1, m2), dc in dp.items():
            for dm0, dm1, dm2, dd in step:
                tot_d = dc + dd
                if tot_d <= d_budget:
                    key = (m0 + dm0, m1 + dm1, m2 + dm2)
                    prev = ndp.get(key)
                    if prev is None or tot_d < prev:
                        ndp[key] = tot_d
        dp = ndp

    for m in dp:
        if any(m[p] < s_lb[p] for p in range(3)):
            continue
        ok = True
        for (p, q), fr in pair_frontiers.items():
            # Not strictly blocked by coalition {p, q}: no (ap, aq) in fr has ap > m[p] and aq > m[q]
            if any(ap > m[p] and aq > m[q] for ap, aq in fr):
                ok = False
                break
        if ok:
            return True
    return False


def exact_parity_lp_ceiling():
    """Exact primal-dual Fraction certificate for the unrestricted odd-clique parity LP (K_3..K_11)."""
    types = []
    for v in (3, 5, 7, 9, 11):
        for a in range(v, -1, -1):
            for b in range(a, -1, -1):
                c = v - a - b
                if c > b or c < 0:
                    continue
                shifts = list({(a, b, c), (b, c, a), (c, a, b)})
                V_orb, C_orb = v * len(shifts), len(shifts)
                s1_orb = sum(1 for x, _, _ in shifts if x % 2 == 1)
                s2_orb = sum(1 for x, y, _ in shifts if (x + y) % 2 == 1)
                r0 = Fraction(2 * C_orb - 3 * s2_orb, 2 * V_orb)
                r1 = Fraction(C_orb - s1_orb, V_orb)
                r2 = Fraction(C_orb - s2_orb, V_orb)
                types.append((v, (a, b, c), (r0, r1, r2)))

    # Primal certificate: w((3,0,0)) = 3/5, w((1,1,1)) = 2/5
    by_key = {t[1]: t[2] for t in types}
    primal_weights = {(3, 0, 0): Fraction(3, 5), (1, 1, 1): Fraction(2, 5)}
    if sum(primal_weights.values()) != 1:
        raise RuntimeError("Primal weights do not sum to 1")
    primal_vals = [
        sum(w * by_key[k][i] for k, w in primal_weights.items())
        for i in range(3)
    ]
    primal_obj = min(primal_vals)

    # Dual certificate: lambda = (2/5, 3/5, 0)
    lam = (Fraction(2, 5), Fraction(3, 5), Fraction(0))
    if sum(lam) != 1 or any(x < 0 for x in lam):
        raise RuntimeError("Invalid dual weights")
    dual_obj = max(sum(lam[i] * t[2][i] for i in range(3)) for t in types)
    if primal_obj != dual_obj or primal_obj != Fraction(2, 15):
        raise RuntimeError(f"LP duality gap: primal={primal_obj}, dual={dual_obj}")
    return primal_obj


for a in (1, 2):
    cl = make_Ha(a)
    V = sum(sum(c) for c in cl)
    d_fail, d_pass = 2 * a - 2, 2 * a - 1
    f_ok = exact_edge_check(cl, d_fail)
    p_ok = exact_edge_check(cl, d_pass)
    if f_ok is not False or p_ok is not True:
        raise RuntimeError(f"Unexpected threshold for H_{a}")
    print(f"Exact edge-level H_{a} (|V|={V}): d={d_fail} feasible={f_ok} (expect False), d={d_pass} feasible={p_ok} (expect True)")

opt = exact_parity_lp_ceiling()
print(f"Unrestricted LP ceiling (all K_3..K_11 incl zeros) = {opt} ({float(opt):.8f}; 2/21={2/21:.8f})")
