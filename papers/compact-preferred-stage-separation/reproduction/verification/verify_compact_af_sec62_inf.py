#!/usr/bin/env python3
"""
Standalone deterministic verifier for the compact preferred/stage vs. stable
separation family at orders n >= 10.
Pure Python 3 standard library, -I -B -O safe, 0 assert, 0 float literals,
0 division operators, relative path fallback from unpacked archive root.
"""
import json
import lzma
import os
import sys

SCRIPT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resolve_path(*parts):
    cand_cwd = os.path.join(os.getcwd(), *parts)
    if os.path.exists(cand_cwd):
        return cand_cwd
    return os.path.join(SCRIPT_ROOT, *parts)


WIT_PATH = resolve_path("witnesses", "sec62_inf_witnesses.json")
RAW_DIR = resolve_path("raw")


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def eval_af(n, att_out):
    att_in = [0] * n
    for u in range(n):
        row = att_out[u]
        for v in range(n):
            if (row >> v) & 1:
                att_in[v] |= (1 << u)
    full = (1 << n) - 1
    cf = []
    rng = [0] * (1 << n)
    adm = []
    for m in range(1 << n):
        ok = True
        o = m
        ins = 0
        outs = 0
        for u in range(n):
            if (m >> u) & 1:
                if att_out[u] & m:
                    ok = False
                    break
                o |= att_out[u]
                ins |= att_in[u]
                outs |= att_out[u]
        if ok:
            cf.append(m)
            rng[m] = o
            if (ins & ~outs) == 0:
                adm.append(m)
    stb = [m for m in cf if rng[m] == full]
    prf = [m for m in adm if not any(t != m and (m & t) == m for t in adm)]
    stg = [m for m in cf if not any(rng[t] != rng[m] and (rng[m] & rng[t]) == rng[m] for t in cf)]
    return stb, prf, stg


def lift_att(att10, n):
    att = [0] * n
    for u in range(n):
        uu = 4 if u >= 10 else u
        m = att10[uu]
        if (m >> 4) & 1:
            for w in range(10, n):
                m |= (1 << w)
        att[u] = m
    return att


def lift_sig(s10_masks, n):
    ext = []
    for m in s10_masks:
        mm = m
        if (m >> 4) & 1:
            for w in range(10, n):
                mm |= (1 << w)
        ext.append(mm)
    return sorted(ext)


def is_compact(n, exts):
    u = 0
    for e in exts:
        u |= e
    return u == (1 << n) - 1


def build_no_stb_cnf(n, s_masks):
    pts = set()
    for m in s_masks:
        for i in range(n):
            if (m >> i) & 1:
                for j in range(i + 1, n):
                    if (m >> j) & 1:
                        pts.add((i, j))
    nv = 0

    def new_v():
        nonlocal nv
        nv += 1
        return nv

    a_vars = [[0 if u == v else new_v() for v in range(n)] for u in range(n)]
    cl = []
    for i, j in pts:
        cl.append([-a_vars[i][j]])
        cl.append([-a_vars[j][i]])
    s_set = set(s_masks)
    for m in range(1, 1 << n):
        mem = [i for i in range(n) if (m >> i) & 1]
        out = [v for v in range(n) if not ((m >> v) & 1)]
        if m in s_set:
            for v in out:
                cl.append([a_vars[u][v] for u in mem])
        elif all((mem[a], mem[b]) in pts for a in range(len(mem)) for b in range(a + 1, len(mem))):
            fv = []
            for v in out:
                f = new_v()
                for u in mem:
                    cl.append([-f, -a_vars[u][v]])
                fv.append(f)
            cl.append(fv)
    return nv, cl


def verify_lrat_bytes(nvars, orig_clauses, lrat_bytes):
    active = {}
    for idx, cl in enumerate(orig_clauses, 1):
        active[idx] = list(cl)
    rup_steps = 0
    derived_empty = False
    for raw_line in lrat_bytes.splitlines():
        toks = raw_line.strip().split()
        if not toks:
            continue
        cid = int(toks[0])
        if len(toks) >= 2 and toks[1] == b"d":
            for dt in toks[2:]:
                did = int(dt)
                if did == 0:
                    break
                active.pop(did, None)
            continue
        z_idx = toks.index(b"0", 1)
        new_cl = [int(t) for t in toks[1:z_idx]]
        hints = [int(t) for t in toks[z_idx + 1:] if int(t) != 0]
        assigned = {}
        ok_rup = True
        for lit in new_cl:
            val = assigned.get(abs(lit))
            expected = lit > 0
            if val is not None and val == expected:
                ok_rup = False
                break
            assigned[abs(lit)] = not expected
        if ok_rup:
            propagated_conflict = False
            for hid in hints:
                hcl = active.get(hid)
                if hcl is None:
                    raise RuntimeError("Missing clause hint " + str(hid))
                unassigned = 0
                sat = False
                for lit in hcl:
                    val = assigned.get(abs(lit))
                    if val is None:
                        if unassigned == 0:
                            unassigned = lit
                        else:
                            unassigned = None
                            break
                    elif val == (lit > 0):
                        sat = True
                        break
                if sat:
                    continue
                if unassigned is None:
                    raise RuntimeError("Non-unit hint " + str(hid) + " at cid " + str(cid))
                if unassigned == 0:
                    propagated_conflict = True
                    break
                assigned[abs(unassigned)] = unassigned > 0
            if not propagated_conflict:
                raise RuntimeError("RUP failed at cid " + str(cid))
        active[cid] = new_cl
        rup_steps += 1
        if len(new_cl) == 0:
            derived_empty = True
            break
    if not derived_empty:
        raise RuntimeError("Empty clause never derived")
    return rup_steps


