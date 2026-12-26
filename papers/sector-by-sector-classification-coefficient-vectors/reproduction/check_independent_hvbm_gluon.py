#!/usr/bin/env python3
"""Independent exact check of the one-loop HVBM polarized gluon mixing algebra.

Source: C. Monahan and T. Neumann, arXiv:2612.35849v1, Eqs. (21)-(23) (pp. 10-11),
Eq. (42) (p. 21), Eqs. (82)-(86) (p. 40), symmetry relations of Sec. 3.2 (p. 18),
Eq. (41) (p. 21), Sec. 3.5 residues (pp. 24-25).

Usage: python3 -I -B check_independent_hvbm_gluon.py [--mutate 1|2|3]
Exit code 0 iff every check passes. A mutation must make the run fail (exit 1).
Basis order: (pp, zz, zp, pz, ppzz, gg, ev). x = Z_par (Z_{par,perp}), y = Z_perp (Z_{perp,perp}).
"""
import itertools
import sys
from fractions import Fraction as F

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stderr.write("usage: python3 -I -B check_independent_hvbm_gluon.py [--mutate 1|2|3]\n")
    sys.exit(2)

N = 7
RESULTS = []


def check(name, ok, info=""):
    RESULTS.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ((" : " + info) if info else ""))


def zeros():
    return [[F(0)] * N for _ in range(N)]


def eye(s=F(1)):
    m = zeros()
    for i in range(N):
        m[i][i] = F(s)
    return m


def mul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(N)), F(0)) for j in range(N)] for i in range(N)]


def add(a, b, s=F(1)):
    return [[a[i][j] + s * b[i][j] for j in range(N)] for i in range(N)]


def scal(s, a):
    return [[s * a[i][j] for j in range(N)] for i in range(N)]


def vm(v, m):
    return [sum((v[i] * m[i][j] for i in range(N)), F(0)) for j in range(N)]


def R(x, y):
    """Eq. (21), typed from the PDF: renormalized = R * bare."""
    x, y = F(x), F(y)
    dz = x - y
    s = F(1) if MUT == 1 else F(-1)
    m = zeros()
    m[0][0] = x * y
    m[1][0], m[1][1], m[1][2], m[1][3] = s * dz * dz, x * y, -x * dz, y * dz
    m[2][0], m[2][2] = x * dz, x * x
    m[3][0], m[3][3] = -y * dz, y * y
    m[4][4] = x * y
    m[5][5] = x * y
    m[6][6] = y * y
    return m


def rank(rows):
    rows = [list(r) for r in rows]
    rk, col, ncol = 0, 0, len(rows[0]) if rows else 0
    while rk < len(rows) and col < ncol:
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / rows[rk][col]
                rows[i] = [rows[i][j] - f * rows[rk][j] for j in range(ncol)]
        rk += 1
        col += 1
    return rk


# Eq. (42), p. 21
K = [F(0), F(2), F(2) if MUT == 2 else F(3), F(-1), F(0), F(2), F(-1)]


def kinf(c):
    return sum((c[i] * K[i] for i in range(N)), F(0))


# 1. Group law, inverse, non-faithfulness, annihilating cubic and its minimality
vals = [F(2), F(-3), F(1, 2), F(5, 3), F(-7, 4)]
hom = all(mul(R(a, b), R(c, d)) == R(a * c, b * d) for a, b, c, d in itertools.product(vals, repeat=4))
check("Eq21 group law R(a,b)R(c,d)=R(ac,bd) on 625 rational quadruples", hom)
check("Eq21 inverse R(a,b)R(1/a,1/b)=I", all(mul(R(a, b), R(1 / a, 1 / b)) == eye() for a in vals for b in vals))
check("NOT faithful: R(-a,-b)=R(a,b), e.g. R(-1,-1)=I", R(-1, -1) == eye() and R(-2, -3) == R(2, 3))


def cubic(a, b):
    a, b = F(a), F(b)
    r = R(a, b)
    return mul(mul(add(r, eye(a * a), F(-1)), add(r, eye(a * b), F(-1))), add(r, eye(b * b), F(-1)))


