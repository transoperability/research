#!/usr/bin/env python3
"""
Standalone deterministic zero-trust verifier for COMPACT_AF_N9_SEM
(pure Python stdlib, -I -B -O safe, 0 asserts, 0 float tolerances, 0 external binaries).

Verifies:
1. First-principles semantic evaluation of n=9 concrete controls:
   - F_prf9 (n=9, stb != empty, prf compact, prf != stb, sem == stb)
   - F_na9 (n=9, stb = sem = prf = stg compact, non-analytic under implicit expansion)
   - C_9 (Baumann Ex. 9, stb = sem = prf = (), stg compact -> non-adm-compact)
   - Bipartite C_8 + isolated vertex (even-cycle control -> stb != empty)
2. Deterministic CNF regeneration + full pure-RUP LRAT replay for ALL 4 odd-cycle regimes
   (raw/n9_c9.lrat.xz, raw/n9_c7.lrat.xz, raw/n9_c5.lrat.xz, raw/n9_c3.lrat.xz).
3. Positive controls (3/3) and adversarial negative controls (4/4).
"""
import lzma
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parent.parent


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError("VERIFICATION_FAIL: " + msg)


def eval_af(n: int, att_out):
    att_in = [0] * n
    for u in range(n):
        row = att_out[u]
        for v in range(n):
            if (row >> v) & 1:
                att_in[v] |= 1 << u
    full = (1 << n) - 1
    cf = []
    rng = [0] * (1 << n)
    adm = []
    for s in range(1 << n):
        ok = True
        o = s
        in_s = 0
        out_s = 0
        for u in range(n):
            if (s >> u) & 1:
                if att_out[u] & s:
                    ok = False
                    break
                o |= att_out[u]
                in_s |= att_in[u]
                out_s |= att_out[u]
        if ok:
            cf.append(s)
            rng[s] = o
            if (in_s & ~out_s) == 0:
                adm.append(s)
    stb = tuple(s for s in cf if rng[s] == full)
    prf = tuple(s for s in adm if not any(t != s and (s & t) == s for t in adm))
    sem = tuple(s for s in adm if not any(rng[t] != rng[s] and (rng[s] & rng[t]) == rng[s] for t in adm))
    stg = tuple(s for s in cf if not any(rng[t] != rng[s] and (rng[s] & rng[t]) == rng[s] for t in cf))
    return stb, sem, prf, stg


def is_compact(n: int, exts) -> bool:
    u = 0
    for e in exts:
        u |= e
    return u == (1 << n) - 1


def expand_implicit(n: int, att_out, exts):
    out2 = list(att_out)
    for u in range(n):
        for v in range(u + 1, n):
            pair = (1 << u) | (1 << v)
            if any((e & pair) == pair for e in exts):
                continue
            if not ((att_out[u] >> v) & 1) and not ((att_out[v] >> u) & 1):
                out2[u] |= 1 << v
                out2[v] |= 1 << u
    return out2


def add_lex_order(clauses, var, vec_a, vec_b):
    L = len(vec_a)
    prev_eq = None
    for i in range(L):
        ai, bi = vec_a[i], vec_b[i]
        if prev_eq is None:
            clauses.append([-ai, bi])
        else:
            clauses.append([-prev_eq, -ai, bi])
        if i + 1 < L:
            eq_i = var(("lex_eq", tuple(vec_a), tuple(vec_b), i))
            sm = var(("lex_sm", tuple(vec_a), tuple(vec_b), i))
            clauses.append([-sm, -ai, bi])
            clauses.append([-sm, ai, -bi])
            clauses.append([sm, ai, bi])
            clauses.append([sm, -ai, -bi])
            if prev_eq is None:
                clauses.append([-eq_i, sm])
                clauses.append([eq_i, -sm])
            else:
                clauses.append([-eq_i, prev_eq])
                clauses.append([-eq_i, sm])
                clauses.append([eq_i, -prev_eq, -sm])
            prev_eq = eq_i


