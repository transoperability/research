"""Generate 2-panel vector PDF figure for 3^88 first enneacosic level."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import math

MOD_Y = 3 ** 88
MOD_D = 3 ** 85
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

def v3(x):
    if x == 0:
        return 999
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c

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
q = [0] * (N_SERIES + 1)
for k in range(2, N_SERIES + 1):
    Tk = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
    q[k] = ((Tk // 27) * INV2_D) % MOD_D

Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}
Q28 = poly_pow_dict(Q_dict, 28, 81)
Q27 = poly_pow_dict(Q_dict, 27, 2187)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.35), dpi=150)

# Panel (a): Q_81(sigma)^28 mod 81 on [56, 114]
ks1 = list(range(56, 115))
palette1 = {0: "#1f5a8a", 1: "#d95f02", 2: "#1b7837", 3: "#762a83"}
for k in ks1:
    if k in Q28:
        v = v3(Q28[k])
        ax1.bar(k, 4.0 - v, width=0.78, color=palette1[v], edgecolor="none")
    else:
        ax1.bar(k, 0.25, width=0.78, color="#d62728", edgecolor="none")
ax1.set_yticks([0.25, 1.0, 2.0, 3.0, 4.0])
ax1.set_yticklabels(["gap", r"$v_3=3$", r"$v_3=2$", r"$v_3=1$", r"$v_3=0$"], fontsize=8)
ax1.set_ylim(0, 4.45)
ax1.set_xlim(54.8, 115.2)
ax1.set_xlabel(r"Series index $k$", fontsize=8.5)
ax1.set_title(r"(a) $Q_{81}(\sigma)^{28}\ \mathrm{mod}\ 81$: 57/59 (gaps $\{62,68\}$)", fontsize=9, fontweight="bold")
ax1.tick_params(axis="x", labelsize=8)
ax1.text(62, 0.42, "62", fontsize=6.5, color="#d62728", ha="center", fontweight="bold")
ax1.text(68, 0.42, "68", fontsize=6.5, color="#d62728", ha="center", fontweight="bold")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Panel (b): Q_2187(sigma)^27 mod 2187 on [54, 111]
ks2 = list(range(54, 112))
palette2 = {0: "#1f5a8a", 1: "#d95f02", 2: "#762a83", 3: "#1b4f72", 4: "#1b7837", 5: "#008080", 6: "#e6ab02"}
for k in ks2:
    v = v3(Q27[k])
    ax2.bar(k, 7.0 - v, width=0.78, color=palette2[v], edgecolor="none")
ax2.set_yticks([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
ax2.set_yticklabels([r"$v_3=6$", r"$v_3=5$", r"$v_3=4$", r"$v_3=3$", r"$v_3=2$", r"$v_3=1$", r"$v_3=0$"], fontsize=8)
ax2.set_ylim(0, 7.55)
ax2.set_xlim(52.8, 112.2)
ax2.set_xlabel(r"Series index $k$", fontsize=8.5)
ax2.set_title(r"(b) $Q_{2187}(\sigma)^{27}\ \mathrm{mod}\ 2187$: 58/58 full closure", fontsize=9, fontweight="bold")
ax2.tick_params(axis="x", labelsize=8)
ax2.annotate("k=56\n(729)", xy=(56, 1.0), xytext=(59.5, 6.35),
             fontsize=6.8, color="#8a6500", fontweight="bold", ha="center",
             arrowprops=dict(arrowstyle="->", color="#b38600", lw=0.9))
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout(w_pad=1.6)
plt.savefig("fig1_enneacosic_3p88.pdf", bbox_inches="tight")
print("FIG_SAVED=fig1_enneacosic_3p88.pdf")
