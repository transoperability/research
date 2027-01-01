#!/usr/bin/env python3
"""Independent exact-arithmetic and empirical-limits verifier for word-boundary reset."""

import argparse
from collections import Counter
import csv
from itertools import product
import json
import math
from pathlib import Path
import sys


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def cycle_metrics(words: list[str]) -> dict[str, float]:
    seq: list[tuple[str, int]] = []
    for w in words:
        for i, ch in enumerate(w):
            seq.append((ch, 1 if i == 0 else 0))
    n = len(seq)
    c_u: Counter[str] = Counter()
    c_ub: Counter[tuple[str, int]] = Counter()
    c_w: Counter[tuple[str, str]] = Counter()
    c_uy: Counter[tuple[str, str]] = Counter()
    c_uby: Counter[tuple[tuple[str, int], str]] = Counter()
    c_wy: Counter[tuple[tuple[str, str], str]] = Counter()
    c_onset_y: Counter[str] = Counter()
    alphabet: set[str] = set()

    for t in range(n):
        y, b = seq[t]
        u, _ = seq[(t - 1) % n]
        alphabet.add(y)
        wctx = ("BOT", "") if b == 1 else ("INT", u)
        c_u[u] += 1
        c_ub[(u, b)] += 1
        c_w[wctx] += 1
        c_uy[(u, y)] += 1
        c_uby[((u, b), y)] += 1
        c_wy[(wctx, y)] += 1
        if b == 1:
            c_onset_y[y] += 1

    def cond_entropy(c_ctx: Counter, c_joint: Counter) -> float:
        h = 0.0
        for ctx, n_ctx in c_ctx.items():
            for y in alphabet:
                n_j = c_joint.get((ctx, y), 0)
                if n_j > 0:
                    p = n_j / n_ctx
                    h -= (n_ctx / n) * p * math.log2(p)
        return h

    h_u = cond_entropy(c_u, c_uy)
    h_b = cond_entropy(c_ub, c_uby)
    h_w = cond_entropy(c_w, c_wy)
    n_onsets = sum(b for _, b in seq)
    p_init = n_onsets / n
    h_onset = 0.0
    if n_onsets > 0:
        for y, cnt in c_onset_y.items():
            p = cnt / n_onsets
            h_onset -= p * math.log2(p)

    return {
        "n": float(n),
        "p_init": p_init,
        "H_b": h_b,
        "H_w": h_w,
        "H_u": h_u,
        "L_onset": h_w - h_b,
        "G_bnd": h_u - h_b,
        "diff": h_w - h_u,
        "H_onset": h_onset,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify cyclic boundary-reset regimes, bounds, and empirical corpus counts."
    )
    parser.add_argument(
        "--negative",
        action="store_true",
        help="Run a negative-control bound-violation check and exit with status 1.",
    )
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args(sys.argv[1:])
    root = Path(__file__).resolve().parent.parent
    tol = 1e-12

    if args.negative:
        m_neg = cycle_metrics(["01", "10", "01", "10"])
        # Deliberately test the false claim H_w >= H_u on "01 10 01 10"
        if m_neg["diff"] < -tol:
            print(
                f"NEGATIVE_CONTROL_TRIGGERED: false bound H_w >= H_u violated on 01 10 01 10 (diff={m_neg['diff']:.4f})",
                file=sys.stderr,
            )
            sys.exit(1)
        fail("negative control did not trigger")

    # 1. Exact four-regime cyclic benchmarks
    m_neg = cycle_metrics(["01", "10", "01", "10"])
    check(abs(m_neg["p_init"] - 0.5) < tol, "01 10 p_init mismatch")
    check(abs(m_neg["H_b"] - 0.0) < tol, "01 10 H_b mismatch")
    check(abs(m_neg["H_w"] - 0.5) < tol, "01 10 H_w mismatch")
    check(abs(m_neg["H_u"] - 1.0) < tol, "01 10 H_u mismatch")
    check(abs(m_neg["L_onset"] - 0.5) < tol, "01 10 L_onset mismatch")
    check(abs(m_neg["G_bnd"] - 1.0) < tol, "01 10 G_bnd mismatch")
    check(abs(m_neg["diff"] - (-0.5)) < tol, "01 10 diff mismatch")
    lb_neg = m_neg["p_init"] * m_neg["H_onset"] - 1.0
    check(abs(m_neg["diff"] - lb_neg) < tol, "01 10 lower bound equality failed")

    m_pos2 = cycle_metrics(["00", "01", "11", "10"])
    h_quarter = 2.0 - 0.75 * math.log2(3.0)
    check(abs(m_pos2["p_init"] - 0.5) < tol, "00 01 11 10 p_init mismatch")
    check(abs(m_pos2["H_b"] - 0.5) < tol, "00 01 11 10 H_b mismatch")
    check(abs(m_pos2["H_w"] - 1.0) < tol, "00 01 11 10 H_w mismatch")
    check(abs(m_pos2["H_u"] - h_quarter) < tol, "00 01 11 10 H_u mismatch")
    check(abs(m_pos2["L_onset"] - 0.5) < tol, "00 01 11 10 L_onset mismatch")
    check(abs(m_pos2["G_bnd"] - (h_quarter - 0.5)) < tol, "00 01 11 10 G_bnd mismatch")
    check(abs(m_pos2["diff"] - (1.0 - h_quarter)) < tol, "00 01 11 10 diff mismatch")
    check(m_pos2["diff"] > 0.1887, "00 01 11 10 positive gap check failed")

    m_zero = cycle_metrics(["01", "01", "01", "01"])
    check(abs(m_zero["H_b"]) < tol and abs(m_zero["H_w"]) < tol and abs(m_zero["H_u"]) < tol,
          "01 01 zero-entropy check failed")

    # Endpoint p_init = 1: "0 1" attains upper bound p_init * H_onset = 1
    m_pos1 = cycle_metrics(["0", "1"])
    check(abs(m_pos1["p_init"] - 1.0) < tol, "0 1 p_init mismatch")
    check(abs(m_pos1["H_b"] - 0.0) < tol, "0 1 H_b mismatch")
    check(abs(m_pos1["H_u"] - 0.0) < tol, "0 1 H_u mismatch")
    check(abs(m_pos1["H_w"] - 1.0) < tol, "0 1 H_w mismatch")
    check(abs(m_pos1["diff"] - 1.0) < tol, "0 1 diff mismatch")
    ub_pos1 = m_pos1["p_init"] * m_pos1["H_onset"]
    check(abs(m_pos1["diff"] - ub_pos1) < tol, "0 1 upper bound equality failed")

    # Endpoint p_init = 1 with uniform unmarked transitions: de Bruijn cycle "0 0 1 1"
    m_p1_lb = cycle_metrics(["0", "0", "1", "1"])
    check(abs(m_p1_lb["p_init"] - 1.0) < tol, "p_init=1 lower-bound witness p_init mismatch")
    check(abs(m_p1_lb["H_u"] - 1.0) < tol, "p_init=1 lower-bound witness H_u mismatch")
    check(abs(m_p1_lb["diff"] - (m_p1_lb["p_init"] * m_p1_lb["H_onset"] - 1.0)) < tol,
          "p_init=1 lower-bound equality failed")

    # 2. Exhaustive bound & sign-reversal check over all 2-letter-word cycles of length k in {2,3,4}
    two_words = ["00", "01", "10", "11"]
    total_checked = 0
    balanced_min_diff = 10.0
    neg_count = 0
    pos_count = 0
    zero_count = 0
    for k in (2, 3, 4):
        for tup in product(two_words, repeat=k):
            m = cycle_metrics(list(tup))
            total_checked += 1
            check(m["L_onset"] >= -tol, f"negative L_onset on {tup}")
            check(m["G_bnd"] >= -tol, f"negative G_bnd on {tup}")
            check(abs((m["L_onset"] - m["G_bnd"]) - m["diff"]) < tol, f"decomposition mismatch on {tup}")
            lb = m["p_init"] * m["H_onset"] - 1.0
            ub = m["p_init"] * m["H_onset"]
            check(m["diff"] >= lb - tol and m["diff"] <= ub + tol, f"bounds violated on {tup}")
            if abs(m["H_onset"] - 1.0) < tol:
                balanced_min_diff = min(balanced_min_diff, m["diff"])
            if m["diff"] < -tol:
                neg_count += 1
            elif m["diff"] > tol:
                pos_count += 1
            else:
                zero_count += 1

    check(total_checked == 16 + 64 + 256, "unexpected cycle count")
    check(abs(balanced_min_diff - (-0.5)) < tol, f"balanced min diff expected -0.5, got {balanced_min_diff}")
    check(neg_count > 0 and pos_count > 0 and zero_count > 0, "all three sign regimes must occur")

    # 3. Empirical-limits audit on InfoRateData.csv and witness JSON
    csv_path = root / "inputs" / "InfoRateData.csv"
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    check(len(rows) == 2288, f"expected 2288 rows, got {len(rows)}")
    freq_dict_langs = {"CAT", "DEU", "ENG", "EUS", "FRA", "SPA", "SRP"}
    fd_rows = sum(1 for r in rows if r["Language"] in freq_dict_langs)
    rt_rows = len(rows) - fd_rows
    check(fd_rows == 885 and rt_rows == 1403, f"unexpected split {fd_rows}/{rt_rows}")

    witness_path = root / "witnesses" / "lingua_ir_symmetry_results.json"
    witness = json.loads(witness_path.read_text(encoding="utf-8"))
    udhr = witness["udhr_aligned_13"]
    check(len(udhr) == 13, f"expected 13 UDHR entries, got {len(udhr)}")
    diffs = []
    losses = []
    gains = []
    for lang, rec in udhr.items():
        loss = rec["chr_leak_Hw_minus_Hcb"]
        gain = rec["chr_bnd_gain_Hc1_minus_Hcb"]
        diff = rec["chr_incomp_Hw_minus_Hc1"]
        check(loss > 0.0 and gain > 0.0 and diff < 0.0, f"UDHR ordering failed for {lang}")
        check(abs((loss - gain) - diff) < 2e-4, f"UDHR decomposition rounding drift for {lang}")
        losses.append(loss)
        gains.append(gain)
        diffs.append(diff)

    check(abs(min(losses) - 0.0247) < 1e-3 and abs(max(losses) - 0.2123) < 1e-3, "UDHR loss range mismatch")
    check(abs(min(gains) - 0.1380) < 1e-3 and abs(max(gains) - 0.5664) < 1e-3, "UDHR gain range mismatch")
    check(abs(min(diffs) - (-0.3541)) < 1e-3 and abs(max(diffs) - (-0.0854)) < 1e-3, "UDHR diff range mismatch")

    print(
        "BOUNDARY_LIMITS_VERIFIED_OK "
        f"cycles={total_checked} regimes=(neg={neg_count},zero={zero_count},pos={pos_count}) "
        f"balanced_min={balanced_min_diff:.4f} pos2_diff={m_pos2['diff']:+.4f} "
        f"dict_rows={fd_rows}/2288 udhr_neg=13/13"
    )


if __name__ == "__main__":
    main()
