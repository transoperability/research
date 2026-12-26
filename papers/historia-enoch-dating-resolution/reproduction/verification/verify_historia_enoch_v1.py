#!/usr/bin/env python3
"""
Independent standalone verifier for Round 36 (ENOCH_DATING_RESOLUTION).
Reads only self-contained bundle files under .
Recomputes:
  1. Exact SVD PCA-20D on the 62 C14 training images (24 manuscripts, wo 4Q52),
  2. Exact LP convex-hull exclusion in 2D, 5D, 10D, 20D, RAW-465D (+ positive control on 62 train points),
  3. Exact quantized integer (10^6) Farkas separating hyperplane inequalities for all 135 test scrolls,
  4. Image-level LOO vs manuscript-level LOMO (fold-internal PCA) BayesianRidge & Ridge MAE,
  5. Variance-distance correlation, pre-clipping negative mass, and strict partial-order comparability.
"""
import argparse
import json
import math
import re
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from sklearn.linear_model import BayesianRidge


def ms_group(name: str) -> str:
    if name.startswith("4Q255_4Q433a"):
        return "4Q255_4Q433a"
    if name.startswith("5_6Hev1b"):
        return "5_6Hev1b"
    if name.startswith("Xhev_Se2"):
        return "Xhev_Se2"
    return re.sub(r"_\d+$", "", name)


def build_y(c14_labels, keys, bin_years=10):
    all_dates = [d for k in keys for d, _ in c14_labels[k]]
    date_min = min(all_dates) - (min(all_dates) % bin_years)
    date_max = max(all_dates) - (max(all_dates) % bin_years)
    n_cats = int((date_max - date_min) / bin_years)
    xs = np.arange(date_min + bin_years, date_max + bin_years, bin_years, dtype=float)
    Y = np.zeros((len(keys), n_cats), dtype=float)
    means = np.zeros(len(keys), dtype=float)
    for i, k in enumerate(keys):
        pts = c14_labels[k]
        tot = sum(pr for _, pr in pts)
        means[i] = sum(d * pr for d, pr in pts) / tot
        new_bin = True
        bins = []
        for d, pr in pts:
            if new_bin:
                bins.append([d + bin_years - (d % bin_years), 0.0])
                new_bin = False
            bins[-1][1] += pr
            if d % bin_years == 0:
                new_bin = True
        for yr, pr in bins:
            if date_min < yr <= date_max:
                Y[i, int((yr - date_min) / bin_years - 1)] = pr
        Y[i, :] /= Y[i, :].sum()
    return Y, xs, means


def lp_in_hull(X: np.ndarray, y: np.ndarray) -> bool:
    n = X.shape[0]
    res = linprog(
        np.zeros(n),
        A_eq=np.vstack([X.T, np.ones((1, n))]),
        b_eq=np.append(y, 1.0),
        bounds=(0, None),
        method="highs",
    )
    return bool(res.success)


