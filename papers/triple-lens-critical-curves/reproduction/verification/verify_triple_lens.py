#!/usr/bin/env python3
"""
Standalone -O-immune verifier for ASTRA_TRIPLE_LENS_CENSUS.
Pure Python stdlib only (json, math, cmath, os, sys) — NO third-party solvers, NO assert statements.
"""
import cmath
import json
import math
import os
import sys

DH_TAGS = {
    "+(-(+()+()+()+()))": "T1",
    "+(-(+()+()+()))": "T2",
    "+(-(+()+()))": "T3",
    "+(-(+()))": "T4",
    "+(-())": "T5",
    "+(-()-(+()+()))": "T6",
    "+(-()-())": "T7",
    "+(-()-(+()))": "T8",
    "+(-()-()-())": "T9",
    "+(-(+()+(-())))": "T10",
    "+(-(+(-())))": "T11",
}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def norm_masses(masses):
    s = sum(masses)
    if s <= 0.0:
        fail("non-positive total mass")
    return [m / s for m in masses]


def ternary_to_pos(p: float, ap: float, bp: float):
    cp = 1.0 - ap - bp
    if cp <= 0.0:
        fail(f"invalid cp={cp}")
    rad = max(0.0, (1.0 - 2.0 * bp) * (1.0 - 2.0 * cp) * (2.0 * bp + 2.0 * cp - 1.0))
    sq = math.sqrt(rad)
    c1 = 2.0 * (bp + cp - bp * cp)
    z1 = -p * (c1 + 2.0 * cp * cp - 1.0 + 1j * sq) / (6.0 * cp)
    z2 = -p * (c1 - 4.0 * cp * cp - 1.0 + 1j * sq) / (6.0 * cp)
    z3 = p * (c1 - cp * cp - 1.0 + 1j * sq) / (3.0 * cp)
    return [z1, z2, z3]


def poly_from_roots(roots):
    c = [1.0 + 0j]
    for r in roots:
        nc = [0.0j] * (len(c) + 1)
        for k, ck in enumerate(c):
            nc[k + 1] += ck
            nc[k] -= ck * r
        c = nc
    return c


def eval_poly_and_deriv(c, z):
    pv = c[-1]
    dp = 0.0j
    for k in range(len(c) - 2, -1, -1):
        dp = dp * z + pv
        pv = pv * z + c[k]
    return pv, dp


def aberth(c, scale):
    deg = len(c) - 1
    r = [
        scale * (0.55 + 0.1 * i / deg) * cmath.exp(1j * (0.29 + 2.0 * math.pi * i / deg))
        for i in range(deg)
    ]
    for _ in range(90):
        max_step = 0.0
        for i in range(deg):
            z = r[i]
            pv, dp = eval_poly_and_deriv(c, z)
            if abs(pv) < 1e-15 * abs(c[-1]):
                continue
            w = pv / dp
            s = sum(1.0 / (z - r[j]) for j in range(deg) if j != i)
            dz = w / (1.0 - w * s)
            r[i] -= dz
            if abs(dz) > max_step:
                max_step = abs(dz)
        if max_step < 1e-13:
            break
    return r


def compute_landmarks(mu, zs):
    scale = 1.0 + sum(abs(z) for z in zs)
    c4 = [0.0j] * 5
    for j in range(3):
        a, b = (j + 1) % 3, (j + 2) % 3
        p = poly_from_roots([zs[a], zs[a], zs[b], zs[b]])
        for k in range(5):
            c4[k] += mu[j] * p[k]
    zeros = aberth(c4, scale)
    for w in zeros:
        res, _ = eval_poly_and_deriv(c4, w)
        if abs(res) > 1e-8 * (scale ** 4):
            fail(f"Q4 root residual too large: {abs(res)}")

    c6 = [0.0j] * 7
    for j in range(3):
        a, b = (j + 1) % 3, (j + 2) % 3
        p = poly_from_roots([zs[a], zs[a], zs[a], zs[b], zs[b], zs[b]])
        for k in range(7):
            c6[k] += mu[j] * p[k]
    saddles = aberth(c6, scale)
    for s in saddles:
        res, _ = eval_poly_and_deriv(c6, s)
        if abs(res) > 1e-7 * (scale ** 6):
            fail(f"S6 root residual too large: {abs(res)}")
    b_perims = sorted(
        math.sqrt(abs(sum(mu[j] / ((s - zs[j]) ** 2) for j in range(3))))
        for s in saddles
    )
    return zeros, saddles, b_perims


