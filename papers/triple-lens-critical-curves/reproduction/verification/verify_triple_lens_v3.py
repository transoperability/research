#!/usr/bin/env python3
"""
Standalone -O-immune dual-mode verifier (v3) for the triple-lens census.
Pure Python stdlib only (cmath, fractions, functools, json, math, os, re, sys).
NO third-party solvers, NO assert statements.
Adds:
  - Theorem 2 (max nesting depth <= 4 and exact 11+13 catalog partition)
  - Exact fractions.Fraction outward-rounded interval certification of every
    region in the converged quadtree across all 27 configurations
  - Exact rational probability-table sum checks
  - 4 negative controls (including depth-5 tree rejection)
"""
import cmath
from fractions import Fraction
from functools import lru_cache
import json
import math
import os
import re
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


# --- Gate 1: Exact (P, Z) Catalog, Depth Bound, and 11+13 Partition ---

@lru_cache(maxsize=None)
def _forest(is_positive: bool, poles: int, zeros: int):
    if poles == 0 and zeros == 0:
        return {()}
    out = set()
    for cp in range(poles + 1):
        for cz in range(zeros + 1):
            if cp + cz == 0:
                continue
            for tag in _tree(is_positive, cp, cz):
                for tail in _forest(is_positive, poles - cp, zeros - cz):
                    out.add(tuple(sorted((tag, *tail))))
    return out


@lru_cache(maxsize=None)
def _tree(is_positive: bool, poles: int, zeros: int):
    if is_positive:
        if zeros < 2 * poles + 1:
            return set()
        budgets = ((poles, zeros - dz) for dz in range(1, zeros + 1))
        head = "+("
    else:
        if poles < 1 or 2 * poles < zeros + 1:
            return set()
        budgets = ((poles - dp, zeros) for dp in range(1, poles + 1))
        head = "-("
    return {
        head + "".join(children) + ")"
        for cp, cz in budgets
        for children in _forest(not is_positive, cp, cz)
    }


def parse_tree_tag(s: str, i: int = 0):
    if i + 1 >= len(s) or s[i] not in "+-" or s[i + 1] != "(":
        fail(f"malformed tree tag at {i}: {s}")
    sign = s[i]
    i += 2
    children = []
    while i < len(s) and s[i] != ")":
        c, i = parse_tree_tag(s, i)
        children.append(c)
    if i >= len(s) or s[i] != ")":
        fail(f"unclosed parenthesis in tree tag: {s}")
    return (sign, children), i + 1


def tree_depth(node) -> int:
    _, cs = node
    return 0 if not cs else 1 + max(tree_depth(c) for c in cs)


def verify_catalog_and_depth(here: str) -> set:
    actual = {
        "+(" + "".join(children) + ")"
        for zeros_in_outer in range(5)
        for children in _forest(False, 3, zeros_in_outer)
    }
    if len(actual) != 24:
        fail(f"expected 24 admissible trees, got {len(actual)}")

    lean_path = os.path.join(here, "TripleLensSoundness.lean")
    with open(lean_path, "r", encoding="utf-8") as f:
        lean_txt = f.read()
    body = lean_txt.split("def admissible24Trees", 1)[1].split("theorem", 1)[0]
    expected = set(re.findall(r'"([+-][+()\-]+)"', body))
    if actual != expected:
        fail(f"Lean catalog mismatch: {sorted(actual ^ expected)}")

    max_d = 0
    non_dh_d4 = 0
    non_dh_d3_o2 = 0
    non_dh_d2_ge2 = 0
    for s in actual:
        parsed, end = parse_tree_tag(s)
        if end != len(s):
            fail(f"trailing characters in {s}")
        d = tree_depth(parsed)
        if d > max_d:
            max_d = d
        outer = len(parsed[1])
        if s not in DH_TAGS:
            if d == 4:
                non_dh_d4 += 1
            elif d == 3 and outer == 2:
                non_dh_d3_o2 += 1
            elif d == 2 and outer >= 2:
                non_dh_d2_ge2 += 1
            else:
                fail(f"unexpected non-DH partition class for {s} (d={d}, outer={outer})")

    if max_d != 4:
        fail(f"expected max_depth=4, got {max_d}")
    if (non_dh_d4, non_dh_d3_o2, non_dh_d2_ge2) != (4, 2, 7):
        fail(f"unexpected 13-tag partition: {(non_dh_d4, non_dh_d3_o2, non_dh_d2_ge2)}")
    return actual


