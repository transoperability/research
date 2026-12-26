"""Exact arithmetic replay of the optimized cubic moment certificate."""
from fractions import Fraction as F


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def coefficients(M, u):
    return M*M+2*M*u+3*u*u, -2*u*(M+u)**2, M*u*u*(M+2*u)


def bound(M, u, a, b, d):
    c3, c2, c1 = coefficients(M, u)
    return c3*d+c2*b+c1*a


def optimum(M, a, b, d):
    slope = M*a-b
    if slope == 0:
        return M if d < M*b else F(0)
    return min(M, max(F(0), (M*b-d)/slope))


def main():
    M = F(1)
    n = 0
    for u in (F(0), F(1,5), F(1,3), F(3,5), F(1)):
        c3,c2,c1 = coefficients(M,u)
        for k in range(21):
            x = F(k, 20)
            left = x**5-c3*x**3-c2*x*x-c1*x
            right = x*(x-M)*(x-u)**2*(x+M+2*u)
            check(left == right <= 0, "factorization and sign")
            n += 1
    for u in (F(1,6),F(2,5),F(3,4)):
        weights = (F(1,5),F(3,5),F(1,5))
        nodes = (F(0),u,M)
        a,b,d,e5 = (sum(p*x**k for p,x in zip(weights,nodes)) for k in (1,2,3,5))
        check(optimum(M,a,b,d)==u, "exact contact")
        check(bound(M,u,a,b,d)==e5, "sharp law")
        check(bound(M,u,a,b+F(1,100),d)<e5, "invalid lower moment")
        choices = [(a,b,d),(a,b,d+F(1,10)),(F(1),F(0),F(0))]
        for aa,bb,dd in choices:
            q=optimum(M,aa,bb,dd)
            check(all(bound(M,q,aa,bb,dd)<=bound(M,F(k,20),aa,bb,dd) for k in range(21)), "clipped minimum")
    check(optimum(M,F(1),F(1),F(1))==0 and bound(M,F(1,3),F(1),F(1),F(1))==1, "endpoint law")
    c3,c2,c1=coefficients(F(3),F(1))
    check(3**5==c3*27+c2*9+3*c1 and c3*27+c2*9+c1<3**5, "first-moment term")
    check(max(F(3,100),F(2,100))>F(1,40)>F(2,100), "two-branch threshold")
    print(f"OPTIMIZED_CUBIC_TANGENT_PASS identities={n} sharp_laws=3 controls=3")


if __name__ == "__main__":
    main()