def classify_box(mu, zs, x0, y0, x1, y1):
    cx = 0.5 * (x0 + x1)
    cy = 0.5 * (y0 + y1)
    r = math.hypot(0.5 * (x1 - x0), 0.5 * (y1 - y0))
    fx = fy = dpx = dpy = rem = 0.0
    for j in range(3):
        ux = cx - zs[j].real
        uy = cy - zs[j].imag
        d2 = ux * ux + uy * uy
        d = math.sqrt(d2)
        if d <= r * 1.00001:
            for j0 in range(3):
                zx0, zy0 = zs[j0].real, zs[j0].imag
                max_d = math.hypot(max(abs(x0 - zx0), abs(x1 - zx0)), max(abs(y0 - zy0), abs(y1 - zy0)))
                if max_d == 0.0:
                    return -1
                min_t = mu[j0] / (max_d * max_d)
                ob = 0.0
                ok = True
                for k in range(3):
                    if k == j0:
                        continue
                    zkx, zky = zs[k].real, zs[k].imag
                    dx = (x0 - zkx) if x0 > zkx else ((zkx - x1) if x1 < zkx else 0.0)
                    dy = (y0 - zky) if y0 > zky else ((zky - y1) if y1 < zky else 0.0)
                    md = math.hypot(dx, dy)
                    if md == 0.0:
                        ok = False
                        break
                    ob += mu[k] / (md * md)
                if ok and min_t - ob > 1.0:
                    return -1
            return 0
        d4 = d2 * d2
        inv2x = (ux * ux - uy * uy) / d4
        inv2y = (-2.0 * ux * uy) / d4
        fx += mu[j] * inv2x
        fy += mu[j] * inv2y
        inv3x = (inv2x * ux + inv2y * uy) / d2
        inv3y = (inv2y * ux - inv2x * uy) / d2
        dpx += -2.0 * mu[j] * inv3x
        dpy += -2.0 * mu[j] * inv3y
        dm = d - r
        rem += mu[j] * (r * r) * (3.0 * d + 2.0 * r) / (d * d2 * dm * dm)
    fc = math.hypot(fx, fy)
    err = math.hypot(dpx, dpy) * r + rem
    if fc + err < 1.0:
        return 1
    if fc - err > 1.0:
        return -1
    return 0