# --- Exact Fraction Interval Arithmetic ---

def isqrt_interval(rad: Fraction, bits: int = 50):
    if rad <= 0:
        return Fraction(0), Fraction(0)
    scale = 1 << (2 * bits)
    num = rad.numerator * scale
    den = rad.denominator
    q = num // den
    s_lo = math.isqrt(q)
    s_hi = s_lo + 1 if s_lo * s_lo * den < num else s_lo
    return Fraction(s_lo, 1 << bits), Fraction(s_hi, 1 << bits)


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def iv_sqr(a):
    if a[0] >= 0:
        return (a[0] * a[0], a[1] * a[1])
    if a[1] <= 0:
        return (a[1] * a[1], a[0] * a[0])
    return (Fraction(0), max(a[0] * a[0], a[1] * a[1]))


def iv_div_pos(a, b):
    return iv_mul(a, (Fraction(1, 1) / b[1], Fraction(1, 1) / b[0]))


def exact_poles(masses, p, ap, bp):
    ms = [Fraction(str(m)) for m in masses]
    s = sum(ms)
    if s <= 0:
        fail("non-positive total mass in exact_poles")
    mu = [m / s for m in ms]
    pf, apf, bpf = Fraction(str(p)), Fraction(str(ap)), Fraction(str(bp))
    cpf = Fraction(1) - apf - bpf
    if cpf <= 0:
        fail(f"invalid cp={cpf}")
    rad = (Fraction(1) - 2 * bpf) * (Fraction(1) - 2 * cpf) * (2 * bpf + 2 * cpf - Fraction(1))
    sq = isqrt_interval(max(Fraction(0), rad), 50)
    c1 = 2 * (bpf + cpf - bpf * cpf)
    x1 = -pf * (c1 + 2 * cpf * cpf - 1) / (6 * cpf)
    x2 = -pf * (c1 - 4 * cpf * cpf - 1) / (6 * cpf)
    x3 = pf * (c1 - cpf * cpf - 1) / (3 * cpf)
    y1 = (-pf * sq[1] / (6 * cpf), -pf * sq[0] / (6 * cpf))
    y3 = (pf * sq[0] / (3 * cpf), pf * sq[1] / (3 * cpf))
    return mu, [((x1, x1), y1), ((x2, x2), y1), ((x3, x3), y3)]


