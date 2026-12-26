"""Exact pure-integer / Fraction verifier for the 120-block tip=96/25 stack.

Stdlib only. Read and print only. No file writes, no env switches, no exec/eval.
Independently reconstructs the 120-block contact graph, checks equilibrium and
clearances, verifies the 22-block single-contact upper bound R*, and runs the
4-state min-sum cut-slack variable elimination for the fixed-force lower bound.
"""
from fractions import Fraction as Q
from itertools import product

# Raw data for N=120, tip=96/25, roots (1, 36, 51) at spine indices (1, 4, 7).
# Force scale F = 10^8, moment scale U = 10^12.
F_SCALE = 10**8
U_SCALE = 10**12
ROOTS = {1: 1, 4: 36, 7: 51}

T_FIRST47 = [
    26089619, 73910381, 126089619, 91882222, 182028159, 317971841,
    156202219, 125825940, 574174060, 221752788, 4073152, 895926848,
    290068467, 3414004685, 1285995315, 362325872, 3151678813, 1748321187,
    439581276, 2812097537, 2287902463, 522866603, 7489230934, 2910769066,
    613238646, 6975992288, 3624007712, 711810011, 6364182277, 4435817723,
    819772252, 5644410025, 5355589975, 938415701, 4805994324, 6394005676,
    1069148165, 3836846159, 7563153841, 1213513701, 2723332458, 8876667542,
    1373212192, 1450120266, 10349879734, 1550120266, 12000000000,
]

M_RAW = [
    741527697776, 1851004712983, 4081527697776, 2059513227047, 3469858032068,
    8880279021351, 2807349679234, 2070961583519, 13982649334043, 3192638471674,
    26449859670, 19112783720101, 3300291310645, 6056468848049, 24048605140746,
    3168553640651, 3264588260570, 28589429856504, 2812071554527, 822555022687,
    32538984606833, 2230991085208, -30377396008138, 35694427497558, 1415073057506,
    -32059511669818, 37838021854053, 345646547902, -32854398192424, 38729994464324,
    -1003523150527, -32471091695599, 38101823683634, -2665984717706, -30587007302640,
    35649511992624, -4682747651255, -26840061057196, 31026542929458, -7102715288502,
    -20820471339487, 23836293267634, -9983348553993, -12061976094357, 13623704970230,
    -13391534765693, -133965507743, 1590299652297, 8690374950565, 8668634587532,
    8646894224499, 8625153861466, 8603413498433, 8581673135400, 8559932772366,
    8526051744906, 8479726536407, 8420638065304, 8348450456266, 8262809678538,
    8163342032989, 8049652466254, 7921322686532, 7777909051006, 7618940189182,
    7443914319566, 7252296208566, 7043513709927, 6816953809804, 6571958085920,
    6307817468131, 6023766160681, 5718974551500, 5392540888339, 5043481441472,
    4670718792626, 4273067781704, 3849218494912, 3397715472478, 2916932024072,
    2405038123070, 1859959739298, 1279326552560, 660403578011, -28900059356632,
    -28267864914814, -27635670472996, -26655178077566, -25674685682137, -24694193286708,
    -23713700891278, -22733208495849, -21752716100419, -20772223704990, -19791731309561,
    -18823379578559, -17867472028596, -16924327741236, -15994282591812, -15077690611078,
    -14174925498164, -13286382306437, -12412479327696, -11553660204760, -10710396308122,
    -9883189419275, -9072574771813, -8279124511990, -7503451653650, -6746214619072,
    -6008122478398, -5289941027386, -4592499878105, -3916700782803, -3263527471208,
    -2634057361591, -2029475614051, -1451092142381, -900362406352, -378913096296,
    111425761164, 568580135855, 990179707579, 1373489491492, 1715318671944,
    2011896284983, 2258697173869, 1565271050961, 934065833246, 373970221464,
    726447885835, 979372101898, 1107854507577, 406724844026, -45521198756,
]


