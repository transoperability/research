"""All-integer binomial sweep and elementary Gaussian comparison constants."""
from fractions import Fraction as F
from math import factorial as fact
def need(ok):
    if not ok:raise ArithmeticError
def atan(x,n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
pi_lo=16*atan(F(1,5),12)-4*atan(F(1,239),5)
phi0=F('.398943')
need(2*pi_lo*phi0**2>1)
t=F('.6121')
q=t*t/2
phi=phi0*sum((-q)**i/fact(i) for i in range(11))
Q=F(1,2)-phi0*t*sum((-q)**i/(fact(i)*(2*i+1)) for i in range(11))
need(2*t*Q>phi and 4*t*phi<F('.810'))
need(4*phi0**2 < sum(F(1,fact(i)) for i in range(6))/4)
n=1100
need((F('.810')+F(3,n))/(1-F(2,n))<F('.81451'))
need(F(1,12)+3*(F(n,2*(n-4)))**2<2 and (1+F(1,n))**2*3<4)
print('analytic tail constants passed')
tests=0
for s in range(1,n):
    b=1
    A=B=0
    for j in range(s,s//2,-1):
        A+=b
        d=2*j-s
        B+=b*d
        b=b*j//(s-j+1)
        if d<2:continue
        # d is the effective cutoff. A nominal a in {d-1,d} has this cutoff.
        tests+=1
        den=(1<<s)*s*A
        num=2*B**2
        if s>110 or d>=7 or (s>40 and d<=3):need(100000*num<81451*den)
        if d>=4 or s>40:need(1000*num<826*den)
print('effective fixed-count tail tests',tests)