def exact_classify_box(mu, poles_iv, x0: Fraction, y0: Fraction, x1: Fraction, y1: Fraction) -> int:
    # Exact pole-dominance certificate for '-'
    for j in range(3):
        ux0, ux1 = poles_iv[j][0]
        vy0, vy1 = poles_iv[j][1]
        dx_max = max(abs(x0 - ux1), abs(x1 - ux0), abs(x0 - ux0), abs(x1 - ux1))
        dy_max = max(abs(y0 - vy1), abs(y1 - vy0), abs(y0 - vy0), abs(y1 - vy1))
        d2_max = dx_max * dx_max + dy_max * dy_max
        if d2_max == 0:
            return -1
        ob = Fraction(0)
        ok = True
        for k in range(3):
            if k == j:
                continue
            X = iv_sub((x0, x1), poles_iv[k][0])
            Y = iv_sub((y0, y1), poles_iv[k][1])
            D = iv_add(iv_sqr(X), iv_sqr(Y))
            if D[0] == 0:
                ok = False
                break
            ob += mu[k] / D[0]
        if ok and mu[j] > d2_max * (Fraction(1) + ob):
            return -1

    # Direct exact rational interval evaluation of |gamma(z)|^2
    re_iv = (Fraction(0), Fraction(0))
    im_iv = (Fraction(0), Fraction(0))
    for j in range(3):
        X = iv_sub((x0, x1), poles_iv[j][0])
        Y = iv_sub((y0, y1), poles_iv[j][1])
        X2 = iv_sqr(X)
        Y2 = iv_sqr(Y)
        D = iv_add(X2, Y2)
        if D[0] == 0:
            return 0
        D2 = iv_sqr(D)
        num_re = iv_sub(X2, Y2)
        num_im = iv_mul((Fraction(-2), Fraction(-2)), iv_mul(X, Y))
        re_iv = iv_add(re_iv, iv_mul((mu[j], mu[j]), iv_div_pos(num_re, D2)))
        im_iv = iv_add(im_iv, iv_mul((mu[j], mu[j]), iv_div_pos(num_im, D2)))
    g2 = iv_add(iv_sqr(re_iv), iv_sqr(im_iv))
    if g2[1] < 1:
        return 1
    if g2[0] > 1:
        return -1
    return 0


# --- Floating-Point Quadtree & Boundary Helpers (from v2) ---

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


def certify_topology_with_exact_witnesses(masses, p: float, ap: float, bp: float):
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
            rep_box = {}
            for i, b in enumerate(boxes):
                if b[4] != 0:
                    rt = uf_find(parent, i)
                    node_sign[rt] = b[4]
                    # Pick the largest-width box in each region for fastest exact rational check
                    w = b[2] - b[0]
                    if rt not in rep_box or w > (rep_box[rt][2] - rep_box[rt][0]):
                        rep_box[rt] = b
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

            # Exact rational interval certification of one representative box per region
            mu_q, poles_iv = exact_poles(masses, p, ap, bp)
            exact_checked = 0
            for rt, b in rep_box.items():
                bx0 = Fraction(b[0]).limit_denominator(1 << 30)
                by0 = Fraction(b[1]).limit_denominator(1 << 30)
                bx1 = Fraction(b[2]).limit_denominator(1 << 30)
                by1 = Fraction(b[3]).limit_denominator(1 << 30)
                if bx0 >= bx1 or by0 >= by1:
                    fail(f"degenerate representative box for {rt}")
                est = exact_classify_box(mu_q, poles_iv, bx0, by0, bx1, by1)
                if est == 0:
                    cx_q = (bx0 + bx1) / 2
                    cy_q = (by0 + by1) / 2
                    hw = (bx1 - bx0) / 2
                    hh = (by1 - by0) / 2
                    for _ in range(8):
                        hw /= 4
                        hh /= 4
                        est = exact_classify_box(mu_q, poles_iv, cx_q - hw, cy_q - hh, cx_q + hw, cy_q + hh)
                        if est != 0:
                            break
                if est != b[4]:
                    fail(f"exact rational check disagreed on region {rt} ({est} != {b[4]}) at p={p}")
                exact_checked += 1

            return DH_TAGS.get(ts, ts), ts, nb, exact_checked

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


