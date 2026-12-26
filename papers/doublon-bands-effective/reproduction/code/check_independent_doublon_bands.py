#!/usr/bin/env python3
"""Independent exact check of the effective doublon model of Peng, Huang, Ke and Lee,
"Topological composite doublon bands in a glide-symmetric superlattice", arXiv:2612.00781v1.
Equation numbers follow the PDF: (12) local block, (19) g, (20)-(21) effective model,
(22)-(23) closing point, (24)-(25) boundary defect and compensation, (43)-(45) appendix B.

Standard library only, exact rationals. Parameters of the paper's Figs. 3-5:
U = 30, V = 25, Delta = 5, t1 = -1, t2 = -1/10.

Checks
  1  J1, J2, g_c = J1 + J2, Eq. (23) value of t_c^2 and its relation to Eq. (19);
     rational enclosure of t_c (effective-model value 0.4158 of the paper, not the
     full-model 0.4127).
  2  Bloch matrix (21): the squared singular values of the chiral block are
     g^2 + |f1|^2 +- 2 g (J1+J2) |cos(K/2)| (same form as Zhang-Zhou 2017 with
     (t1,t2,t) -> (J1,J2,g)); interior gap minimum iff g < 4 J1 J2/(J1+J2).
  3  Winding of det Q(K): 1 for g < J1+J2, 0 above (Schur-Cohn root count);
     double decay root at g^2 = 4 J1 J2; ordering g_cross < g_osc < g_c.
  4  Open chain (44), L cells: exact eigenvalue counts in the central gap by
     Sylvester inertia. Compensated (45): two in-gap states on the tested grid for g < g_c, none above.
     With the defects (24) at full strength: none, as in Fig. 5(a).
  5  Two-boson Fock space, L = 2 open chain (36 states): second-order
     Schrieffer-Wolff projection built from the Fock matrix elements reproduces
     (44) with g replaced by 2t^2/Delta, including the edge defects -J2, -J1, and the
     one-body potentials of (25) add exactly delta_sigma to the edge doublon energies.

--mutate k (k = 1..4) perturbs one ingredient; the run must then fail (rc 1).
"""
import sys
from math import isqrt
from fractions import Fraction as Q

MUT = 0
U, V = Q(30), Q(25)
DEL = U - V
T1, T2 = Q(-1), Q(-1, 10)
RESULTS = []


def check(name, ok, info=""):
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name + (" :: " + info if info else ""))


def J(t):
    return 2 * t * t / U


J1, J2 = J(T1), J(T2)


def part1():
    gc = J1 + J2
    s = T1 * T1 + T2 * T2
    tc2 = DEL * s / U + 4 * s * s / (U * U)
    if MUT == 1:
        tc2 = DEL * s / U
    # g(t) = (sqrt(D^2 + 16 t^2) - D)/4 = gc  <=>  16 t^2 = (4 gc + D)^2 - D^2
    ok = (J1 == Q(1, 15) and J2 == Q(1, 1500) and gc == Q(101, 1500)
          and 16 * tc2 == (4 * gc + DEL) ** 2 - DEL * DEL
          and tc2 == Q(388951, 2250000) and DEL * s / U == Q(101, 600)
          and tc2 / (DEL * s / U) == Q(3851, 3750)
          and 16 * tc2 + DEL * DEL == Q(1976, 375) ** 2)
    check("1a J1=1/15, J2=1/1500, g_c=101/1500, t_c^2 = 388951/2250000 from Eqs. (19),(22),(23)", ok)
    lo, hi = Q(41577, 100000), Q(41578, 100000)
    check("1b 0.41577 < t_c(eff) < 0.41578; full-model 0.4127 lies outside", lo * lo < tc2 < hi * hi
          and Q(4127, 10000) < lo, "effective-model value only")


def sv_pair(g, x):
    f2 = (J1 - J2) ** 2 + 4 * J1 * J2 * x * x
    return g * g + f2 + 2 * g * (J1 + J2) * x, g * g + f2 - 2 * g * (J1 + J2) * x


