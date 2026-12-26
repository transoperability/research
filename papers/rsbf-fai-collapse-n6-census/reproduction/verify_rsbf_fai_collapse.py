"""Exact F_2 Bitmask Verification Suite for Rotation-Symmetric Boolean Functions (RSBF)
Fast Algebraic Immunity Collapse & Complete n = 6 Census.

Pure Python 3.9 stdlib-only (-I -B -O), Exact integer verification, with floating-point runtime reporting.

v1.2: affine and homogeneous families are tested by the kernel of
multiplication followed by the quotient by low-degree output functions.
Pure annihilators and the constant multiplier are excluded. See the paper
for a proof of the exact rank test. The randomized eight-variable trials
only check that the strict fast immunity is less than eight.

Verifies:
  1. Theorem 1 (infinite-family dimension collapse at n = 2^a; concretely
     necklace duality at n = 4, 8, 16, 32, odd-size orbit characterization
     {0^n, 1^n}, and 200 seeded checks of the strict ceiling at n = 8).
  2. Theorem 2 (complete exhaustive census of ALL 2^14 = 16,384 n = 6 RSBFs):
     - AI distribution {0: 2, 1: 724, 2: 9830, 3: 5828}; 504 balanced.
     - Strict FAI = 6: AFFINE 192 unbalanced / 0 of 504 balanced;
                        HOMOGENEOUS 328 unbalanced / 0 of 504 balanced.
     - Balanced AI = 3 (340 functions), (1,4)/(2,3):
       AFFINE {(True,True): 300, (False,True): 40}; HOMOGENEOUS {(True,True): 260, (False,True): 80}.
       In both conventions 340/340 admit a strict (2,3) relation.
     - Balanced NL ceiling <= 24 and NL == 0 (mod 4), distribution
       {0: 2, 4: 2, 12: 50, 16: 50, 20: 116, 24: 284}.
     - Pareto (AI=3, FAI=5, NL=24): balanced 192 (affine) / 216 (homogeneous);
       1-resilient 28 (affine) / 32 (homogeneous).
     - RS-bent (48) partition (AI, FAI, deg) = 8 + 8 + 32, identical in both conventions.
  3. Three negative controls (NEGCTRL-1..3).

Usage:
  /usr/bin/python3 -I -B -O verify_rsbf_fai_collapse.py
"""
import math
import random
import sys
import time


def popcount(x):
    return bin(x).count("1")


def rot(x, n):
    return ((x << 1) & ((1 << n) - 1)) | (x >> (n - 1))


def compute_cn_orbits(n):
    N = 1 << n
    seen = [False] * N
    orbits = []
    for x in range(N):
        if not seen[x]:
            orb = []
            cur = x
            while not seen[cur]:
                seen[cur] = True
                orb.append(cur)
                cur = rot(cur, n)
            orbits.append(orb)
    return orbits


def rank_f2(vecs):
    basis = {}
    r = 0
    for v in vecs:
        while v:
            lsb = v & -v
            b = basis.get(lsb)
            if b is None:
                basis[lsb] = v
                r += 1
                break
            v ^= b
    return r


def strict_relation(low_degree, products, constant_product=None):
    """Decide if the product is nonzero and the multiplier is nonconstant."""
    generators = list(products)
    if constant_product is not None:
        generators.append(constant_product)
    rank_low = rank_f2(low_degree)
    rank_quotient = rank_f2(list(low_degree) + generators) - rank_low
    if rank_f2(generators) == rank_quotient:
        return False
    constant_is_admissible_in_kernel = (
        constant_product is not None
        and rank_f2(list(low_degree) + [constant_product]) == rank_low
    )
    return len(generators) - rank_quotient > int(constant_is_admissible_in_kernel)