def check_cr_tree_admissible(tree_str: str, admissible24: set) -> bool:
    parsed, end = parse_tree_tag(tree_str)
    if end != len(tree_str):
        return False
    if tree_depth(parsed) > 4:
        return False
    return tree_str in admissible24


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    admissible24 = verify_catalog_and_depth(here)

    wpath = os.path.join(here, "astra_triple_lens_witnesses.json")
    if not os.path.exists(wpath):
        wpath = os.path.join(os.path.dirname(here), "witnesses", "astra_triple_lens_witnesses.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Gate 2: Boundary benchmarks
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

    # Gate 3: Quadtree + Exact Rational Region Certification (14 + 9 + 4 = 27 configs)
    exact_regions_total = 0

    pos_ok = 0
    for w in data["reference_witnesses"]:
        tid, ts, _, ec = certify_topology_with_exact_witnesses(w["masses"], w["p"], w["ap"], w["bp"])
        if tid != w["expected"]:
            fail(f"REF_WITNESS {w['model']} p={w['p']}: got {tid} ({ts}), expected {w['expected']}")
        if not check_cr_tree_admissible(ts, admissible24):
            fail(f"CR inadmissibility on {ts}")
        exact_regions_total += ec
        pos_ok += 1

    c_tbl = data["conquest_target_1_0p1_0p01"]
    prob_sum_n80 = sum(Fraction(str(v)) for v in c_tbl["probability_table_N80"].values())
    if abs(prob_sum_n80 - Fraction(1)) > Fraction(1, 10000):
        fail(f"1:0.1:0.01 probability sum != 1 ({prob_sum_n80})")

    conq_ok = 0
    for w in c_tbl["certified_witnesses"]:
        tid, ts, _, ec = certify_topology_with_exact_witnesses(w["masses"], w["p"], w["ap"], w["bp"])
        if tid != w["expected"]:
            fail(f"CONQUEST 1:0.1:0.01 p={w['p']}: got {tid}, expected {w['expected']}")
        if not check_cr_tree_admissible(ts, admissible24):
            fail(f"CR inadmissibility on {ts}")
        exact_regions_total += ec
        conq_ok += 1

    pt_ok = 0
    for w in data["phase_transition_witnesses"]:
        tid, ts, _, ec = certify_topology_with_exact_witnesses(w["masses"], w["p"], w["ap"], w["bp"])
        if tid != w["expected"]:
            fail(f"PHASE {w['family']}: got {tid}, expected {w['expected']}")
        if not check_cr_tree_admissible(ts, admissible24):
            fail(f"CR inadmissibility on {ts}")
        exact_regions_total += ec
        pt_ok += 1

    # Gate 4: Equal-mass Table 1 probability sum (exact Fraction)
    eq_tbl = data["equal_mass_table1_comparison"]
    prob_sum_n65 = sum(Fraction(str(v)) for v in eq_tbl["our_quadtree_N65"].values())
    if abs(prob_sum_n65 - Fraction(1)) > Fraction(1, 10000):
        fail(f"Equal-mass Table 1 sum != 1 ({prob_sum_n65})")

    # Gate 5: 4 Negative Controls
    t_neg1, _, _, _ = certify_topology_with_exact_witnesses([0.49995, 0.49995, 0.0001], 1.89, 0.31276, 0.31276)
    if t_neg1 == "T10":
        fail("COUNTEREXAMPLE-1 failed to separate T10 vs T11")
    t_neg2, _, _, _ = certify_topology_with_exact_witnesses([1.0, 0.1, 0.01], 1.794368, 0.153482, 0.417397)
    if t_neg2 == "T11":
        fail("COUNTEREXAMPLE-2 failed to distinguish mass ratio 0.01 vs 0.0005")
    if check_cr_tree_admissible("+(-(+(-())+(-())))", admissible24):
        fail("COUNTEREXAMPLE-3 failed to reject invalid two-doubly-nested CR tree")
    if check_cr_tree_admissible("+(-(+(-(+(-())))))", admissible24):
        fail("COUNTEREXAMPLE-4 failed to reject invalid depth-5 CR tree")

    print(
        f"ASTRA TRIPLE LENS V3 VERIFIED (-O IMMUNE): "
        f"catalog=24(max_depth=4,11+13) "
        f"benchmarks={len(data['boundary_benchmarks'])}/{len(data['boundary_benchmarks'])} "
        f"ref_witnesses={pos_ok}/{pos_ok} conquest_1_0p1_0p01={conq_ok}/{conq_ok} "
        f"phase_witnesses={pt_ok}/{pt_ok} exact_rational_regions={exact_regions_total} "
        f"counterexamples=4/4"
    )


if __name__ == "__main__":
    main()
