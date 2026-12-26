"""FLAG20 independent check (Liu-Banno-Funada-Azuma 2612.25567v1).
(a) Spectral abscissa of the paper's A (Sec. III-B) from the exact characteristic polynomial:
    real root and real part of the complex pair, by bisection on rationals. Paper eq. (31): alpha(A) = -1.4178.
(b) Principal minors of -[(A+Delta)^T P + P(A+Delta)], Delta=-I, for the paper's P1=I and P2=diag(2,1,1).
    Submitted: P1 -> (5, 2499/100, 61967/500), P2 -> (10, 1241/25, 24511/100).
(c) n=2 aliasing witness: A=-I, J=[[0,-1],[1,0]], A'=A+(2*pi/T)J has exp(A'T)=exp(AT);
    for P=diag(1,4) report whether -(A'^T P + P A') is PD (c = 2*pi/T taken as the rational 6.28/T bound check).
Fractions only."""
from fractions import Fraction as F

A = [[F(-15, 10), F(5, 10), F(-3, 10)], [F(-4, 10), F(-15, 10), F(2, 10)], [F(1, 10), F(-6, 10), F(-15, 10)]]

def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))

tr = sum(A[i][i] for i in range(3))
m2 = sum(A[i][i] * A[j][j] - A[i][j] * A[j][i] for i in range(3) for j in range(i + 1, 3))
dt = det3(A)
p = lambda s: s**3 - tr * s**2 + m2 * s - dt  # char poly
lo, hi = F(-3), F(0)
for _ in range(80):
    mid = (lo + hi) / 2
    if p(lo) * p(mid) <= 0: hi = mid
    else: lo = mid
r = (lo + hi) / 2
re_pair = (tr - r) / 2
im2 = (dt / r) - re_pair**2  # |z|^2 = det / r
print("(a) real eigenvalue ~", float(r), " complex pair real part ~", float(re_pair), " imag ~", float(im2) ** 0.5)
print("    alpha(A) in (-1.417781,-1.417780):", F(-1417781, 10**6) < max(r, re_pair) < F(-1417780, 10**6))

def minors(P):
    Ad = [[A[i][j] - (1 if i == j else 0) for j in range(3)] for i in range(3)]
    M = [[-(sum(Ad[k][i] * P[k][j] for k in range(3)) + sum(P[i][k] * Ad[k][j] for k in range(3))) for j in range(3)] for i in range(3)]
    return M[0][0], M[0][0] * M[1][1] - M[0][1] * M[1][0], det3(M)

I3 = [[F(int(i == j)) for j in range(3)] for i in range(3)]
P2 = [[F(2), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]]
print("(b) P1 minors:", minors(I3), " match:", minors(I3) == (5, F(2499, 100), F(61967, 500)))
print("    P2 minors:", minors(P2), " match:", minors(P2) == (10, F(1241, 25), F(24511, 100)))

T = F(1); c = F(628, 100) / T
Ap = [[F(-1), -c], [c, F(-1)]]
P = [[F(1), F(0)], [F(0), F(4)]]
M = [[-(sum(Ap[k][i] * P[k][j] for k in range(2)) + sum(P[i][k] * Ap[k][j] for k in range(2))) for j in range(2)] for i in range(2)]
print("(c) -(A'^T P + P A') =", M, " det =", M[0][0] * M[1][1] - M[0][1] * M[1][0], "(PD needs det>0); for A=-I it is 2P (PD)")