def build_stack():
    """Construct edge list, node layers, and tower forces."""
    layers = {"B0": 17}
    for s in range(1, 16):
        layers[f"B{s}"] = 17 - s
        layers[f"S{s}"] = 17 - s
    layers["B16"] = 1
    for s in sorted(ROOTS):
        for i in range(1, ROOTS[s] + 1):
            layers[f"C{s}_{i}"] = 17 - s + i

    edges = [("B0", "B1"), ("B0", "S1")]
    for s in range(1, 16):
        edges.append((f"B{s}", f"B{s+1}"))
        edges.append((f"S{s}", f"B{s+1}"))
        if s < 15:
            edges.append((f"S{s}", f"S{s+1}"))
    edges.append(("B16", "TABLE"))
    for s in sorted(ROOTS):
        for i in range(1, ROOTS[s] + 1):
            dst = f"S{s}" if i == 1 else f"C{s}_{i-1}"
            edges.append((f"C{s}_{i}", dst))

    t_list = list(T_FIRST47)
    for s in sorted(ROOTS):
        m = ROOTS[s]
        for i in range(1, m + 1):
            t_list.append(F_SCALE * (m - i + 1))

    if len(edges) != 135 or len(t_list) != 135 or len(M_RAW) != 135 or len(layers) != 120:
        raise ValueError("Stack size mismatch")
    return layers, edges, t_list, list(M_RAW)


