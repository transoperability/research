#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Exact General-K Tridiagonal BKK Mixed Volume, Unconditional Three-State
  Matching Bijection, and Spectral Growth Law in Q(sqrt(g^2 + 8)).

Audit contract:
  - Python 3.9+ stdlib only (fractions.Fraction, itertools, math.gcd, sys)
  - Zero floating-point literals or float() calls
  - Zero assert statements (safe under python3 -I -B -O)
  - 3/3 strict negative controls
"""

from fractions import Fraction
from itertools import combinations
from math import gcd
import sys


class AuditTracker:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.negative_control_passed = 0
        self.negative_control_total = 0

    def check(self, name, cond, detail=""):
        if cond:
            self.passed += 1
            print(f"[PASS] {name}" + (f" ({detail})" if detail else ""))
        else:
            self.failed += 1
            print(f"[FAIL] {name}" + (f" ({detail})" if detail else ""))

    def negative_control(self, name, rejected, detail=""):
        self.negative_control_total += 1
        if rejected:
            self.negative_control_passed += 1
            self.passed += 1
            print(f"[NEGATIVE_CONTROL PASS] {name}" + (f" ({detail})" if detail else ""))
        else:
            self.failed += 1
            print(f"[NEGATIVE_CONTROL FAIL] {name}" + (f" ({detail})" if detail else ""))


# ---------------------------------------------------------------------------
# Transfer matrix and exact subset-pair enumeration
# ---------------------------------------------------------------------------

def u_transfer(profile):
    u, v = 1, 0
    for g in profile:
        u, v = (1 + g * g) * u + g * v, 2 * g * u + v
    return u


def dp_three_state(profile):
    dm, d0, dp = 0, 1, 0
    for g in profile:
        dm, d0, dp = g * d0 + dm, (1 + g * g) * d0 + g * (dm + dp), g * d0 + dp
    return dm, d0, dp


def tridiag_matching_enum(profile, enforce_tridiag=True):
    K = len(profile)
    total = 0
    all_idx = list(range(K))
    for r in range(K + 1):
        subsets = list(combinations(all_idx, r))
        for A in subsets:
            setA = set(A)
            wA = 1
            for j in range(K):
                if j not in setA:
                    wA *= profile[j]
            for B in subsets:
                if enforce_tridiag and any(abs(a - b) > 1 for a, b in zip(A, B)):
                    continue
                setB = set(B)
                wB = 1
                for j in range(K):
                    if j not in setB:
                        wB *= profile[j]
                total += wA * wB
    return total


# ---------------------------------------------------------------------------
# Exact 2D convex hull & 4D polarization mixed volume (K = 2)
# ---------------------------------------------------------------------------

def cross2(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull2(pts):
    pts = sorted(set(pts))
    if len(pts) <= 1:
        return pts
    lo = []
    for p in pts:
        while len(lo) >= 2 and cross2(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    hi = []
    for p in reversed(pts):
        while len(hi) >= 2 and cross2(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def area2(pts):
    h = hull2(pts)
    if len(h) < 3:
        return Fraction(0)
    s = 0
    n = len(h)
    for i in range(n):
        x1, y1 = h[i]
        x2, y2 = h[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return Fraction(abs(s), 2)


def minkowski2(poly_list):
    cur = {(0, 0)}
    for poly in poly_list:
        nxt = set()
        for a in cur:
            for b in poly:
                nxt.add((a[0] + b[0], a[1] + b[1]))
        cur = set(hull2(nxt))
    return list(cur)


def mv4_product(x_polys, w_polys):
    total = Fraction(0)
    for mask in range(1, 16):
        bits = [i for i in range(4) if (mask >> i) & 1]
        sign = 1 if (4 - len(bits)) % 2 == 0 else -1
        vx = area2(minkowski2([x_polys[i] for i in bits]))
        if vx == 0:
            continue
        vw = area2(minkowski2([w_polys[i] for i in bits]))
        if vw == 0:
            continue
        total += sign * vx * vw
    return total


# ---------------------------------------------------------------------------
# Exact 3D convex polytope volume & 6D polarization mixed volume (K = 3)
# ---------------------------------------------------------------------------

def sub3(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def cross3(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def gcd3(a, b, c):
    g = gcd(gcd(abs(a), abs(b)), abs(c))
    return g if g else 1


def vol3(pts):
    pts = sorted(set(pts))
    if len(pts) < 4:
        return Fraction(0)
    p0, p1 = pts[0], pts[1]
    p2 = None
    for p in pts[2:]:
        if cross3(sub3(p1, p0), sub3(p, p0)) != (0, 0, 0):
            p2 = p
            break
    if p2 is None:
        return Fraction(0)
    n0 = cross3(sub3(p1, p0), sub3(p2, p0))
    if all(dot3(n0, sub3(p, p0)) == 0 for p in pts):
        return Fraction(0)

    facets = {}
    for a, b, c in combinations(pts, 3):
        nv = cross3(sub3(b, a), sub3(c, a))
        if nv == (0, 0, 0):
            continue
        g = gcd3(*nv)
        nv = (nv[0] // g, nv[1] // g, nv[2] // g)
        d = dot3(nv, a)
        pos = neg = False
        for p in pts:
            val = dot3(nv, p) - d
            if val > 0:
                pos = True
                if neg:
                    break
            elif val < 0:
                neg = True
                if pos:
                    break
        if pos and neg:
            continue
        if pos:
            nv = (-nv[0], -nv[1], -nv[2])
            d = -d
        if (nv, d) not in facets:
            facets[(nv, d)] = [p for p in pts if dot3(nv, p) == d]

    vol6 = Fraction(0)
    for (nv, _), fpts in facets.items():
        ax = max(range(3), key=lambda k: abs(nv[k]))
        axes = [k for k in range(3) if k != ax]
        proj = sorted((p[axes[0]], p[axes[1]], p) for p in fpts)
        lo = []
        for item in proj:
            while len(lo) >= 2 and cross2(lo[-2], lo[-1], item) <= 0:
                lo.pop()
            lo.append(item)
        hi = []
        for item in reversed(proj):
            while len(hi) >= 2 and cross2(hi[-2], hi[-1], item) <= 0:
                hi.pop()
            hi.append(item)
        cyc = [item[2] for item in (lo[:-1] + hi[:-1])]
        if dot3(cross3(sub3(cyc[1], cyc[0]), sub3(cyc[2], cyc[0])), nv) < 0:
            cyc.reverse()
        v0 = cyc[0]
        for i in range(1, len(cyc) - 1):
            vol6 += dot3(v0, cross3(cyc[i], cyc[i + 1]))
    return vol6 / Fraction(6)


def minkowski3(poly_list):
    cur = {(0, 0, 0)}
    for poly in poly_list:
        nxt = set()
        for a in cur:
            for b in poly:
                nxt.add((a[0] + b[0], a[1] + b[1], a[2] + b[2]))
        cur = nxt
    return list(cur)


def mv6_product(x_polys, w_polys):
    total = Fraction(0)
    for mask in range(1, 64):
        bits = [i for i in range(6) if (mask >> i) & 1]
        sign = 1 if (6 - len(bits)) % 2 == 0 else -1
        vx = vol3(minkowski3([x_polys[i] for i in bits]))
        if vx == 0:
            continue
        vw = vol3(minkowski3([w_polys[i] for i in bits]))
        if vw == 0:
            continue
        total += sign * vx * vw
    return total


# ---------------------------------------------------------------------------
# Exact quadratic field Q(sqrt(D)) arithmetic (0 float)
# ---------------------------------------------------------------------------

def q_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def q_mul(u, v, D):
    return (u[0] * v[0] + u[1] * v[1] * D, u[0] * v[1] + u[1] * v[0])


def q_pow(u, k, D):
    res = (Fraction(1), Fraction(0))
    base = u
    e = k
    while e > 0:
        if e & 1:
            res = q_mul(res, base, D)
        base = q_mul(base, base, D)
        e >>= 1
    return res


# ---------------------------------------------------------------------------
# Main audit suite
# ---------------------------------------------------------------------------

def run_audit():
    audit = AuditTracker()

    # ===== PART 1: Theorem 1 — Direct 4D and 6D Geometric Polarization =====
    tri = [(0, 0), (1, 0), (0, 1)]
    k2_ok = True
    for g1 in range(1, 4):
        for g2 in range(1, 4):
            x_true = [tri, tri, [(0, 0), (g1, 0)], [(0, 0), (0, g2)]]
            w_true = [[(0, 0), (g1, 0)], [(0, 0), (0, g2)], tri, tri]
            mv4 = mv4_product(x_true, w_true)
            u2 = u_transfer([g1, g2])
            if mv4 != u2:
                k2_ok = False
    audit.check("T1.1 Direct 4D polarization MV_4(E1,E2,H1,H2) == u_2(g1,g2) for all 9/9 in {1,2,3}^2", k2_ok, "(2,2)->33")

    # NEGATIVE_CONTROL 1: Baseline truncated adjacent-plane envelope at (2,2) gives 25 != 33
    seg_x1 = [(0, 0), (1, 0)]
    x_trunc = [seg_x1, tri, [(0, 0), (2, 0)], [(0, 0), (0, 2)]]
    w_trunc = [[(0, 0), (2, 0)], [(0, 0), (0, 2)], seg_x1, tri]
    mv4_trunc = mv4_product(x_trunc, w_trunc)
    audit.negative_control(
        "NC1 Baseline truncated adjacent-plane support at (2,2) fails (MV_4 = 25 != 33)",
        mv4_trunc == 25 and mv4_trunc != u_transfer([2, 2]),
        f"MV4_trunc={mv4_trunc}",
    )

    # Direct 6D polarization for K = 3
    D1 = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
    D2 = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    D3 = [(0, 0, 0), (0, 1, 0), (0, 0, 1)]
    for prof, expected in [((1, 1, 1), 18), ((2, 2, 1), 90), ((2, 2, 2), 213)]:
        g1, g2, g3 = prof
        S1 = [(0, 0, 0), (g1, 0, 0)]
        S2 = [(0, 0, 0), (0, g2, 0)]
        S3 = [(0, 0, 0), (0, 0, g3)]
        mv6 = mv6_product([D1, D2, D3, S1, S2, S3], [S1, S2, S3, D1, D2, D3])
        audit.check(
            f"T1.2 Direct 6D polarization MV_6 at K=3 {prof} == u_3 == {expected}",
            mv6 == expected == u_transfer(prof),
            f"MV6={mv6}",
        )

    # ===== PART 2: Theorem 2 — Unconditional General-K Bijection (K=1..6) =====
    profiles = [
        (0,), (1,), (3,),
        (1, 1), (2, 2), (3, 1), (0, 4),
        (1, 1, 1), (2, 2, 1), (2, 2, 2), (3, 0, 2),
        (1, 1, 1, 1), (2, 1, 2, 1), (2, 2, 2, 2),
        (1, 1, 1, 1, 1), (2, 1, 1, 2, 1),
        (1, 1, 1, 1, 1, 1), (2, 1, 2, 1, 2, 1),
    ]
    bij_ok = True
    for prof in profiles:
        enum_val = tridiag_matching_enum(prof, enforce_tridiag=True)
        _, d0, _ = dp_three_state(prof)
        u_val = u_transfer(prof)
        if not (enum_val == d0 == u_val):
            bij_ok = False
    audit.check(
        f"T2.1 Exhaustive subset-pair bijection M_K == D_0(K) == u_K across {len(profiles)}/{len(profiles)} profiles (K=1..6)",
        bij_ok,
        "K=5 unit: 162, K=6 unit: 486",
    )

    # Explicit prefix-state bijection audit on K=6 (2,1,2,1,2,1)
    prof6 = (2, 1, 2, 1, 2, 1)
    prefix_ok = True
    for j in range(1, len(prof6) + 1):
        sub_p = prof6[:j]
        dm, d0, dp = dp_three_state(sub_p)
        # Direct enumeration of prefix states (0, +, -) on [0..j-1]
        c_m = c_0 = c_p = 0
        for rA in range(j + 1):
            for A in combinations(range(j), rA):
                setA = set(A)
                wA = 1
                for idx in range(j):
                    if idx not in setA:
                        wA *= sub_p[idx]
                for rB in (rA - 1, rA, rA + 1):
                    if rB < 0 or rB > j:
                        continue
                    for B in combinations(range(j), rB):
                        if any(abs(a - b) > 1 for a, b in zip(A, B)):
                            continue
                        if rA == rB + 1 and A[-1] != j - 1:
                            continue
                        if rB == rA + 1 and B[-1] != j - 1:
                            continue
                        setB = set(B)
                        wB = 1
                        for idx in range(j):
                            if idx not in setB:
                                wB *= sub_p[idx]
                        if rA == rB:
                            c_0 += wA * wB
                        elif rA == rB + 1:
                            c_p += wA * wB
                        else:
                            c_m += wA * wB
        if (c_m, c_0, c_p) != (dm, d0, dp):
            prefix_ok = False
    audit.check("T2.2 Exact prefix-state bijection (D_-, D_0, D_+) at every step j=1..6 on (2,1,2,1,2,1)", prefix_ok)

    # NEGATIVE_CONTROL 2: Dropping tridiagonal constraint at (1,1,1) yields 20 != 18
    unres = tridiag_matching_enum((1, 1, 1), enforce_tridiag=False)
    audit.negative_control(
        "NC2 Unrestricted subset-pair sum at (1,1,1) rejects tridiagonal identity (20 != 18)",
        unres == 20 and unres != u_transfer((1, 1, 1)),
        f"unrestricted={unres}",
    )

    # ===== PART 3: Theorem 3 — Exact Spectral Law in Q(sqrt(g^2 + 8)) =====
    spec_ok = True
    ineq_ok = True
    spec_count = 0
    for g in range(1, 7):
        D = g * g + 8
        lam_p = (Fraction(g * g + 2, 2), Fraction(g, 2))
        lam_m = (Fraction(g * g + 2, 2), Fraction(-g, 2))
        alpha = (Fraction(1, 2), Fraction(g, 2 * D))
        beta = (Fraction(1, 2), Fraction(-g, 2 * D))
        # Algebraic strict sharpening: (g^2 + 4)^2 - g^2*(g^2 + 8) == 16 > 0
        if (g * g + 4) ** 2 - g * g * D != 16:
            ineq_ok = False
        # Algebraic |lambda_-(g)| < 1: for g=1, (3-3)/2=0; for g>=2, g*sqrt(D) < g^2+4 and (g^2+2) - g*sqrt(D) > -2
        # Equivalently g*sqrt(D) < g^2 + 4 (already checked!) and g*sqrt(D) > g^2 + 2 iff g^2*(g^2+8) > (g^2+2)^2 iff 4g^2 > 4 (true for g>=2)
        if g == 1:
            if (g * g + 2) ** 2 != g * g * D:
                ineq_ok = False
        else:
            if not (g * g * D > (g * g + 2) ** 2 and g * g * D < (g * g + 4) ** 2):
                ineq_ok = False
        for K in range(1, 11):
            term1 = q_mul(alpha, q_pow(lam_p, K, D), D)
            term2 = q_mul(beta, q_pow(lam_m, K, D), D)
            val = q_add(term1, term2)
            u_val = u_transfer([g] * K)
            if val != (Fraction(u_val), Fraction(0)):
                spec_ok = False
            spec_count += 1
    audit.check(
        f"T3.1 Exact closed-form spectral law in Q(sqrt(g^2+8)) for g=1..6, K=1..10 ({spec_count}/{spec_count})",
        spec_ok and spec_count == 60,
    )
    audit.check(
        "T3.2 Strict spectral bounds lambda_+(g) < g^2+3 (gap 16) and |lambda_-(g)| < 1 for g=1..6",
        ineq_ok,
    )

    # NEGATIVE_CONTROL 3: Perturbed transfer matrix (2g -> g) fails bijection at (1,1) and (2,2)
    def u_bad(profile):
        u, v = 1, 0
        for g in profile:
            u, v = (1 + g * g) * u + g * v, g * u + v
        return u

    audit.negative_control(
        "NC3 Perturbed transfer (2g -> g) fails bijection at (1,1) and (2,2)",
        u_bad((1, 1)) == 5 != 6 and u_bad((2, 2)) == 29 != 33,
        f"u_bad(1,1)={u_bad((1,1))}, u_bad(2,2)={u_bad((2,2))}",
    )

    # T4.1 Exact Perry E_K^2 + O_K^2 Table 1 verification (polynomial expansion + closed form)
    def perry_bound_poly(profile):
        coeffs = [1]
        for g in profile:
            nxt = [0] * (len(coeffs) + 1)
            for idx, c in enumerate(coeffs):
                nxt[idx] += c
                nxt[idx + 1] += c * g
            coeffs = nxt
        ek = sum(coeffs[i] for i in range(0, len(coeffs), 2))
        ok = sum(coeffs[i] for i in range(1, len(coeffs), 2))
        return ek * ek + ok * ok

    def perry_bound_closed(profile):
        p_plus = 1
        p_minus = 1
        for g in profile:
            p_plus *= (1 + g)
            p_minus *= (1 - g)
        num = p_plus * p_plus + p_minus * p_minus
        return num // 2 if num % 2 == 0 else -1

    table1_perry = [
        ((1, 1), 8),
        ((2, 2), 41),
        ((1, 1, 1), 32),
        ((2, 2, 1), 162),
        ((2, 2, 2), 365),
        ((1, 1, 1, 1, 1), 512),
        ((1, 1, 1, 1, 1, 1), 2048),
    ]
    perry_ok = True
    for prof, expected in table1_perry:
        v_poly = perry_bound_poly(prof)
        v_closed = perry_bound_closed(prof)
        u_val = u_transfer(prof)
        if not (v_poly == expected and v_closed == expected and u_val < expected):
            perry_ok = False
    # Also verify unit-mass closed form 2 * 4^(K-1) for K = 2..8
    unit_ok = all(perry_bound_poly((1,) * k) == 2 * (4 ** (k - 1)) and u_transfer((1,) * k) == 2 * (3 ** (k - 1)) for k in range(2, 9))
    audit.check(
        "T4.1 Table 1 Perry E_K^2+O_K^2 exact values (8,41,32,162,365,512,2048) and unit-mass 2*4^(K-1)",
        perry_ok and unit_ok,
    )

    print(
        f"MULTIPLANE_MIXED_VOLUME_REPLAY_PASS "
        f"passed={audit.passed} failures={audit.failed} "
        f"negative_control={audit.negative_control_passed}/{audit.negative_control_total}"
    )
    if audit.failed != 0:
        sys.exit(1)


def run_negative_mode():
    # Deliberate failure trap: check legacy wrong Perry value 10 for (1,1) against exact 8
    exact_11 = ((1 + 1) ** 2 * (1 + 1) ** 2 + (1 - 1) ** 2 * (1 - 1) ** 2) // 2
    if exact_11 != 10:
        print(f"NEGATIVE_MODE_FAIL: expected deliberate mismatch caught (exact Perry(1,1)={exact_11} != 10)")
        sys.exit(2)
    print("NEGATIVE_MODE_UNEXPECTED_PASS")
    sys.exit(1)


if __name__ == "__main__":
    args = sys.argv[1:]
    if any(a in ("-h", "--help") for a in args):
        print("Usage: verify_multiplane_mixed_volume.py [--negative | --help]")
        sys.exit(0)
    if args == ["--negative"]:
        run_negative_mode()
    if args:
        print(f"Unsupported argument(s): {' '.join(args)}", file=sys.stderr)
        sys.exit(2)
    run_audit()