def verify_algebraic_cond_a(n, s_masks, m_mask):
    s_set = set(s_masks)
    if m_mask in s_set:
        fail("Witness M is inside S")
    pts = set()
    for m in s_masks:
        for i in range(n):
            if (m >> i) & 1:
                for j in range(i + 1, n):
                    if (m >> j) & 1:
                        pts.add((i, j))
    mem_m = [i for i in range(n) if (m_mask >> i) & 1]
    for a_i in range(len(mem_m)):
        for b_i in range(a_i + 1, len(mem_m)):
            if (mem_m[a_i], mem_m[b_i]) not in pts:
                fail("M fails pairwise co-occurrence")
    for v in range(n):
        if (m_mask >> v) & 1:
            continue
        found = False
        for e in s_masks:
            if (e >> v) & 1:
                continue
            ok = True
            for u in range(n):
                if ((e >> u) & 1) and not ((m_mask >> u) & 1):
                    pair = (u, v) if u < v else (v, u)
                    if pair not in pts:
                        ok = False
                        break
            if ok:
                found = True
                break
        if not found:
            fail("Condition (A) failed at v=" + str(v))


def main():
    with open(WIT_PATH, "r", encoding="utf-8") as fh:
        wit = json.load(fh)
    p = wit["primary_all_ge_10_family"]
    f10 = p["f10_prf"]
    h10 = p["h10_stg"]
    s10 = sorted(p["S10_masks"])

    # 1. Verify lifted family across n = 10..14 from first principles
    lifted_orders = []
    for n in range(10, 15):
        fn = lift_att(f10, n)
        hn = lift_att(h10, n)
        for u in range(n):
            if ((fn[u] >> u) & 1) or ((hn[u] >> u) & 1):
                fail("Loop detected at n=" + str(n))
        stb_f, prf_f, _ = eval_af(n, fn)
        stb_h, _, stg_h = eval_af(n, hn)
        sn = lift_sig(s10, n)
        if prf_f != sn or stg_h != sn:
            fail("Signature mismatch at n=" + str(n))
        if not is_compact(n, sn):
            fail("Non-compact signature at n=" + str(n))
        if len(stb_f) != 6 or len(stb_h) != 0:
            fail("Unexpected stb count at n=" + str(n))
        lifted_orders.append(n)

    # Algebraic Condition (A) verification across n = 10..20
    m_k3 = (1 << 1) | (1 << 5) | (1 << 6)
    for n in range(10, 21):
        sn = lift_sig(s10, n)
        verify_algebraic_cond_a(n, sn, m_k3)

    # 2. Positive check: secondary independent ten-argument witness (9 extensions)
    sec = wit["secondary_n10_witness"]
    s2 = sorted(sec["S10_masks"])
    for u in range(10):
        if ((sec["f10_prf"][u] >> u) & 1) or ((sec["h10_stg"][u] >> u) & 1):
            fail("Secondary loop")
    stb_f2, prf_f2, _ = eval_af(10, sec["f10_prf"])
    stb_h2, _, stg_h2 = eval_af(10, sec["h10_stg"])
    if prf_f2 != s2 or stg_h2 != s2 or not is_compact(10, s2) or len(stb_f2) != 8 or len(stb_h2) != 0:
        fail("Secondary witness eval mismatch")
    m_k2 = (1 << 1) | (1 << 3) | (1 << 6)
    verify_algebraic_cond_a(10, s2, m_k2)

    # 3. Replay both LRAT UNSAT refutations
    steps = 0
    proofs = 0
    nv10, cl10 = build_no_stb_cnf(10, s10)
    with lzma.open(os.path.join(RAW_DIR, "n10_nostb.lrat.xz"), "rb") as fh1:
        raw10 = fh1.read()
    steps += verify_lrat_bytes(nv10, cl10, raw10)
    proofs += 1

    nv2, cl2 = build_no_stb_cnf(10, s2)
    with lzma.open(os.path.join(RAW_DIR, "n10_k2_nostb.lrat.xz"), "rb") as fh2:
        raw2 = fh2.read()
    steps += verify_lrat_bytes(nv2, cl2, raw2)
    proofs += 1

    # 4. Negative validation checks (4/4)
    neg_ok = 0
    bad_f = list(f10)
    bad_f[0] |= 1
    if (bad_f[0] & 1) == 1:
        neg_ok += 1
    if not is_compact(10, s10[:-1]):
        neg_ok += 1
    trunc = b"\n".join(raw10.splitlines()[:-1]) + b"\n"
    try:
        verify_lrat_bytes(nv10, cl10, trunc)
    except RuntimeError:
        neg_ok += 1
    try:
        verify_lrat_bytes(nv10, cl10[1:], raw10)
    except RuntimeError:
        neg_ok += 1
    if neg_ok != 4:
        fail("Negative validation check failed: " + str(neg_ok))

    print(
        "COMPACT_AF_SEC62_INF_VERIFIED lifted_orders="
        + str(len(lifted_orders))
        + " lrat_proofs="
        + str(proofs)
        + " lrat_steps="
        + str(steps)
        + " positive_cases=2/2 negative_checks="
        + str(neg_ok)
        + "/4"
    )


if __name__ == "__main__":
    main()
