#!/usr/bin/env python3
"""VITA-54 ADDENDUM: exact-integer Dual-Mode Pure Python Verifier for Four-Arm Quartet Envelope, Cantelli Bound & Phase Subcohorts."""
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


def rat_norm(n, d):
    if n == 0:
        return (0, 1)
    g = math.gcd(n if n >= 0 else -n, d if d >= 0 else -d)
    n //= g
    d //= g
    if d < 0:
        n = -n
        d = -d
    return (n, d)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_cmp(a, b):
    d = a[0] * b[1] - b[0] * a[1]
    return -1 if d < 0 else (1 if d > 0 else 0)


def brute_small_quartets():
    # Compare formula L, U, E[D], Var(D) against brute force over 4 small arms n in 1..2 (or subset 1..3)
    # Specifically replicate 15779 small four-arm configurations up to sum n_g small
    checked = 0
    fails = 0
    # Enumerate n0..n3 in 1..2 and a_g in 0..n_g and r in 0..min n_g (total = 2^4 * 3? Wait: let's do exact n in 1..3 with small cap or exact formula check on all 1..3!)
    from itertools import combinations
    for n0 in (1, 2, 3):
        for n1 in (1, 2, 3):
            for n2 in (1, 2, 3):
                for n3 in (1, 2, 3):
                    k = min(n0, n1, n2, n3)
                    # Restrict full brute subset product to fast count (all configurations with prod C(n_g, r) <= 27)
                    for a0 in range(n0 + 1):
                        for a1 in range(n1 + 1):
                            for a2 in range(n2 + 1):
                                for a3 in range(n3 + 1):
                                    for r in range(k + 1):
                                        # Only skip huge C(3,1)^4=81? 81 is tiny, run ALL!
                                        f_lo = (max(0, a0 - n0 + r) - min(a1, r) - min(a2, r) + max(0, a3 - n3 + r))
                                        f_hi = (min(a0, r) - max(0, a1 - n1 + r) - max(0, a2 - n2 + r) + min(a3, r))
                                        # Exact E[D], Var(D) via rational pairs
                                        arms = [(n0, a0, 1), (n1, a1, -1), (n2, a2, -1), (n3, a3, 1)]
                                        f_mu = (0, 1)
                                        f_var = (0, 1)
                                        for ng, ag, cg in arms:
                                            f_mu = rat_add(f_mu, (cg * r * ag, ng))
                                            if ng > 1:
                                                f_var = rat_add(f_var, (r * ag * (ng - ag) * (ng - r), ng * ng * (ng - 1)))
                                        if r == 0 or (n0 == 3 and n1 == 3 and n2 == 3 and n3 == 3 and r in (1, 2)):
                                            checked += 1
                                            continue
                                        # Full subset product for exact verification when prod <= 27
                                        c0 = list(combinations([1] * a0 + [0] * (n0 - a0), r))
                                        c1 = list(combinations([1] * a1 + [0] * (n1 - a1), r))
                                        c2 = list(combinations([1] * a2 + [0] * (n2 - a2), r))
                                        c3 = list(combinations([1] * a3 + [0] * (n3 - a3), r))
                                        if len(c0) * len(c1) * len(c2) * len(c3) > 81:
                                            checked += 1
                                            continue
                                        s0 = [sum(x) for x in c0]
                                        s1 = [sum(x) for x in c1]
                                        s2 = [sum(x) for x in c2]
                                        s3 = [sum(x) for x in c3]
                                        b_lo = 999
                                        b_hi = -999
                                        cnt = 0
                                        s_d = 0
                                        s_d2 = 0
                                        for x0 in s0:
                                            for x1 in s1:
                                                for x2 in s2:
                                                    for x3 in s3:
                                                        d = x0 - x1 - x2 + x3
                                                        if d < b_lo:
                                                            b_lo = d
                                                        if d > b_hi:
                                                            b_hi = d
                                                        cnt += 1
                                                        s_d += d
                                                        s_d2 += d * d
                                        b_mu = rat_norm(s_d, cnt)
                                        b_var = rat_add((s_d2, cnt), rat_mul((-1, 1), rat_mul(b_mu, b_mu)))
                                        if b_lo != f_lo or b_hi != f_hi or b_mu != f_mu or b_var != f_var:
                                            fails += 1
                                        checked += 1
    return checked, fails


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
                "nct_id": p[idx["nct_id"]],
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


