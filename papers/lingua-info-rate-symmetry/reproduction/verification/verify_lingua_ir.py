#!/usr/bin/env python3
"""Verify the speech CSV, Lean input table, and the archived corpus-derived summaries.

With --udhr-zip, also regenerate the aligned corpus measurements from the pinned source.
"""
import csv
import hashlib
import json
import math
import os
import sys
from pathlib import Path
import re
from collections import Counter

BUNDLE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fail(msg):
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def mean(xs):
    return sum(xs) / len(xs)


def sd(xs):
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def cv(xs):
    return sd(xs) / mean(xs)


def pearson(xs, ys):
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy)


def close(a, b, tol=1e-3, label=""):
    if not math.isfinite(a) or not math.isfinite(b) or abs(a - b) > tol:
        fail(f"{label} mismatch: got {a}, expected {b} (tol={tol})")


def check_preseal():
    expected = "b4b9aecbbd1656f736a3f0bb8dc962c98e821191b64a8fd5462d1fedfe7982a7"
    source = Path(BUNDLE_DIR) / "inputs"
    recorded = (source / "PRESEAL.sha256").read_text().split()[0]
    if expected != recorded:
        fail("Prediction digest mismatch")
    preseal = source / "PRESEAL.md"
    if preseal.is_file() and hashlib.sha256(preseal.read_bytes()).hexdigest() != recorded:
        fail("Prediction source hash mismatch")
    return expected


def validate_row_count(rows):
    if len(rows) != 2288:
        raise ValueError(f"expected 2288 rows, got {len(rows)}")