def part2():
    ok = True
    for gn in range(0, 21):
        g = Q(gn, 150)
        for xn in range(0, 41):
            x = Q(xn, 40)
            c = 2 * x * x - 1  # cos K
            f1sq = J1 * J1 + J2 * J2 + 2 * J1 * J2 * c
            tr = 2 * (g * g + f1sq)
            re = g * g - 2 * J1 * J2 - (J1 * J1 + J2 * J2) * c
            det = re * re + (J1 * J1 - J2 * J2) ** 2 * (1 - c * c)
            sp, sm = sv_pair(g, x)
            if MUT == 2:
                sm = sm + Q(1, 10 ** 9)
            if sp + sm != tr or sp * sm != det:
                ok = False
    check("2a singular values of chiral block of (21): g^2+|f1|^2 +- 2g(J1+J2)|cos K/2|", ok)
    gx = 4 * J1 * J2 / (J1 + J2)
    ok = gx == Q(4, 1515)
    for g in (gx / 2, gx * Q(3, 2), Q(1, 75)):
        vals = [sv_pair(g, Q(k, 400))[1] for k in range(401)]
        interior = min(range(401), key=lambda k: vals[k]) < 400
        if interior != (g < gx):
            ok = False
    check("2b gap minimum interior iff g < g_cross = 4 J1 J2/(J1+J2) = 4/1515", ok)


def roots_inside(a2, a1, a0):
    """number of roots of a2 z^2 + a1 z + a0 (real coeffs) with |z| < 1 (Schur-Cohn / Jury)."""
    p1 = a2 + a1 + a0
    m1 = a2 - a1 + a0
    if a2 > 0 and p1 > 0 and m1 > 0 and abs(a0) < a2:
        return 2
    if p1 * m1 < 0:
        return 1
    if abs(a0) > abs(a2) and p1 > 0 and m1 > 0:
        return 0
    return None


def part3():
    ok = True
    gc = J1 + J2
    for gn in range(0, 31):
        g = Q(gn, 200)
        if g == gc:
            continue
        c = g * g - 2 * J1 * J2
        n = roots_inside(J1 * J1, -c, J2 * J2)
        w = None if n is None else n - 1
        want = 1 if g < gc else 0
        if MUT == 3:
            want = 1
        if w != want:
            ok = False
    check("3a winding of det Q: 1 for g < J1+J2, 0 for g > J1+J2", ok)
    gosc2 = 4 * J1 * J2
    c = gosc2 - 2 * J1 * J2
    ok = (gosc2 == Q(1, 75) ** 2 and c * c - 4 * J1 * J1 * J2 * J2 == 0
          and Q(4, 1515) < Q(1, 75) < gc)
    check("3b double decay root at g = 1/75 = 2 sqrt(J1 J2); g_cross < g_osc < g_c", ok)


def open_chain(L, g, scale):
    """(44) minus epsilon, order (A_up, A_dn, B_up, B_dn) per cell; defects scaled."""
    n = 4 * L
    H = [[Q(0)] * n for _ in range(n)]

    def idx(j, a, s):
        return 4 * j + 2 * a + s

    def put(i, k, v):
        H[i][k] += v
        if i != k:
            H[k][i] += v
    T = (J1, J2)  # intra A-B for (up, dn)
    S = (J2, J1)  # inter B_j - A_{j+1}
    for j in range(L):
        for s in (0, 1):
            put(idx(j, 0, s), idx(j, 1, s), T[s])
            if j + 1 < L:
                put(idx(j, 1, s), idx(j + 1, 0, s), S[s])
        for a in (0, 1):
            put(idx(j, a, 0), idx(j, a, 1), g)
    dl = (J2, J1)
    for s in (0, 1):
        put(idx(0, 0, s), idx(0, 0, s), -scale * dl[s])
        put(idx(L - 1, 1, s), idx(L - 1, 1, s), -scale * dl[s])
    return H


def count_below(H, x):
    """number of eigenvalues < x (Sylvester inertia of H - x I via LDL^T, banded)."""
    n = len(H)
    A = [[H[i][k] - (x if i == k else 0) for k in range(n)] for i in range(n)]
    neg = 0
    bw = 4
    for i in range(n):
        p = A[i][i]
        if p == 0:
            return None
        if p < 0:
            neg += 1
        for r in range(i + 1, min(n, i + bw + 1)):
            if A[r][i] == 0:
                continue
            f = A[r][i] / p
            for c in range(i, min(n, i + bw + 1)):
                A[r][c] -= f * A[i][c]
    return neg


