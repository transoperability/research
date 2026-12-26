#!/usr/bin/env python3
"""
Independent standalone verifier for ETHOS_LEX_COMPACT_AF_INTERSECTION (Round 37).
1. Recomputes ALL labeled AFs for n = 1..4 (66,066 frameworks, with self-loops),
2. Independently verifies all 9,608 canonical loopless n = 5 AFs (raw/canon5_9608.txt),
   including compact stb/sem/prf/stg counts, canonical signatures (34), and Prop. 39 non-analyticity (0),
3. Computes all 156 undirected MIS(H) signatures on n = 6,
4. Verifies both minimal n = 6 asymmetric compact stable witnesses (F1_3ext, F2_4ext) satisfy
   stb = sem = prf = stg (compact) and lie strictly outside the 156 undirected MIS(H) signatures,
5. Cross-checks the 1,540,944-class n = 6 exhaustive log (raw/n6_exhaustive_1540944.log).
"""
import itertools
import json
from pathlib import Path


def is_canonical_loopless_5(g: int) -> bool:
    for u in range(5):
        if (g >> (u * 5 + u)) & 1:
            return False
    # Exact canonicality check over all 120 permutations in S_5: g must be lex-minimum.
    for perm in itertools.permutations(range(5)):
        ng = 0
        for u in range(5):
            pu = perm[u]
            row = (g >> (u * 5)) & 31
            nrow = 0
            for v in range(5):
                if (row >> v) & 1:
                    nrow |= 1 << perm[v]
            ng |= nrow << (pu * 5)
        if ng < g:
            return False
    return True


def expand_implicit(n: int, att_out, exts):
    out2 = list(att_out)
    in2 = [0] * n
    for u in range(n):
        for v in range(u + 1, n):
            pair = (1 << u) | (1 << v)
            if any((e & pair) == pair for e in exts):
                continue
            if not ((att_out[u] >> v) & 1) and not ((att_out[v] >> u) & 1):
                out2[u] |= 1 << v
                out2[v] |= 1 << u
    for u in range(n):
        for v in range(n):
            if (out2[u] >> v) & 1:
                in2[v] |= 1 << u
    return out2, in2


def eval_af(n: int, att_out, att_in, self_att=0):
    full = (1 << n) - 1
    cf = []
    rng = [0] * (1 << n)
    adm = []
    for s in range(1 << n):
        if s & self_att:
            continue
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


def canon_sig(n: int, exts, perms):
    # Canonicalize using frequency pre-sort or full perms on small exts
    freq = [0] * n
    for e in exts:
        for u in range(n):
            if (e >> u) & 1:
                freq[u] += 1
    # Only permutations respecting sorted frequency buckets? No, fast frequency bucket perms:
    ord_u = sorted(range(n), key=lambda u: freq[u])
    buckets = []
    i = 0
    while i < n:
        j = i + 1
        while j < n and freq[ord_u[j]] == freq[ord_u[i]]:
            j += 1
        buckets.append(ord_u[i:j])
        i = j
    # Enumerate permutations mapping each bucket onto sorted target positions
    best = None
    target_pos = []
    pos = 0
    for b in buckets:
        target_pos.append(list(range(pos, pos + len(b))))
        pos += len(b)
    for prod in itertools.product(*(itertools.permutations(b) for b in buckets)):
        p = [0] * n
        for bi, tup in enumerate(prod):
            for k, orig_u in enumerate(tup):
                p[orig_u] = target_pos[bi][k]
        ns = tuple(sorted(sum((1 << p[u]) for u in range(n) if (e >> u) & 1) for e in exts))
        if best is None or ns < best:
            best = ns
    return best