def load_rows():
    csv_path = os.path.join(BUNDLE_DIR, "inputs", "InfoRateData.csv")
    expected = "f4dde6def980ed4c461ad8fd666af64cbbaa967a2ac73702855fc70484c0732a"
    if hashlib.sha256(Path(csv_path).read_bytes()).hexdigest() != expected:
        fail("Speech CSV hash mismatch")
    rows = []
    with open(csv_path, "r", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            ns = int(r["NS"])
            dur = float(r["Duration"])
            she = float(r["ShE"])
            idv = float(r["ID"])
            sr = ns / dur
            rows.append({
                "Speaker": r["Speaker"],
                "Language": r["Language"],
                "Text": r["Text"],
                "NS": ns,
                "Duration": dur,
                "SR": sr,
                "ShE": she,
                "ID": idv,
                "ShIR": sr * she,
                "IR": sr * idv,
            })
    validate_row_count(rows)
    return rows


def check_dyadic_counterexample():
    # Cyclic 8-symbol sequence "01 10 01 10" (4 two-letter words)
    words = ["01", "10", "01", "10"]
    seq = []
    for w in words:
        for idx, ch in enumerate(w):
            seq.append((idx == 0, ch))
    n = len(seq)
    c_w, j_w = Counter(), Counter()
    c_1, j_1 = Counter(), Counter()
    c_b, j_b = Counter(), Counter()
    for i in range(n):
        ini, tok = seq[i]
        prev = seq[(i - 1) % n][1]
        kw = "__NULL__" if ini else prev
        c_w[kw] += 1
        j_w[(kw, tok)] += 1
        c_1[prev] += 1
        j_1[(prev, tok)] += 1
        kb = (ini, prev)
        c_b[kb] += 1
        j_b[(kb, tok)] += 1

    def cond_h(c, j):
        return -sum((v / n) * math.log2(v / c[k[0]]) for k, v in j.items())

    h_cb = cond_h(c_b, j_b)
    h_w = cond_h(c_w, j_w)
    h_1 = cond_h(c_1, j_1)
    close(h_cb, 0.0, 1e-12, "dyadic H(Y|Y-1,B)")
    close(h_w, 0.5, 1e-12, "dyadic H_within")
    close(h_1, 1.0, 1e-12, "dyadic H(Y|Y-1)")
    if not (h_cb < h_w < h_1):
        fail("dyadic counterexample strict ordering failed")
    return h_cb, h_w, h_1


def main():
    udhr_zip = None
    argv = sys.argv[1:]
    if "--udhr-zip" in argv:
        idx = argv.index("--udhr-zip")
        if idx + 1 >= len(argv):
            fail("--udhr-zip requires a path argument")
        udhr_zip = Path(argv[idx + 1])
    preseal_sha = check_preseal()
    rows = load_rows()

    w_path = os.path.join(BUNDLE_DIR, "witnesses", "lingua_ir_symmetry_results.json")
    with open(w_path, "r", encoding="utf-8") as f:
        w = json.load(f)

    # 1. Positive control: exact baseline reproduction
    sr_xs = [r["SR"] for r in rows]
    ir_xs = [r["IR"] for r in rows]
    shir_xs = [r["ShIR"] for r in rows]
    id_xs = [r["ID"] for r in rows]
    she_xs = [r["ShE"] for r in rows]

    for key, values in (("SR", sr_xs), ("IR", ir_xs), ("ShIR", shir_xs)):
        for metric, value in (("mean", mean(values)), ("sd", sd(values)), ("cv", cv(values))):
            close(value, w["baseline"][key][metric], 5.1e-5, f"{key} {metric}")
    close(pearson(sr_xs, id_xs), w["p2_17lang_corrs"]["r_SR_ID_2288"], 1e-3, "r(SR,ID)")

    # 2. P2 language-level anti-correlation
    langs = sorted(set(r["Language"] for r in rows))
    if len(langs) != 17:
        fail(f"expected 17 languages, got {len(langs)}")
    l_id = []
    l_dw = []
    lang_pairs = {}
    ratios_by_row = []
    ratios_by_text = []
    vie_counts = {r["Text"]: r["NS"] for r in rows if r["Language"] == "VIE"}
    for l in langs:
        sub = [r for r in rows if r["Language"] == l]
        pair = {(r["ShE"], r["ID"]) for r in sub}
        if len(pair) != 1:
            fail(f"Nonconstant entropy in language {l}")
        she, idv = pair.pop()
        lang_pairs[l] = (she, idv)
        l_id.append(idv)
        l_dw.append(she - idv)
        counts = sorted({(r["Text"], r["NS"]) for r in sub})
        ratios_by_row.append(mean([vie_counts[r["Text"]] / r["NS"] for r in sub]))
        ratios_by_text.append(mean([vie_counts[text] / ns for text, ns in counts]))
    close(pearson(l_id, ratios_by_row), w["p2_17lang_corrs"]["r_ID_SDIR_17"], 5.1e-5, "recording-weighted SDIR")
    close(pearson(l_id, ratios_by_text), w["p2_17lang_corrs"]["r_ID_SDIR_17_equal_texts"], 5.1e-5, "text-weighted SDIR")
    r_id_dw = pearson(l_id, l_dw)
    close(r_id_dw, w["p2_17lang_corrs"]["r_ID_delta_within_17"], 1e-3, "r(ID, dW)")
    if r_id_dw >= -0.50:
        fail(f"P2 threshold violated: r(ID, dW)={r_id_dw}")

    # 3. P4 ablations (freq_dict_7 vs running_text_10, multext_3 vs new_14)
    multext = {"DEU", "ENG", "ITA"}
    freq_dict = {"EUS", "ENG", "CAT", "FRA", "DEU", "SRP", "SPA"}
    fd_rows = [r for r in rows if r["Language"] in freq_dict]
    rt_rows = [r for r in rows if r["Language"] not in freq_dict]
    mx_rows = [r for r in rows if r["Language"] in multext]
    nw_rows = [r for r in rows if r["Language"] not in multext]
    if len(fd_rows) != 885 or len(rt_rows) != 1403 or len(mx_rows) != 189 or len(nw_rows) != 2099:
        fail("ablation partition sizes mismatch")

    fd_sr_cv = cv([r["SR"] for r in fd_rows])
    fd_ir_cv = cv([r["IR"] for r in fd_rows])
    mx_sr_cv = cv([r["SR"] for r in mx_rows])
    mx_ir_cv = cv([r["IR"] for r in mx_rows])
    rt_sr_cv = cv([r["SR"] for r in rt_rows])
    rt_ir_cv = cv([r["IR"] for r in rt_rows])
    if not (fd_ir_cv > fd_sr_cv and mx_ir_cv > mx_sr_cv and rt_ir_cv < rt_sr_cv):
        fail("corpus/recording CV reversal invariant failed")

    lean_path = Path(BUNDLE_DIR) / "verification/LinguaInfoRateSymmetry.lean"
    embedded = re.findall(r'⟨"([A-Z]{3})",\s*(\d+),\s*(\d+),\s*(true|false),\s*(true|false)⟩',
                          lean_path.read_text(encoding="utf-8"))
    original = {
        (l, round(100 * she), round(100 * iv), l in multext, l in freq_dict)
        for l, (she, iv) in lang_pairs.items()
    }
    actual = {(l, int(she), int(iv), m == "true", f == "true") for l, she, iv, m, f in embedded}
    if len(embedded) != 17 or actual != original:
        fail("Lean input table differs from the source CSV")

    subsets = {
        "all_17": rows, "freq_dict_7": fd_rows, "running_text_10": rt_rows,
        "multext_3": mx_rows, "new_recordings_14": nw_rows,
    }
    for name, subset in subsets.items():
        archived = w["ablation"][name]
        for key in ("SR", "ShIR", "IR"):
            close(cv([r[key] for r in subset]), archived[f"{key}_cv"], 5.1e-5, f"{name} {key} CV")
        close(pearson([r["SR"] for r in subset], [r["ID"] for r in subset]),
              archived["r_SR_ID"], 5.1e-5, f"{name} SR–ID Pearson")

    speaker_rates = {}
    for r in nw_rows:
        speaker_rates.setdefault(r["Speaker"], []).append(r["IR"])
    if len(speaker_rates) != 140:
        fail("speaker aggregation count mismatch")
    close(cv([mean(rates) for rates in speaker_rates.values()]),
          w["ablation"]["speaker_means_new14"]["IR_cv"], 5.1e-5, "speaker means CV")

    udhr = w["udhr_aligned_13"]
    if len(udhr) != 13 or any(rec["articles"] != 20 for rec in udhr.values()):
        fail("Expected 13 lists of 20 aligned articles")
    if udhr_zip is not None:
        vdir = str(Path(__file__).resolve().parent)
        if vdir not in sys.path:
            sys.path.insert(0, vdir)
        import replay_udhr
        if replay_udhr.measure_archive(udhr_zip) != udhr:
            fail("Aligned corpus replay differs from archived measurements")
    for l, rec in udhr.items():
        if not rec["chr_Hcb"] < rec["chr_Hw"] < rec["chr_Hc1"]:
            fail(f"UDHR strict entropy ordering failed at {l}")
        close(rec["words"] / rec["syls"], rec["p_init_syl"], 5.1e-5, l)
        for delta, hi, lo in (("leak_Hw_minus_Hcb", "Hw", "Hcb"),
                              ("bnd_gain_Hc1_minus_Hcb", "Hc1", "Hcb"),
                              ("incomp_Hw_minus_Hc1", "Hw", "Hc1")):
            close(rec[f"chr_{hi}"] - rec[f"chr_{lo}"], rec[f"chr_{delta}"], 1.51e-4, f"{l} {delta}")

    udhr_langs = sorted(udhr)
    p_init = [udhr[l]["p_init_syl"] for l in udhr_langs]
    ids = [lang_pairs[l][1] for l in udhr_langs]
    drops = [lang_pairs[l][0] - lang_pairs[l][1] for l in udhr_langs]
    close(pearson(p_init, ids), w["p2_17lang_corrs"]["r_pinit_ID_13"], 5.1e-5, "onset and ID")
    close(pearson(p_init, drops), w["p2_17lang_corrs"]["r_pinit_delta_within_13"], 5.1e-5, "onset and within drop")
    p_map = {l: rec["p_init_syl"] for l, rec in udhr.items()}
    p_map.update(CMN=0.65, YUE=0.65, THA=0.65, JPN=0.36)
    if p_map != w["p_init_17_model"]:
        fail("sweep onset fractions differ from the defined scenarios")
    for vie in ("1.00", "0.74"):
        model = dict(p_map, VIE=float(vie))
        sweep = w[f"parametric_sweep_VIE_{vie}"]
        expected_grid = {str(i / 2) for i in range(8)}
        if set(sweep) != expected_grid:
            fail("sweep grid mismatch")
        for ib_str, archived in sweep.items():
            ib = float(ib_str)
            adj_id = [r["ID"] - model[r["Language"]] * ib for r in rows]
            adj_ir = [r["SR"] * density for r, density in zip(rows, adj_id)]
            close(cv(adj_ir), archived["IR_cv"], 5.1e-5, f"CV at {vie}/{ib_str}")
            close(mean(adj_ir), archived["IR_mean"], 5.1e-5, f"mean at {vie}/{ib_str}")

    # 5. Dyadic exact counterexample check
    h_cb, h_w, h_1 = check_dyadic_counterexample()

    # 6. Negative-control suite
    # Control-1: uniform constant scaling preserves CV identically (cannot compress 17.3% -> 13.0%)
    const_ir = [r["SR"] * 6.0 for r in rows]
    if abs(cv(const_ir) - cv(sr_xs)) > 1e-12:
        fail("Control-1 failed: uniform scaling altered CV")
    # Control-2: the same count guard must reject the truncated input.
    try:
        validate_row_count(rows[:-1])
    except ValueError:
        pass
    else:
        fail("Control-2 failed: truncated rows accepted")
    # Control-3: naive claim H_within >= H(Y|Y-1) is false on "01 10 01 10"
    if h_w >= h_1:
        fail("Control-3 failed: naive dominance held on counterexample")

    print(
        f"VERIFIED_OK preseal={preseal_sha[:12]} rows=2288 "
        f"r_ID_dW={r_id_dw:.4f} fd_cv={fd_sr_cv:.4f}->{fd_ir_cv:.4f} "
        f"rt_cv={rt_sr_cv:.4f}->{rt_ir_cv:.4f} dyadic=({abs(h_cb):.1f}<{h_w:.1f}<{h_1:.1f}) "
        f"controls=3/3 table=17/17 sweep=16/16 udhr={'source' if udhr_zip is not None else 'summary'}"
    )


if __name__ == "__main__":
    main()
