"""Rational box enclosures for the first two derivatives w.r.t. log loading."""
from fractions import Fraction as F
from math import factorial as fact
from pathlib import Path
import runpy
module=runpy.run_path(str(Path(__file__).with_name('finite.py')))
designs=module['designs']
row=module['row']
need=module['need']
class I:
    def __init__(self,a,b=None):
        self.a=F(a);self.b=self.a if b is None else F(b)
        need(self.a<=self.b,'interval')
    def __add__(self,z):
        z=Q(z)
        return I(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,z):return self+-Q(z)
    def __mul__(self,z):
        z=Q(z)
        x=[self.a*z.a,self.a*z.b,self.b*z.a,self.b*z.b]
        return I(min(x),max(x))
    __rmul__=__mul__
    def __truediv__(self,z):
        z=Q(z)
        need(z.a>0,'positive denominator')
        return self*I(1/z.b,1/z.a)
def Q(x):return x if isinstance(x,I) else I(x)
def moments(lam,coef):
    # 0<=coef_s<=s^2, all s>=41. Includes exponential normalizer.
    v=lam.b
    u=41**4*v**41/fact(41)/(1-v*F(42,41)**4/42)
    need(u>0,'tail')
    ans=[]
    for j in range(3):
        def part(x):
            return sum(cs*x**s*s**j/fact(s) for s,cs in enumerate(coef))
        ans.append(I(part(lam.a),part(lam.b)+u))
    return ans
A=[F(0)]*2+[F(row(s,2)[0],2**s) for s in range(2,41)]
B=[F(0)]*2+[F(row(s,2)[1],2**s) for s in range(2,41)]
def score(lam,S):
    if S is None:
        T,V,W=moments(lam,[b*b/a if a else 0 for a,b in zip(A,B)])
    else:
        T=I(0);V=I(0);W=I(0)
        for side in (0,1) if S else (0,):
            def restrict(coef):
                return moments(lam,[x if (s in S)==side else 0 for s,x in enumerate(coef)])
            a,u,v=restrict(A);b,w,y=restrict(B)
            t=b*b/a
            g=2*w/b-u/a
            h=2*(y/b-(w/b)*(w/b))-(v/a-(u/a)*(u/a))
            T+=t;V+=t*g;W+=t*(g*g+h)
    Z=moments(lam,[F(1)]*41)[0]
    return 2*T/Z/lam,V/T-1-lam,W/T-(V/T)*(V/T)-lam
for tag,S,m,r in designs:
    m=F(m)
    span=F(1,10**5)
    small=F(1,10**10)
    _,__,h=score(I(m-span,m+span),S)
    need(h.b<0,(tag,'curvature',h.b))
    need(score(I(m),S)[0].a>F(r),(tag,'lower'))
    need(score(I(m-small),S)[1].a>0 and score(I(m+small),S)[1].b<0,(tag,'root'))
    print(tag,'loading x1e12',int((m-small)*10**12),int((m+small)*10**12),
          'eff x1e13',int(F(r)*10**13),int(F(r)*10**13)+1,'log curvature upper x1e3',-((-h.b*1000)//1))