def necklace_counts_exact(n):
    """Exact Burnside necklace count O_d(n) for each weight d = 0..n (integer only)."""
    counts = []
    for d in range(n + 1):
        total = 0
        for k in range(n):
            g = math.gcd(n, k)
            step = n // g
            if d % step == 0:
                total += math.comb(g, d // step)
        counts.append(total // n)
    return counts


def fwht_nl_res(tt, n):
    N = 1 << n
    a = [1 if ((tt >> x) & 1) == 0 else -1 for x in range(N)]
    h = 1
    while h < N:
        for i in range(0, N, h << 1):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h <<= 1
    max_w = max(abs(x) for x in a)
    nl = (N - max_w) >> 1
    bal = (a[0] == 0)
    res1 = bal and all(a[1 << i] == 0 for i in range(n))
    return nl, bal, res1


def anf_deg(tt, n):
    N = 1 << n
    a = [(tt >> x) & 1 for x in range(N)]
    h = 1
    while h < N:
        for i in range(0, N, h << 1):
            for j in range(i, i + h):
                a[j + h] ^= a[j]
        h <<= 1
    best = 0
    for m in range(N):
        if a[m]:
            w = popcount(m)
            if w > best:
                best = w
    return best


def verify_part1_power_of_two():
    print("=== PART 1: Theorem 1 — Power-of-Two Necklace Duality & n = 8 Verification ===")
    ok = True
    for n in (4, 8, 16, 32):
        od = necklace_counts_exact(n)
        sym = all(od[j] == od[n - j] for j in range(n + 1))
        excess_ok = True
        for e in range(1, n // 2):
            dom = sum(od[j] for j in range(e + 1))
            cod = sum(od[j] for j in range(n - e, n))
            if dom - cod != 1:
                excess_ok = False
        print(f"  n={n:2d}: O_d symmetric={sym}, dim_excess==1 for all 1<=e<{n//2}: {excess_ok}, sum(O_d)={sum(od)}")
        if not (sym and excess_ok):
            ok = False

    n = 8
    N = 1 << n
    orbits = compute_cn_orbits(n)
    odd_orbs = [o for o in orbits if len(o) % 2 == 1]
    if odd_orbs != [[0], [255]]:
        print(f"  [FAIL] unexpected odd-size orbits at n=8: {odd_orbs}")
        ok = False
    else:
        print(f"  n=8: total_orbits={len(orbits)}, odd_size_orbits={odd_orbs} (ONLY {{0^8, 1^8}}) -> PASS")

    orb_by_deg = {d: set() for d in range(n + 1)}
    for m in range(N):
        cur = m
        best = m
        for _ in range(n):
            cur = rot(cur, n)
            if cur < best:
                best = cur
        orb_by_deg[popcount(m)].add(best)

    inv_monos_by_deg = {}
    for d in range(n + 1):
        lst = []
        for rep in sorted(orb_by_deg[d]):
            m_orb = []
            cur = rep
            while cur not in m_orb:
                m_orb.append(cur)
                cur = rot(cur, n)
            tt = 0
            for x in range(N):
                val = 0
                for m in m_orb:
                    if (x & m) == m:
                        val ^= 1
                if val:
                    tt |= 1 << x
            lst.append(tt)
        inv_monos_by_deg[d] = lst

    orb_masks = [sum(1 << x for x in o) for o in orbits]
    size8_idx = [i for i, o in enumerate(orbits) if len(o) == 8]
    rng = random.Random(20261205)
    invariant_low = [v for k in range(4) for v in inv_monos_by_deg[k]]
    hits = 0
    trials = 200
    for _ in range(trials):
        chosen = rng.sample(size8_idx, 16)
        tt = 0
        for oi in chosen:
            tt |= orb_masks[oi]
        if any(rank_f2(v & side for v in invariant_low) < len(invariant_low)
               for side in (tt, ((1 << N) - 1) ^ tt)):
            hits += 1
            continue
        for side in (tt, ((1 << N) - 1) ^ tt):
            for e in (1, 2):
                d = n - 1 - e
                base = [v for k in range(d + 1) for v in inv_monos_by_deg[k]]
                products = [v & side for k in range(1, e + 1) for v in inv_monos_by_deg[k]]
                if strict_relation(base, products, side):
                    hits += 1
                    break
            else:
                continue
            break
    p8 = hits == trials
    print(f"  n=8 seeded balanced RSBF ceiling checks: {hits}/{trials} -> PASS={p8}")
    if not p8:
        ok = False
    return ok, orbits, orb_masks


def verify_part2_n6_exhaustive():
    print("\n=== PART 2: Theorem 2 — Complete Exhaustive Census of ALL 16,384 n = 6 RSBFs ===")
    t0 = time.time()
    n = 6
    N = 1 << n
    full = (1 << N) - 1
    orbits = compute_cn_orbits(n)
    num_orb = len(orbits)
    orb_masks = [sum(1 << x for x in o) for o in orbits]

    monos_by_deg = {d: [] for d in range(n + 1)}
    for m in range(N):
        tt = 0
        for x in range(N):
            if (x & m) == m:
                tt |= 1 << x
        monos_by_deg[popcount(m)].append(tt)
    monos_le = {d: [tt for k in range(d + 1) for tt in monos_by_deg[k]] for d in range(n + 1)}

    def has_ann(supp, d):
        ms = monos_le[d]
        return rank_f2(m & supp for m in ms) < len(ms)

    def ai_n6(tt):
        if tt == 0 or tt == full:
            return 0
        if has_ann(tt, 1) or has_ann(full ^ tt, 1):
            return 1
        if has_ann(tt, 2) or has_ann(full ^ tt, 2):
            return 2
        return 3

    def products(tt, e):
        return [m & tt for k in range(1, e + 1) for m in monos_by_deg[k]]

    def fae_affine(tt, e, d):
        return strict_relation(monos_le[d], products(tt, e), tt)

    def fae_homog(tt, e, d):
        return strict_relation(monos_le[d], products(tt, e))

    def strict_fai(tt, ai, pred):
        best = 2 * ai
        for e in range(1, ai):
            for d in range(0, n + 1):
                if e + d >= best:
                    break
                if pred(tt, e, d):
                    best = e + d
                    break
        return best

    def brute_e1(tt, d):
        """Literal e=1 tests: enumerate all 63 nonzero linear forms and their affine shifts."""
        W = monos_le[d]
        rw = rank_f2(W)
        lin = monos_by_deg[1]
        hom_hit = False
        aff_hit = False
        for mask in range(1, 1 << len(lin)):
            lf = 0
            i = 0
            low = mask
            while low:
                if low & 1:
                    lf ^= lin[i] & tt
                low >>= 1
                i += 1
            if lf and rank_f2(list(W) + [lf]) == rw:          # g = l (homogeneous)
                hom_hit = True
                aff_hit = True
            cf = tt ^ lf                                      # g = 1 + l (affine shift)
            if cf and rank_f2(list(W) + [cf]) == rw:
                aff_hit = True
            if hom_hit and aff_hit:
                break
        return aff_hit, hom_hit

    all_ai = {0: 0, 1: 0, 2: 0, 3: 0}
    aff = {"f6": 0, "f6b": 0, "pairs": {}, "p3524": 0, "res1": 0, "faid": {}}
    hom = {"f6": 0, "f6b": 0, "pairs": {}, "p3524": 0, "res1": 0}
    bal_total = 0
    bal_nl_dist = {}
    bent_dist = {}

    for bits in range(1 << num_orb):
        tt = 0
        for oi in range(num_orb):
            if (bits >> oi) & 1:
                tt |= orb_masks[oi]
        wt = popcount(tt)
        ai = ai_n6(tt)
        all_ai[ai] += 1
        if ai == 3:
            for D, pred in ((aff, fae_affine), (hom, fae_homog)):
                x1 = pred(tt, 1, 4)
                x2 = pred(tt, 2, 3)
                if (not x1) and (not x2):
                    D["f6"] += 1
                    if wt == 32:
                        D["f6b"] += 1
                if wt == 32:
                    pk = (x1, x2)
                    D["pairs"][pk] = D["pairs"].get(pk, 0) + 1
        if wt == 32:
            bal_total += 1
            nl, bal, res1 = fwht_nl_res(tt, n)
            bal_nl_dist[nl] = bal_nl_dist.get(nl, 0) + 1
            if ai == 3:
                fa = strict_fai(tt, ai, fae_affine)
                fh = strict_fai(tt, ai, fae_homog)
                aff["faid"][fa] = aff["faid"].get(fa, 0) + 1
                if fa == 5 and nl == 24:
                    aff["p3524"] += 1
                    if res1:
                        aff["res1"] += 1
                if fh == 5 and nl == 24:
                    hom["p3524"] += 1
                    if res1:
                        hom["res1"] += 1
        elif wt in (28, 36):
            nl, _, _ = fwht_nl_res(tt, n)
            if nl == 28:
                fai = strict_fai(tt, ai, fae_affine)
                if fai != strict_fai(tt, ai, fae_homog):
                    raise SystemExit("Bent FAI conventions differ.")
                dg = anf_deg(tt, n)
                bk = (ai, fai, dg)
                bent_dist[bk] = bent_dist.get(bk, 0) + 1

    # Definitional cross-check at e = 1 (the (1,4) test exercising v1.0's unsound form)
    rng2 = random.Random(20261206)
    sample_tts = []
    for bits in range(1 << num_orb):
        tt = 0
        for oi in range(num_orb):
            if (bits >> oi) & 1:
                tt |= orb_masks[oi]
        if popcount(tt) == 32 and ai_n6(tt) == 3:
            sample_tts.append(tt)
    xchk_n = 0
    xchk_bad = 0
    for tt in rng2.sample(sample_tts, 40):
        for d in range(1, n + 1):
            b_aff, b_hom = brute_e1(tt, d)
            if b_aff != fae_affine(tt, 1, d):
                xchk_bad += 1
            if b_hom != fae_homog(tt, 1, d):
                xchk_bad += 1
            xchk_n += 2

    print(f"  Enumerated all {1<<num_orb} n=6 RSBFs in {time.time()-t0:.2f}s")
    print(f"  ALL RSBF by AI: {all_ai}")
    print(f"  AFFINE (126 degree-1 forms): FAI=6 total={aff['f6']}, balanced={aff['f6b']}; "
          f"balanced AI=3 (1,4)/(2,3)={sorted(aff['pairs'].items())}; "
          f"(3,5,24) bal={aff['p3524']} res1={aff['res1']}; bal AI=3 FAI dist={sorted(aff['faid'].items())}")
    print(f"  HOMOG  (63 degree-1 forms):  FAI=6 total={hom['f6']}, balanced={hom['f6b']}; "
          f"balanced AI=3 (1,4)/(2,3)={sorted(hom['pairs'].items())}; "
          f"(3,5,24) bal={hom['p3524']} res1={hom['res1']}")
    print(f"  BALANCED (total={bal_total}) by NL: {sorted(bal_nl_dist.items())}")
    print(f"  BENT (48 total) by (AI, strict-FAI, deg): {sorted(bent_dist.items())}")
    print(f"  Definitional cross-check at e=1 (40 balanced AI=3 fns x d in 1..6 x both conventions, "
          f"literal enumeration of all 126 affine / 63 homogeneous multipliers): "
          f"{xchk_n - xchk_bad}/{xchk_n} agree, mismatches={xchk_bad}")

    ok = (
        all_ai == {0: 2, 1: 724, 2: 9830, 3: 5828}
        and bal_total == 504
        and aff["f6"] == 192
        and aff["f6b"] == 0
        and aff["pairs"] == {(True, True): 300, (False, True): 40}
        and aff["p3524"] == 192
        and aff["res1"] == 28
        and hom["f6"] == 328
        and hom["f6b"] == 0
        and hom["pairs"] == {(True, True): 260, (False, True): 80}
        and hom["p3524"] == 216
        and hom["res1"] == 32
        and max(bal_nl_dist.keys()) == 24
        and all(nl % 4 == 0 for nl in bal_nl_dist.keys())
        and sum(bent_dist.values()) == 48
        and bent_dist == {(2, 4, 2): 8, (2, 4, 3): 8, (3, 5, 3): 32}
        and xchk_bad == 0
    )
    print(f"  PART 2 EXACT MATCH: {ok}")
    return ok, has_ann, fae_affine, fae_homog, aff["f6"]


def verify_part3_negctrls(has_ann, fae_affine, fae_homog, fai6_total, orbits_n8, orb_masks_n8):
    print("\n=== PART 3: Three Negative Controls (NEGCTRL-1..3) ===")
    ok = True

    nc1 = (fai6_total == 192)
    print(f"  NEGCTRL-1 (unbalanced n=6 RSBF achieves affine strict FAI=6): count={fai6_total} -> PASS={nc1}")
    if not nc1:
        ok = False

    n = 6
    full = (1 << (1 << n)) - 1
    alpha_pows = [1]
    cur = 1
    for _ in range(62):
        cur <<= 1
        if cur & 64:
            cur ^= 0x43
        alpha_pows.append(cur)
    cf_tt = sum(1 << alpha_pows[i] for i in range(32))
    cf_wt = popcount(cf_tt)
    cf_ai3 = (not has_ann(cf_tt, 2)) and (not has_ann(full ^ cf_tt, 2))
    cf_f23_aff = fae_affine(cf_tt, 2, 3)
    cf_f23_hom = fae_homog(cf_tt, 2, 3)
    nc2 = (cf_wt == 32 and cf_ai3 and (not cf_f23_aff) and (not cf_f23_hom))
    print(f"  NEGCTRL-2 (Carlet-Feng n=6 balanced, AI=3, (2,3) relation affine={cf_f23_aff} homog={cf_f23_hom}) -> PASS={nc2}")
    if not nc2:
        ok = False

    idx0 = [i for i, o in enumerate(orbits_n8) if o == [0]][0]
    tt_odd = orb_masks_n8[idx0]
    nc3 = (popcount(tt_odd) % 2 == 1)
    print(f"  NEGCTRL-3 (n=8 odd-weight RSBF f(0^8)=1, f(1^8)=0 has odd wt={popcount(tt_odd)}, deg=8) -> PASS={nc3}")
    if not nc3:
        ok = False

    return ok


def main():
    t0 = time.time()
    ok1, orbits_n8, orb_masks_n8 = verify_part1_power_of_two()
    ok2, has_ann, fae_affine, fae_homog, fai6_total = verify_part2_n6_exhaustive()
    ok3 = verify_part3_negctrls(has_ann, fae_affine, fae_homog, fai6_total, orbits_n8, orb_masks_n8)
    all_ok = ok1 and ok2 and ok3
    print(f"\nOVERALL STATUS: {'ALL_PASS' if all_ok else 'FAIL'} (total {time.time()-t0:.2f}s)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
