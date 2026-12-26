from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_path = Path(__file__).resolve().parent / "fig1.png"

def g_curve(rho, thetas, k):
    n = 2 * k
    t1 = 1.0 - rho
    t2 = 1.0 - rho**2
    out = np.zeros_like(thetas)
    g1 = rho * ((n - 1) - sum(rho**j for j in range(n - 1)))
    g2 = (rho**2) * (n - 1) * (1.0 - rho**(n - 2))
    for idx, th in enumerate(thetas):
        if th <= t1:
            u = 1.0 - th
            out[idx] = u * ((n - 1) - sum(u**j for j in range(n - 1)))
        elif th <= t2:
            s = (th - t1) / (t2 - t1)
            out[idx] = (1.0 - s) * g1 + s * g2
        else:
            u = (1.0 - th) / (rho**2)
            out[idx] = (1.0 - th) * ((n - 1) - (rho**(n - 2)) * sum(u**j for j in range(n - 1)))
    return out

thetas = np.linspace(0.0, 1.0, 400)
rho = 0.4  # L=2, M=5

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.45), dpi=300)

# Panel (a): Universal gap shape G_{2k}(theta; rho=2/5) for k=2,3,4
ax1.plot(thetas, g_curve(rho, thetas, 2), color="#1f4e79", lw=1.7, label=r"$G_4(\theta; 2/5)$")
ax1.plot(thetas, g_curve(rho, thetas, 3), color="#2e7d5b", lw=1.7, label=r"$G_6(\theta; 2/5)$")
ax1.plot(thetas, g_curve(rho, thetas, 4), color="#b83a2d", lw=1.7, label=r"$G_8(\theta; 2/5)$")
ax1.axvline(1.0 - rho, color="#555555", lw=0.85, ls=":")
ax1.axvline(1.0 - rho**2, color="#555555", lw=0.85, ls=":")
ax1.text(0.585, 0.25, r"$1-\rho=0.60$", fontsize=5.5, rotation=90, ha="right", color="#333333")
ax1.text(0.825, 0.25, r"$1-\rho^2=0.84$", fontsize=5.5, rotation=90, ha="right", color="#333333")
ax1.set_title(r"(a) Universal gap shapes $G_{2k}(\theta; \rho=2/5)$", fontsize=7.3)
ax1.set_xlabel(r"Rescaled variance $\theta = (v - v_{\mathrm{sat}}) / (v_{\mathrm{hi}} - v_{\mathrm{sat}})$", fontsize=6.8)
ax1.set_ylabel(r"$G_{2k}(\theta; \rho)$", fontsize=7)
ax1.set_xlim(0.0, 1.0)
ax1.set_ylim(-0.05, 3.05)
ax1.tick_params(labelsize=6.5)
ax1.legend(fontsize=5.8, loc="upper left", frameon=True, framealpha=0.9)
ax1.grid(alpha=0.22, lw=0.5)

# Panel (b): Phase-I universality across different asymmetry ratios rho = 0.2, 0.4, 0.6 for k=3
for rr, col, ls in [(0.2, "#1f4e79", "-"), (0.4, "#2e7d5b", "--"), (0.6, "#b83a2d", "-.")]:
    ax2.plot(thetas, g_curve(rr, thetas, 3), color=col, lw=1.6, ls=ls, label=rf"$\rho = L/M = {rr:.1f}$")
ax2.set_title(r"(b) Phase I universality of $G_6(\theta; \rho)$ across $\rho$", fontsize=7.3)
ax2.set_xlabel(r"Rescaled variance $\theta$", fontsize=7)
ax2.set_ylabel(r"$G_6(\theta; \rho)$", fontsize=7)
ax2.set_xlim(0.0, 1.0)
ax2.set_ylim(-0.05, 1.75)
ax2.tick_params(labelsize=6.5)
ax2.legend(fontsize=5.8, loc="upper right", frameon=True, framealpha=0.9)
ax2.grid(alpha=0.22, lw=0.5)

plt.tight_layout(pad=0.9, w_pad=1.6)
fig.savefig(out_path, dpi=300)
print(f"Saved {out_path} ({out_path.stat().st_size} bytes)")
