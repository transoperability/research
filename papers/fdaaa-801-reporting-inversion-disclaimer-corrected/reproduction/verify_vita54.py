# exact-integer Pure Python Dual-Mode Verifier for VITA-54 (EMPIRICA)
# Zero floats, zero /, zero //, zero /=, zero //=, zero assert, zero eval/exec/compile.

from pathlib import Path
import sys


def rate_gt(a, b, c, d):
    return (a * d) > (c * b)


def _strip_comments_and_strings(src):
    out = []
    i = 0
    n = len(src)
    while i < n:
        ch = src[i]
        if ch == "#":
            while i < n and src[i] != "\n":
                i += 1
            continue
        if ch in ("'", '"'):
            quote = ch
            if src[i:i + 3] == quote * 3:
                end = quote * 3
                i += 3
                while i < n and src[i:i + 3] != end:
                    if src[i] == "\\":
                        i += 2
                    else:
                        i += 1
                i += 3
            else:
                i += 1
                while i < n and src[i] != quote:
                    if src[i] == "\\":
                        i += 2
                    else:
                        i += 1
                i += 1
            out.append(" ")
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _scan_identifiers_and_ops(code, count_floordiv):
    div_ops = 0
    asserts = 0
    float_lits = 0
    i = 0
    n = len(code)
    tokens = []
    while i < n:
        ch = code[i]
        if ch == "/":
            if i + 1 < n and code[i + 1] == "/":
                if count_floordiv:
                    div_ops += 1
                i += 2
                if i < n and code[i] == "=":
                    i += 1
                continue
            div_ops += 1
            i += 1
            if i < n and code[i] == "=":
                i += 1
            continue
        if ch.isalpha() or ch == "_":
            j = i + 1
            while j < n and (code[j].isalnum() or code[j] == "_"):
                j += 1
            tok = code[i:j]
            k = j
            while k < n and code[k] == " ":
                k += 1
            is_call = (k < n and code[k] == "(")
            tokens.append((tok, is_call))
            if tok == "assert" and not is_call:
                asserts += 1
            i = j
            continue
        if ch.isdigit():
            j = i + 1
            has_dot = False
            has_exp = False
            while j < n and (code[j].isdigit() or code[j] == "_"):
                j += 1
            if j < n and code[j] == ".":
                has_dot = True
                j += 1
                while j < n and (code[j].isdigit() or code[j] == "_"):
                    j += 1
            if j < n and code[j] in ("e", "E"):
                has_exp = True
                j += 1
                if j < n and code[j] in ("+", "-"):
                    j += 1
                while j < n and (code[j].isdigit() or code[j] == "_"):
                    j += 1
            if has_dot or has_exp:
                float_lits += 1
            i = j
            continue
        i += 1
    return div_ops, asserts, float_lits, tokens


def check_static_hygiene(script_path):
    with open(script_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    code = _strip_comments_and_strings(src)
    div_ops, asserts, float_lits, tokens = _scan_identifiers_and_ops(code, True)
    forbidden = ("float", "eval", "exec", "compile")
    dyn_exec = sum(1 for tok, is_call in tokens if is_call and tok in forbidden)
    clean = (div_ops == 0 and asserts == 0 and float_lits == 0 and dyn_exec == 0)
    return clean, div_ops, asserts, float_lits, dyn_exec


def load_tsv(path):
    rows = []
    int_cols = {
        "has_res", "has_us", "is_covid", "is_onc", "is_child", "is_bio_iv", "is_rand", "enroll",
        "why_nonempty", "w_accrual", "w_efficacy", "w_saf_naive", "w_saf_clean", "w_business"
    }
    with open(path, "r", encoding="utf-8") as fh:
        hdr = fh.readline().rstrip("\r\n").split("\t")
        for line in fh:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) != len(hdr):
                return None
            rec = {}
            for i in range(len(hdr)):
                col = hdr[i]
                rec[col] = int(parts[i]) if col in int_cols else parts[i]
            rows.append(rec)
    return rows