def ingap(L, g, scale, a):
    H = open_chain(L, g, scale)
    lo, hi = count_below(H, -a), count_below(H, a)
    if lo is None or hi is None:
        return None
    return hi - lo


def part4():
    L = 24
    res = {}
    ok = True
    for g in (Q(0), Q(1, 50), Q(1, 20), Q(1, 10), Q(1, 5)):
        gx = 4 * J1 * J2 / (J1 + J2)
        if g < gx:
            edge2 = (J1 - J2) ** 2 * (1 - g * g / (4 * J1 * J2))
        else:
            edge2 = (J1 + J2 - g) ** 2
        # rational a with a^2 < edge2/4 (half the bulk gap edge)
        a = Q(1, 10 ** 6)
        while (2 * a) ** 2 < edge2 / 4:
            a *= 2
        comp = ingap(L, g, Q(0), a)
        phys = ingap(L, g, Q(1), a)
        res[str(g)] = (comp, phys)
        want = 2 if g < J1 + J2 else 0
        if MUT == 4:
            want = 1
        if comp != want or phys != 0:
            ok = False
    check("4 open chain L=24 (tested grid): compensated (45) 2 below g_c, 0 above; with defects (24) none",
          ok, " ".join("g=%s:%s" % (k, v) for k, v in res.items()))


