"""Generate fig_bamboo_backlog.pdf and fig_inst23_window.pdf for Greedy Bamboo Garden Trimming v1.1.1."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def sim_k6_window():
    fast = [112395, 31221, 29487, 28339, 25073, 23825]
    m, rs = 5897, 10
    mf = len(fast)
    S = sum(fast) + m * rs
    hf = [0] * mf
    fifo = [-1] * m
    head = 0
    ts, max_norm, f0_norm = [], [], []
    for t in range(40587):
        for i in range(mf):
            hf[i] += fast[i]
        hs = (t - fifo[head]) * rs
        mx = max(max(hf), hs)
        w = -1
        best_r = -1
        for i in range(mf):
            if hf[i] == mx and fast[i] > best_r:
                best_r = fast[i]
                w = i
        if hs == mx and rs > best_r:
            w = mf
        if 40574 <= t <= 40586:
            ts.append(t - 40577)
            max_norm.append(mx / S)
            f0_norm.append(hf[0] / S)
        if w < mf:
            hf[w] = 0
        else:
            fifo[head] = t
            head = (head + 1) % m
    return S, ts, max_norm, f0_norm


def sim_inst23_window():
    rates = [2955, 806, 672, 619] + [33] * 19
    S = sum(rates)
    h = [0] * len(rates)
    ts, max_norm, f0_norm, cuts = [], [], [], []
    for t in range(200):
        for i in range(len(rates)):
            h[i] += rates[i]
        w = max(range(len(rates)), key=lambda i: (h[i], rates[i]))
        if 189 <= t <= 199:
            ts.append(t)
            max_norm.append(h[w] / S)
            f0_norm.append(h[0] / S)
            cuts.append(f"$F_{w}$" if w < 4 else "slow")
        h[w] = 0
    return S, ts, max_norm, f0_norm, cuts


def main():
    S, ts, max_norm, f0_norm = sim_k6_window()

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.labelsize": 8.5,
        "axes.titlesize": 9.0,
        "xtick.labelsize": 7.8,
        "ytick.labelsize": 7.8,
    })

    # Figure 1: 2-panel overview + k6 staircase
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(7.0, 3.0), gridspec_kw={"width_ratios": [1.22, 1.0]}
    )

    jk = [
        (2000, 20004 / 10000, "JK warm-up (2.0004)", (8, 2), "left"),
        (2702, 519 / 250, "JK Thm 1 (2.0760)", (7, -3), "left"),
    ]
    v10 = [
        (10, 12800 / 6331, r"$n=10$ (2.0218)", (6, 2), "left"),
        (12, 6052 / 3018, r"$n=12$", (6, -6), "left"),
        (1128, 1617903 / 781200, r"$n=1128$ ($L=3$)", (-7, -4), "right"),
        (1538, 1656980 / 769601, r"$n=1538$ (2.1530)", (-8, -10), "right"),
        (7454, 8284995 / 3818921, r"$n=7454$ (2.1695)", (7, -8), "left"),
    ]
    v11 = [
        (18, 5420 / 2655, r"inst18 (2.0414)", (7, 0), "left"),
        (23, 11820 / 5679, r"inst23 (2.0814)", (7, 4), "left"),
        (2729, 306625 / 141252, r"$k_5$ (2.1708)", (0, 14), "center"),
        (5903, 67437 / 30931, r"$k_6$ (2.1802)", (6, 10), "left"),
    ]

    ax1.axhline(2.0, color="#666666", linestyle="--", linewidth=0.9, label="Optimal bound (2.0)")
    ax1.axhline(2.076, color="#4e79a7", linestyle=":", linewidth=0.8, alpha=0.75)

    ax1.scatter([x for x, _, _, _, _ in jk], [y for _, y, _, _, _ in jk],
                s=34, marker="s", color="#4e79a7", zorder=4, label="Jasinska-Kuszmaul (2026)")
    ax1.scatter([x for x, _, _, _, _ in v10], [y for _, y, _, _, _ in v10],
                s=34, marker="^", color="#7f8c8d", zorder=4, label="Version 1.0.0")
    ax1.scatter([x for x, _, _, _, _ in v11], [y for _, y, _, _, _ in v11],
                s=42, marker="o", color="#c0392b", zorder=5, label="Version 1.1 (new)")

    for x, y, lbl, off, ha in jk + v10 + v11:
        ax1.annotate(
            lbl, (x, y), xytext=off, textcoords="offset points",
            fontsize=6.3, ha=ha, va="center",
            arrowprops=dict(arrowstyle="-", color="#999999", lw=0.5) if abs(off[0]) > 9 or abs(off[1]) > 9 else None,
        )

    ax1.set_xscale("log")
    ax1.set_xlim(6, 120000)
    ax1.set_ylim(1.985, 2.220)
    ax1.set_xlabel("Number of bamboos $n$ (log scale)")
    ax1.set_ylabel("Peak normalized backlog $M/S$")
    ax1.set_title("(a) Counterexample Size vs. Peak Backlog", fontweight="bold")
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", fontsize=5.7, frameon=True, framealpha=0.95)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    ax2.axhline(2.0, color="#666666", linestyle="--", linewidth=0.9)
    ax2.plot(ts, max_norm, "-o", color="#2c3e50", markersize=3.5, linewidth=1.2,
             label=r"$\max_i h_i(t)/S$")
    ax2.plot(ts, f0_norm, "--s", color="#c0392b", markersize=3.2, linewidth=1.1,
             label=r"Bamboo $F_0$: $h_0(t)/S$")
    ax2.scatter([6], [67437 / 30931], s=52, color="#c0392b", zorder=6)
    ax2.annotate(r"$t=40{,}583$: $67437/30931 \approx 2.1802$",
                 xy=(6, 67437 / 30931), xytext=(-2.8, 2.11),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.9),
                 fontsize=6.6, color="#c0392b", fontweight="bold")

    ax2.set_xlim(-3.3, 9.3)
    ax2.set_ylim(0.28, 2.28)
    ax2.set_xlabel(r"Offset $t - 40{,}577$ around $F_0$ reset")
    ax2.set_ylabel("Normalized height $h_i(t)/S$")
    ax2.set_title(r"(b) 5-Blocker Staircase for $k_6$ ($n=5903$)", fontweight="bold")
    ax2.grid(True, linestyle=":", alpha=0.45)
    ax2.legend(loc="lower left", fontsize=6.4, frameon=True, framealpha=0.94)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=0.8)
    plt.savefig("../fig_bamboo_backlog.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: inst23 six-step peak window (t = 189..199, highlighting 191..196)
    S23, ts23, mx23, f023, cuts23 = sim_inst23_window()
    fig2, ax = plt.subplots(figsize=(6.4, 2.35))
    ax.axvspan(191, 196, color="#f9ebea", alpha=0.65, zorder=0, label="6-step peak window ($t=191$–$196$)")
    ax.axhline(2.0, color="#666666", linestyle="--", linewidth=0.9, label="Optimal bound (2.0)")
    ax.axhline(2.076, color="#4e79a7", linestyle=":", linewidth=0.85, label="Jasińska–Kuszmaul (2.076)")
    ax.plot(ts23, mx23, "-o", color="#2c3e50", markersize=4.0, linewidth=1.3, label=r"$\max_i h_i(t)/S$")
    ax.plot(ts23, f023, "--s", color="#c0392b", markersize=3.5, linewidth=1.15, label=r"Bamboo $F_0$: $h_0(t)/S$")
    ax.scatter([196], [11820 / 5679], s=58, color="#c0392b", zorder=6)

    # Label the cut bamboo on each step of the 6-step window
    offsets = {191: (0, 8), 192: (0, 8), 193: (0, 8), 194: (-2, 8), 195: (-34, 15), 196: (-4, 8)}
    for t_val, y_val, c_lbl in zip(ts23, mx23, cuts23):
        if 191 <= t_val <= 196:
            dx, dy = offsets[t_val]
            txt = f"cut {c_lbl}" if t_val != 195 else "cut $F_1$ (8866 > 8865)"
            if t_val == 196:
                txt = r"peak $F_0$: $3940/1893 \approx 2.08135$"
            ax.annotate(
                txt, (t_val, y_val), xytext=(dx, dy), textcoords="offset points",
                fontsize=6.5, ha="center" if t_val != 196 else "right",
                color="#c0392b" if t_val in (195, 196) else "#2c3e50",
                fontweight="bold" if t_val == 196 else "normal",
            )

    ax.set_xlim(188.6, 199.4)
    ax.set_ylim(0.35, 2.34)
    ax.set_xticks(ts23)
    ax.set_xlabel("Discrete step $t$")
    ax.set_ylabel("Normalized height $h_i(t)/S$")
    ax.set_title(r"Exact 3-Blocker Staircase Peak Window for inst23 ($n=23$, $S=5679$)", fontweight="bold")
    ax.grid(True, linestyle=":", alpha=0.45)
    ax.legend(loc="lower left", fontsize=6.2, ncol=2, frameon=True, framealpha=0.95)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout(pad=0.6)
    plt.savefig("../fig_inst23_window.pdf", bbox_inches="tight")
    plt.close(fig2)
    print("FIGS_SAVED_OK")


if __name__ == "__main__":
    main()
