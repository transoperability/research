#!/usr/bin/env python3
"""5-ZERO Dual-Mode Pure Python Verifier for VITA Study 38."""
import ast
from collections import defaultdict
import csv
from fractions import Fraction
import io
import json
import gzip
from pathlib import Path
import sys


def ast_5zero_check(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    forbidden_names = set()
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            viols.append("Assert@" + str(node.lineno))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            viols.append("Div@" + str(node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            viols.append("AugDiv@" + str(node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            viols.append("Float@" + str(node.lineno))
        elif isinstance(node, ast.Name) and node.id.lower() in forbidden_names:
            viols.append("Name:" + node.id + "@" + str(node.lineno))
        elif isinstance(node, ast.arg) and node.arg.lower() in forbidden_names:
            viols.append("Arg:" + node.arg + "@" + str(node.lineno))
        elif isinstance(node, ast.FunctionDef) and node.name.lower() in forbidden_names:
            viols.append("Fn:" + node.name + "@" + str(node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            val = node.value
            if val.startswith(chr(47) + "Users" + chr(47)) or val.startswith(chr(47) + "tmp" + chr(47)):
                viols.append("AbsPath@" + str(node.lineno))
    return len(viols), viols


def exact_dw(rows_subset, key_fn, flip=False):
    pos = [key_fn(r) for r in rows_subset if (r["y"] == ("0" if flip else "1"))]
    neg = [key_fn(r) for r in rows_subset if (r["y"] == ("1" if flip else "0"))]
    tot = 2 * len(pos) * len(neg)
    if tot == 0:
        return 0, 0
    dw = 0
    for a in pos:
        for b in neg:
            if a > b:
                dw += 2
            elif a == b:
                dw += 1
    return dw, tot


def _bisect_left(seq, target):
    lo, hi = 0, len(seq)
    while lo < hi:
        mid = (lo + hi) >> 1
        if seq[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _bisect_right(seq, target):
    lo, hi = 0, len(seq)
    while lo < hi:
        mid = (lo + hi) >> 1
        if seq[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def rk2_list(vals):
    s = sorted(vals)
    return [_bisect_left(s, v) + _bisect_right(s, v) - 1 for v in vals]


def main():
    here = Path(__file__).resolve().parent
    vcount, vlist = ast_5zero_check(__file__)
    print("HYGIENE_AST_5ZERO: PASS=" + str(vcount == 0) + " violations=" + str(vcount) + " detail=" + str(vlist))

    def _read_data_text(name):
        data_dir = here if (here.joinpath(name + ".gz").exists() or here.joinpath(name).exists()) else here.parent.joinpath("data")
        gz_path = data_dir.joinpath(name + ".gz")
        if gz_path.exists():
            with gzip.open(str(gz_path), "rt", encoding="utf-8", newline="") as f:
                return f.read()
        return data_dir.joinpath(name).read_text(encoding="utf-8")

    b46_rows = list(csv.DictReader(io.StringIO(_read_data_text("blind46_6cohorts_8159variants.tsv")), delimiter="\t"))
    s25_rows = list(csv.DictReader(io.StringIO(_read_data_text("blind9_atpase_full_1099variants.tsv")), delimiter="\t"))
    ref = json.loads(_read_data_text("blind_cohort_audit.json"))
    s37_genes = set(r["gene"] for r in csv.DictReader(io.StringIO(_read_data_text("biophysics_hse_3695variants.tsv")), delimiter="\t"))

    fails = 0
    b46_genes = set(r["gene"] for r in b46_rows)
    if vcount != 0 or len(b46_rows) != 8159 or len(b46_genes) != 46 or len(s25_rows) != 1099:
        fails += 1
    if len(b46_genes & s37_genes) != 0 or len(s37_genes) != 28:
        fails += 1
    print("POSCTRL_DISJOINT_74GENES: discovery=" + str(len(s37_genes)) + " blind=" + str(len(b46_genes)) + " overlap=" + str(len(b46_genes & s37_genes)))

    # POSCTRL 1: Exact cohort-by-cohort match against blind_cohort_audit.json
    by_coh = defaultdict(list)
    for r in b46_rows:
        by_coh[r["cohort"]].append(r)

    matched_coh = 0
    for rec in ref:
        crs = by_coh[rec["cohort"]]
        gs = defaultdict(list)
        for r in crs:
            gs[r["gene"]].append(r)
        ww_pl = sum(exact_dw(grs, lambda r: int(r["plddt_x100"]))[0] for grs in gs.values())
        tw = sum(exact_dw(grs, lambda r: int(r["plddt_x100"]))[1] for grs in gs.values())
        ww_af = sum(exact_dw(grs, lambda r: -int(r["af_ppb"]))[0] for grs in gs.values())
        if len(crs) == rec["n"] and tw == rec["wg_tot2"] and ww_pl == rec["wg_dw_plddt"] and ww_af == rec["wg_dw_af"]:
            matched_coh += 1
        else:
            fails += 1
    print("POSCTRL_6BLIND_COHORTS: matched=" + str(matched_coh) + " total=" + str(len(ref)))

    # POSCTRL 2: Zero-fit Study 25 replication (0.9551 Unsup, 0.9061 BuriedB62, HSE-up > HSE-dn in PDB1)
    r1 = rk2_list([-int(r["af_ppb"]) for r in s25_rows])
    r2 = rk2_list([int(r["buried_b62"]) for r in s25_rows])
    r3 = rk2_list([int(r["lig8"]) for r in s25_rows])
    for i, r in enumerate(s25_rows):
        r["unsup"] = r1[i] + r2[i] + r3[i]
    s25_g = defaultdict(list)
    for r in s25_rows:
        s25_g[r["gene"]].append(r)

    s25_tot = sum(exact_dw(grs, lambda r: int(r["unsup"]))[1] for grs in s25_g.values())
    s25_un = sum(exact_dw(grs, lambda r: int(r["unsup"]))[0] for grs in s25_g.values())
    s25_bb = sum(exact_dw(grs, lambda r: int(r["buried_b62"]))[0] for grs in s25_g.values())
    s25_af = sum(exact_dw(grs, lambda r: -int(r["af_ppb"]))[0] for grs in s25_g.values())
    s25_nb = sum(exact_dw(grs, lambda r: int(r["nb10"]))[0] for grs in s25_g.values())
    s25_pdb_up = sum(exact_dw([x for x in grs if x["in_any_pdb"] == "1"], lambda r: int(r["hse_up"]))[0] for grs in s25_g.values())
    s25_pdb_dn = sum(exact_dw([x for x in grs if x["in_any_pdb"] == "1"], lambda r: int(r["hse_dn"]))[0] for grs in s25_g.values())
    s25_pdb_pl = sum(exact_dw([x for x in grs if x["in_any_pdb"] == "1"], lambda r: int(r["plddt_x100"]))[0] for grs in s25_g.values())
    s25_pdb_tot = sum(exact_dw([x for x in grs if x["in_any_pdb"] == "1"], lambda r: int(r["hse_up"]))[1] for grs in s25_g.values())

    ok_s25 = (
        s25_tot == 59508 and s25_un == 56838 and s25_bb == 53921 and s25_af == 53166 and s25_nb == 49887
        and s25_pdb_tot == 9540 and s25_pdb_up == 7377 and s25_pdb_dn == 4888 and s25_pdb_pl == 4557
        and Fraction(s25_un, s25_tot) > Fraction(955, 1000)
        and Fraction(s25_bb, s25_tot) > Fraction(906, 1000)
        and s25_pdb_up > s25_pdb_dn and s25_pdb_dn > s25_pdb_pl
    )
    if not ok_s25:
        fails += 1
    print("POSCTRL_STUDY25_BLIND: ok=" + str(ok_s25) + " unsup=" + str(s25_un) + ":59508 bb=" + str(s25_bb) + ":59508 hse_up=" + str(s25_pdb_up) + ":9540")

    # NEGCTRL: (a) 0x1 blind pLDDT inversion (< 0.15), (b) Study 25 |dChg| < 0.59, (c) Study 25 PDB1 pLDDT < 0.48,
    # (d) exact label flip y -> 1-y complement on Study 25 unsup
    c01_tot = sum(r["c01"] for r in ref)
    pl01_tot = sum(r["pl01"] for r in ref)
    s25_dc = sum(exact_dw(grs, lambda r: int(r["dchg"]))[0] for grs in s25_g.values())
    flip_s25 = sum(exact_dw(grs, lambda r: int(r["unsup"]), flip=True)[0] for grs in s25_g.values())

    ok_neg = (
        c01_tot == 15614 and pl01_tot == 2246
        and Fraction(pl01_tot, c01_tot) < Fraction(15, 100)
        and Fraction(s25_pdb_pl, s25_pdb_tot) < Fraction(48, 100)
        and s25_dc == 34756 and Fraction(s25_dc, s25_tot) < Fraction(59, 100)
        and flip_s25 + s25_un == s25_tot
    )
    if not ok_neg:
        fails += 1
    print("NEGCTRL_COLLIDER_AND_FLIP: ok=" + str(ok_neg) + " pl01=" + str(pl01_tot) + ":15614 s25_dc=" + str(s25_dc) + " flip_s25=" + str(flip_s25))

    status = "PASS" if fails == 0 else "FAIL"
    print("PY_VERIFY_STATUS=" + status + " checks=5_5 failures=" + str(fails))
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
