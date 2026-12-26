from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def phi_res(t): return 1.0 / (1.0 - 0.5 * t)
def dphi_res(t): return 0.5 / (1.0 - 0.5 * t)**2
def ddphi_res(t): return 0.5 / (1.0 - 0.5 * t)**3

def dual_params(phi, dphi, S, w, T):
    a2 = (phi(T) - phi(w) - dphi(w) * (T - w)) / (T - w)**2
    bm = dphi(w) - 2.0 * a2 * w
    a0 = phi(w) - w * dphi(w) + a2 * w**2
    bp = (phi(S) - a0 - a2 * S**2) / S
    return a0, bp, bm, a2

S, w, T = 0.2, 0.4, 0.8

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)
plt.rcParams.update({"font.size": 7.5, "axes.linewidth": 0.7})

# Panel (a): Dual residuals for phi(t) = (1 - t/2)^{-1}
a0, bp, bm, a2 = dual_params(phi_res, dphi_res, S, w, T)
ts_s = np.linspace(0.0, S, 200)
ts_l = np.linspace(0.0, T, 400)
res_s = (a0 + bp * ts_s + a2 * ts_s**2) - phi_res(ts_s)
res_l = (a0 + bm * ts_l + a2 * ts_l**2) - phi_res(ts_l)

ax1.plot(ts_l, res_l, color="#1f4e79", lw=1.3, ls="--", label=r"$P_{w,T}(t)-\phi(t)$ on $[0,T]$")
ax1.plot(ts_s, res_s, color="#c0392b", lw=1.5, label=r"$Q(t)-\phi(t)$ on $[0,S]$")
ax1.axhline(0.0, color="#666666", lw=0.6, ls=":")
ax1.scatter([S, w, T], [0.0, 0.0, 0.0], color=["#c0392b", "#1f4e79", "#1f4e79"], s=20, zorder=5)
ax1.annotate(r"$S$", (S, 0.0), xytext=(S - 0.015, 0.012), fontsize=7)
ax1.annotate(r"$w$", (w, 0.0), xytext=(w - 0.012, 0.012), fontsize=7)
ax1.annotate(r"$T$", (T, 0.0), xytext=(T - 0.025, 0.012), fontsize=7)
ax1.set_title(r"(a) Dual residuals: $\phi(t)=(1-t/2)^{-1}$", fontsize=8, pad=4)
ax1.set_xlabel(r"$t$", fontsize=7.5)
ax1.set_ylabel("majorant gap", fontsize=7.5)
ax1.set_xlim(0.0, 0.82)
ax1.set_ylim(-0.008, 0.105)
ax1.legend(frameon=False, fontsize=6.5, loc="upper center")
ax1.grid(alpha=0.22, lw=0.4)

# Panel (b): Auxiliary monotonicity g(t) - g(w) <= 0 on [S, w]
tg = np.linspace(S, w, 200)
funcs = [
    (r"$t^3$", lambda t: t**3, lambda t: 3*t**2, "#1f4e79", "-"),
    (r"$t^4$", lambda t: t**4, lambda t: 4*t**3, "#2e7d32", "--"),
    (r"$(1-t/2)^{-1}$", phi_res, dphi_res, "#c0392b", "-."),
]
for lab, fn, dfn, col, ls in funcs:
    a0f, bpf, bmf, a2f = dual_params(fn, dfn, S, w, T)
    g = lambda t, fn=fn, dfn=dfn, a2f=a2f: fn(t) - t * dfn(t) + a2f * t**2
    ax2.plot(tg, g(tg) - g(w), color=col, lw=1.35, ls=ls, label=lab)

ax2.axhline(0.0, color="#666666", lw=0.6, ls=":")
ax2.scatter([w], [0.0], color="#333333", s=18, zorder=5)
ax2.set_title(r"(b) Auxiliary gap $g(t)-g(w) \leq 0$ on $[S,w]$", fontsize=8, pad=4)
ax2.set_xlabel(r"$t \in [S,w]$", fontsize=7.5)
ax2.set_ylabel(r"$g(t)-g(w)$", fontsize=7.5)
ax2.set_xlim(0.195, 0.405)
ax2.legend(frameon=False, fontsize=6.5, loc="lower right")
ax2.grid(alpha=0.22, lw=0.4)

fig.tight_layout(pad=0.8)
out = Path(__file__).resolve().parent.parent / "fig1_wall_general_c3.pdf"
fig.savefig(out, format="pdf")
print("WROTE:", out, out.stat().st_size)