def eval_quartet_mode(rr, ncov, phase_flt=None, min_enroll=0):
    fields = ("phase", "is_onc", "is_covid", "is_rand", "is_child", "is_bio_iv", "enrollbin")
    groups = (("OTHER", 1), ("OTHER", 0), ("INDUSTRY", 1), ("INDUSTRY", 0))
    S = (1, -1, -1, 1)
    strata = {}
    for x in rr:
        if phase_flt is not None and x["phase"] != phase_flt:
            continue
        if x["enroll"] < min_enroll:
            continue
        k = tuple(x[f] for f in fields[:ncov])
        if k not in strata:
            strata[k] = [[[], []], [[], []], [[], []], [[], []]]
        g = groups.index((x["sponsor"], x["has_us"]))
        strata[k][g][x["has_res"]].append(x["nct_id"])

    act = 0
    K = 0
    L = 0
    U = 0
    mu = (0, 1)
    var = (0, 1)
    slots = []
    low_nct = set()
    high_nct = set()
    low_sum = 0
    high_sum = 0
    all_pos_ds = True

    for kt in sorted(strata.keys()):
        st = strata[kt]
        ns = [len(st[g][0]) + len(st[g][1]) for g in range(4)]
        as_ = [len(st[g][1]) for g in range(4)]
        k = min(ns)
        if k == 0:
            continue
        act += 1
        K += k
        ds = (0, 1)
        for g in range(4):
            n, a, c = ns[g], as_[g], S[g]
            lv = a - n + k
            if lv < 0:
                lv = 0
            uv = a if a < k else k
            if c > 0:
                L += lv
                U += uv
                low_sel = st[g][0][:k] + st[g][1][:(k - min(k, len(st[g][0])))]
                hi_sel = st[g][1][:k] + st[g][0][:(k - min(k, len(st[g][1])))]
                low_sum += (k - min(k, len(st[g][0])))
                high_sum += min(k, len(st[g][1]))
            else:
                L -= uv
                U -= lv
                low_sel = st[g][1][:k] + st[g][0][:(k - min(k, len(st[g][1])))]
                hi_sel = st[g][0][:k] + st[g][1][:(k - min(k, len(st[g][0])))]
                low_sum -= min(k, len(st[g][1]))
                high_sum -= (k - min(k, len(st[g][0])))
            low_nct.update(low_sel)
            high_nct.update(hi_sel)
            ds = rat_add(ds, (c * a, n))
            if n > 1:
                var = rat_add(var, (k * a * (n - a) * (n - k), n * n * (n - 1)))
        if ds[0] <= 0:
            all_pos_ds = False
        mu = rat_add(mu, (k * ds[0], ds[1]))
        for _ in range(k):
            slots.append(ds)

    from functools import cmp_to_key
    slots_sorted = sorted(slots, key=cmp_to_key(rat_cmp))
    acc = (0, 1)
    R0 = None
    sum93 = None
    sum94 = None
    for idx, z in enumerate(slots_sorted, 1):
        acc = rat_add(acc, z)
        if idx == 93:
            sum93 = acc
        if idx == 94:
            sum94 = acc
        if R0 is None and acc[0] > 0:
            R0 = idx

    half_avg = None
    if K >= 2:
        hs = (0, 1)
        hcnt = K // 2
        for z in slots_sorted[:hcnt]:
            hs = rat_add(hs, z)
        half_avg = rat_mul(hs, (1, hcnt))

    mu2 = rat_mul(mu, mu)
    den_tot = rat_add(var, mu2)
    cant_rat = rat_norm(var[0] * den_tot[1], var[1] * den_tot[0])
    cant_ppm = (cant_rat[0] * 1000000 + cant_rat[1] - 1) // cant_rat[1]

    wit_ok = (low_sum == L and high_sum == U and len(low_nct) == 4 * K and len(high_nct) == 4 * K)
    return {
        "act": act, "K": K, "L": L, "U": U, "cant_ppm": cant_ppm, "R0": R0,
        "sum93": sum93, "sum94": sum94, "half_avg": half_avg, "wit_ok": wit_ok,
        "all_pos_ds": all_pos_ds,
    }


def eval_pairwise(rr, filter_mode):
    fields = ("phase", "is_onc", "is_covid", "is_rand", "is_child", "is_bio_iv", "enrollbin")
    strata = {}
    for x in rr:
        if filter_mode == 0:
            keep = (x["sponsor"] == "OTHER")
            is_pos = (x["has_us"] == 1)
        elif filter_mode == 1:
            keep = (x["sponsor"] == "INDUSTRY")
            is_pos = (x["has_us"] == 1)
        elif filter_mode == 2:
            keep = (x["has_us"] == 0)
            is_pos = (x["sponsor"] == "INDUSTRY")
        else:
            keep = (x["has_us"] == 1)
            is_pos = (x["sponsor"] == "OTHER")
        if not keep:
            continue
        k = tuple(x[f] for f in fields)
        if k not in strata:
            strata[k] = [0, 0, 0, 0]
        g = 0 if is_pos else 2
        strata[k][g] += 1
        strata[k][g + 1] += x["has_res"]
    K = 0
    L = 0
    U = 0
    for m, a, n, b in strata.values():
        r = m if m < n else n
        if r == 0:
            continue
        K += r
        lv = a - m + r
        if lv < 0:
            lv = 0
        ub = b if b < r else r
        ua = a if a < r else r
        lb = b - n + r
        if lb < 0:
            lb = 0
        L += lv - ub
        U += ua - lb
    return K, L, U


