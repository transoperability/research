#!/usr/bin/env python3
"""Generate publication-grade vector PDF figure for the non-minimal reference
element symmetry-drop manuscript."""

from collections import Counter
import heapq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def T_star(d):
    if d == 0:
        return -1
    if d <= 4:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def apery_from_gens(gens, m):
    inf = 10**18
    dist = [inf] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        val, r = heapq.heappop(pq)
        if val > dist[r]:
            continue
        for g in gens:
            nr = (r + g) % m
            nv = val + g
            if nv < dist[nr]:
                dist[nr] = nv
                heapq.heappush(pq, (nv, nr))
    return dist


def sum_counts(ap):
    cnt = Counter()
    for a in ap:
        for b in ap:
            cnt[a + b] += 1
    return cnt


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.4,
        "xtick.labelsize": 8.8,
        "ytick.labelsize": 8.8,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

    # Panel A: Unconditional ceiling T*(d) vs exact low-drop non-minimal ceiling & k=2 quadratic family
    ds = list(range(0, 21))
    ts = [T_star(d) for d in ds]
    ts_plus1 = [T_star(d) + 1 for d in ds]

    ax1.plot(ds, ts_plus1, linestyle=":", color="#94a3b8", linewidth=1.5,
             label=r"Prior slack $T^*(d)+1$ (eliminated)")
    ax1.plot(ds, ts, color="#1d4ed8", linewidth=2.1, marker="o", markersize=3.8,
             label=r"Unconditional ceiling $T^*(d)$ (Thm. 4.1)")

    low_d = [0, 1, 2, 3, 4]
    low_nm = [-1, -1, -1, 0, 1]
    ax1.scatter(low_d, low_nm, color="#dc2626", s=52, zorder=6, marker="s",
                label=r"Exact $T_{\max}^{\mathrm{non\text{-}mingen}}(d)$, $0 \leq d \leq 4$ (Thm. 5.1)")

    dbl_d = [2 * d0 for d0 in range(5, 11)]
    dbl_te = [T_star(d0) for d0 in range(5, 11)]
    ax1.plot(dbl_d, dbl_te, color="#0f766e", linewidth=1.9, linestyle="--",
             marker="D", markersize=4.8,
             label=r"$k=2$ doubled family $T^*(d/2) \sim d^2/8$ (Thm. 6.1)")

    ax1.annotate(r"$-1$ penalty ($d=2,3,4$)", xy=(3, 0), xytext=(4.8, -14),
                 fontsize=8.3, color="#b91c1c",
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=0.9))

    ax1.set_title("(a) Unconditional Ceiling & Non-Minimal Realizations")
    ax1.set_xlabel(r"Symmetry drop $d = d_m(S)$")
    ax1.set_ylabel(r"$t(S) - e(S)$")
    ax1.set_xlim(-0.6, 20.6)
    ax1.set_ylim(-22, 178)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel B: Exact 2-fold convolution N_{18}(C) = N_9(C) + 2 N_9(C-9) + N_9(C-18) for S = <9,16,30,37>
    gens = [9, 16, 30, 37]
    ap9 = apery_from_gens(gens, 9)
    ap18 = apery_from_gens(gens, 18)
    cnt9 = sum_counts(ap9)
    cnt18 = sum_counts(ap18)

    max9 = max(cnt9.values())
    c9_peak = min(c for c, v in cnt9.items() if v == max9)
    max18 = max(cnt18.values())
    c18_peak = min(c for c, v in cnt18.items() if v == max18)

    c_vals = sorted(set(cnt9.keys()) | set(cnt18.keys()))
    y9 = [cnt9.get(c, 0) for c in c_vals]
    y18 = [cnt18.get(c, 0) for c in c_vals]

    ax2.bar([c - 0.55 for c in c_vals], y9, width=1.1, color="#2563eb", alpha=0.72,
            label=rf"$N_9(C)$ ($m=9$, $\max={max9}$, $d_9={9 - max9}$)")
    ax2.bar([c + 0.55 for c in c_vals], y18, width=1.1, color="#0f766e", alpha=0.78,
            label=rf"$N_{{18}}(C)$ ($2m=18$, $\max={max18}$, $d_{{18}}={18 - max18}$)")

    ax2.annotate(rf"Peak $N_{{18}}({c18_peak})={max18}$", xy=(c18_peak + 0.55, max18),
                 xytext=(c18_peak - 52, max18 + 0.3),
                 fontsize=8.3, color="#0f766e",
                 arrowprops=dict(arrowstyle="->", color="#0f766e", lw=0.9))
    ax2.annotate(rf"Peak $N_9({c9_peak})={max9}$", xy=(c9_peak - 0.55, max9),
                 xytext=(10, 10.6),
                 fontsize=8.3, color="#1d4ed8",
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.9))

    ax2.set_title(r"(b) Exact Doubling Convolution on $S=\langle 9,16,30,37\rangle$")
    ax2.set_xlabel(r"Pair sum $C$")
    ax2.set_ylabel(r"Multiplicity $N_m(C)$")
    ax2.set_xlim(-2, 144)
    ax2.set_ylim(0, 17.5)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    plt.tight_layout()
    plt.savefig("fig_nonmingen.pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig_nonmingen.pdf (peaks: N_9({c9_peak})={max9}, N_18({c18_peak})={max18}).")


if __name__ == "__main__":
    main()
