import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

MOD_Y = 3 ** 93
MOD_D = 3 ** 90
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

def v3(x):
    if x == 0:
        return -1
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
q = {}
for k in range(2, N_SERIES):
    Tk = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
    qk = ((Tk // 27) * INV2_D) % MOD_D
    if qk != 0:
        q[k] = qk

p30 = poly_pow_dict(q, 30, 27)
p29 = poly_pow_dict(q, 29, 729)
p28 = poly_pow_dict(q, 28, 19683)

fig, axes = plt.subplots(3, 1, figsize=(8.2, 5.4), sharex=False)
plt.subplots_adjust(hspace=0.56, left=0.09, right=0.98, top=0.93, bottom=0.09)

# Panel A: Q_27^30 mod 27
ax = axes[0]
xs = list(range(60, 120))
ys = [v3(p30[k]) + 1 if k in p30 else 0 for k in xs]
cols = [
    "#C0392B" if (k in p30 and v3(p30[k]) == 2) else ("#2E6DA4" if k in p30 else "#EAECEE")
    for k in xs
]
ax.bar(xs, [y if y > 0 else 0.15 for y in ys], color=cols, width=0.82, edgecolor="none")
ax.set_yticks([0, 1, 2, 3])
ax.set_yticklabels(["0", "$v_3=0$", "$v_3=1$", "$v_3=2$"], fontsize=8)
ax.set_ylim(0, 3.85)
ax.set_xlim(59.2, 119.8)
ax.set_title(r"(A) $Q_{27}(\sigma)^{30} \,\mathrm{mod}\, 27$ — $33/60$ on $[60,119]$, 13 new at $v_3=2$ (split $(18,7,8)$)", fontsize=9.5, fontweight="bold", loc="left")
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.tick_params(axis="x", labelsize=8)
ax.legend(handles=[
    mpatches.Patch(color="#2E6DA4", label="prior $v_3\\leq 1$ (20)"),
    mpatches.Patch(color="#C0392B", label="new $v_3=2$ (13)"),
    mpatches.Patch(color="#EAECEE", label="gap (27)"),
], loc="upper right", fontsize=7, ncol=3, frameon=False)

# Panel B: Q_729^29 mod 729
ax = axes[1]
xs = list(range(58, 120))
ys = [v3(p29[k]) + 1 for k in xs]
cols = ["#D35400" if v3(p29[k]) == 5 else "#2E6DA4" for k in xs]
ax.bar(xs, ys, color=cols, width=0.82, edgecolor="none")
ax.set_yticks([1, 2, 3, 4, 5, 6])
ax.set_yticklabels(["0", "1", "2", "3", "4", "5"], fontsize=8)
ax.set_ylim(0, 7.2)
ax.set_xlim(57.2, 119.8)
ax.set_title(r"(B) $Q_{729}(\sigma)^{29} \,\mathrm{mod}\, 729$ — $62/62$ on $[58,119]$, new $k=119$ at $v_3=5$ (split $(20,21,21)$)", fontsize=9.5, fontweight="bold", loc="left")
ax.set_ylabel("$v_3$", fontsize=8.5)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.tick_params(axis="x", labelsize=8)
ax.legend(handles=[
    mpatches.Patch(color="#2E6DA4", label="prior $v_3\\leq 3$ (61)"),
    mpatches.Patch(color="#D35400", label="new $k=119$, $v_3=5$ (1)"),
], loc="upper left", fontsize=7, ncol=2, frameon=False)

# Panel C: Q_19683^28 mod 19683
ax = axes[2]
xs = list(range(56, 119))
ys = [v3(p28[k]) + 1 for k in xs]
cols = ["#7F8C8D" if v3(p28[k]) >= 6 else "#2E6DA4" for k in xs]
ax.bar(xs, ys, color=cols, width=0.82, edgecolor="none")
ax.set_yticks([1, 2, 3, 4, 5, 6, 7, 8, 9])
ax.set_yticklabels(["0", "1", "2", "3", "4", "5", "6", "7", "8"], fontsize=7.5)
ax.set_ylim(0, 9.6)
ax.set_xlim(55.2, 118.8)
ax.set_title(r"(C) $Q_{19683}(\sigma)^{28} \,\mathrm{mod}\, 19683$ — frozen $63/63$ on $[56,118]$, 0 new at $v_3=8$ (split $(21,21,21)$)", fontsize=9.5, fontweight="bold", loc="left")
ax.set_xlabel(r"Series index $k$", fontsize=9)
ax.set_ylabel("$v_3$", fontsize=8.5)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.tick_params(axis="x", labelsize=8)
ax.legend(handles=[
    mpatches.Patch(color="#2E6DA4", label="prior $v_3\\leq 4$ (61)"),
    mpatches.Patch(color="#7F8C8D", label="prior $k=117,118$ ($v_3=6,7$)"),
], loc="upper left", fontsize=7, ncol=2, frameon=False)

fig.savefig("fig1_triacosic_3p93.pdf")
print("Saved fig1_triacosic_3p93.pdf")