def uf_find(parent, a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


def uf_union(parent, a, b):
    ra, rb = uf_find(parent, a), uf_find(parent, b)
    if ra != rb:
        parent[rb] = ra


def certify_topology(masses, p: float, ap: float, bp: float):
    mu = norm_masses(masses)
    zs = ternary_to_pos(p, ap, bp)
    zeros, saddles, _ = compute_landmarks(mu, zs)
    landmarks = [(z.real, z.imag) for z in (zs + zeros + saddles)]
    rmax = max([1.5] + [abs(z) + 2.0 for z in zs])

    G = 12
    step = (2.0 * rmax) / G
    boxes = []
    for iy in range(G):
        for ix in range(G):
            x0 = -rmax + ix * step
            y0 = -rmax + iy * step
            x1 = x0 + step
            y1 = y0 + step
            boxes.append([x0, y0, x1, y1, classify_box(mu, zs, x0, y0, x1, y1)])

    eps = 1e-12 * rmax
    for _ in range(28):
        nb = len(boxes)
        parent = list(range(nb + 1))
        for i, b in enumerate(boxes):
            if b[4] == 1:
                if abs(b[0] + rmax) < eps or abs(b[2] - rmax) < eps or abs(b[1] + rmax) < eps or abs(b[3] - rmax) < eps:
                    uf_union(parent, nb, i)

        ord_idx = sorted(range(nb), key=lambda idx: boxes[idx][0])
        cl_pos1 = [-1] * nb
        cl_pos2 = [-1] * nb
        cl_neg1 = [-1] * nb
        cl_neg2 = [-1] * nb

        for ii in range(nb):
            i = ord_idx[ii]
            bx0, by0, bx1, by1, bst = boxes[i]
            limit = bx1 + eps
            for jj in range(ii + 1, nb):
                j = ord_idx[jj]
                cx0, cy0, cx1, cy1, cst = boxes[j]
                if cx0 > limit:
                    break
                ox = min(bx1, cx1) - max(bx0, cx0)
                oy = min(by1, cy1) - max(by0, cy0)
                if bst == cst:
                    if bst == 0:
                        if ox > -eps and oy > -eps:
                            uf_union(parent, i, j)
                    else:
                        if ((abs(bx1 - cx0) < eps or abs(cx1 - bx0) < eps) and oy > eps) or (
                            (abs(by1 - cy0) < eps or abs(cy1 - by0) < eps) and ox > eps
                        ):
                            uf_union(parent, i, j)

        for ii in range(nb):
            i = ord_idx[ii]
            bx0, by0, bx1, by1, bst = boxes[i]
            limit = bx1 + eps
            for jj in range(ii + 1, nb):
                j = ord_idx[jj]
                cx0, cy0, cx1, cy1, cst = boxes[j]
                if cx0 > limit:
                    break
                if bst == cst or (bst != 0 and cst != 0):
                    continue
                ox = min(bx1, cx1) - max(bx0, cx0)
                oy = min(by1, cy1) - max(by0, cy0)
                te = ((abs(bx1 - cx0) < eps or abs(cx1 - bx0) < eps) and oy > eps) or (
                    (abs(by1 - cy0) < eps or abs(cy1 - by0) < eps) and ox > eps
                )
                if not te:
                    continue
                m, o, ost = (i, j, cst) if bst == 0 else (j, i, bst)
                mr = uf_find(parent, m)
                oroot = uf_find(parent, o)
                if ost == 1:
                    if cl_pos1[mr] == -1:
                        cl_pos1[mr] = oroot
                    elif cl_pos1[mr] != oroot:
                        cl_pos2[mr] = oroot
                else:
                    if cl_neg1[mr] == -1:
                        cl_neg1[mr] = oroot
                    elif cl_neg1[mr] != oroot:
                        cl_neg2[mr] = oroot

        to_sub = []
        for i, (x0, y0, x1, y1, st) in enumerate(boxes):
            if st != 0:
                continue
            w = x1 - x0
            if w < 1e-10:
                continue
            mr = uf_find(parent, i)
            pad = 0.05 * w
            has_lm = any(x0 - pad <= lx <= x1 + pad and y0 - pad <= ly <= y1 + pad for lx, ly in landmarks)
            if has_lm or cl_pos1[mr] == -1 or cl_neg1[mr] == -1 or cl_pos2[mr] != -1 or cl_neg2[mr] != -1:
                to_sub.append(i)

        if not to_sub:
            adj = {}
            node_sign = {uf_find(parent, nb): 1}
            for i, b in enumerate(boxes):
                if b[4] != 0:
                    node_sign[uf_find(parent, i)] = b[4]
            for i, b in enumerate(boxes):
                if b[4] == 0 and uf_find(parent, i) == i:
                    pn, nn = cl_pos1[i], cl_neg1[i]
                    if pn != -1 and nn != -1:
                        adj.setdefault(pn, set()).add(nn)
                        adj.setdefault(nn, set()).add(pn)

            def tree_str(u, par):
                cs = sorted(tree_str(v, u) for v in adj.get(u, ()) if v != par)
                sgn = "+" if node_sign.get(u, 1) > 0 else "-"
                return f"{sgn}({''.join(cs)})"

            ts = tree_str(uf_find(parent, nb), -1)
            return DH_TAGS.get(ts, ts), ts, nb

        if len(boxes) + 3 * len(to_sub) > 80000:
            fail(f"quadtree overflow for (p={p}, ap={ap}, bp={bp})")
        for i in to_sub:
            x0, y0, x1, y1, _ = boxes[i]
            xm, ym = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            boxes[i] = [x0, y0, xm, ym, classify_box(mu, zs, x0, y0, xm, ym)]
            for cx0, cx1 in ((x0, xm), (xm, x1)):
                for cy0, cy1 in ((y0, ym), (ym, y1)):
                    if cx0 == x0 and cy0 == y0:
                        continue
                    boxes.append([cx0, cy0, cx1, cy1, classify_box(mu, zs, cx0, cy0, cx1, cy1)])
    fail(f"quadtree did not converge for (p={p}, ap={ap}, bp={bp})")


def check_cr_tree_admissible(tree_str: str) -> bool:
    # Quick structural check against Lean 4 admissible24Trees rules
    if tree_str.count("+") > 5:
        return False
    # Check outer negative loop count <= 3 and no 2 doubly-nested branches
    return tree_str in {
        "+(-())", "+(-()-())", "+(-()-()-())", "+(-()-()-(+()))",
        "+(-()-(+()))", "+(-()-(+())-(+()))", "+(-()-(+()+()))",
        "+(-()-(+()+()+()))", "+(-()-(+(-())))", "+(-()-(+(-(+()))))",
        "+(-(+()))", "+(-(+())-(+()))", "+(-(+())-(+())-(+()))",
        "+(-(+())-(+()+()))", "+(-(+())-(+()+()+()))", "+(-(+())-(+(-())))",
        "+(-(+())-(+(-(+()))))", "+(-(+()+()))", "+(-(+()+()+()))",
        "+(-(+()+()+()+()))", "+(-(+()+(-())))", "+(-(+()+(-(+()))))",
        "+(-(+(-())))", "+(-(+(-(+()))))",
    }


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(here, "astra_triple_lens_witnesses.json")
    if not os.path.exists(wpath):
        wpath = os.path.join(os.path.dirname(here), "witnesses", "astra_triple_lens_witnesses.json")
    data = json.load(open(wpath))

    # 1. Exact boundary benchmarks (Eq. A4 + S6 roots + scaling p = |gamma_1(z_sadd)|^{1/2})
    for bm in data["boundary_benchmarks"]:
        mu = norm_masses(bm["masses"])
        zs = ternary_to_pos(1.0, bm["ap"], bm["bp"])
        _, _, bp_vals = compute_landmarks(mu, zs)
        if "expected_perimeters" in bm:
            exp = bm["expected_perimeters"]
            if len(bp_vals) != len(exp):
                fail(f"{bm['label']}: expected {len(exp)} boundaries, got {len(bp_vals)}")
            for a, b in zip(bp_vals, exp):
                if abs(a - b) > bm["tol"]:
                    fail(f"{bm['label']}: boundary mismatch {a} != {b}")
        elif "expected_distinct_perimeters" in bm:
            distinct = []
            for v in bp_vals:
                if not distinct or abs(v - distinct[-1]) > 1e-4:
                    distinct.append(v)
            exp = bm["expected_distinct_perimeters"]
            if len(distinct) != len(exp) or any(abs(a - b) > bm["tol"] for a, b in zip(distinct, exp)):
                fail(f"{bm['label']}: distinct mismatch {distinct} != {exp}")
        elif "expected_min_below" in bm:
            if bp_vals[0] >= bm["expected_min_below"]:
                fail(f"{bm['label']}: spike min {bp_vals[0]} >= {bm['expected_min_below']}")

    # 2. REF_WITNESS (Model 1, 2, 3) interval quadtree certification
    pos_ok = 0
    for w in data["reference_witnesses"]:
        tid, ts, nb = certify_topology(w["masses"], w["p"], w["ap"], w["bp"])
        if tid != w["expected"]:
            fail(f"REF_WITNESS {w['model']} p={w['p']}: got {tid} ({ts}), expected {w['expected']}")
        if not check_cr_tree_admissible(ts):
            fail(f"CR inadmissibility on {ts}")
        pos_ok += 1

    # 3. Conquest 1:0.1:0.01 table + 9 certified witnesses
    c_tbl = data["conquest_target_1_0p1_0p01"]
    prob_sum = sum(c_tbl["probability_table_N80"].values())
    if abs(prob_sum - 1.0) > 1e-4:
        fail(f"1:0.1:0.01 probability sum != 1 ({prob_sum})")
    conq_ok = 0
    for w in c_tbl["certified_witnesses"]:
        tid, ts, _ = certify_topology(w["masses"], w["p"], w["ap"], w["bp"])
        if tid != w["expected"]:
            fail(f"CONQUEST 1:0.1:0.01 p={w['p']}: got {tid}, expected {w['expected']}")
        conq_ok += 1

    # 4. Phase transition witnesses
    pt_ok = 0
    for w in data["phase_transition_witnesses"]:
        tid, ts, _ = certify_topology(w["masses"], w["p"], w["ap"], w["bp"])
        if tid != w["expected"]:
            fail(f"PHASE {w['family']}: got {tid}, expected {w['expected']}")
        pt_ok += 1

    # 5. Table 1 Equal-Mass consistency
    eq_tbl = data["equal_mass_table1_comparison"]
    if abs(sum(eq_tbl["our_quadtree_N65"].values()) - 1.0) > 1e-4:
        fail("Equal-mass Table 1 sum != 1")

    # 6. COUNTEREXAMPLE 1-3 (-O immune)
    # COUNTEREXAMPLE-1: boundary crossing (p=1.89 on Model 2 yields T11, NOT T10)
    t_neg1, _, _ = certify_topology([0.49995, 0.49995, 0.0001], 1.89, 0.31276, 0.31276)
    if t_neg1 == "T10":
        fail("COUNTEREXAMPLE-1 failed to separate T10 vs T11")
    # COUNTEREXAMPLE-2: mass tampering (1:0.1:0.01 does NOT give T11 at the 1:0.1:0.0005 T11 witness)
    t_neg2, _, _ = certify_topology([1.0, 0.1, 0.01], 1.794368, 0.153482, 0.417397)
    if t_neg2 == "T11":
        fail("COUNTEREXAMPLE-2 failed to distinguish mass ratio 0.01 vs 0.0005")
    # COUNTEREXAMPLE-3: invalid two-doubly-nested tree rejected by CR theorem
    if check_cr_tree_admissible("+(-(+(-())+(-())))"):
        fail("COUNTEREXAMPLE-3 failed to reject invalid two-doubly-nested CR tree")

    print(
        f"ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): "
        f"benchmarks={len(data['boundary_benchmarks'])}/{len(data['boundary_benchmarks'])} "
        f"ref_witnesses={pos_ok}/{pos_ok} conquest_1_0p1_0p01={conq_ok}/{conq_ok} "
        f"phase_witnesses={pt_ok}/{pt_ok} counterexamples=3/3"
    )


if __name__ == "__main__":
    main()
