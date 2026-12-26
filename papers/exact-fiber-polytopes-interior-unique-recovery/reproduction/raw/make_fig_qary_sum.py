"""Generate the two-panel vector figure fig_qary_sum.pdf."""
from math import comb
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.5,
    "legend.fontsize": 7.2,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
})


def central_qnomial(d, q):
    t_mid = (d * (q - 1)) // 2
    val = 0
    for j in range(t_mid // q + 1):
        term = comb(d, j) * comb(t_mid - q * j + d - 1, d - 1)
        val += -term if (j % 2 == 1) else term
    return val


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.85), dpi=300)

# Panel (a): Exact d=2 global Bayes error E_global,q(N, 2) = (1 - 1/q)^N across q in {2,3,4,5}
N_even = np.arange(4, 22, 2)
styles = [
    (2, "#1b7837", "o", "-",  r"$q=2$: $(1/2)^N$, $e_{\max}=1/2$"),
    (3, "#2166ac", "s", "--", r"$q=3$: $(2/3)^N$, $e_{\max}=2/3$"),
    (4, "#d95f02", "^", "-.", r"$q=4$: $(3/4)^N$, $e_{\max}=3/4$"),
    (5, "#b2182b", "D", ":",  r"$q=5$: $(4/5)^N$, $e_{\max}=4/5$"),
]
for q, col, mk, ls, lbl in styles:
    eg = [((q - 1) / q) ** int(n) for n in N_even]
    ax1.semilogy(N_even, eg, color=col, marker=mk, markersize=4.3, linewidth=1.8, linestyle=ls, label=lbl)

ax1.set_xlim(3.5, 20.5)
ax1.set_ylim(5e-7, 1.2)
ax1.set_xticks(N_even)
ax1.set_xlabel(r"Signal length $N$ (even, $d = \gcd(N, 2) = 2$)")
ax1.set_ylabel(r"Global Bayes error $E_{\mathrm{global},q}(N,2)$ (log scale)")
ax1.set_title(r"(a) Exact $d=2$ Decay Law $E_{\mathrm{global},q} = (1 - 1/q)^N$", fontweight="bold")
ax1.grid(True, which="both", linestyle=":", alpha=0.40)
ax1.legend(loc="lower left", frameon=True, framealpha=0.93, fontsize=6.9)

# Panel (b): Growth of worst collision class M_q(N, W) = central q-nomial across d = 1..6
d_vals = np.arange(1, 7)
for q, col, mk, ls, lbl in [
    (2, "#1b7837", "o", "-",  r"$q=2$ (central binomial $\binom{d}{\lfloor d/2\rfloor}$)"),
    (3, "#2166ac", "s", "--", r"$q=3$ (central trinomial $T_d$)"),
    (4, "#d95f02", "^", "-.", r"$q=4$ (central quadrinomial)"),
    (5, "#b2182b", "D", ":",  r"$q=5$ (central pentanomial)"),
]:
    mq = [central_qnomial(int(d), q) for d in d_vals]
    ax2.semilogy(d_vals, mq, color=col, marker=mk, markersize=4.5, linewidth=1.8, linestyle=ls, label=lbl)

ax2.annotate(r"$7$", (3, 7), xytext=(5, -2), textcoords="offset points", fontsize=7.0, color="#2166ac")
ax2.annotate(r"$19$", (3, 19), xytext=(-14, 4), textcoords="offset points", fontsize=7.0, color="#b2182b")
ax2.annotate(r"$20$", (6, 20), xytext=(-18, -11), textcoords="offset points", fontsize=7.0, color="#1b7837")
ax2.annotate(r"$141$", (6, 141), xytext=(-22, 4), textcoords="offset points", fontsize=7.0, color="#2166ac")
ax2.annotate(r"$1451$", (6, 1451), xytext=(-26, 4), textcoords="offset points", fontsize=7.0, color="#b2182b")

ax2.set_xlim(0.7, 6.45)
ax2.set_ylim(0.7, 4500)
ax2.set_xticks(d_vals)
ax2.set_xlabel(r"Common divisor $d = \gcd(N, W)$")
ax2.set_ylabel(r"Maximum collision class size $M_q(N, W)$ (log scale)")
ax2.set_title(r"(b) Central $q$-Nomial Worst-Case Collision Growth", fontweight="bold")
ax2.grid(True, which="both", linestyle=":", alpha=0.40)
ax2.legend(loc="upper left", frameon=True, framealpha=0.93, fontsize=6.7)

plt.tight_layout(w_pad=2.2)
plt.savefig("../fig_qary_sum.pdf", format="pdf", bbox_inches="tight")
print("Saved fig_qary_sum.pdf successfully.")
