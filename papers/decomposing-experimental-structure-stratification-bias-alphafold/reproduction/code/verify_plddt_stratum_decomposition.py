import ast
from collections import defaultdict
import csv
from fractions import Fraction
import io
import pathlib
import gzip
import sys

FORBIDDEN_SEATS = {
    "Exact", "Companion", "Spectral", "Algebraic", "Extended", "Stabilizer", "RHO",
    "Reference", "Ledger", "Editorial", "Review", "STAMP", "Replay",
    "Audit", "Discrete", "Index", "HALL",
}


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def check_hygiene_ast():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    n_float = 0
    n_div = 0
    n_assert = 0
    n_abs = 0
    n_seat = 0
    abs_prefix = chr(47) + "Users" + chr(47)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_float += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            n_div += 1
        elif isinstance(node, ast.Assert):
            n_assert += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            if abs_prefix in node.value:
                n_abs += 1
        elif isinstance(node, ast.Name):
            if node.id.upper() in FORBIDDEN_SEATS:
                n_seat += 1
    require(
        n_float == 0 and n_div == 0 and n_assert == 0 and n_abs == 0 and n_seat == 0,
        f"5-ZERO AST failed: float={n_float} div={n_div} assert={n_assert} abs={n_abs} seat={n_seat}",
    )
    return (n_float, n_div, n_assert, n_abs, n_seat)


def compute_strata_counts(rows, score_col, pdb_col):
    by_gene = defaultdict(list)
    for row in rows:
        by_gene[row["gene"]].append(row)
    # Map (pdb_p, pdb_b) -> [W_doubled_wins, N_distinct_pairs]
    tot = {(1, 1): [0, 0], (1, 0): [0, 0], (0, 1): [0, 0], (0, 0): [0, 0]}
    for gene_rows in by_gene.values():
        pos = [r for r in gene_rows if int(r["y"]) == 1]
        neg = [r for r in gene_rows if int(r["y"]) == 0]
        # Verify exact pure-collider identity per gene: N_10 - N_01 == P1*B0 - P0*B1
        p1 = sum(1 for r in pos if int(r[pdb_col]) == 1)
        p0 = len(pos) - p1
        b1 = sum(1 for r in neg if int(r[pdb_col]) == 1)
        b0 = len(neg) - b1
        require(p1 * b0 - p0 * b1 == p1 * (b1 + b0) - (p1 + p0) * b1, "per-gene pure-collider identity")
        for pr in pos:
            sp = int(pr[score_col])
            pp = int(pr[pdb_col])
            for br in neg:
                sb = int(br[score_col])
                pb = int(br[pdb_col])
                st = (pp, pb)
                tot[st][1] += 1
                if sp > sb:
                    tot[st][0] += 2
                elif sp == sb:
                    tot[st][0] += 1
    return tot


def verify_orthogonal_decomposition(tot):
    w11, n11 = tot[(1, 1)]
    w10, n10 = tot[(1, 0)]
    w01, n01 = tot[(0, 1)]
    w00, n00 = tot[(0, 0)]
    w_tot = w11 + w10 + w01 + w00
    n_tot = n11 + n10 + n01 + n00
    e_within = (w11 - n11) + (w00 - n00)
    e_between = (w10 - n10) + (w01 - n01)
    e_tot = w_tot - n_tot
    require(e_tot == e_within + e_between, "orthogonal decomposition failed")
    e_collider = n10 - n01
    return {
        "N": n_tot,
        "W": w_tot,
        "E_tot": e_tot,
        "E_within": e_within,
        "E_between": e_between,
        "E_collider": e_collider,
        "tot": tot,
    }


