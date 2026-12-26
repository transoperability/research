"""Hydrogen ground state, static field along z. Exact second-order moments.
Wave function psi0*(1+F*f1+F^2*f2), psi0=exp(-r)/sqrt(pi), mu=z/r.
The intermediate normalization is removed in each expectation below.
Python 3, standard library only. Run normally or with -O.
"""
from fractions import Fraction as Q
from math import factorial

# Tuples are coefficient, power of r, power of mu.
one = [(Q(1),0,0)]
f1 = [(Q(1),1,1),(Q(1,2),2,1)]
scalar = [(Q(-81,16),0),(Q(3,4),2),(Q(1,4),3),(Q(1,24),4)]
quad = [(Q(5,8),2),(Q(5,12),3),(Q(1,12),4)]
f2 = [(c,i,0) for c,i in scalar]+[(c*d,i,j) for c,i in quad for d,j in [(Q(-1,2),0),(Q(3,2),2)]]

def mean(*polys):
    terms = one
    for p in polys:
        terms = [(a*b,i+j,m+n) for a,i,m in terms for b,j,n in p]
    return sum(c*Q(factorial(i+2),2**(i+1)*(m+1)) for c,i,m in terms if m%2==0)

def derivative(p,z):
    # Divide the derivative of psi0*p by psi0. For x, factor out x/r.
    out = []
    for c,i,m in p:
        j = m+int(z)
        out.extend([(-c,i,j),((i-m)*c,i-1,j)])
        if z and m:
            out.append((m*c,i-1,m-1))
    return [t for t in out if t[0]]

def require(x,y):
    if x!=y:
        raise ArithmeticError((x,y))
    return x

def main():
    require(mean(f2),0)
    norm = require(mean(f1,f1),Q(43,8))
    alpha = require(2*mean(f1,[(Q(1),1,1)]),Q(9,2))
    high=[]
    for z in [True,False]:
        # Azimuthal average of (x/r)^2 is (1-mu^2)/2.
        w = one if z else [(Q(1,2),0,0),(Q(-1,2),0,2)]
        a,b,c = (derivative(p,z) for p in [one,f1,f2])
        require(mean(w,a,a),Q(1,3))
        kinetic = mean(w,b,b)+2*mean(w,a,c)-norm*mean(w,a,a)
        high.append(require(kinetic,Q(-371,60) if z else Q(-439,120)))
        coord = [(Q(1),2,2)] if z else [(Q(1,2),2,0),(Q(-1,2),2,2)]
        low = -mean(coord,f1,f1)-2*mean(coord,f2)+norm*mean(coord)+(alpha**2 if z else 0)
        require(low,Q(-423,8) if z else Q(-159,8))
        print('parallel' if z else 'perpendicular','static',low,'high-frequency',kinetic)
    print('trace',require(high[0]+2*high[1],-3*alpha))
if __name__=='__main__':
    main()
