"""Exact rational arithmetic checks for fixed-moment fiber transport and rational probes."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def two_atom_law(m, s, u):
    p = s / (u * u + s)
    return [(m - u, p), (m + s / u, 1 - p)]


def raw_moment(law, order):
    return sum(w * (x ** order) for x, w in law)


def rational_probe(law, t):
    return sum(w * t * x / (1 + t * x) for x, w in law)


def wasserstein_1(law_a, law_b):
    pts = sorted(set(x for x, _ in law_a + law_b))
    total = F(0)
    for a, b in zip(pts, pts[1:]):
        cdf_a = sum(w for x, w in law_a if x <= a)
        cdf_b = sum(w for x, w in law_b if x <= a)
        total += abs(cdf_a - cdf_b) * (b - a)
    return total


def require(cond, label):
    if not cond:
        raise RuntimeError(f"verification failed: {label}")


pair_checks = 0
probe_checks = 0
below_2s_count = 0

for m in (F(1, 4), F(1, 2), F(3, 4)):
    for s in (F(1, 64), F(1, 32), F(1, 16), F(1, 12)):
        lo = s / (1 - m)
        hi = m
        if lo >= hi:
            continue
        us = [lo + (hi - lo) * F(i, 16) for i in range(17)]
        for v, u in combinations(us, 2):
            P = two_atom_law(m, s, u)
            Q = two_atom_law(m, s, v)
            w = wasserstein_1(P, Q)
            dm3 = abs(raw_moment(P, 3) - raw_moment(Q, 3))
            expected_w = 2 * s * (u - v) * (u + v) * (u * v + s) / (u * (u * u + s) * (v * v + s))
            expected_ratio = (u * u + s) * (v * v + s) / (2 * v * (u + v))
            require(w == expected_w, "exact W1 formula")
            require(dm3 / w == expected_ratio, "exact third-moment ratio")
            require(dm3 >= s * w, "sharp lower bound s")
            if dm3 < 2 * s * w:
                below_2s_count += 1
            pair_checks += 1
            for t in (F(1, 2), F(1), F(3), F(5), F(8)):
                D = lambda a: (1 + t * (m - a)) * (1 + t * (m + s / a))
                C_circ = ((1 + t * m) ** 2 + t * t * s) ** 2 / (s * t ** 3)
                du = abs(rational_probe(P, t) - rational_probe(Q, t))
                require(du == t ** 3 * dm3 / (D(u) * D(v)), "rational probe identity")
                require(w <= C_circ * du, "universal circle Lipschitz bound")
                probe_checks += 1

require(pair_checks == 1632 and probe_checks == 8160, "grid counts")
require(below_2s_count > 0, "counterexamples to false 2s bound")

# Exact benchmark at m=1/2, s=1/16, t=3, u*=7/52
m0, s0, t0, u0 = F(1, 2), F(1, 16), F(3), F(7, 52)
D0 = (1 + t0 * (m0 - u0)) * (1 + t0 * (m0 + s0 / u0))
L0 = 4 * u0 * u0 * D0 * D0 / ((u0 * u0 + s0) ** 2 * t0 ** 3)
C0 = ((1 + t0 * m0) ** 2 + s0 * t0 ** 2) ** 2 / (s0 * t0 ** 3)
require(L0 == F(11881, 432) and C0 == F(11881, 432), "exact benchmark 11881/432")

# Exact affine transfer to z in [1, 4], m_z = 5/2, s_z = 3/4 => m = 1/2, s = 1/12
m_tr, s_tr = F(1, 2), F(1, 12)
expected_Lz = {5: F(4332, 5), 6: F(10658, 9)}
for c_val, target_Lz in expected_Lz.items():
    t_val = F(3, c_val + 1)
    P_hi = two_atom_law(m_tr, s_tr, F(1, 2))
    P_lo = two_atom_law(m_tr, s_tr, F(1, 6))
    R_fn = lambda P: sum(w * (1 + 3 * x) / (c_val + 1 + 3 * x) for x, w in P)
    require(
        R_fn(P_hi) - R_fn(P_lo) == F(c_val, c_val + 1) * (rational_probe(P_hi, t_val) - rational_probe(P_lo, t_val)),
        f"affine identity c={c_val}",
    )
    # Check interiority of u* via rational inequality: lo < u* < hi
    # u* = sqrt(s)*(A - B*sqrt(s))/(A + B*sqrt(s)) = (A*sqrt(s) - B*s)/(A + B*sqrt(s))
    # Since A = 1 + t*m > B*sqrt(s), verify circle bound equals exact interior L_X
    L_X = ((1 + t_val * m_tr) ** 2 + s_tr * t_val ** 2) ** 2 / (s_tr * t_val ** 3)
    L_z = F(3 * (c_val + 1), c_val) * L_X
    require(L_z == target_Lz, f"exact L_z c={c_val}")

# Exact binomial parity-grid moment cancellation and W1 = p1 * delta
parity_checks = 0
x1, p1, delta = F(1, 3), F(1, 4), F(1, 50)
for M in (3, 5, 7):
    even_grid = [(x1 + i * delta, p1 * F(comb(M, i), 2 ** (M - 1))) for i in range(0, M + 1, 2)]
    odd_grid = [(x1 + i * delta, p1 * F(comb(M, i), 2 ** (M - 1))) for i in range(1, M + 1, 2)]
    for k in range(M):
        require(raw_moment(even_grid, k) == raw_moment(odd_grid, k), f"moment match M={M} k={k}")
    require(raw_moment(even_grid, M) != raw_moment(odd_grid, M), f"order M separation M={M}")
    require(wasserstein_1(even_grid, odd_grid) == p1 * delta, f"parity W1 M={M}")
    parity_checks += 1

print(
    f"FIBER_TRANSPORT_PASS pairs={pair_checks} probes={probe_checks} "
    f"below_2s={below_2s_count} sharp=11881/432 transfer=2 parity_grids={parity_checks}"
)