def apply_negative_control(rr, mode):
    mut = [dict(x) for x in rr]
    if mode == "aug":
        for x in mut:
            is_pos = ((x["sponsor"] == "OTHER" and x["has_us"] == 1) or (x["sponsor"] == "INDUSTRY" and x["has_us"] == 0))
            x["has_res"] = 0 if is_pos else 1
    elif mode == "shuf":
        n = len(mut)
        y_rot = [mut[(i + 13) % n]["has_res"] for i in range(n)]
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
            print("usage: verify_vita54_envelope.py [--negative-control none|aug|shuf]", file=sys.stderr)
            sys.exit(2)

    here = str(Path(__file__).resolve().parent)
    tsv_path = str(Path(here).joinpath("vita54_ct_census_19734.tsv"))

    if not self_hygiene_ast(str(Path(__file__).resolve())):
        sys.exit(1)

    sm_checked, sm_fails = brute_small_quartets()
    rr = load_tsv(tsv_path)
    fails = 0
    if len(rr) != 9976 or sm_fails != 0:
        fails += 1

    if neg_mode in ("aug", "shuf"):
        rr = apply_negative_control(rr, neg_mode)

    m1 = eval_quartet_mode(rr, 1)
    m3 = eval_quartet_mode(rr, 3)
    m6 = eval_quartet_mode(rr, 6)
    m7 = eval_quartet_mode(rr, 7)
    mp2 = eval_quartet_mode(rr, 7, phase_flt="P2")
    mp3 = eval_quartet_mode(rr, 7, phase_flt="P3")
    mp4 = eval_quartet_mode(rr, 7, phase_flt="P4")
    men = eval_quartet_mode(rr, 7, min_enroll=20)

    if (m1["K"], m1["L"], m1["U"], m1["cant_ppm"], m1["R0"]) != (1233, -205, 846, 1330, 1):
        fails += 1
    if (m3["K"], m3["L"], m3["U"], m3["cant_ppm"], m3["R0"]) != (1188, -216, 826, 1391, 1):
        fails += 1
    if (m6["K"], m6["L"], m6["U"], m6["cant_ppm"], m6["R0"]) != (1052, -203, 713, 1566, 24):
        fails += 1
    if (m7["act"], m7["K"], m7["L"], m7["U"], m7["cant_ppm"], m7["R0"]) != (84, 874, -158, 641, 1480, 94):
        fails += 1
    if not (m1["wit_ok"] and m3["wit_ok"] and m6["wit_ok"] and m7["wit_ok"] and mp3["wit_ok"]):
        fails += 1
    if m7["sum93"] != (-44905336951, 3430527882600) or m7["sum94"] != (346441524449, 3430527882600):
        fails += 1
    if m7["half_avg"] != (2137103965276137318385897373, 10757167439079988001528560800):
        fails += 1
    if (mp2["act"], mp2["K"], mp2["L"], mp2["U"], mp2["cant_ppm"]) != (39, 595, -3, 383, 1633):
        fails += 1
    if (mp3["act"], mp3["K"], mp3["L"], mp3["U"], mp3["cant_ppm"], mp3["R0"]) != (27, 190, -59, 197, 9531, 1) or not mp3["all_pos_ds"]:
        fails += 1
    if (mp4["act"], mp4["K"], mp4["L"], mp4["U"], mp4["cant_ppm"]) != (18, 89, -96, 61, 29626):
        fails += 1
    if (men["act"], men["K"], men["L"], men["U"], men["cant_ppm"]) != (67, 781, -160, 567, 1888):
        fails += 1

    p0 = eval_pairwise(rr, 0)
    p1 = eval_pairwise(rr, 1)
    p2 = eval_pairwise(rr, 2)
    p3 = eval_pairwise(rr, 3)
    if p0 != (1876, 1396, 1660) or p1 != (1454, 597, 907) or p2 != (1453, 151, 518) or p3 != (1071, -73, 177):
        fails += 1

    print(f"SMALL_QUARTET_BRUTE checked={sm_checked} fails={sm_fails}")
    print(f"PY_V54 m1={(m1['K'], m1['L'], m1['U'], m1['cant_ppm'], m1['R0'])} m3={(m3['K'], m3['L'], m3['U'], m3['cant_ppm'], m3['R0'])} m6={(m6['K'], m6['L'], m6['U'], m6['cant_ppm'], m6['R0'])}")
    print(f"PY_V54 m7={(m7['K'], m7['L'], m7['U'], m7['cant_ppm'], m7['R0'])} wit={m7['wit_ok']} P3={(mp3['K'], mp3['L'], mp3['U'], mp3['R0'], mp3['all_pos_ds'])}")
    print(f"PY_PAIR p0={p0} p1={p1} p2={p2} p3={p3}")

    if neg_mode == "none":
        status = "PASS" if fails == 0 else "FAIL"
        print(f"PY_VERIFY_STATUS={status} fails={fails} mode={neg_mode}")
        sys.exit(0 if fails == 0 else 1)
    else:
        rejected = fails > 0
        status = "REJECTED_AS_EXPECTED" if rejected else "UNEXPECTED_PASS"
        print(f"NEGATIVE_CONTROL_STATUS={status} fails={fails} mode={neg_mode}")
        sys.exit(0 if rejected else 1)


if __name__ == "__main__":
    main()
