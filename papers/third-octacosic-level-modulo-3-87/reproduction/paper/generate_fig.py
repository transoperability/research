"""Generate Figure 1 for the third octacosic expansion modulo 3^87."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Panel (a): Q_27(sigma)^28 mod 27 on [56, 113] (52/58, 6 gaps)
q28_items = [
    (56, 10), (57, 20), (58, 20), (59, 15), (60, 9), (61, 9), (65, 15), (66, 3), (67, 3),
    (69, 9), (70, 9), (71, 18), (72, 9), (73, 9), (74, 18), (75, 9), (76, 9), (77, 9),
    (78, 18), (79, 18), (80, 18), (81, 9), (82, 9), (83, 5), (84, 10), (85, 10), (86, 21),
    (87, 18), (88, 18), (89, 9), (90, 18), (91, 18), (92, 9), (93, 18), (94, 18), (95, 18),
    (96, 9), (97, 9), (98, 9), (99, 18), (100, 18), (101, 15), (102, 3), (103, 3), (104, 9),
    (107, 18), (108, 9), (109, 9), (110, 17), (111, 7), (112, 7), (113, 3),
]
q28_map = dict(q28_items)

# Panel (b): Q_729(sigma)^27 mod 729 on [54, 111] (57/58, singleton gap {56})
# Recompute v_3 levels directly from the exact sets verified by Python
v3_0_27 = {54, 81, 108}
v3_1_27 = {63, 99}
v3_4_27 = {60, 64, 68, 76, 80, 86, 94, 98, 102, 109}
v3_5_27 = {82, 106, 110, 111}
gaps_27 = {56}

def v3(x):
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.3))

# Plot Panel (a)
xs1 = list(range(56, 114))
heights1 = []
colors1 = []
for k in xs1:
    if k not in q28_map:
        heights1.append(0.35)
        colors1.append("#c0392b")
    else:
        val = v3(q28_map[k])
        heights1.append(3.0 - val)
        colors1.append(["#1b4f72", "#d35400", "#1e8449"][val])

ax1.bar(xs1, heights1, width=0.82, color=colors1, edgecolor="none")
ax1.set_yticks([0.35, 1, 2, 3])
ax1.set_yticklabels(["gap", r"$v_3=2$", r"$v_3=1$", r"$v_3=0$"], fontsize=8)
ax1.set_xlim(54.8, 114.2)
ax1.set_ylim(0, 3.45)
ax1.set_xlabel(r"Series index $k$", fontsize=9)
ax1.set_title(r"(a) $Q_{27}(\sigma)^{28} \mathrm{mod}\  27$: 52/58 (34 new $v_3=2$, 6 gaps)", fontsize=9.5, fontweight="bold")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Annotate deserts
ax1.text(70.5, 3.16, "20/24", ha="center", fontsize=7.5, color="#1e8449", fontweight="bold")
ax1.text(97.5, 3.16, "22/24", ha="center", fontsize=7.5, color="#1e8449", fontweight="bold")

# Plot Panel (b)
# For exact bar heights in (b), import valuation counts via quick inline computation
from fractions import Fraction
import math

MOD_Y = 3 ** 87
MOD_D = 3 ** 84
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)
N_SERIES = 120

def hensel_S_mod(N, mod):
    c3 = [0] * (N + 1); c3[0] = (-20) % mod; c3[1] = 4 % mod
    c2 = [0] * (N + 1); c2[0] = 4 % mod; c2[1] = 16 % mod; c2[2] = 2 % mod
    c1 = [0] * (N + 1); c1[2] = (-4) % mod; c1[3] = (-4) % mod
    c0 = [0] * (N + 1); c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1); r0 = [0] * (N + 1); P = [0] * (N + 1); R = [0] * (N + 1)
    P[0] = 20 % mod; R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1); rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]

def poly_mul_dict(a, b, mod):
    out = {}
    for ia, va in a.items():
        if va == 0: continue
        for ib, vb in b.items():
            if vb == 0: continue
            idx = ia + ib
            if idx < N_SERIES:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}

def poly_pow_dict(a, e, mod):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod)
        base = poly_mul_dict(base, base, mod)
        e >>= 1
    return res

S = hensel_S_mod(N_SERIES, MOD_Y)
Q_dict = {}
for k in range(2, N_SERIES):
    tk = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
    qk = ((tk // 27) * INV2_D) % MOD_D
    if qk != 0:
        Q_dict[k] = qk
Q27_729 = poly_pow_dict(Q_dict, 27, 729)

xs2 = list(range(54, 112))
heights2 = []
colors2 = []
pal2 = ["#1b4f72", "#d35400", "#7d3c98", "#2471a3", "#1e8449", "#117864"]
for k in xs2:
    if k not in Q27_729:
        heights2.append(0.45)
        colors2.append("#c0392b")
    else:
        val = v3(Q27_729[k])
        heights2.append(6.0 - val)
        colors2.append(pal2[val])

ax2.bar(xs2, heights2, width=0.82, color=colors2, edgecolor="none")
ax2.text(56, 0.7, "56", ha="center", va="bottom", fontsize=7.5, color="#c0392b", fontweight="bold")
ax2.set_yticks([0.45, 1, 2, 3, 4, 5, 6])
ax2.set_yticklabels(["gap", r"$v_3=5$", r"$v_3=4$", r"$v_3=3$", r"$v_3=2$", r"$v_3=1$", r"$v_3=0$"], fontsize=8)
ax2.set_xlim(52.8, 112.2)
ax2.set_ylim(0, 6.6)
ax2.set_xlabel(r"Series index $k$", fontsize=9)
ax2.set_title(r"(b) $Q_{729}(\sigma)^{27} \mathrm{mod}\  729$: 57/58 (singleton gap $\{56\}$)", fontsize=9.5, fontweight="bold")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout(pad=1.2)
plt.savefig("paper/fig1_octacosic_3p87.pdf", bbox_inches="tight")
print("Saved paper/fig1_octacosic_3p87.pdf")
