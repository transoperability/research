"""Rational checks of Legendre gaps, noise scaling and moment boundaries."""

from fractions import Fraction as F
from math import comb, factorial


def require(condition, label):
    if not condition:
        raise ValueError(label)


def legendre(degree):
    return {
        degree - 2*j: F((-1)**j * factorial(2*degree-2*j),
                        2**degree * factorial(j) * factorial(degree-j) * factorial(degree-2*j))
        for j in range(degree//2+1)
    }


def check_gaps():
    tests = 0
    for k in range(1, 21):
        coeffs = legendre(2*k)
        for degree in range(2*k):
            integral = sum(2*c/F(power+degree+1) for power,c in coeffs.items()
                           if (power+degree) % 2 == 0)
            require(integral == 0, (k, degree))
            tests += 1
        midpoint_gap = abs(sum(c/F(power+2) for power,c in coeffs.items()))/2
        formula = F(comb(2*k,k), 2*4**k*(2*k-1)*(2*k+2))
        require(midpoint_gap == formula, (k, midpoint_gap))
        tests += 1
    return tests


def check_noise():
    # For k=1, the signed stop-loss difference is t^2(1-t)^2.
    bound = F(1,16)
    for i in range(129):
        c = F(i,128)
        integral = 2*sum(weight*((1-c**(power+2))/F(power+2)
                    - c*(1-c**(power+1))/F(power+1))
                    for power,weight in enumerate((1,-6,6)))
        require(integral == c*c*(1-c)**2 <= bound, ('sup separation', c))
    for alpha in (F(1,3),F(1)):
        for sigma in (F(1,100),F(1,10)):
            for sq in (1,2,4,8):
                lam = min(F(1),sigma/(sq*alpha*bound))
                sep = alpha*lam*bound
                require(sep == min(alpha*bound,sigma/sq)
                        and sq**2*sep**2/(2*sigma**2) <= F(1,2), ('noise',alpha,sigma,sq))


def check_weights():
    for v, tau, alpha in ((F(1,8),F(3,160),F(3,8)),(F(1,12),F(1,72),F(1,2))):
        s = v-alpha/12
        residual = 1-alpha
        require(s/2-2*s*s/residual == tau, ('uniform weight',alpha))
        derivative = -F(1,24) + s/(3*residual) - 2*s*s/(residual**2)
        require(derivative < 0, ('strict slope',alpha))
        var = s/residual
        nodes = -2*var, F(1,2)
        p = -nodes[0]/(nodes[1]-nodes[0])
        for degree, expected in ((1,0),(2,var),(3,tau/residual)):
            require((1-p)*nodes[0]**degree + p*nodes[1]**degree == expected,
                    ('residual atoms',alpha,degree))


print(f'Legendre comparisons={check_gaps()}')
check_noise()
check_weights()
print('RELEASE_REPLAY_PASS')