def build_n9_cnf(k: int):
    n = 9
    vmap = {}
    nxt = 1

    def var(key):
        nonlocal nxt
        v = vmap.get(key)
        if v is None:
            v = nxt
            vmap[key] = v
            nxt += 1
        return v

    clauses = []
    att = [[var(("e", u, v)) if u != v else 0 for v in range(n)] for u in range(n)]

    for i in range(k):
        clauses.append([att[i][(i + 1) % k]])

    for u in range(k, n - 1):
        v1 = [att[u][c] for c in range(k)] + [att[c][u] for c in range(k)]
        v2 = [att[u + 1][c] for c in range(k)] + [att[c][u + 1] for c in range(k)]
        add_lex_order(clauses, var, v1, v2)

    for s in range(1, 1 << n):
        members = [u for u in range(n) if (s >> u) & 1]
        cf = var(("cf", s))
        edges = [att[u][v] for u in members for v in members if u != v]
        for e in edges:
            clauses.append([-cf, -e])
        clauses.append([cf] + edges)
        if len(members) < n:
            unatt_lits = []
            for v in range(n):
                if (s >> v) & 1:
                    continue
                uv = var(("un", s, v))
                for u in members:
                    clauses.append([-uv, -att[u][v]])
                clauses.append([uv] + [att[u][v] for u in members])
                unatt_lits.append(uv)
            clauses.append([-cf] + unatt_lits)
        else:
            clauses.append([-cf])

    for v in range(n):
        inA = [var(("inA", v, u)) for u in range(n)]
        clauses.append([inA[v]])
        for a in range(n):
            for b in range(n):
                if a != b:
                    clauses.append([-inA[a], -inA[b], -att[a][b]])
        for w in range(n):
            dw = var(("def", v, w))
            blits = []
            for b in range(n):
                if b == w:
                    continue
                hb = var(("hit", v, w, b))
                clauses.append([-hb, inA[b]])
                clauses.append([-hb, att[b][w]])
                clauses.append([hb, -inA[b], -att[b][w]])
                blits.append(hb)
            clauses.append([-dw] + blits)
            for a in range(n):
                if a == w:
                    continue
                clauses.append([-inA[a], -att[w][a], dw])

    return clauses


def verify_lrat_stream(clauses, lrat_lines) -> int:
    db = {i + 1: list(c) for i, c in enumerate(clauses)}
    derived_empty = False
    steps = 0
    for line in lrat_lines:
        parts = line.split()
        if not parts:
            continue
        if len(parts) >= 2 and parts[1] == "d":
            for tok in parts[2:]:
                cid = int(tok)
                if cid == 0:
                    break
                db.pop(cid, None)
            continue
        cid = int(parts[0])
        i = 1
        lits = []
        while parts[i] != "0":
            lits.append(int(parts[i]))
            i += 1
        i += 1
        hints = []
        while parts[i] != "0":
            h = int(parts[i])
            if h < 0:
                raise ValueError(f"RAT step {cid} unsupported in pure-RUP checker")
            hints.append(h)
            i += 1
        falsified = set(lits)
        if any(-l in falsified for l in lits):
            raise ValueError(f"Tautological clause {cid}")
        conflict = False
        for h in hints:
            hc = db.get(h)
            if hc is None:
                raise ValueError(f"Missing hint clause {h} at step {cid}")
            unit = None
            sat_or_mult = 0
            for lit in hc:
                if -lit in falsified:
                    sat_or_mult = 2
                    break
                if lit not in falsified:
                    unit = lit
                    sat_or_mult += 1
                    if sat_or_mult > 1:
                        break
            if sat_or_mult == 0:
                conflict = True
                break
            if sat_or_mult == 1:
                falsified.add(-unit)
            else:
                raise ValueError(f"Hint clause {h} at step {cid} not unit/conflict")
        if not conflict:
            raise ValueError(f"RUP failed at step {cid}")
        db[cid] = lits
        steps += 1
        if not lits:
            derived_empty = True
            break
    if not derived_empty:
        raise ValueError("LRAT did not derive empty clause []")
    return steps


