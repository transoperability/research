#!/usr/bin/env python3
"""Exact integer check of rational-function U_h degree c* = max(d_P+d_R, 2*d_R)."""
import math, sys


def poly_mul(a, b, p):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % p
    return res


def poly_scale_x(a, s, p):
    res = []
    pow_s = 1
    for x in a:
        res.append((x * pow_s) % p)
        pow_s = (pow_s * s) % p
    return res


def poly_deg(a):
    for i in range(len(a) - 1, -1, -1):
        if a[i] != 0:
            return i
    return -1


def check_cstar(negative=False):
    cases = [
        # (p, g, P, R, dP, dR)
        (101, 2, [1], [0, 1], 0, 1),          # 1/X
        (101, 2, [1], [0, 0, 1], 0, 2),       # 1/X^2
        (101, 2, [3, 1], [1, 0, 0, 1], 1, 3), # (3+X)/(1+X^3)
        (257, 3, [1], [0, 1], 0, 1),          # 1/X mod 257
        (257, 3, [2, 1], [1, 1, 0, 1], 1, 3), # (2+X)/(1+X+X^3) mod 257
    ]
    checked = 0
    for p, g, P, R, dP, dR in cases:
        cstar = dP + dR if negative else max(dP + dR, 2 * dR)
        N = p - 1
        # Check degree of U_h for h = 1..min(20, p-2)
        for h in range(1, min(21, p - 1)):
            s = pow(g, h, p)
            Ps = poly_scale_x(P, s, p)
            Rs = poly_scale_x(R, s, p)
            t1 = poly_mul(Ps, R, p)
            t2 = poly_mul(P, Rs, p)
            t3 = poly_mul(Rs, R, p)
            L = max(len(t1), len(t2), len(t3))
            U = [0] * L
            for i in range(L):
                v = 0
                if i < len(t1): v += t1[i]
                if i < len(t2): v -= t2[i]
                if i < len(t3): v -= h * t3[i]
                U[i] = v % p
            deg = poly_deg(U)
            if deg < 0 or deg > cstar:
                print(f"FAIL: p={p} (dP,dR)=({dP},{dR}) h={h} deg={deg} > c={cstar}", file=sys.stderr)
                return 1
            checked += 1
        # Check agreement set T vs bound sqrt(c* N) + (c* N)^(1/4) + 1
        T = []
        for a in range(N):
            ga = pow(g, a, p)
            pv = sum(c * pow(ga, i, p) for i, c in enumerate(P)) % p
            rv = sum(c * pow(ga, i, p) for i, c in enumerate(R)) % p
            if rv != 0 and pv == (a * rv) % p:
                T.append(a)
        A = len(T)
        # Integer check of (A - 1)^4 vs ... simply check r_{T-T}(h) <= cstar for h >= 1
        counts = {}
        for x in T:
            for y in T:
                if x > y:
                    d = x - y
                    counts[d] = counts.get(d, 0) + 1
        mx_r = max(counts.values()) if counts else 0
        if mx_r > cstar:
            print(f"FAIL: p={p} (dP,dR)=({dP},{dR}) max_r={mx_r} > c={cstar}", file=sys.stderr)
            return 1
    print(f"RATIONAL_CSTAR_PASS cases={len(cases)} shifts_checked={checked}")
    return 0


if __name__ == "__main__":
    raise SystemExit(check_cstar("--negative" in sys.argv))