check("annihilating cubic (R-a^2)(R-ab)(R-b^2)=0", all(cubic(a, b) == zeros() for a in vals for b in vals))
r = R(3, 3)
check("boundary a=b: R=a^2 I (minimal polynomial degree 1)", r == eye(9))
r = R(2, -2)
q2 = mul(add(r, eye(4), F(-1)), add(r, eye(-4), F(-1)))
check("boundary a=-b: degree-2 polynomial already annihilates", q2 == zeros())
r = R(2, 5)
pairs = [(4, 10), (4, 25), (10, 25)]
check("generic a!=+-b: no product of two factors vanishes (minimal degree 3)",
      all(mul(add(r, eye(p), F(-1)), add(r, eye(q), F(-1))) != zeros() for p, q in pairs))

# 2. Left-eigenspace dimensions and Eq. (23) vectors at generic (2,5)
dims = {}
for lam in (4, 10, 25):
    a = add(r, eye(lam), F(-1))
    dims[lam] = N - rank([[a[i][j] for i in range(N)] for j in range(N)])
check("left eigenspace dims Z_par^2:1, Z_par Z_perp:4, Z_perp^2:2", dims == {4: 1, 10: 4, 25: 2}, str(dims))
e = lambda *ix: [F(1) if i in ix else F(0) for i in range(N)]
eq23 = [(e(6), 25), (e(0, 3), 25), (e(0), 10), (e(5), 10), (e(4), 10), (e(1, 2, 3), 10), (e(0, 2), 4)]
check("Eq23 seven left eigenvectors", all(vm(v, r) == [lam * t for t in v] for v, lam in eq23))

# 3. Exterior coefficient classification (tree-normalized, c_pp = 1)
check("Table 1: K(M00)=0, K(O_gh)=3, K(m03)=-1", (kinf(e(0)), kinf(e(0, 2)), kinf(e(0, 3))) == (0, 3, -1))
grid = [F(k, 2) for k in range(-6, 7)]
ok = True
for al, be, ga in itertools.product(grid, repeat=3):
    c = [F(1), al, al, al, be, ga, F(0)]
    ok = ok and vm(c, r) == [10 * t for t in c]
    ok = ok and ((kinf(c) == 0) == (ga == -2 * al))
check("Z_par Z_perp family (1,a,a,a,b,g,0): K=0 iff g=-2a (2197 grid points)", ok)
pz_ev = [F(1), F(0), F(0), F(1), F(0), F(0), F(-1)]
check("boundary: with ev allowed, pp+pz-ev is Z_perp^2-multiplicative with K=0",
      vm(pz_ev, r) == [25 * t for t in pz_ev] and kinf(pz_ev) == 0)

# 4. Collapse onto pp: Sec. 3.2 relations (ppzz=0, 2gg=zz+zp+pz) and one-loop g/q Eqs. (82)-(86)
ok = True
for al, be, ga in itertools.product(grid[::3], repeat=3):
    for mpp, mzz, mzp, mpz in [(F(7, 2), F(3, 5), F(-2, 3), F(11, 4)), (F(-1, 3), F(0), F(5, 2), F(7, 6))]:
        s = mzz + mzp + mpz
        m = [mpp, mzz, mzp, mpz, F(0), s / 2, F(0)]
        val = sum((c * t for c, t in zip([F(1), al, al, al, be, ga, F(0)], m)), F(0))
        ok = ok and val == mpp + (al + ga / 2) * s
check("Sec3.2 relations give c.M = M_pp + (a+g/2)(M_zz+M_zp+M_pz)", ok)
# Eqs. (82)-(86): coefficients of [(e^{iv}+e^{-iv}-2)/v, i(e^{iv}-e^{-iv})] as functions of d
gq = {"zz": lambda d: (d - 2, F(0)), "zp": lambda d: (-(d - 5), F(1)), "pz": lambda d: (F(1), F(-1)),
      "gg": lambda d: (F(2), F(0))}
