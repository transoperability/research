"""Independent exact check of Witness B (a scalar point at V_a = 11/100; not a profile)."""
from fractions import Fraction as F
V = F(11, 100); ua = F(39, 50); us = F(61, 100); q = F(153, 100)
A = (3 + ua * ua) / 4; d = 1 - A; D = 3 * d; B = 4 * A - 3; lam = V + d
gs = (3 + us * us) / 4; dl = A - gs
theta = 2 * A - 3 * B / q
w = (q * dl + lam + D) / (3 - q)
b = (3 - q) * w - q * dl - D
v = b + w
print("d", d, "strong credit d<=V(1-V):", d <= V * (1 - V), "eq:", d == V * (1 - V))
print("delta", dl, "w", w, "b-lam", b - lam, "v", v, "theta", theta, "v<theta", v < theta)
print("r_a(s)=A-dl-w", A - dl - w, ">=0", A - dl - w >= 0)
print("q>=4/3", q >= F(4, 3), "A>=33/40", A >= F(33, 40), "lam>=D", lam >= D)
print("active s: lam_s<3g_s", v + dl < 3 * gs)
RHS = (5 - ua * ua - 2 * ua - 2 * us) / 4
print("RHS", RHS, "w-RHS", w - RHS)
# strict safety of [e_a,e_s] (J_as>0): J(z)=B/4-(dl+r)z+r z^2, r=r_a(s)
r = A - dl - w; M = (A - w) * (w - D) - B * dl
print("M>0 (no real root => strictly safe)", M > 0, M)
# Is the w_s < RHS really producing two unsafe shortcuts? Only if overlaps are extremal; RHS is a sufficient condition only.
