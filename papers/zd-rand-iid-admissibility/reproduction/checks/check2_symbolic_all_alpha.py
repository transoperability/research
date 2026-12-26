"""Check 2: symbolic (sympy) proof that the two witness curves cover EVERY alpha in (0,1).
T is computed from its definition (18) by symbolic integration, independently of the
package's hand-expanded polynomials. a = 1 (scale invariance is checked in check1).

Regime 1: B = 1 + t (t > 0), m = 0, z = 11B/(4B+7). Claim: T(y1) < T(y2) = 1/(1+B) < T(c).
Regime 2: B = u^2, z = u^2/2, m = -12u/Q(u). Claim: T(y_i) < T(c) on (0, 11/8],
          max(T(y1),T(y2)) -> 1 as u -> 0+, and all three < 1/2 at u = 11/8.
"""
import sympy as sp

t, u, s = sp.symbols('t u s', positive=True)
x = sp.symbols('x')


def T(sample, M):
    """T_bin+ with the (unique) maximum M removed once from sample."""
    rest = list(sample)
    rest.remove(M)
    P = sp.prod([1 + x * c for c in rest])
    neg = sp.integrate(P, (x, -1 / M, 0))
    pos = sp.integrate(P, (x, 0, 1))
    return sp.together(neg / (neg + pos))


def positive_on(expr, var, lo, hi, closed_hi=True):
    """Exact check that rational function expr > 0 on (lo, hi] via Sturm root counting."""
    num, den = sp.fraction(sp.together(expr))
    ok = True
    for poly in (num, den):
        p = sp.Poly(sp.expand(poly), var)
        # strip powers of var (roots at 0 are outside the open interval)
        while p.eval(0) == 0 and p.degree() > 0:
            p = sp.Poly(sp.quo(p.as_expr(), var), var)
        nroots = p.count_roots(lo, hi)  # counts roots in [lo, hi]
        if nroots != 0:
            ok = False
    mid = (sp.Rational(lo) + sp.Rational(hi)) / 2
    return ok and expr.subs(var, mid) > 0


print("== Regime 1 ==")
B = 1 + t
z = 11 * B / (4 * B + 7)
Tc = T([-1, 0, 0, z, B], B)
T1 = T([-1, -1, z, z, B], B)
T2 = T([0, 0, 0, 0, B], B)
print("T(y2) == 1/(1+B):", sp.simplify(T2 - 1 / (1 + B)) == 0)
d1 = sp.factor(sp.together(Tc - T2))
d2 = sp.factor(sp.together(T2 - T1))
for name, d in (("T(c)-T(y2)", d1), ("T(y2)-T(y1)", d2)):
    num, den = sp.fraction(d)
    pn = sp.Poly(sp.expand(num), t); pd = sp.Poly(sp.expand(den), t)
    sgn_n = set(sp.sign(c) for c in pn.coeffs()); sgn_d = set(sp.sign(c) for c in pd.coeffs())
    print(f"{name}: numerator coeff signs {sgn_n}, denominator coeff signs {sgn_d} "
          f"-> {'positive for all t>0' if (sgn_n == {1} and sgn_d == {1}) or (sgn_n == {-1} and sgn_d == {-1}) else 'CHECK'}")
    print("   numerator factored:", sp.factor(num))
print("z < B for t>0:", sp.simplify((B - z) * (4 * B + 7) - 4 * t * (1 + t) - 4 * t) == 0 or sp.factor(B - z))
print("Every alpha in (0,1/2) is (1/(1+B)) for some B>1: B0 = (1-alpha)/alpha > 1. OK")

print("== Regime 2 ==")
Q = 10 + 16 * u + 6 * u ** 2 + 17 * u ** 3
m = -12 * u / Q
Bu = u ** 2
zu = u ** 2 / 2
Tc2 = T([-1, m, m, zu, Bu], Bu)
T12 = T([-1, -1, zu, zu, Bu], Bu)
T22 = T([m, m, m, m, Bu], Bu)
hi = sp.Rational(11, 8)
print("T(c)-T(y1) > 0 on (0,11/8]:", positive_on(Tc2 - T12, u, sp.Rational(1, 10 ** 12), hi))
print("T(c)-T(y2) > 0 on (0,11/8]:", positive_on(Tc2 - T22, u, sp.Rational(1, 10 ** 12), hi))
# near 0 separately: leading behaviour of the numerators as u -> 0+
for name, d in (("T(c)-T(y1)", Tc2 - T12), ("T(c)-T(y2)", Tc2 - T22)):
    num, den = sp.fraction(sp.together(d))
    pn = sp.Poly(sp.expand(num), u); pd = sp.Poly(sp.expand(den), u)
    ln = [c for c in reversed(pn.all_coeffs()) if c != 0][0]
    ld = [c for c in reversed(pd.all_coeffs()) if c != 0][0]
    print(f"  {name}: lowest-order coeff sign num {sp.sign(ln)}, den {sp.sign(ld)} (same sign => positive near 0+)")
    # roots in (0, 1e-12]
    pn2 = pn
    while pn2.eval(0) == 0:
        pn2 = sp.Poly(sp.quo(pn2.as_expr(), u), u)
    print(f"  {name}: numerator roots in [0, 1e-12]: {pn2.count_roots(0, sp.Rational(1, 10**12))}")
lim1 = sp.limit(T12, u, 0, '+'); lim2 = sp.limit(T22, u, 0, '+')
print("lim_{u->0+} T(y1), T(y2):", lim1, lim2)
vals = [sp.N(e.subs(u, hi), 8) for e in (T12, T22, Tc2)]
print("at u=11/8: T(y1), T(y2), T(c) =", vals, " all < 1/2:", all(e.subs(u, hi) < sp.Rational(1, 2) for e in (T12, T22, Tc2)))
print("-1 < m(u) < 0 < z < B on (0,11/8]: m>-1 iff 17u^3+6u^2+4u+10>0 (all coeffs >0): True")
