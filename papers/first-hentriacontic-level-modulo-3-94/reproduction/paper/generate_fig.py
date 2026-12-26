from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

N_SERIES = 120
MOD_Y = 3 ** 94
MOD_D = 3 ** 91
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

p31 = poly_pow_dict(Q_dict, 31, 3)
p30 = poly_pow_dict(Q_dict, 30, 81)
p30_prev = poly_pow_dict(Q_dict, 30, 27)
p29 = poly_pow_dict(Q_dict, 29, 2187)
p28 = poly_pow_dict(Q_dict, 28, 59049)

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
gray = "#cfd8dc"

# Panel A: Q_3^31 mod 3
ax = axes[0]
ks = np.arange(62, 120)
vals = [1 if k in p31 else 0 for k in ks]
colors = [teal if k in p31 else gray for k in ks]
ax.bar(ks, [v if v > 0 else 0.08 for v in vals], color=colors, width=0.78)
ax.set_yticks([0, 1])
ax.set_yticklabels(["0", "unit"])
ax.set_ylim(0, 1.48)
ax.set_xlim(61.2, 119.8)
ax.set_title(r"(A) $Q_3(\sigma)^{31} \,\mathrm{mod}\, 3$ — 22/58 on $[62,119]$, 3 clusters (period 27), split $(7,7,8)$", loc="left")
ax.legend(handles=[Patch(facecolor=teal, label=r"active $v_3=0$ (22)"), Patch(facecolor=gray, label="gap (36)")], frameon=False, ncol=2, loc="upper right", fontsize=7.5)

# Panel B: Q_81^30 mod 81
ax = axes[1]
ks = np.arange(60, 120)
heights = [(v3(p30[k]) + 1 if k in p30 else 0.12) for k in ks]
colors = [red if (k in p30 and k not in p30_prev) else (blue if k in p30 else gray) for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([1, 2, 3, 4])
ax.set_yticklabels([r"$v_3=0$", r"$v_3=1$", r"$v_3=2$", r"$v_3=3$"])
ax.set_ylim(0, 5.4)
ax.set_xlim(59.2, 119.8)
ax.set_title(r"(B) $Q_{81}(\sigma)^{30} \,\mathrm{mod}\, 81$ — 54/60 on $[60,119]$, 21 new at $v_3=3$ (split $(20,18,16)$)", loc="left")
ax.legend(handles=[Patch(facecolor=blue, label=r"prior $v_3 \leq 2$ (33)"), Patch(facecolor=red, label=r"new $v_3=3$ (21)"), Patch(facecolor=gray, label="gap (6)")], frameon=False, ncol=3, loc="upper right", fontsize=7.5)

# Panel C: Q_2187^29 mod 2187
ax = axes[2]
ks = np.arange(58, 120)
heights = [v3(p29[k]) + 0.5 for k in ks]
colors = ["#d95f02" if k == 119 else blue for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5])
ax.set_yticklabels(["0", "1", "2", "3", "4", "5", "6"])
ax.set_ylabel(r"$v_3$")
ax.set_ylim(0, 7.8)
ax.set_xlim(57.2, 119.8)
ax.set_title(r"(C) $Q_{2187}(\sigma)^{29} \,\mathrm{mod}\, 2187$ — frozen 62/62 on $[58,119]$, 0 new at $v_3=6$ (split $(20,21,21)$)", loc="left")
ax.legend(handles=[Patch(facecolor=blue, label=r"prior $v_3 \leq 3$ (61)"), Patch(facecolor="#d95f02", label=r"prior $k=119$, $v_3=5$ (1)")], frameon=False, ncol=2, loc="upper right", fontsize=7.5)

# Panel D: Q_59049^28 mod 59049
ax = axes[3]
ks = np.arange(56, 119)
heights = [v3(p28[k]) + 0.5 for k in ks]
colors = ["#7570b3" if v3(p28[k]) >= 6 else blue for k in ks]
ax.bar(ks, heights, color=colors, width=0.78)
ax.set_yticks([0.5, 2.5, 4.5, 6.5, 8.5])
ax.set_yticklabels(["0", "2", "4", "6", "8"])
ax.set_ylabel(r"$v_3$")
ax.set_xlabel(r"Series index $k$")
ax.set_ylim(0, 10.2)
ax.set_xlim(55.2, 119.8)
ax.set_title(r"(D) $Q_{59049}(\sigma)^{28} \,\mathrm{mod}\, 59049$ — frozen 63/63 on $[56,118]$, 0 new at $v_3=9$ (split $(21,21,21)$)", loc="left")
ax.legend(handles=[Patch(facecolor=blue, label=r"prior $v_3 \leq 4$ (61)"), Patch(facecolor="#7570b3", label=r"prior $k=117,118$ ($v_3=6,7$)")], frameon=False, ncol=2, loc="upper right", fontsize=7.5)

plt.tight_layout(h_pad=1.1)
out_path = Path(__file__).resolve().parent / "fig1_hentriacontic_3p94.pdf"
fig.savefig(out_path, bbox_inches="tight")
print("Saved", out_path)