ok = True
for d in [F(4), F(3), F(7, 2), F(9, 2), F(6)]:
    t = [gq["zz"](d)[i] + gq["zp"](d)[i] + gq["pz"](d)[i] - 2 * gq["gg"](d)[i] for i in (0, 1)]
    ok = ok and t == [0, 0]
check("one-loop g/q Eqs.(82)-(86): 2gg = zz+zp+pz identically in d", ok)

# 5. One-loop generator: coefficient of a in R(1+a zpar, 1+a zperp), exact
ok_dec, ok_col = True, True
Jref = None
for CA, TR, nf in [(F(3), F(1, 2), F(0)), (F(3), F(1, 2), F(3)), (F(3), F(1, 2), F(5)), (F(4), F(1, 2), F(6))]:
    b0 = F(11, 3) * CA - F(4, 3) * TR * nf
    zpar = -b0 / 2 + (TR * nf if MUT == 3 else 0)
    zperp = CA - b0 / 2
    h = F(1, 1000)
    G1 = scal(1 / (2 * h), add(R(1 + h * zpar, 1 + h * zperp), R(1 - h * zpar, 1 - h * zperp), F(-1)))
    J = scal(1 / CA, add(G1, eye(CA - b0), F(-1)))
    Jref = J if Jref is None else Jref
    ok_dec = ok_dec and J == Jref and mul(mul(J, J), J) == J
    ok_col = ok_col and [G1[i][0] for i in range(N)] == [CA - b0, 0, -CA, CA, 0, 0, 0]
check("G1=(CA-b0)I+CA*J, J^3=J, J independent of nf, T_R, C_A", ok_dec)
check("Eq22 counterterm column (CA-b0,0,-CA,CA,0,0,0)", ok_col)
roots = sorted([(F(11) - lam) * F(3, 2) for lam in (F(0), F(3), F(6))])
check("SU(3) roots of eigenvalues -b0, CA-b0, 2CA-b0: nf = 15/2, 12, 33/2", roots == [F(15, 2), F(12), F(33, 2)])

# 6. Moments of Eq. (41) on 0<x<1 with weight x^(n-1): exact polynomial integration
def integ(poly):  # poly: {power: coeff}, integral over [0,1]
    return sum((c / (p + 1) for p, c in poly.items()), F(0))


ok = True
for n in range(0, 31):
    Lc = integ({n + 1: F(1), n: F(-2)})       # x^(n-1)*(x-2)*x
    Fc = integ({n + 1: F(2), n: F(-2)})       # x^(n-1)*2*(x-1)*x
    ok = ok and Lc == F(-(n + 3), (n + 1) * (n + 2)) and Fc == F(-2, (n + 1) * (n + 2))
    ok = ok and (n == 0 or F(-2, n + 3) > F(-2, n + 2))
check("M_n(L)=-((n+3)L+2)/((n+1)(n+2)), n=0..30; L*_n=-2/(n+3) increasing", ok)
check("M_0(L)=-(3/2)L-1 (equals the ancillary x^-1 pseudo moment of M00)",
      (integ({1: F(1), 0: F(-2)}), integ({1: F(2), 0: F(-2)})) == (F(-3, 2), F(-1)))

# 7. Residue = K/2 (p. 22 derivative-delta weight) vs integral of DeltaP_gq/CF = 2-x (Eq. 30)
ipgq = integ({0: F(2), 1: F(-1)})
rog, rm3 = kinf(e(0, 2)) / 2, kinf(e(0, 3)) / 2
check("residues: O_gh 3/2 = int DeltaP_gq/CF, m03 -1/2, shift -2 = DeltaK/2",
      ipgq == F(3, 2) and rog == ipgq and rm3 == F(-1, 2) and rm3 - rog == F(-2) == (kinf(e(0, 3)) - kinf(e(0, 2))) / 2)

npass = sum(1 for t in RESULTS if t)
print("SUMMARY %d/%d PASS" % (npass, len(RESULTS)))
sys.exit(0 if npass == len(RESULTS) else 1)
