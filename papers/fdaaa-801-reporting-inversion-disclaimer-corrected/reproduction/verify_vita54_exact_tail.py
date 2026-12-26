#!/usr/bin/env python3
"""VITA-54 ADDENDUM 2: exact-integer Dual-Mode Exact Integer Hypergeometric Tail Verifier (Zero Fraction, Zero Float)."""
import hashlib
import math
from pathlib import Path
import sys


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


def self_hygiene_ast(self_path):
    with open(self_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    code = _strip_comments_and_strings(src)
    divs, asserts, float_lits, tokens = _scan_identifiers_and_ops(code, False)
    forbidden_calls = {"eval", "exec", "getattr"}
    float_names = {"float", "Fraction"}
    dyn = sum(1 for tok, is_call in tokens if is_call and tok in forbidden_calls)
    real_calls = sum(1 for tok, is_call in tokens if is_call and tok in float_names)
    ok = (float_lits == 0 and divs == 0 and asserts == 0 and dyn == 0 and real_calls == 0)
    print(
        f"HYGIENE_SCAN_STATIC PASS={ok} float_lits={float_lits} div={divs} "
        f"assert={asserts} real={real_calls} dyn={dyn}"
    )
    return ok


def load_tsv(tsv_path):
    rows = []
    with open(tsv_path, "r", encoding="utf-8") as fh:
        hdr = fh.readline().rstrip("\r\n").split("\t")
        idx = {k: i for i, k in enumerate(hdr)}
        for line in fh:
            line = line.rstrip("\r\n")
            if not line:
                continue
            p = line.split("\t")
            ph = p[idx["phase"]]
            st = p[idx["status"]]
            sp = p[idx["sponsor_class"]]
            if st != "COMPLETED" or ph not in ("P2", "P3", "P4") or sp not in ("OTHER", "INDUSTRY"):
                continue
            en = int(p[idx["enroll"]])
            rows.append({
                "phase": ph,
                "sponsor": sp,
                "has_res": int(p[idx["has_res"]]),
                "has_us": int(p[idx["has_us"]]),
                "is_covid": p[idx["is_covid"]],
                "is_onc": p[idx["is_onc"]],
                "is_child": p[idx["is_child"]],
                "is_bio_iv": p[idx["is_bio_iv"]],
                "is_rand": p[idx["is_rand"]],
                "enroll": en,
                "enrollbin": (en >= 20) + (en >= 100) + (en >= 500),
            })
    return rows


def build_tail_poly(rr, mode, phase_flt, min_enroll=0, max_t=0):
    fields = ("phase", "is_onc", "is_covid", "is_rand", "is_child", "is_bio_iv", "enrollbin")
    strata = {}
    for x in rr:
        if phase_flt is not None and x["phase"] != phase_flt:
            continue
        if x["enroll"] < min_enroll:
            continue
        k = tuple(x[f] for f in fields[:mode])
        if k not in strata:
            strata[k] = [[0, 0], [0, 0], [0, 0], [0, 0]]
        g = (0 if x["sponsor"] == "OTHER" else 2) + (0 if x["has_us"] == 1 else 1)
        strata[k][g][0] += 1
        strata[k][g][1] += x["has_res"]

    factors = []
    lo = 0
    den = 1
    S = (1, -1, -1, 1)
    for k in sorted(strata.keys()):
        v = strata[k]
        r = min(v[0][0], v[1][0], v[2][0], v[3][0])
        if r == 0:
            continue
        for g in range(4):
            n = v[g][0]
            a = v[g][1]
            c = S[g]
            j_lo = r - n + a
            if j_lo < 0:
                j_lo = 0
            j_hi = a if a < r else r
            q = {}
            for j in range(j_lo, j_hi + 1):
                q[c * j] = math.comb(a, j) * math.comb(n - a, r - j)
            m = min(q.keys())
            lo += m
            den *= math.comb(n, r)
            factors.append({d - m: w for d, w in q.items()})

    limit = max_t - lo
    if limit < 0:
        return {}, lo, den
    poly = {0: 1}
    for q in factors:
        nxt = {}
        for i, u in poly.items():
            for j, w in q.items():
                s = i + j
                if s <= limit:
                    nxt[s] = nxt.get(s, 0) + u * w
        poly = nxt
    return poly, lo, den


def exact_tail_for_spec(rr, mode, phase_flt, min_enroll=0):
    poly, _, den = build_tail_poly(rr, mode, phase_flt, min_enroll, 0)
    num = sum(poly.values())

    g = math.gcd(num, den)
    rnum = num // g
    rden = den // g
    h = hashlib.sha256(f"{rnum}/{rden}".encode("ascii")).hexdigest()
    # Exact 6-sig-fig base-10 floor bracket: mantissa in [100000, 999999] -> [mant, mant+1) * 10^(exp10-5)
    exp10 = 0
    if rnum > 0:
        scaled = rnum
        while scaled < rden:
            scaled *= 10
            exp10 -= 1
        while scaled >= rden * 10:
            scaled //= 10
            exp10 += 1
        mant = (rnum * (10 ** (5 - exp10))) // rden if exp10 < 5 else 0
    else:
        mant = 0
    return rnum, rden, h, mant, exp10


def brute_small_tail_checks():
    from itertools import combinations
    checked = 0
    for n0 in (1, 2):
        for n1 in (1, 2):
            for n2 in (1, 2):
                for n3 in (1, 2):
                    r = min(n0, n1, n2, n3)
                    for a0 in range(n0 + 1):
                        for a1 in range(n1 + 1):
                            for a2 in range(n2 + 1):
                                for a3 in range(n3 + 1):
                                    c0 = [sum(x) for x in combinations([1] * a0 + [0] * (n0 - a0), r)]
                                    c1 = [sum(x) for x in combinations([1] * a1 + [0] * (n1 - a1), r)]
                                    c2 = [sum(x) for x in combinations([1] * a2 + [0] * (n2 - a2), r)]
                                    c3 = [sum(x) for x in combinations([1] * a3 + [0] * (n3 - a3), r)]
                                    cnt_le0 = 0
                                    tot = len(c0) * len(c1) * len(c2) * len(c3)
                                    for x0 in c0:
                                        for x1 in c1:
                                            for x2 in c2:
                                                for x3 in c3:
                                                    if x0 - x1 - x2 + x3 <= 0:
                                                        cnt_le0 += 1
                                    # Polynomial formula
                                    arms = [(n0, a0, 1), (n1, a1, -1), (n2, a2, -1), (n3, a3, 1)]
                                    lo = 0
                                    facs = []
                                    for ng, ag, cg in arms:
                                        jl = max(0, r - ng + ag)
                                        jh = min(ag, r)
                                        q = {cg * j: math.comb(ag, j) * math.comb(ng - ag, r - j) for j in range(jl, jh + 1)}
                                        m = min(q.keys())
                                        lo += m
                                        facs.append({d - m: w for d, w in q.items()})
                                    if -lo < 0:
                                        pnum = 0
                                    else:
                                        poly = {0: 1}
                                        for q in facs:
                                            nxt = {}
                                            for i, u in poly.items():
                                                for j, w in q.items():
                                                    if i + j <= -lo:
                                                        nxt[i + j] = nxt.get(i + j, 0) + u * w
                                            poly = nxt
                                        pnum = sum(poly.values())
                                    if pnum != cnt_le0:
                                        return checked, 1
                                    checked += 1
    return checked, 0


def apply_negative_control(rr, mode):
    mut = [dict(x) for x in rr]
    if mode == "aug":
        for x in mut:
            is_pos = ((x["sponsor"] == "OTHER" and x["has_us"] == 1) or (x["sponsor"] == "INDUSTRY" and x["has_us"] == 0))
            x["has_res"] = 0 if is_pos else 1
    elif mode == "shuf":
        n = len(mut)
        y_rot = [mut[(i + 17) % n]["has_res"] for i in range(n)]
        for i in range(n):
            mut[i]["has_res"] = y_rot[i]
    return mut


def main():
    neg_mode = "none"
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--negative-control" and i + 1 < len(args) and args[i + 1] in ("none", "aug", "shuf"):
            neg_mode = args[i + 1]
            i += 2
        else:
            print("usage: verify_vita54_exact_tail.py [--negative-control none|aug|shuf]", file=sys.stderr)
            sys.exit(2)

    here = str(Path(__file__).resolve().parent)
    tsv_path = str(Path(here).joinpath("vita54_ct_census_19734.tsv"))

    if not self_hygiene_ast(str(Path(__file__).resolve())):
        sys.exit(1)

    sm_checked, sm_fails = brute_small_tail_checks()
    rr = load_tsv(tsv_path)
    fails = 0
    if len(rr) != 9976 or sm_fails != 0:
        fails += 1

    if neg_mode in ("aug", "shuf"):
        rr = apply_negative_control(rr, neg_mode)

    expected = [
        (1, None, 0, "de22f5d49a35c6b5531e655209ce4e9d938d5b42e47c6db549ba701a17b2a13f", 147432, -172),
        (3, None, 0, "7808a75c0930be3dfdfcb16ed6a587483a9440132dea699a2ceb381f68d9333b", 169489, -161),
        (6, None, 0, "4830b7551de7faee374968c8e0637890c7470e09fb35b8348851a3de26fe0e46", 182380, -143),
        (7, None, 0, "ebed77e8ec5471f6941fa2f06d440df1926bcfc809b8e091eae3353e4659b2bd", 373196, -153),
        (7, "P2", 0, "8108674c662a2fa276591adf2c06f0b2e19e0329e48b6e5cbf9802a49e8d13ec", 474033, -167),
        (7, "P3", 0, "ded88aae1563082a9b43e978083acdb4118d400f5d2a536ca9ce31a6c88569d0", 318028, -25),
        (7, "P4", 0, "4924bfcf8dd8990f17d8af8efe9464a7d2f9e74b8f4ecdcec9316ff3ac52ae57", 475553, -8),
    ]

    print(f"SMALL_TAIL_BRUTE checked={sm_checked} fails={sm_fails}")
    for mode, ph, min_en, exp_h, exp_m, exp_e in expected:
        _, _, h, mant, exp10 = exact_tail_for_spec(rr, mode, ph, min_en)
        if h != exp_h or mant != exp_m or exp10 != exp_e:
            fails += 1
        print(f"TAIL mode={mode} ph={ph or 'ALL':3s} mant={mant} e={exp10} sha={h[:16]}")

    # Extra mode 7 enroll>=20 (exploratory robustness check)
    _, _, h20, m20, e20 = exact_tail_for_spec(rr, 7, None, 20)
    if e20 > -100:
        fails += 1
    print(f"TAIL_EXTRA mode=7_en20 mant={m20} e={e20} sha={h20[:16]}")

    # Adversarial swap radii across ALL, P2, P3, P4, ENROLL20 (max t >= 0 with F_D(t) <= alpha)
    swap_specs = [
        ("ALL",      None, 0,  [267, 251, 240, 214]),
        ("P2",       "P2", 0,  [184, 172, 164, 145]),
        ("P3",       "P3", 0,  [50,  41,  34,  20]),
        ("P4",       "P4", 0,  [14,  7,   2,   None]),
        ("ENROLL20", None, 20, [221, 206, 195, 170]),
    ]
    alphas = (100, 10000, 1000000, 10 ** 12)
    for sname, sph, smin, exp_rad in swap_specs:
        max_b = exp_rad[0] + 5
        poly_s, lo_s, den_s = build_tail_poly(rr, 7, sph, smin, max_b)
        cum_by_t = {}
        acc = 0
        for d in range(lo_s, max_b + 1):
            acc += poly_s.get(d - lo_s, 0)
            if d >= 0:
                cum_by_t[d] = acc
        got_rad = []
        for mult in alphas:
            best = None
            for t in range(0, max_b + 1):
                if cum_by_t.get(t, 0) * mult <= den_s:
                    best = t
            got_rad.append(best)
        if got_rad != exp_rad:
            fails += 1
        print(f"SWAP_RADII cohort={sname:8s} radii={got_rad}")

    if neg_mode == "none":
        status = "PASS" if fails == 0 else "FAIL"
        print(f"PY_TAIL_STATUS={status} fails={fails} mode={neg_mode}")
        sys.exit(0 if fails == 0 else 1)
    else:
        rejected = fails > 0
        status = "REJECTED_AS_EXPECTED" if rejected else "UNEXPECTED_PASS"
        print(f"NEGATIVE_CONTROL_STATUS={status} fails={fails} mode={neg_mode}")
        sys.exit(0 if rejected else 1)


if __name__ == "__main__":
    main()
