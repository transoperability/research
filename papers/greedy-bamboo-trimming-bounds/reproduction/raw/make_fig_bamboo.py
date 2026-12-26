"""Generate fig_bamboo_backlog.pdf for Greedy Bamboo Garden Trimming v1.1.0."""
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
        (2729, 306625 / 141252, r"$k_5$ (2.1708)", (-8, 14), "right"),
        (5903, 67437 / 30931, r"$k_6$ (2.1802)", (6, 10), "left"),
    ]

    ax1.axhline(2.0, color="#666666", linestyle="--", linewidth=0.9, label="Optimal bound (2.0)")
    ax1.axhline(2.076, color="#4e79a7", linestyle=":", linewidth=0.8, alpha=0.75)

    ax1.scatter([x for x, _, _, _, _ in jk], [y for _, y, _, _, _ in jk],
                s=34, marker="s", color="#4e79a7", zorder=4, label="Jasinska-Kuszmaul (2026)")
    ax1.scatter([x for x, _, _, _, _ in v10], [y for _, y, _, _, _ in v10],
                s=34, marker="^", color="#7f8c8d", zorder=4, label="Version 1.0.0")
    ax1.scatter([x for x, _, _, _, _ in v11], [y for _, y, _, _, _ in v11],
                s=42, marker="o", color="#c0392b", zorder=5, label="Version 1.1.0 (new)")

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
    print("FIG_SAVED_OK")


if __name__ == "__main__":
    main()