def part5():
    tx = Q(2, 5)
    modes = [(j, a, s) for j in (0, 1) for a in (0, 1) for s in (0, 1)]
    hop = {}

    def h(p, q, v):
        hop[(p, q)] = hop.get((p, q), 0) + v
        hop[(q, p)] = hop.get((q, p), 0) + v
    m = {md: i for i, md in enumerate(modes)}
    for j in (0, 1):
        h(m[(j, 0, 0)], m[(j, 1, 0)], T1)   # t1 a_up^+ b_up
        h(m[(j, 0, 1)], m[(j, 1, 1)], T2)   # t2 a_dn^+ b_dn
        h(m[(j, 0, 0)], m[(j, 0, 1)], tx)   # t a_up^+ a_dn
        h(m[(j, 1, 0)], m[(j, 1, 1)], tx)
    h(m[(0, 1, 1)], m[(1, 0, 1)], T1)       # t1 b_j,dn^+ a_j+1,dn
    h(m[(0, 1, 0)], m[(1, 0, 0)], T2)       # t2 b_j,up^+ a_j+1,up
    states = [(i, k) for i in range(8) for k in range(i, 8)]

    def occ(st):
        n = [0] * 8
        for i in st:
            n[i] += 1
        return tuple(n)

    def energy(n, pot):
        e = Q(0)
        for i in range(8):
            e += U * n[i] * (n[i] - 1) / 2 + pot[i] * n[i]
        for j in (0, 1):
            for a in (0, 1):
                e += V * n[m[(j, a, 0)]] * n[m[(j, a, 1)]]
        return e
    idx = {occ(s): k for k, s in enumerate(states)}

    def vmat():
        """squared amplitude and sign of <n'|sum h a_p^+ a_q|n> stored as (sign, square)."""
        out = {}
        for s in states:
            n = occ(s)
            for (p, q), v in hop.items():
                if n[q] == 0:
                    continue
                n2 = list(n); n2[q] -= 1; n2[p] += 1
                sq = Q(n[q] * (n[p] + 1 if p != q else n[p])) * v * v
                key = (idx[tuple(n2)], idx[n])
                out.setdefault(key, []).append((1 if v > 0 else -1, sq))
        return out
    Vm = vmat()
    for key in Vm:
        if len(Vm[key]) != 1:
            raise SystemExit("unexpected multiple paths")

    def prod(a, b):
        (sa, qa), (sb, qb) = a, b
        r = qa * qb
        num, den = r.numerator, r.denominator
        rn, rd = isqrt(num), isqrt(den)
        if rn * rn != num or rd * rd != den:
            raise SystemExit("irrational product")
        return sa * sb * Q(rn, rd)
    P = [k for k, s in enumerate(states) if s[0] == s[1]]

    def heff(pot):
        E = {k: energy(occ(s), pot) for k, s in enumerate(states)}
        Hp = {}
        for a in P:
            for b in P:
                tot = E[a] if a == b else Q(0)
                for qk, s in enumerate(states):
                    if qk in P:
                        continue
                    if (qk, a) in Vm and (b, qk) in Vm:
                        tot += prod(Vm[(b, qk)][0], Vm[(qk, a)][0]) / (U - E[qk])
                Hp[(a, b)] = tot
        return Hp
    zero = [Q(0)] * 8
    Hp = heff(zero)
    g2 = 2 * tx * tx / DEL
    eps = U + J1 + J2 + g2
    want = {}
    lab = {k: states[k][0] for k in P}
    for a in P:
        for b in P:
            want[(a, b)] = Q(0)
    for a in P:
        j, al, s = modes[lab[a]]
        d = eps
        if (j, al) == (0, 0) or (j, al) == (1, 1):
            d -= (J2, J1)[s]
        want[(a, a)] = d
    def setw(p, q, v):
        a = [k for k in P if lab[k] == p][0]
        b = [k for k in P if lab[k] == q][0]
        want[(a, b)] = v; want[(b, a)] = v
    for j in (0, 1):
        setw(m[(j, 0, 0)], m[(j, 1, 0)], J1)
        setw(m[(j, 0, 1)], m[(j, 1, 1)], J2)
        setw(m[(j, 0, 0)], m[(j, 0, 1)], g2)
        setw(m[(j, 1, 0)], m[(j, 1, 1)], g2)
    setw(m[(0, 1, 0)], m[(1, 0, 0)], J2)
    setw(m[(0, 1, 1)], m[(1, 0, 1)], J1)
    ok = len(states) == 36 and len(P) == 8 and all(Hp[k] == want[k] for k in want)
    check("5a 36-state Fock projection, 2nd order: reproduces (44) with g -> 2t^2/Delta = 8/125",
          ok, "eps2 = %s" % eps)
    pot = [Q(0)] * 8
    for s in (0, 1):
        pot[m[(0, 0, s)]] = (J2, J1)[s] / 2
        pot[m[(1, 1, s)]] = (J2, J1)[s] / 2
    Hc = heff(pot)
    diag = [Hc[(a, a)] - Hp[(a, a)] for a in P]
    exp = [((J2, J1)[modes[lab[a]][2]] if modes[lab[a]][:2] in ((0, 0), (1, 1)) else 0) for a in P]
    # compensated diagonal: zeroth-order shift exactly delta; second-order denominators shift too
    zeroth = all(energy(occ(states[a]), pot) - energy(occ(states[a]), zero) == e for a, e in zip(P, exp))
    r1_exp = Q(218530051, 502835662875)
    r2_exp = Q(8731603, 20091301500)
    roff_exp = Q(808, 1862375)
    rint_up = Q(1, 1349985)
    rint_dn = Q(1, 1348500)
    edge_diag_res = {d - e for d, e in zip(diag, exp) if e != 0}
    int_diag_res = {d - e for d, e in zip(diag, exp) if e == 0}
    def res_pair(md_a, md_b):
        pa = [k for k in P if lab[k] == m[md_a]][0]
        pb = [k for k in P if lab[k] == m[md_b]][0]
        return Hc[(pa, pb)] - Hp[(pa, pb)]
    off_res = {res_pair((0, 0, 0), (0, 0, 1)), res_pair((1, 1, 0), (1, 1, 1))}
    res_ok = (edge_diag_res == {r1_exp, r2_exp}
              and int_diag_res == {rint_up, rint_dn}
              and off_res == {roff_exp})
    check("5b one-body potentials (25): zeroth-order shift exact and 2nd-order residues match (diag + off-diag)",
          zeroth and res_ok,
          "edge_diag=%s off_diag=%s int_diag=%s" % (sorted(map(str, edge_diag_res)), sorted(map(str, off_res)), sorted(map(str, int_diag_res))))


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: check_independent_doublon_bands.py [--mutate 1..4]")
        return 2
    part1(); part2(); part3(); part4(); part5()
    nfail = sum(1 for _, ok in RESULTS if not ok)
    print("SUMMARY %d/%d %s" % (len(RESULTS) - nfail, len(RESULTS), "FAIL" if nfail else "PASS"))
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
