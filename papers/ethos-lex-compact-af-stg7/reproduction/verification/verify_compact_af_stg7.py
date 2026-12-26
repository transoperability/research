#!/usr/bin/env python3
"""
Standalone deterministic verifier for ETHOS_LEX_COMPACT_AF_STG7
(pure Python stdlib, -I -B -O safe, 0 asserts, 0 float tolerances).

Verifies:
1. Self-contained n <= 4 exhaustive loopless AF enumeration (4,165 AFs):
   Sigma^stg_CAF(n) == Sigma^stb_CAF(n) == Sigma^sem_CAF(n) == Sigma^prf_CAF(n).
2. Self-contained n = 5, 6 collapse via deterministic CNF regeneration + LRAT RUP replay
   plus permutation-orbit realization of G6_orb = {7, 26, 41}:
   Sigma^stg_CAF(5) == Sigma^stb_CAF(5) and Sigma^stg_CAF(6) == Sigma^stb_CAF(6).
3. First-principles evaluation of F_stg7_b (10 attacks) and F_stg7_a (11 attacks),
   their explicit 2-blocker algebraic obstructions (T = {2,5,6} and T = {4,5,6}),
   and full LRAT RUP refutation replay proving neither signature is stb- or prf-realizable.
4. Positive and negative controls (>= 5 controls, including LRAT corruption rejection).
"""
import itertools
import json
import lzma
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def popcount(x: int) -> int:
    return bin(x).count("1")


def eval_af(n: int, att_out):
    """Evaluate stb, sem, prf, stg extension sets from first principles."""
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


def permute_af(n: int, att_out, perm):
    out = [0] * n
    for u in range(n):
        pu = perm[u]
        row = att_out[u]
        for v in range(n):
            if (row >> v) & 1:
                out[pu] |= 1 << perm[v]
    return out


def verify_n1_to_n4_exhaustive() -> int:
    total = 0
    for n in range(1, 5):
        pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
        cnt = 1 << len(pairs)
        total += cnt
        sig_stb, sig_sem, sig_prf, sig_stg = set(), set(), set(), set()
        for bits in range(cnt):
            att = [0] * n
            for k, (u, v) in enumerate(pairs):
                if (bits >> k) & 1:
                    att[u] |= 1 << v
            stb, sem, prf, stg = eval_af(n, att)
            if is_compact(n, stb):
                sig_stb.add(stb)
            if is_compact(n, sem):
                sig_sem.add(sem)
            if is_compact(n, prf):
                sig_prf.add(prf)
            if is_compact(n, stg):
                sig_stg.add(stg)
        check(
            sig_stg == sig_stb and sig_sem == sig_stb and sig_prf == sig_stb,
            f"Signature mismatch at n={n}",
        )
    check(total == 4165, f"Expected 4165 AFs for n<=4, got {total}")
    return total