def verify_all(bundle_dir: Path):
    wit = json.loads((bundle_dir / "witnesses" / "ethos_af_witnesses.json").read_text())

    # 1. Exhaustive n = 1..4
    for n in [1, 2, 3, 4]:
        full = (1 << n) - 1
        sig_stb, sig_sem, sig_prf, sig_stg = set(), set(), set(), set()
        for r_bits in range(1 << (n * n)):
            att_out = [0] * n
            att_in = [0] * n
            self_att = 0
            for u in range(n):
                row = (r_bits >> (u * n)) & full
                att_out[u] = row
                if (row >> u) & 1:
                    self_att |= (1 << u)
                for v in range(n):
                    if (row >> v) & 1:
                        att_in[v] |= (1 << u)
            stb, sem, prf, stg = eval_af(n, att_out, att_in, self_att)
            if is_compact(n, stb): sig_stb.add(stb)
            if is_compact(n, sem): sig_sem.add(sem)
            if is_compact(n, prf): sig_prf.add(prf)
            if is_compact(n, stg): sig_stg.add(stg)
        exp = wit["n1_to_n4_labeled"][str(n)]
        if not (len(sig_stb) == exp["stb"] and len(sig_sem) == exp["sem"]): raise RuntimeError("Verification failed")
        if not (len(sig_prf) == exp["prf"] and len(sig_stg) == exp["stg"]): raise RuntimeError("Verification failed")
        if not (sig_stb == sig_sem == sig_prf == sig_stg): raise RuntimeError("Verification failed")

    # 2. All 9,608 canonical loopless n = 5 AFs
    def _valid_mask5(m: int) -> bool:
        if not (0 <= m < (1 << 25)):
            return False
        for u in range(5):
            if (m >> (u * 5 + u)) & 1:
                return False
        return True

    canon5 = [int(line.strip()) for line in (bundle_dir / "raw" / "canon5_9608.txt").read_text().splitlines() if line.strip()]
    if not (len(canon5) == 9608 and len(set(canon5)) == 9608): raise RuntimeError("Verification failed")
    if not all(_valid_mask5(m) for m in canon5): raise RuntimeError("Mask out of range or diagonal bit set")
    # Negative controls for mask range and diagonal-bit validation
    neg_controls = 0
    for bad_m in (-1, 1 << 25, 1 << 0):
        if _valid_mask5(bad_m):
            raise RuntimeError(f"Negative control failed for mask={bad_m}")
        neg_controls += 1
    c5_stb = c5_sem = c5_prf = c5_stg = na5_sem = na5_prf = 0
    iso5_stb, iso5_sem, iso5_prf, iso5_stg = set(), set(), set(), set()
    for g in canon5:
        if not (is_canonical_loopless_5(g)): raise RuntimeError("Verification failed")
        att_out = [(g >> (u * 5)) & 31 for u in range(5)]
        att_in = [0] * 5
        for u in range(5):
            for v in range(5):
                if (att_out[u] >> v) & 1:
                    att_in[v] |= (1 << u)
        stb, sem, prf, stg = eval_af(5, att_out, att_in, 0)
        if is_compact(5, stb):
            c5_stb += 1
            iso5_stb.add(canon_sig(5, stb, None))
        if is_compact(5, sem):
            c5_sem += 1
            iso5_sem.add(canon_sig(5, sem, None))
            out2, in2 = expand_implicit(5, att_out, sem)
            if out2 != att_out:
                _, sem2, _, _ = eval_af(5, out2, in2, 0)
                if sem2 != sem:
                    na5_sem += 1
        if is_compact(5, prf):
            c5_prf += 1
            iso5_prf.add(canon_sig(5, prf, None))
            out2, in2 = expand_implicit(5, att_out, prf)
            if out2 != att_out:
                _, _, prf2, _ = eval_af(5, out2, in2, 0)
                if prf2 != prf:
                    na5_prf += 1
        if is_compact(5, stg):
            c5_stg += 1
            iso5_stg.add(canon_sig(5, stg, None))
    if not ((c5_stb, c5_sem, c5_prf, c5_stg) == (524, 524, 524, 791)): raise RuntimeError("Verification failed")
    if not ((na5_sem, na5_prf) == (0, 0)): raise RuntimeError("Verification failed")
    if not (len(iso5_stb) == 34 and iso5_stb == iso5_sem == iso5_prf == iso5_stg): raise RuntimeError("Verification failed")

    # 3. Undirected 6-vertex MIS signatures = 156
    undir6 = set()
    for m15 in range(1 << 15):
        adj = [0] * 6
        b = 0
        for u in range(6):
            for v in range(u + 1, 6):
                if (m15 >> b) & 1:
                    adj[u] |= (1 << v)
                    adj[v] |= (1 << u)
                b += 1
        cf = [s for s in range(64) if not any(((s >> u) & 1) and (adj[u] & s) for u in range(6))]
        mis = tuple(s for s in cf if not any(t != s and (s & t) == s for t in cf))
        undir6.add(canon_sig(6, mis, None))
    if not (len(undir6) == 156): raise RuntimeError("Verification failed")

    # 4. Verify minimal n=6 non-symmetric compact stable witnesses F1, F2
    extra_iso = set()
    for witem in wit["n6_non_symmetric_compact_witnesses"]:
        att_out = [0] * 6
        att_in = [0] * 6
        for u, v in witem["edges"]:
            att_out[u] |= (1 << v)
            att_in[v] |= (1 << u)
        stb, sem, prf, stg = eval_af(6, att_out, att_in, 0)
        if not (is_compact(6, stb) and stb == sem == prf == stg): raise RuntimeError("Verification failed")
        out2, _ = expand_implicit(6, att_out, stb)
        if not (out2 == att_out): raise RuntimeError("Verification failed")  # every non-cooccurring pair already has a directed attack
        # Shared {0,1,2} obstruction: {0,1}, {0,2}, {1,2} each appear in an extension, yet {0,1,2} is not an extension.
        if not (all(any(((e >> u) & 1) and ((e >> v) & 1) for e in stb) for u, v in [(0, 1), (0, 2), (1, 2)])): raise RuntimeError("Verification failed")
        if not ((1 | 2 | 4) not in stb): raise RuntimeError("Verification failed")
        decoded = sorted([u for u in range(6) if (s >> u) & 1] for s in stb)
        if not (decoded == witem["expected_exts_sorted"]): raise RuntimeError("Verification failed")
        cs = canon_sig(6, stb, None)
        if not (cs not in undir6): raise RuntimeError("Verification failed")
        extra_iso.add(cs)
    if not (len(extra_iso) == 2): raise RuntimeError("Verification failed")

    # 5. Cross-check n = 6 full 1,540,944 exhaustive log
    log6 = (bundle_dir / "raw" / "n6_exhaustive_1540944.log").read_text()
    if not ("N6_LOOPLESS_CANON=1540944" in log6): raise RuntimeError("Verification failed")
    if not ("N6_SUMMARY comp_af=(36379,36379,36379,68675) sig_iso=(stb=158,sem=158,prf=158,stg=158) extra_vs_stb=(prf=0,sem=0,stg=0) prf_stg_minus_stb=0 sem_stg_minus_stb=0 non_anal=(sem=0,prf=0)" in log6): raise RuntimeError("Verification failed")

    print(
        f"ETHOS_COMPACT_AF_VERIFIED n1_n4_labeled_equal=1 n5_canon=9608 n5_iso=34 "
        f"n6_undir=156 n6_extra_asym=2 n6_log_match=1 neg_controls={neg_controls}"
    )


if __name__ == "__main__":
    verify_all(Path(__file__).resolve().parent.parent)
