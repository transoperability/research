# Independent symbolic check: the three predicted kagome AT boundaries of Peng et al. Eq. (18)
# (x = e^{4J}, y = e^{4K}) meet at one point; locate it with sympy exactly and numerically.
import sympy as sp
x,y=sp.symbols('x y',positive=True)
r3=sp.sqrt(3)
F02=(x**2-1)**2*y**2-4*(x+1)*(x**2+3)*y-4*(x**2+6*x+1)
y01=2*(3+2*r3)*(x+1)/(x**2+3)
F12=(x**4-6*x**2-3)*y**2-24*x
g02=sp.expand(sp.numer(sp.together(F02.subs(y,y01))))
g12=sp.expand(sp.numer(sp.together(F12.subs(y,y01))))
# real roots x>1 of each restriction
def roots(g):
    p=sp.Poly(g,x,extension=r3) if False else None
    return sorted(set(round(float(sp.re(s)),12) for s in sp.Poly(sp.expand(g*1),x).nroots(n=40) if abs(sp.im(s))<1e-20 and sp.re(s)>1))
r02,r12=roots(g02),roots(g12)
print('0-2 ∩ 0-1 at x =',r02); print('1-2 ∩ 0-1 at x =',r12)
common=[a for a in r02 if any(abs(a-b)<1e-9 for b in r12)]
print('common x:',common, ' y =',[float(y01.subs(x,c)) for c in common])
# ratio 3*g02 vs 2*g12 (claimed proportional up to a constant)
q=sp.simplify(sp.cancel(g02/g12)); print('g02/g12 simplifies to:',q)
# J=K check: x=y on 0-2 gives Wu's 4-state Potts kagome critical point (Wu: sextic); print the x=y root
print('J=K root of 0-2 (x>1):',[float(s) for s in sp.Poly(sp.expand(F02.subs(y,x)),x).nroots() if abs(sp.im(s))<1e-12 and sp.re(s)>1])