def gen_non_sym_stg(n: int, exclude_orbits=()):
    clauses = []
    vmap = {}
    nxt = 1

    def var(name):
        nonlocal nxt
        v = vmap.get(name)
        if v is None:
            v = nxt
            nxt += 1
            vmap[name] = v
        return v

    r = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u != v:
                r[u][v] = var(("r", u, v))
    cf_v = [0] * (1 << n)
    rng_v = [[0] * n for _ in range(1 << n)]
    for mask in range(1, 1 << n):
        s_nodes = [u for u in range(n) if (mask >> u) & 1]
        out = [v for v in range(n) if not ((mask >> v) & 1)]
        cf = var(("cf", mask))
        cf_v[mask] = cf
        pairs = [r[u][v] for u in s_nodes for v in s_nodes if u != v]
        for lit in pairs:
            clauses.append([-cf, -lit])
        clauses.append([cf] + pairs)
        for v in out:
            rv = var(("rng", mask, v))
            rng_v[mask][v] = rv
            for u in s_nodes:
                clauses.append([-r[u][v], rv])
            clauses.append([-rv] + [r[u][v] for u in s_nodes])
        if out:
            clauses.append([-cf] + [-rng_v[mask][v] for v in out])
        else:
            clauses.append([-cf])
    stg_v = [0] * (1 << n)
    for s_mask in range(1, 1 << n):
        stg_v[s_mask] = var(("stg", s_mask))
    for s_mask in range(1, 1 << n):
        doms = []
        for t_mask in range(1, 1 << n):
            if t_mask == s_mask:
                continue
            sub = var(("sub", s_mask, t_mask))
            nimp = []
            for v in range(n):
                if (t_mask >> v) & 1:
                    continue
                if (s_mask >> v) & 1:
                    lit = -rng_v[t_mask][v]
                    clauses.append([-sub, -lit])
                    nimp.append(lit)
                else:
                    gv = var(("g", s_mask, t_mask, v))
                    clauses.append([-gv, rng_v[s_mask][v]])
                    clauses.append([-gv, -rng_v[t_mask][v]])
                    clauses.append([gv, -rng_v[s_mask][v], rng_v[t_mask][v]])
                    clauses.append([-sub, -gv])
                    nimp.append(gv)
            clauses.append([sub] + nimp)
            str_v = var(("str", s_mask, t_mask))
            str_lits = []
            for v in range(n):
                if (s_mask >> v) & 1:
                    continue
                if (t_mask >> v) & 1:
                    lit = -rng_v[s_mask][v]
                    clauses.append([str_v, -lit])
                    str_lits.append(lit)
                else:
                    hv = var(("h", s_mask, t_mask, v))
                    clauses.append([-hv, rng_v[t_mask][v]])
                    clauses.append([-hv, -rng_v[s_mask][v]])
                    clauses.append([hv, -rng_v[t_mask][v], rng_v[s_mask][v]])
                    clauses.append([str_v, -hv])
                    str_lits.append(hv)
            clauses.append([-str_v] + str_lits)
            dv = var(("dom", s_mask, t_mask))
            clauses.append([-dv, cf_v[t_mask]])
            clauses.append([-dv, sub])
            clauses.append([-dv, str_v])
            clauses.append([dv, -cf_v[t_mask], -sub, -str_v])
            doms.append(dv)
            clauses.append([-stg_v[s_mask], -dv])
        clauses.append([-stg_v[s_mask], cf_v[s_mask]])
        clauses.append([stg_v[s_mask], -cf_v[s_mask]] + doms)
    for u in range(n):
        clauses.append([stg_v[m] for m in range(1, 1 << n) if (m >> u) & 1])
    co = [[0] * n for _ in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            cv = var(("co", a, b))
            co[a][b] = co[b][a] = cv
            ms = [stg_v[m] for m in range(1, 1 << n) if ((m >> a) & 1) and ((m >> b) & 1)]
            for m in ms:
                clauses.append([-m, cv])
            clauses.append([-cv] + ms)
    t_vars = [var(("t", u)) for u in range(n)]
    clauses.append(t_vars[:])
    for a in range(n):
        for b in range(a + 1, n):
            clauses.append([-t_vars[a], -t_vars[b], co[a][b]])
    for w in range(n):
        evs = [t_vars[w]]
        for u in range(n):
            if u == w:
                continue
            hw = var(("tw_nco", w, u))
            clauses.append([-hw, t_vars[u]])
            clauses.append([-hw, -co[u][w]])
            evs.append(hw)
        clauses.append(evs)
    for m in range(1, 1 << n):
        diff = [(-t_vars[u] if (m >> u) & 1 else t_vars[u]) for u in range(n)]
        clauses.append(diff + [-stg_v[m]])
    for base_sig in exclude_orbits:
        perms = sorted(
            {
                tuple(sorted(sum((1 << p[u]) for u in range(n) if (m >> u) & 1) for m in base_sig))
                for p in itertools.permutations(range(n))
            }
        )
        for psig in perms:
            clauses.append([-stg_v[m] if m in psig else stg_v[m] for m in range(1, 1 << n)])
    return clauses


def gen_realizability(n: int, ext_set, mode: str):
    clauses = []
    vmap = {}
    nxt = 1

    def var(name):
        nonlocal nxt
        v = vmap.get(name)
        if v is None:
            v = nxt
            nxt += 1
            vmap[name] = v
        return v

    r = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u != v:
                r[u][v] = var(("r", u, v))
    if mode == "stb":
        for mask in range(1, 1 << n):
            s_nodes = [u for u in range(n) if (mask >> u) & 1]
            out = [v for v in range(n) if not ((mask >> v) & 1)]
            if mask in ext_set:
                for u in s_nodes:
                    for v in s_nodes:
                        if u != v:
                            clauses.append([-r[u][v]])
                for v in out:
                    clauses.append([r[u][v] for u in s_nodes])
            else:
                if out:
                    natks = []
                    for v in out:
                        nv = var(("natk", mask, v))
                        for u in s_nodes:
                            clauses.append([-nv, -r[u][v]])
                        natks.append(nv)
                    clauses.append([r[u][v] for u in s_nodes for v in s_nodes if u != v] + natks)
                else:
                    clauses.append([r[u][v] for u in s_nodes for v in s_nodes if u != v])
    elif mode == "prf":
        adm_v = [0] * (1 << n)
        for mask in range(1, 1 << n):
            s_nodes = [u for u in range(n) if (mask >> u) & 1]
            out = [v for v in range(n) if not ((mask >> v) & 1)]
            adm = var(("adm", mask))
            adm_v[mask] = adm
            not_cf = []
            for u in s_nodes:
                for v in s_nodes:
                    if u != v:
                        clauses.append([-adm, -r[u][v]])
                        not_cf.append(r[u][v])
            undef = []
            for u in s_nodes:
                for v in out:
                    ud = var(("ud", mask, u, v))
                    clauses.append([-ud, r[v][u]])
                    for w in s_nodes:
                        clauses.append([-ud, -r[w][v]])
                    clauses.append([-adm, -r[v][u]] + [r[w][v] for w in s_nodes])
                    clauses.append([ud, -r[v][u]] + [r[w][v] for w in s_nodes])
                    undef.append(ud)
            clauses.append([adm] + not_cf + undef)
        for mask in range(1, 1 << n):
            if mask in ext_set:
                clauses.append([adm_v[mask]])
                for sup in range(mask + 1, 1 << n):
                    if (sup & mask) == mask:
                        clauses.append([-adm_v[sup]])
            else:
                if not any((sup & mask) == mask for sup in ext_set):
                    clauses.append([-adm_v[mask]])
    else:
        fail(f"Unsupported realizability mode {mode}")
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
        raise ValueError("LRAT proof did not derive empty clause")
    return steps


def verify_stg7_witness(name: str, w: dict) -> None:
    n = w["n"]
    att = w["att_out"]
    edges = sum(popcount(x) for x in att)
    check(edges == w["edge_count"], f"{name} edge count mismatch")
    stb, sem, prf, stg = eval_af(n, att)
    check(list(stb) == w["stb_masks"], f"{name} stb mismatch")
    check(list(sem) == w["sem_masks"], f"{name} sem mismatch")
    check(list(prf) == w["prf_masks"], f"{name} prf mismatch")
    check(list(stg) == w["stg_masks"], f"{name} stg mismatch")
    check(is_compact(n, stg), f"{name} stg not compact")
    check(not is_compact(n, sem), f"{name} sem unexpectedly compact")
    check(not is_compact(n, prf), f"{name} prf unexpectedly compact")

    def co(a: int, b: int) -> bool:
        return any(((e >> a) & 1) and ((e >> b) & 1) for e in stg)

    t_mask = w["blocker_T_mask"]
    check(t_mask not in stg, f"{name} blocker T unexpectedly in stg")
    t_elems = [u for u in range(n) if (t_mask >> u) & 1]
    check(t_elems == w["blocker_T_set"], f"{name} blocker T elems mismatch")
    for idx, a in enumerate(t_elems):
        for b in t_elems[idx + 1 :]:
            check(co(a, b), f"{name} pair ({a},{b}) in T fails to co-occur")
    for w_str, info in w["forced_attacks"].items():
        wv = int(w_str)
        check(not ((t_mask >> wv) & 1), f"{name} w={wv} already in T")
        ext_mask = sum(1 << u for u in info["blocker_ext"])
        check(ext_mask in stg and not ((ext_mask >> wv) & 1), f"{name} blocker ext invalid for w={wv}")
        bad = [x for x in info["blocker_ext"] if not co(x, wv)]
        check(sorted(bad) == sorted(info["bad_subset"]), f"{name} bad subset mismatch for w={wv}")
        check(bool(bad) and all((t_mask >> x) & 1 for x in bad), f"{name} bad subset not contained in T")
        for x in info["cooccur_excluded"]:
            check(co(x, wv), f"{name} excluded x={x} fails to co-occur with w={wv}")


def verify_g6_orbit(w: dict) -> int:
    att6 = w["att_out"]
    stb6, _, _, _ = eval_af(6, att6)
    check(list(stb6) == w["stb_masks"] and is_compact(6, stb6), "G6_orb mismatch")
    seen_sigs = set()
    for p in itertools.permutations(range(6)):
        att_p = permute_af(6, att6, p)
        stb_p, _, _, _ = eval_af(6, att_p)
        expected = tuple(sorted(sum((1 << p[u]) for u in range(6) if (m >> u) & 1) for m in stb6))
        check(stb_p == expected, "G6_orb permutation equivariance failed")
        seen_sigs.add(stb_p)
    check(len(seen_sigs) == 120, f"Expected 120 orbit signatures, got {len(seen_sigs)}")
    return len(seen_sigs)


def main() -> None:
    t0 = time.time()
    wit = json.loads((ROOT / "witnesses" / "stg7_witnesses.json").read_text(encoding="utf-8"))

    n14 = verify_n1_to_n4_exhaustive()
    orb6 = verify_g6_orbit(wit["G6_orb"])
    verify_stg7_witness("F_stg7_b", wit["F_stg7_b"])
    verify_stg7_witness("F_stg7_a", wit["F_stg7_a"])

    lrat_specs = [
        ("n5_non_sym_stg", lambda: gen_non_sym_stg(5, ())),
        ("n6_non_sym_stg_orb", lambda: gen_non_sym_stg(6, ((7, 26, 41),))),
        ("s7b_stb", lambda: gen_realizability(7, set(wit["F_stg7_b"]["stg_masks"]), "stb")),
        ("s7b_prf", lambda: gen_realizability(7, set(wit["F_stg7_b"]["stg_masks"]), "prf")),
        ("s7a_stb", lambda: gen_realizability(7, set(wit["F_stg7_a"]["stg_masks"]), "stb")),
        ("s7a_prf", lambda: gen_realizability(7, set(wit["F_stg7_a"]["stg_masks"]), "prf")),
    ]
    total_steps = 0
    for lbl, gen_fn in lrat_specs:
        cls = gen_fn()
        lrat_path = ROOT / "certificates" / f"{lbl}.lrat.xz"
        check(lrat_path.exists(), f"Missing {lrat_path}")
        with lzma.open(lrat_path, "rt", encoding="utf-8") as fh:
            steps = verify_lrat_stream(cls, fh)
        total_steps += steps

    # Negative controls: 4 edge perturbations + 1 LRAT corruption
    neg_ok = 0
    wb = wit["F_stg7_b"]
    for u, v in [(0, 1), (2, 0), (3, 6)]:
        att_bad = list(wb["att_out"])
        att_bad[u] ^= 1 << v
        _, _, _, stg_bad = eval_af(7, att_bad)
        if list(stg_bad) != wb["stg_masks"]:
            neg_ok += 1
    att_loop = list(wb["att_out"])
    att_loop[6] |= 1 << 6
    _, _, _, stg_loop = eval_af(7, att_loop)
    if not is_compact(7, stg_loop):
        neg_ok += 1

    cls_s7b = gen_realizability(7, set(wb["stg_masks"]), "stb")
    with lzma.open(ROOT / "certificates" / "s7b_stb.lrat.xz", "rt", encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    corrupted = list(lines)
    for idx in range(len(corrupted) - 1, -1, -1):
        toks = corrupted[idx].split()
        if toks and toks[1] != "d":
            corrupted[idx] = f"{toks[0]} 0 0"
            break
    rejected = False
    try:
        verify_lrat_stream(cls_s7b, corrupted)
    except ValueError:
        rejected = True
    if rejected:
        neg_ok += 1
    check(neg_ok == 5, f"Negative control failures: {neg_ok} != 5")

    dt = time.time() - t0
    print(
        f"COMPACT_AF_STG7_VERIFIED n1_4_afs={n14} g6_orbit={orb6} "
        f"lrat_proofs={len(lrat_specs)} lrat_steps={total_steps} "
        f"f_stg7_b=OK f_stg7_a=OK negctrl={neg_ok}/5 time={dt:.2f}s"
    )


if __name__ == "__main__":
    main()