def main():
    if sys.argv[1:]:
        print("usage: verify_vita54.py", file=sys.stderr)
        sys.exit(2)
    script_dir = str(Path(__file__).resolve().parent)
    tsv_path = str(Path(script_dir).joinpath("vita54_ct_census_19734.tsv"))

    clean, d_cnt, a_cnt, f_cnt, x_cnt = check_static_hygiene(str(Path(__file__).resolve()))
    print("HYGIENE_SCAN_STATIC PASS=%s div=%d assert=%d real=%d dyn=%d" % (clean, d_cnt, a_cnt, f_cnt, x_cnt))
    if not clean:
        sys.exit(1)


    rows = load_tsv(tsv_path)
    if rows is None:
        print("DATA_LOAD_FAIL")
        sys.exit(1)

    by_id = {r["nct_id"]: r for r in rows}
    positive_check_ok = (
        len(rows) == 19734
        and by_id["NCT04625972"]["phase"] == "P3"
        and by_id["NCT04625972"]["has_res"] == 1
        and by_id["NCT04625972"]["enroll"] == 1131
        and by_id["NCT02763475"]["phase"] == "P2"
        and by_id["NCT02763475"]["has_us"] == 0
        and by_id["NCT02763475"]["has_res"] == 0
        and by_id["NCT04931667"]["w_saf_naive"] == 1
        and by_id["NCT04931667"]["w_saf_clean"] == 0
        and by_id["NCT02352753"]["w_saf_naive"] == 1
        and by_id["NCT02352753"]["w_saf_clean"] == 1
        and by_id["NCT05780463"]["sponsor_class"] == "NIH"
        and by_id["NCT05780463"]["has_res"] == 1
    )

    def ph_sub(ph):
        return [r for r in rows if r["phase"] == ph]

    def term_cnt(sub):
        return sum(1 for r in sub if r["status"] in ("TERMINATED", "WITHDRAWN"))

    def comp_res(sub):
        c = [r for r in sub if r["status"] == "COMPLETED"]
        return sum(r["has_res"] for r in c), len(c)

    p1, p2, p3, p4 = ph_sub("P1"), ph_sub("P2"), ph_sub("P3"), ph_sub("P4")
    us_p1_r, us_p1_n = comp_res([r for r in p1 if r["has_us"] == 1])
    us_p2_r, us_p2_n = comp_res([r for r in p2 if r["has_us"] == 1])
    nu_p2_r, nu_p2_n = comp_res([r for r in p2 if r["has_us"] == 0])
    us_p3_r, us_p3_n = comp_res([r for r in p3 if r["has_us"] == 1])
    nu_p3_r, nu_p3_n = comp_res([r for r in p3 if r["has_us"] == 0])
    us_p4_r, us_p4_n = comp_res([r for r in p4 if r["has_us"] == 1])
    nu_p4_r, nu_p4_n = comp_res([r for r in p4 if r["has_us"] == 0])

    def sp_p24(sp, us_val):
        return comp_res([r for r in rows if r["phase"] in ("P2", "P3", "P4") and r["sponsor_class"] == sp and r["has_us"] == us_val])

    us_ind_r, us_ind_n = sp_p24("INDUSTRY", 1)
    nu_ind_r, nu_ind_n = sp_p24("INDUSTRY", 0)
    us_oth_r, us_oth_n = sp_p24("OTHER", 1)
    nu_oth_r, nu_oth_n = sp_p24("OTHER", 0)
    us_nih_r, us_nih_n = sp_p24("NIH", 1)

    w1 = [r for r in p1 if r["status"] in ("TERMINATED", "WITHDRAWN") and r["why_nonempty"] == 1]
    w3 = [r for r in p3 if r["status"] in ("TERMINATED", "WITHDRAWN") and r["why_nonempty"] == 1]
    w_ind = [r for r in rows if r["sponsor_class"] == "INDUSTRY" and r["status"] in ("TERMINATED", "WITHDRAWN") and r["why_nonempty"] == 1]
    w_oth = [r for r in rows if r["sponsor_class"] == "OTHER" and r["status"] in ("TERMINATED", "WITHDRAWN") and r["why_nonempty"] == 1]
    w_nih = [r for r in rows if r["sponsor_class"] == "NIH" and r["status"] in ("TERMINATED", "WITHDRAWN") and r["why_nonempty"] == 1]

    saf_naive_all = sum(r["w_saf_naive"] for r in rows)
    saf_clean_all = sum(r["w_saf_clean"] for r in rows)
    sn3 = sum(r["w_saf_naive"] for r in w3)
    sc3 = sum(r["w_saf_clean"] for r in w3)

    nc23 = [r for r in rows if r["is_covid"] == 0 and r["phase"] in ("P2", "P3")]
    onc = [r for r in nc23 if r["is_onc"] == 1]
    oth = [r for r in nc23 if r["is_onc"] == 0]
    rnd = [r for r in nc23 if r["is_rand"] == 1]
    nrnd = [r for r in nc23 if r["is_rand"] == 0]
    chd = [r for r in nc23 if r["is_child"] == 1]
    adl = [r for r in nc23 if r["is_child"] == 0]
    bio = [r for r in nc23 if r["is_bio_iv"] == 1]
    drg = [r for r in nc23 if r["is_bio_iv"] == 0]

    chd_r, chd_c = comp_res(chd)
    adl_r, adl_c = comp_res(adl)
    bio_r, bio_c = comp_res(bio)
    drg_r, drg_c = comp_res(drg)

    checks = [
        len(rows) == 19734,
        positive_check_ok,
        rate_gt(us_p2_r, us_p2_n, 3 * us_p1_r, us_p1_n),
        rate_gt(us_p2_r, us_p2_n, 4 * nu_p2_r, nu_p2_n),
        rate_gt(us_p3_r, us_p3_n, 4 * nu_p3_r, nu_p3_n),
        rate_gt(us_p4_r, us_p4_n, 8 * nu_p4_r, nu_p4_n),
        rate_gt(us_oth_r, us_oth_n, 10 * nu_oth_r, nu_oth_n),
        rate_gt(nu_ind_r, nu_ind_n, 4 * nu_oth_r, nu_oth_n),
        rate_gt(us_nih_r, us_nih_n, us_ind_r, us_ind_n),
        rate_gt(term_cnt(p2), len(p2), term_cnt(p1), len(p1)),
        rate_gt(term_cnt(p2), len(p2), term_cnt(p3), len(p3)),
        rate_gt(term_cnt(p2), len(p2), term_cnt(p4), len(p4)),
        (2 * saf_clean_all) < saf_naive_all,
        (2 * sc3) < sn3,
        rate_gt(100 * sum(r["w_efficacy"] for r in w3), len(w3), 399 * sum(r["w_efficacy"] for r in w1), len(w1)),
        rate_gt(sum(r["w_business"] for r in w1), len(w1), sum(r["w_business"] for r in w3), len(w3)),
        rate_gt(sum(r["w_accrual"] for r in w_oth), len(w_oth), 2 * sum(r["w_accrual"] for r in w_ind), len(w_ind)),
        rate_gt(sum(r["w_accrual"] for r in w_nih), len(w_nih), 2 * sum(r["w_accrual"] for r in w_ind), len(w_ind)),
        rate_gt(sum(r["w_efficacy"] for r in w_ind), len(w_ind), 2 * sum(r["w_efficacy"] for r in w_oth), len(w_oth)),
        rate_gt(term_cnt(onc), len(onc), term_cnt(oth), len(oth)),
        rate_gt(term_cnt(nrnd), len(nrnd), term_cnt(rnd), len(rnd)),
        rate_gt(term_cnt(adl), len(adl), term_cnt(chd), len(chd)),
        rate_gt(chd_r, chd_c, adl_r, adl_c),
        rate_gt(bio_r, bio_c, drg_r, drg_c),
    ]

    neg_nu_oth_gt_ind = not rate_gt(nu_oth_r, nu_oth_n, nu_ind_r, nu_ind_n)
    neg_p1_gt_p2_term = not rate_gt(term_cnt(p1), len(p1), term_cnt(p2), len(p2))
    neg_chd_gt_adl_term = not rate_gt(term_cnt(chd), len(chd), term_cnt(adl), len(adl))
    checks.extend([neg_nu_oth_gt_ind, neg_p1_gt_p2_term, neg_chd_gt_adl_term])

    passed = sum(1 for c in checks if c)
    total = len(checks)
    print("PY_POSITIVE_CHECK=%s TOTAL=%d" % (positive_check_ok, len(rows)))
    print("PY_FDAAA US24_OTH=(%d/%d) NU24_OTH=(%d/%d) NU24_IND=(%d/%d) US24_IND=(%d/%d) US24_NIH=(%d/%d)" % (
        us_oth_r, us_oth_n, nu_oth_r, nu_oth_n, nu_ind_r, nu_ind_n, us_ind_r, us_ind_n, us_nih_r, us_nih_n
    ))
    print("PY_TERM P1=(%d/%d) P2=(%d/%d) P3=(%d/%d) P4=(%d/%d) SAF=(naive=%d,clean=%d)" % (
        term_cnt(p1), len(p1), term_cnt(p2), len(p2), term_cnt(p3), len(p3), term_cnt(p4), len(p4),
        saf_naive_all, saf_clean_all
    ))
    print("PY_NC23 ONC=(%d/%d) OTH=(%d/%d) RAND=(%d/%d) NONR=(%d/%d) CHILD=(%d/%d,res=%d/%d) ADULT=(%d/%d,res=%d/%d) BIO=(%d/%d) DRUG=(%d/%d)" % (
        term_cnt(onc), len(onc), term_cnt(oth), len(oth), term_cnt(rnd), len(rnd), term_cnt(nrnd), len(nrnd),
        term_cnt(chd), len(chd), chd_r, chd_c, term_cnt(adl), len(adl), adl_r, adl_c, bio_r, bio_c, drg_r, drg_c
    ))
    print("PY_NEGATIVE_CHECK NU_OTH_GT_IND=%s P1_GT_P2=%s CHD_GT_ADL=%s" % (
        neg_nu_oth_gt_ind, neg_p1_gt_p2_term, neg_chd_gt_adl_term
    ))
    status = "PASS" if passed == total else "FAIL"
    print("PY_VERIFY_STATUS=%s checks=%d_%d" % (status, passed, total))
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