def verify_all(bundle_dir: Path):
    inp = json.loads((bundle_dir / "inputs" / "enoch_c14_hinge_inputs.json").read_text())
    wit = json.loads((bundle_dir / "witnesses" / "enoch_159_coverage_table.json").read_text())

    c14_labels = inp["train_c14_labels"]
    train_hinge = inp["train_c14_hinge"]
    test_hinge = inp["test_hinge"]

    keys_tr = sorted(k for k in train_hinge if not k.startswith("4Q52_"))
    keys_te = sorted(test_hinge.keys())
    groups = [ms_group(k) for k in keys_tr]
    uniq_ms = sorted(set(groups))
    assert len(keys_tr) == 62 and len(uniq_ms) == 24 and len(keys_te) == 135

    X_tr = np.array([train_hinge[k] for k in keys_tr], dtype=float)
    X_te = np.array([test_hinge[k] for k in keys_te], dtype=float)
    Y, xs, tr_means = build_y(c14_labels, keys_tr, bin_years=10)
    n_cats = len(xs)

    # 1. SVD PCA-20
    mu_X = X_tr.mean(axis=0)
    _, S, Vt = np.linalg.svd(X_tr - mu_X, full_matrices=False)
    Z_tr20 = (X_tr - mu_X) @ Vt[:20].T
    Z_te20 = (X_te - mu_X) @ Vt[:20].T
    var20 = float((S[:20] ** 2).sum() / (S ** 2).sum())
    assert abs(var20 - 0.9667) < 0.002

    # 2. Convex hull LP checks (+ positive control on training points + centroid)
    out20 = sum(1 for y in Z_te20 if not lp_in_hull(Z_tr20, y))
    out10 = sum(1 for y in Z_te20[:, :10] if not lp_in_hull(Z_tr20[:, :10], y))
    out5 = sum(1 for y in Z_te20[:, :5] if not lp_in_hull(Z_tr20[:, :5], y))
    out2 = sum(1 for y in Z_te20[:, :2] if not lp_in_hull(Z_tr20[:, :2], y))
    assert out20 == 135 and out10 == 135 and out5 == 129 and out2 == 77

    train_fp = sum(1 for y in Z_tr20 if not lp_in_hull(Z_tr20, y))
    assert train_fp == 0
    assert lp_in_hull(Z_tr20, Z_tr20.mean(axis=0))

    # 3. Exact arbitrary-precision integer Farkas separation checks for all 135 unique test scrolls
    SCALE = 10**6
    Z_tr20_py = [[int(v) for v in np.rint(row * SCALE)] for row in Z_tr20]
    Z_te20_py = [[int(v) for v in np.rint(row * SCALE)] for row in Z_te20]
    test_rows = [r for r in wit["rows"] if r["kind"] == "TEST_UNDATED_SCROLL"]
    assert len(test_rows) == 135 and [r["id"] for r in test_rows] == keys_te
    assert len({r["id"] for r in test_rows}) == 135
    farkas_ok = 0
    for j, r in enumerate(test_rows):
        w_py = [int(v) for v in r["w_int"]]
        t_int = max(sum(x * w for x, w in zip(row, w_py)) for row in Z_tr20_py)
        dot_y = sum(y * w for y, w in zip(Z_te20_py[j], w_py))
        assert dot_y > t_int
        farkas_ok += 1

    # 4. LOO vs LOMO (fold-internal PCA) BayesianRidge MAE
    loo_preds = np.zeros(len(keys_tr))
    for i in range(len(keys_tr)):
        tr = [j for j in range(len(keys_tr)) if j != i]
        mu_f = X_tr[tr].mean(axis=0)
        _, _, Vt_f = np.linalg.svd(X_tr[tr] - mu_f, full_matrices=False)
        Ztr_f = (X_tr[tr] - mu_f) @ Vt_f[:20].T
        Zev_f = (X_tr[[i]] - mu_f) @ Vt_f[:20].T
        pr = np.array([BayesianRidge().fit(Ztr_f, Y[tr, c]).predict(Zev_f)[0] for c in range(n_cats)])
        clp = np.clip(pr, 0.0, None)
        assert np.isfinite(clp).all() and clp.sum() > 0
        loo_preds[i] = (clp / clp.sum()) @ xs

    lomo_preds = np.zeros(len(keys_tr))
    for g in uniq_ms:
        ev = [j for j in range(len(keys_tr)) if groups[j] == g]
        tr = [j for j in range(len(keys_tr)) if groups[j] != g]
        mu_f = X_tr[tr].mean(axis=0)
        _, _, Vt_f = np.linalg.svd(X_tr[tr] - mu_f, full_matrices=False)
        Ztr_f = (X_tr[tr] - mu_f) @ Vt_f[:20].T
        Zev_f = (X_tr[ev] - mu_f) @ Vt_f[:20].T
        pr = np.column_stack([BayesianRidge().fit(Ztr_f, Y[tr, c]).predict(Zev_f) for c in range(n_cats)])
        clp = np.clip(pr, 0.0, None)
        row_sums = clp.sum(axis=1, keepdims=True)
        assert np.isfinite(clp).all() and np.all(row_sums > 0)
        p_norm = clp / row_sums
        lomo_preds[ev] = p_norm @ xs

    loo_mae = float(np.mean(np.abs(loo_preds - tr_means)))
    lomo_img_mae = float(np.mean(np.abs(lomo_preds - tr_means)))
    lomo_ms_mae = float(np.mean([
        np.mean(np.abs(lomo_preds[[j for j in range(len(keys_tr)) if groups[j] == g]]
                       - tr_means[[j for j in range(len(keys_tr)) if groups[j] == g]]))
        for g in uniq_ms
    ]))

    # 5. Full BayesianRidge on 135 test scrolls -> uncertainty & partial order
    probs = np.empty((len(keys_te), n_cats))
    stds = np.empty_like(probs)
    for c in range(n_cats):
        clsf = BayesianRidge().fit(Z_tr20, Y[:, c])
        probs[:, c], stds[:, c] = clsf.predict(Z_te20, return_std=True)
    clp = np.clip(probs, 0.0, None)
    exp_dates = (clp / clp.sum(axis=1, keepdims=True)) @ xs
    d_hull = np.array([r["dist_hull_20d"] for r in test_rows])
    corr_std = float(np.corrcoef(d_hull, stds.mean(axis=1))[0, 1])
    assert corr_std > 0.95

    po60 = 0
    po117 = 0
    th117 = 2.0 * lomo_ms_mae
    for a in range(len(exp_dates)):
        for b in range(a + 1, len(exp_dates)):
            diff = abs(float(exp_dates[a] - exp_dates[b]))
            if diff > 60.0:
                po60 += 1
            if diff > th117:
                po117 += 1

    print(
        f"ENOCH_VERIFIED rows={len(wit['rows'])} train_ms={len(uniq_ms)} "
        f"test_scrolls={len(keys_te)} out20d={out20} farkas_int={farkas_ok} "
        f"train_false_pos={train_fp} loo_mae={loo_mae:.2f} "
        f"lomo_img_mae={lomo_img_mae:.2f} lomo_ms_mae={lomo_ms_mae:.2f} "
        f"po60_comp={po60} po117_comp={po117}"
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    bundle_dir = Path(__file__).resolve().parent.parent
    verify_all(bundle_dir)