def main():
    t0 = time.time()

    # 1. Positive controls at n=9
    f_prf9 = [24, 33, 107, 84, 42, 86, 44, 0, 0]
    stb9, sem9, prf9, _ = eval_af(9, f_prf9)
    check(stb9 == (394, 404, 417), f"F_prf9 stb mismatch: {stb9}")
    check(sem9 == stb9, "F_prf9 sem != stb")
    check(prf9 == (394, 404, 417, 448), f"F_prf9 prf mismatch: {prf9}")
    check(is_compact(9, prf9), "F_prf9 prf should be compact")

    f_na9 = [190, 33, 129, 17, 233, 195, 170, 85, 0]
    stb_na, sem_na, prf_na, stg_na = eval_af(9, f_na9)
    check(stb_na == (278, 300, 321, 394), f"F_na9 stb mismatch: {stb_na}")
    check(sem_na == stb_na and prf_na == stb_na and stg_na == stb_na, "F_na9 extensions differ")
    check(is_compact(9, sem_na), "F_na9 should be compact")
    stb_exp, _, _, _ = eval_af(9, expand_implicit(9, f_na9, sem_na))
    check(stb_exp == (270, 278, 300, 321, 394), f"F_na9 expanded mismatch: {stb_exp}")

    # Posctrl 3: even-cycle C_8 + isolated vertex 8 has nonempty stb
    c8_iso = [1 << ((i + 1) % 8) for i in range(8)] + [0]
    stb_c8, sem_c8, _, _ = eval_af(9, c8_iso)
    check(len(stb_c8) == 2 and sem_c8 == stb_c8 and is_compact(9, sem_c8), "C_8+iso control failed")

    # 2. Replay all 4 LRAT RUP UNSAT proofs
    total_steps = 0
    for k in (9, 7, 5, 3):
        clauses = build_n9_cnf(k)
        lrat_path = ROOT / "raw" / f"n9_c{k}.lrat.xz"
        check(lrat_path.exists(), f"Missing LRAT {lrat_path}")
        with lzma.open(lrat_path, "rt") as f:
            steps = verify_lrat_stream(clauses, f)
        total_steps += steps

    # 3. Adversarial negative controls (4/4)
    neg_passed = 0

    # NEGCTRL 1: Directed 9-cycle C_9 has stb=empty, sem=prf=(0,) non-compact, while stg is compact
    c9 = [1 << ((i + 1) % 9) for i in range(9)]
    stb_c9, sem_c9, prf_c9, stg_c9 = eval_af(9, c9)
    check(stb_c9 == () and sem_c9 == (0,) and prf_c9 == (0,) and is_compact(9, stg_c9), f"C_9 check: {stb_c9} {sem_c9} {prf_c9}")
    check(not is_compact(9, sem_c9), "NEGCTRL 1 failed")
    neg_passed += 1

    # NEGCTRL 2: Corrupted LRAT empty clause without valid RUP must fail
    clauses9 = build_n9_cnf(9)
    try:
        verify_lrat_stream(clauses9, [f"{len(clauses9) + 1} 0 0\n"])
        raise RuntimeError("NEGCTRL 2 failed to reject empty clause without RUP")
    except ValueError:
        neg_passed += 1

    # NEGCTRL 3: Perturbing F_prf9 edge (0 -> 1) breaks target signature
    f_prf9_bad = list(f_prf9)
    f_prf9_bad[0] ^= 1 << 1
    _, _, prf9_bad, _ = eval_af(9, f_prf9_bad)
    check(prf9_bad != prf9, "NEGCTRL 3 failed")
    neg_passed += 1

    # NEGCTRL 4: Self-loop on F_na9 breaks compactness under sem
    f_na9_loop = list(f_na9)
    f_na9_loop[8] |= 1 << 8
    _, sem_loop, _, _ = eval_af(9, f_na9_loop)
    check(not is_compact(9, sem_loop), "NEGCTRL 4 failed")
    neg_passed += 1

    dt = time.time() - t0
    print(f"N9_SEM_VERIFIED lrat_proofs=4 lrat_steps={total_steps} posctrl=3/3 negctrl={neg_passed}/4 time={dt:.2f}s")


if __name__ == "__main__":
    main()
