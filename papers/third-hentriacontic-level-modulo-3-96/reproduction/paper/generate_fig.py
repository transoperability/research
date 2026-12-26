from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np

N_SERIES = 120
MOD_Y = 3 ** 96
MOD_D = 3 ** 93
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

def v3(x):
    if x == 0:
        return None
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c

def hensel_S_mod(N, mod):
    c3 = [0]*(N+1); c3[0]=(-20)%mod; c3[1]=4%mod
    c2 = [0]*(N+1); c2[0]=4%mod; c2[1]=16%mod; c2[2]=2%mod
    c1 = [0]*(N+1); c1[2]=(-4)%mod; c1[3]=(-4)%mod
    c0 = [0]*(N+1); c0[4]=1%mod
    inv4 = pow(4, -1, mod)
    p0=[0]*(N+1); r0=[0]*(N+1); P=[0]*(N+1); R=[0]*(N+1)
    P[0]=20%mod; R[0]=4%mod
    for k in range(1, N+1):
        s0 = sum(r0[i]*R[k-i] for i in range(k)) % mod
        r0[k] = ((c0[k]-s0)*inv4) % mod
        s1 = (sum(p0[i]*R[k-i] for i in range(k)) - sum(r0[i]*P[k-i] for i in range(k+1))) % mod
        p0[k] = ((c1[k]-s1)*inv4) % mod
        P[k] = (p0[k]-c3[k]) % mod
        s2 = sum(p0[i]*P[k-i] for i in range(k+1)) % mod
        R[k] = (c2[k]-r0[k]+s2) % mod
    rho=[0]*(N+1); rho[0]=2
    for k in range(1, N+1):
        conv = sum(rho[i]*rho[k-i] for i in range(1, k)) % mod
        rho[k] = ((R[k]-conv)*inv4) % mod
    return [((P[k]+2*rho[k])*inv4)%mod for k in range(N+1)]

def poly_mul_dict(a, b, mod):
    out={}
    for ia, va in a.items():
        if va==0: continue
        for ib, vb in b.items():
            if vb==0: continue
            idx = ia+ib
            if idx < N_SERIES:
                out[idx] = (out.get(idx,0)+va*vb)%mod
    return {k:v for k,v in out.items() if v!=0}

def poly_pow_dict(a, e, mod):
    res={0:1}; base={k:v%mod for k,v in a.items() if v%mod!=0}
    while e>0:
        if e&1: res=poly_mul_dict(res,base,mod)
        base=poly_mul_dict(base,base,mod); e>>=1
    return res