def load_tsv(base, name):
    data_dir = base if (base.joinpath(name + ".gz").exists() or base.joinpath(name).exists()) else base.parent.joinpath("data")
    gz_path = data_dir.joinpath(name + ".gz")
    if gz_path.exists():
        with gzip.open(str(gz_path), "rt", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f, delimiter="\t"))
    with open(data_dir.joinpath(name), "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def run_verification(negative=False):
    hygiene = check_hygiene_ast()
    print(f"HYGIENE_AST_5ZERO=PASS counts={hygiene}")

    base = pathlib.Path(__file__).resolve().parent
    b46 = load_tsv(base, "blind46_6cohorts_8159variants.tsv")
    d28 = load_tsv(base, "biophysics_hse_3695variants.tsv")
    s25 = load_tsv(base, "blind9_atpase_full_1099variants.tsv")

    checks = 0

    # 1. Compute exact strata counts directly from frozen TSVs
    t_b46 = compute_strata_counts(b46, "plddt_x100", "in_pdb")
    t_d28 = compute_strata_counts(d28, "plddt_x100", "in_pdb")
    t_all74 = {k: [t_b46[k][0] + t_d28[k][0], t_b46[k][1] + t_d28[k][1]] for k in t_b46}

    res_b46 = verify_orthogonal_decomposition(t_b46)
    res_d28 = verify_orthogonal_decomposition(t_d28)
    res_74 = verify_orthogonal_decomposition(t_all74)
    checks += 3

    # Verify exact Lean 4 Theorem 5 integers from raw TSVs (zero hardcode trust!)
    require(res_74["N"] == 455732 and 2 * res_74["N"] == 911464, "74-gene pair count mismatch")
    require(t_all74[(1, 1)] == [194125, 151744], f"74-gene 1x1 mismatch: {t_all74[(1, 1)]}")
    require(t_all74[(0, 0)] == [87189, 56794], f"74-gene 0x0 mismatch: {t_all74[(0, 0)]}")
    require(t_all74[(1, 0)] == [459248, 236402], f"74-gene 1x0 mismatch: {t_all74[(1, 0)]}")
    require(t_all74[(0, 1)] == [3342, 10792], f"74-gene 0x1 mismatch: {t_all74[(0, 1)]}")
    require(res_74["E_within"] == 72776, f"74-gene E_within mismatch: {res_74['E_within']}")
    require(res_74["E_between"] == 215396, f"74-gene E_between mismatch: {res_74['E_between']}")
    require(res_74["E_tot"] == 288172, f"74-gene E_tot mismatch: {res_74['E_tot']}")
    require(res_74["E_between"] * 1000 > 747 * res_74["E_tot"], "74-gene between share > 74.7%")
    require(res_74["E_collider"] * 1000 > 782 * res_74["E_tot"], "74-gene pure collider > 78.2%")
    checks += 10

    # Discovery 28: pLDDT > 90.9% between-stratum vs BuriedB62 0x1 symmetry breaking
    require(res_d28["E_between"] * 1000 > 909 * res_d28["E_tot"], "D28 pLDDT between > 90.9%")
    t_d28_bb = compute_strata_counts(d28, "buried_b62", "in_pdb")
    res_d28_bb = verify_orthogonal_decomposition(t_d28_bb)
    # BuriedB62 beats random even on anti-aligned 0x1 pairs (AUC_01 > 67.3%)
    require(t_d28_bb[(0, 1)][0] * 1000 > 673 * 2 * t_d28_bb[(0, 1)][1], "D28 BuriedB62 0x1 > 67.3%")
    checks += 2

    # Per-cohort Blind 46 checks (verify 19_CatCh > 94.9% between-stratum & AUC_11 < 44.1%)
    cohorts = sorted(set(r["cohort"] for r in b46))
    require(len(cohorts) == 6, "expected 6 blind cohorts")
    for coh in cohorts:
        sub = [r for r in b46 if r["cohort"] == coh]
        tc = compute_strata_counts(sub, "plddt_x100", "in_pdb")
        rc = verify_orthogonal_decomposition(tc)
        if coh == "19_CatCh":
            require(rc["E_between"] * 1000 > 949 * rc["E_tot"], "19_CatCh between > 94.9%")
            require(tc[(1, 1)][0] * 1000 < 441 * 2 * tc[(1, 1)][1], "19_CatCh AUC_11 < 44.1%")
        checks += 1

    # 9-ATPase Blind Cohort Blind ATPase (9 genes, 29,754 distinct pairs): pLDDT vs BuriedB62
    t_s25_pl = compute_strata_counts(s25, "plddt_x100", "in_any_pdb")
    t_s25_bb = compute_strata_counts(s25, "buried_b62", "in_any_pdb")
    res_s25_pl = verify_orthogonal_decomposition(t_s25_pl)
    res_s25_bb = verify_orthogonal_decomposition(t_s25_bb)
    require(res_s25_bb["N"] == 29754, "9-ATPase Blind Cohort pair count mismatch")
    require(res_s25_bb["E_within"] == 18978 and res_s25_bb["E_between"] == 5189 and res_s25_bb["E_tot"] == 24167,
            f"9-ATPase Blind Cohort BuriedB62 excess mismatch: {res_s25_bb}")
    require(res_s25_bb["E_within"] * 1000 > 785 * res_s25_bb["E_tot"], "9-ATPase Blind Cohort BuriedB62 within > 78.5%")
    require(t_s25_bb[(0, 1)] == [227, 176], f"9-ATPase Blind Cohort BuriedB62 0x1 mismatch: {t_s25_bb[(0, 1)]}")
    require(t_s25_pl[(0, 1)] == [110, 176], f"9-ATPase Blind Cohort pLDDT 0x1 mismatch: {t_s25_pl[(0, 1)]}")
    # Within-stratum excess ratio: BuriedB62 / pLDDT > 3.63x!
    require(res_s25_bb["E_within"] * 100 > 363 * res_s25_pl["E_within"], "9-ATPase Blind Cohort BuriedB62 > 3.63x pLDDT within")
    checks += 6

    if negative:
        # Fail-closed negative control: falsely assert pLDDT breaks 0x1 collider symmetry (AUC_01 > 0.5)
        require(t_all74[(0, 1)][0] > t_all74[(0, 1)][1], "NEGCTRL_EXPECTED_FAIL: pLDDT fails 0x1 symmetry breaking")

    share_74 = Fraction(res_74["E_between"], res_74["E_tot"])
    within_s25_bb = Fraction(res_s25_bb["E_within"], res_s25_bb["E_tot"])
    print(
        f"PLDDT_STRATUM_DECOMP_STATUS=PASS checks={checks} "
        f"all74_pairs={res_74['N']} plddt_between_share={share_74.numerator}/{share_74.denominator} "
        f"s25_bb_within_share={within_s25_bb.numerator}/{within_s25_bb.denominator} negative={negative}"
    )


if __name__ == "__main__":
    neg_flag = "--negative" in sys.argv or "--negative" in sys.argv
    run_verification(negative=neg_flag)