def eliminate_cut(layers, edges, t_list, m_raw, c_int, r_scaled, u_scaled, f_scaled, sign, penalty):
    """Exact 4-state min-sum variable elimination for cut-slack sign in {+1, -1}.

    Each block v has state (a_v in {0,1}, sigma_v in {-1,+1}).
    Eliminates tower chains top-down, then spine rows (B0, B1, S1, ..., B15, S15, B16).
    Every intermediate factor scope has size at most 3.
    """
    nodes = list(layers.keys())
    factors = []

    def unary(v):
        vals = {}
        for a in (0, 1):
            for sig in (-1, 1):
                if a == 0:
                    vals[((a, sig),)] = 0
                else:
                    xv = 2 * c_int[v] + sig * r_scaled
                    vals[((a, sig),)] = (-f_scaled * xv if sign == 1 else f_scaled * xv) - penalty
        return ([v], vals)

    for v in nodes:
        factors.append(unary(v))

    for (u, v), t_orig in zip(edges, t_list):
        t_sc = t_orig * (f_scaled // F_SCALE)
        if v == "TABLE":
            vals = {}
            for a in (0, 1):
                for sig in (-1, 1):
                    if a == 0:
                        vals[((a, sig),)] = 0
                    else:
                        xu = 2 * c_int[u] + sig * r_scaled
                        lo = t_sc * (xu - u_scaled)
                        hi = t_sc * min(xu + u_scaled, 0)
                        vals[((a, sig),)] = hi if sign == 1 else -lo
            factors.append(([u], vals))
        else:
            vals = {}
            for au in (0, 1):
                for su in (-1, 1):
                    for av in (0, 1):
                        for sv in (-1, 1):
                            if au == av:
                                vals[((au, su), (av, sv))] = 0
                            else:
                                xu = 2 * c_int[u] + su * r_scaled
                                xv = 2 * c_int[v] + sv * r_scaled
                                lo = t_sc * (max(xu, xv) - u_scaled)
                                hi = t_sc * (min(xu, xv) + u_scaled)
                                if au == 1 and av == 0:
                                    vals[((au, su), (av, sv))] = hi if sign == 1 else -lo
                                else:
                                    vals[((au, su), (av, sv))] = -lo if sign == 1 else hi
            factors.append(([u, v], vals))

    elim_order = []
    for s in sorted(ROOTS):
        for i in range(ROOTS[s], 0, -1):
            elim_order.append(f"C{s}_{i}")
    elim_order.append("B0")
    for s in range(1, 16):
        elim_order.append(f"B{s}")
        elim_order.append(f"S{s}")
    elim_order.append("B16")

    states = [(a, sig) for a in (0, 1) for sig in (-1, 1)]
    max_scope = 0

    for var in elim_order:
        involved = [fac for fac in factors if var in fac[0]]
        remaining = [fac for fac in factors if var not in fac[0]]
        scope_set = []
        for sc, _ in involved:
            for v in sc:
                if v != var and v not in scope_set:
                    scope_set.append(v)
        if len(scope_set) > max_scope:
            max_scope = len(scope_set)
        if len(scope_set) > 3:
            raise ValueError(f"Scope exceeded 3: {scope_set}")

        # Precompute index maps for fast exact integer lookup.
        maps = []
        for sc, tab in involved:
            idxs = [scope_set.index(v) if v != var else -1 for v in sc]
            maps.append((idxs, tab))

        new_tab = {}
        for assign in product(states, repeat=len(scope_set)):
            best = None
            for vstate in states:
                total = 0
                for idxs, tab in maps:
                    k = tuple(vstate if i == -1 else assign[i] for i in idxs)
                    total += tab[k]
                if best is None or total < best:
                    best = total
            new_tab[assign] = best
        remaining.append((scope_set, new_tab))
        factors = remaining

    total_min = sum(tab[()] for _, tab in factors)
    return total_min, max_scope


def main():
    layers, edges, t_list, m_raw = build_stack()

    # 1. Equilibrium and geometry checks in exact integer arithmetic.
    net_f = {v: 0 for v in layers}
    c_int = {v: 0 for v in layers}
    table_m = None
    for (u, v), t, m in zip(edges, t_list, m_raw):
        if t <= 0:
            raise ValueError(f"Nonpositive force on {u}->{v}")
        net_f[u] += t
        c_int[u] += m
        if v == "TABLE":
            table_m = m
        else:
            net_f[v] -= t
            c_int[v] -= m

    for v, nf in net_f.items():
        if nf != F_SCALE:
            raise ValueError(f"Force residual at {v}: {nf}")

    if sum(c_int.values()) != table_m:
        raise ValueError("Global moment balance failed")

    # Rightmost block and tip coordinate.
    max_v = max(layers.keys(), key=lambda v: c_int[v])
    tip = Q(c_int[max_v], U_SCALE) + Q(1, 2)
    if max_v != "B1" or tip != Q(96, 25):
        raise ValueError(f"Unexpected rightmost/tip: {max_v}, {tip}")

    # Footprints: 269 incident block checks.
    fp_count = 0
    for (u, v), t, m in zip(edges, t_list, m_raw):
        if v == "TABLE":
            if m >= 0:
                raise ValueError("Table contact not strictly negative")
        else:
            for k in (u, v):
                slack = t * U_SCALE - 2 * abs(m * F_SCALE - c_int[k] * t)
                if slack <= 0:
                    raise ValueError(f"Footprint violation {u}->{v} at {k}")
                fp_count += 1

    # Noncontact clearance checks (same layer and adjacent layers).
    edge_set = set()
    for u, v in edges:
        if v != "TABLE":
            edge_set.add((u, v))
            edge_set.add((v, u))

    nodes = sorted(layers.keys())
    min_gap = None
    min_gap_pair = None
    clear_count = 0
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            u, v = nodes[i], nodes[j]
            if abs(layers[u] - layers[v]) <= 1 and (u, v) not in edge_set:
                gap = abs(c_int[u] - c_int[v]) - U_SCALE
                if gap <= 0:
                    raise ValueError(f"Clearance violation {u}|{v}")
                clear_count += 1
                if min_gap is None or gap < min_gap:
                    min_gap = gap
                    min_gap_pair = (u, v)

    geom_cap = Q(min_gap, 2 * U_SCALE)
    if geom_cap != Q(1116379231, U_SCALE):
        raise ValueError(f"Unexpected geometry cap: {geom_cap}")

    # 2. Single-contact upper bound (independent of force redistribution).
    a_set = {f"C7_{i}" for i in range(30, 52)}
    out_edges = [(u, v) for u, v in edges if u in a_set and v not in a_set]
    in_edges = [(u, v) for u, v in edges if u not in a_set and v in a_set]
    if len(a_set) != 22 or out_edges != [("C7_30", "C7_29")] or in_edges:
        raise ValueError("Single-contact cut structure mismatch")

    x_anchor = Q(c_int["C7_29"], U_SCALE)
    s_a = sum((Q(c_int[v], U_SCALE) for v in a_set), Q(0))
    if x_anchor != Q(-675799095302, U_SCALE) or s_a != Q(-3916700782803, U_SCALE):
        raise ValueError("Anchor or moment sum mismatch")

    def bridge_slack(rho):
        return 22 * (x_anchor - rho + Q(1, 2)) - s_a - 22 * rho

    r_star = Q(49120686159, 44 * U_SCALE)
    if bridge_slack(r_star) != 0:
        raise ValueError("Bridge slack nonzero at R*")
    if bridge_slack(geom_cap) >= 0:
        raise ValueError("Bridge slack not negative at geom_cap")
    if bridge_slack(r_star + Q(1, 44 * U_SCALE)) >= 0:
        raise ValueError("Negative control R*+eps failed")
    gap_to_cap = geom_cap - r_star
    if gap_to_cap != Q(1, 8800000000000):
        raise ValueError("Gap to cap mismatch")

    # 3. Fixed-force cut-slack lower bound via 4-state variable elimination.
    # Scale by 11000 so R* = 49120686159 / (44 * 10^12) is an exact integer numerator:
    # 2 * U_scaled * R* = 2 * (11000 * 10^12) * 49120686159 / (44 * 10^12) = 24560343079500.
    mult = 11000
    u_sc = U_SCALE * mult
    f_sc = F_SCALE * mult
    c_sc = {v: c_int[v] * mult for v in layers}
    r_sc = 24560343079500
    if Q(r_sc, 2 * u_sc) != r_star:
        raise ValueError("Scaled radius mismatch")

    min_p_rstar, scope_p1 = eliminate_cut(layers, edges, t_list, m_raw, c_sc, r_sc, u_sc, f_sc, +1, 0)
    min_m_rstar, scope_m1 = eliminate_cut(layers, edges, t_list, m_raw, c_sc, r_sc, u_sc, f_sc, -1, 0)
    min_p_zero, scope_p0 = eliminate_cut(layers, edges, t_list, m_raw, c_sc, 0, u_sc, f_sc, +1, 1)
    min_m_zero, scope_m0 = eliminate_cut(layers, edges, t_list, m_raw, c_sc, 0, u_sc, f_sc, -1, 1)
    min_p_over, _ = eliminate_cut(layers, edges, t_list, m_raw, c_sc, r_sc + 1, u_sc, f_sc, +1, 0)

    if (min_p_rstar, min_m_rstar, min_p_zero, min_m_zero) != (0, 0, 0, 0):
        raise ValueError("Cut-slack lower bound failed")
    if min_p_over >= 0:
        raise ValueError("Upper radius negative control failed to go negative")

    print(
        f"BLOCKS={len(layers)} EDGES={len(edges)} FOOTPRINTS={fp_count} "
        f"CLEARANCES={clear_count} TIP={tip} CAP={geom_cap} CAP_PAIR={min_gap_pair[0]}|{min_gap_pair[1]} "
        f"R_STAR={r_star} GAP={gap_to_cap} MAX_SCOPE={max(scope_p1, scope_m1, scope_p0, scope_m0)} "
        f"CUT_RSTAR=({min_p_rstar},{min_m_rstar}) CUT_ORIGIN_PENALTY1=({min_p_zero},{min_m_zero}) "
        f"CUT_RSTAR_PLUS1_PLUS={min_p_over} STATUS=PASS"
    )


if __name__ == "__main__":
    main()