S = hensel_S_mod(N_SERIES, MOD_Y)
q = [0]*(N_SERIES+1)
for k in range(2, N_SERIES+1):
    Tk = (pow(3, k-1, MOD_Y)*S[k]*INV2)%MOD_Y
    q[k] = ((Tk//27)*INV2_D)%MOD_D
Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

p31 = poly_pow_dict(Q_dict, 31, 27)
p31_prev = poly_pow_dict(Q_dict, 31, 9)
p30 = poly_pow_dict(Q_dict, 30, 729)
p29 = poly_pow_dict(Q_dict, 29, 19683)
p28 = poly_pow_dict(Q_dict, 28, 531441)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, axes = plt.subplots(4, 1, figsize=(7.0, 6.2), sharex=False)
blue = "#1f5a8a"
red = "#b83227"
teal = "#1b7f6e"
orange = "#d95f02"
purple = "#7570b3"
gray = "#cfd8dc"

# Panel A: Q_27^31 mod 27
ax = axes[0]
ks = np.arange(62, 120)
heights = [(v3(p31[k]) + 1 if k in p31 else 0.14) for k in ks]
colors = [red if (k in p31 and k not in p31_prev) else (teal if k in p31 else gray) for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([1, 2, 3])
ax.set_yticklabels([r"$v_3=0$", r"$v_3=1$", r"$v_3=2$"])
ax.set_ylim(0, 4.1)
ax.set_xlim(61.2, 119.8)
ax.set_title(r"(A) $Q_{27}(\sigma)^{31} \,\mathrm{mod}\, 27$ — 51/58 on $[62,119]$, 11 new at $v_3=2$ (split $(17,17,17)$)", loc="left")
ax.legend(handles=[
    Patch(facecolor=teal, label=r"prior $v_3 \leq 1$ (40)"),
    Patch(facecolor=red, label=r"new $v_3=2$ (11)"),
    Patch(facecolor=gray, label="gap (7)")
], frameon=False, ncol=3, loc="upper right", fontsize=7.5)

# Panel B: Q_729^30 mod 729 — FULL 60/60 CLOSURE
ax = axes[1]
ks = np.arange(60, 120)
heights = [v3(p30[k]) + 0.5 for k in ks]
colors = [red if k == 118 else (orange if v3(p30[k]) == 4 else blue) for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5, 5.5])
ax.set_yticklabels(["0", "1", "2", "3", "4", "5"])
ax.set_ylabel(r"$v_3$")
ax.set_ylim(0, 7.2)
ax.set_xlim(59.2, 119.8)
ax.set_title(r"(B) $Q_{729}(\sigma)^{30} \,\mathrm{mod}\, 729$ — 60/60 closure on $[60,119]$, new $k=118$ ($v_3=5$, split $(20,20,20)$)", loc="left")
ax.legend(handles=[
    Patch(facecolor=blue, label=r"prior $v_3 \leq 3$ (54)"),
    Patch(facecolor=orange, label=r"prior $v_3=4$ (5)"),
    Patch(facecolor=red, label=r"new $k=118$ ($v_3=5$)")
], frameon=False, ncol=3, loc="upper left", fontsize=7.2)

# Panel C: Q_19683^29 mod 19683
ax = axes[2]
ks = np.arange(58, 120)
heights = [v3(p29[k]) + 0.5 for k in ks]
colors = [orange if k == 119 else blue for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([0.5, 2.5, 4.5, 6.5, 8.5])
ax.set_yticklabels(["0", "2", "4", "6", "8"])
ax.set_ylabel(r"$v_3$")
ax.set_ylim(0, 10.2)
ax.set_xlim(57.2, 119.8)
ax.set_title(r"(C) $Q_{19683}(\sigma)^{29} \,\mathrm{mod}\, 19683$ — frozen 62/62 closure on $[58,119]$, 0 new at $v_3=8$", loc="left")
ax.legend(handles=[
    Patch(facecolor=blue, label=r"prior $v_3 \leq 3$ (61)"),
    Patch(facecolor=orange, label=r"prior $k=119$, $v_3=5$ (1)")
], frameon=False, ncol=2, loc="upper left", fontsize=7.3)

# Panel D: Q_531441^28 mod 531441
ax = axes[3]
ks = np.arange(56, 120)
heights = [v3(p28[k]) + 0.5 for k in ks]
colors = [purple if v3(p28[k]) >= 6 else blue for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([0.5, 2.5, 4.5, 6.5, 8.5, 10.5])
ax.set_yticklabels(["0", "2", "4", "6", "8", "10"])
ax.set_ylabel(r"$v_3$")
ax.set_xlabel(r"Series index $k$")
ax.set_ylim(0, 12.6)
ax.set_xlim(55.2, 119.8)
ax.set_title(r"(D) $Q_{531441}(\sigma)^{28} \,\mathrm{mod}\, 531441$ — frozen 64/64 closure on $[56,119]$, 0 new at $v_3=11$", loc="left")
ax.legend(handles=[
    Patch(facecolor=blue, label=r"prior $v_3 \leq 4$ (61)"),
    Patch(facecolor=purple, label=r"prior $k=117,118,119$ ($v_3=6,7,10$)")
], frameon=False, ncol=2, loc="upper left", fontsize=7.3)

plt.tight_layout(h_pad=1.1)
out_path = Path(__file__).resolve().parent / "fig1_hentriacontic_3p96.pdf"
fig.savefig(out_path, bbox_inches="tight")
print("Saved", out_path)
