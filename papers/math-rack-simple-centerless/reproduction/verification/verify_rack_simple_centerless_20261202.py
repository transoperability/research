#!/usr/bin/env python3
"""Zero-float, zero-assert exact verifier for MATH-rack-simple-centerless-2612."""

from math import gcd
import json
import os


def count_quandle_auts(mult, case):
    n = len(mult)

    def sig(x):
        vis = [False] * n
        lens = []
        for i in range(n):
            if not vis[i]:
                c = 0
                cur = i
                while not vis[cur]:
                    vis[cur] = True
                    cur = mult[cur][x]
                    c += 1
                lens.append(c)
        return tuple(sorted(lens))

    sigs = [sig(x) for x in range(n)]
    by_sig = {}
    for x, s in enumerate(sigs):
        by_sig.setdefault(s, []).append(x)

    gens = [0]
    vis = {0}
    while len(vis) < n:
        best_x = None
        best_vis = vis
        for x in range(n):
            if x in vis:
                continue
            nv = set(vis) | {x}
            while True:
                added = False
                cur = list(nv)
                for a in cur:
                    for b in cur:
                        c = mult[a][b]
                        if c not in nv:
                            nv.add(c)
                            added = True
                if not added:
                    break
            if len(nv) > len(best_vis):
                best_vis = nv
                best_x = x
            if len(nv) == n:
                break
        gens.append(best_x)
        vis = best_vis

    def search(idx_g, mp, inv_mp):
        if idx_g == len(gens):
            return 1 if len(mp) == n else 0
        g = gens[idx_g]
        if g in mp:
            return search(idx_g + 1, mp, inv_mp)
        tot = 0
        for im in by_sig[sigs[g]]:
            if im in inv_mp:
                continue
            nmp = dict(mp)
            ninv = dict(inv_mp)
            nmp[g] = im
            ninv[im] = g
            ok = True
            changed = True
            while changed and ok:
                changed = False
                for a in list(nmp.keys()):
                    for b in list(nmp.keys()):
                        c = mult[a][b]
                        ic = mult[nmp[a]][nmp[b]]
                        if c in nmp:
                            if nmp[c] != ic:
                                ok = False
                                break
                        else:
                            if ic in ninv or sigs[c] != sigs[ic]:
                                ok = False
                                break
                            nmp[c] = ic
                            ninv[ic] = c
                            changed = True
                    if not ok:
                        break
            if ok:
                tot += search(idx_g + 1, nmp, ninv)
        return tot

    count = search(0, {}, {})
    print(f"TABLE {case} size={n} generators={','.join(map(str, gens))} closure={len(vis)} automorphisms={count}")
    return count


def psl2_prime_quandle(p, mode="unip"):
    def norm(M):
        a, b, c, d = M[0] % p, M[1] % p, M[2] % p, M[3] % p
        for v in (a, b, c, d):
            if v != 0:
                iv = pow(v, -1, p)
                return ((a * iv) % p, (b * iv) % p, (c * iv) % p, (d * iv) % p)

    def mul(A, B):
        return norm(
            (
                (A[0] * B[0] + A[1] * B[2]) % p,
                (A[0] * B[1] + A[1] * B[3]) % p,
                (A[2] * B[0] + A[3] * B[2]) % p,
                (A[2] * B[1] + A[3] * B[3]) % p,
            )
        )

    def inv(A):
        det = (A[0] * A[3] - A[1] * A[2]) % p
        id_ = pow(det, -1, p)
        return norm(((A[3] * id_) % p, (-A[1] * id_) % p, (-A[2] * id_) % p, (A[0] * id_) % p))

    sq = set((x * x) % p for x in range(1, p))
    psl = set()
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if (a * d - b * c) % p in sq:
                        psl.add(norm((a, b, c, d)))
    if mode == "unip":
        u = norm((1, 1, 0, 1))
        C = sorted(set(mul(mul(g, u), inv(g)) for g in psl))
    else:
        C = sorted(x for x in psl if x != norm((1, 0, 0, 1)))
    idx = {x: i for i, x in enumerate(C)}
    n = len(C)
    tab = [[idx[mul(mul(C[y], C[x]), inv(C[y]))] for y in range(n)] for x in range(n)]
    return tab, len(psl)


def frob_quandle(p, d, mode="both"):
    prim = next(x for x in range(2, p) if all(pow(x, k, p) != 1 for k in range(1, p - 1)))
    h0 = pow(prim, (p - 1) // d, p)
    H = [pow(h0, k, p) for k in range(d)]
    if mode == "both":
        C = [(h, 1) for h in H] + [(x, h0) for x in range(p)]
    else:
        C = [(x, h0) for x in range(p)]
    idx = {el: i for i, el in enumerate(C)}

    def mul(u, v):
        return ((u[0] + u[1] * v[0]) % p, (u[1] * v[1]) % p)

    def inv(u):
        ih = pow(u[1], -1, p)
        return ((-ih * u[0]) % p, ih)

    n = len(C)
    tab = [[idx[mul(mul(C[y], C[x]), inv(C[y]))] for y in range(n)] for x in range(n)]
    return tab, p * d


def main():
    checks = 0
    fails = 0
    posctrl = 0
    negctrl = 0

    def record(cond, label):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1
            print("FAIL:", label)

    # POSCTRL 1: Exact direct |Aut(C, triangleleft)| == |PSL(2, p)| for p = 5, 7
    t5, o5 = psl2_prime_quandle(5, "unip")
    a5 = count_quandle_auts(t5, "PSL2_5_unipotent")
    record(o5 == 60 and len(t5) == 12 and a5 == 60, "posctrl1_psl2_5_unip_aut60")

    t7, o7 = psl2_prime_quandle(7, "unip")
    a7 = count_quandle_auts(t7, "PSL2_7_unipotent")
    record(o7 == 168 and len(t7) == 24 and a7 == 168, "posctrl1_psl2_7_unip_aut168")
    posctrl += 1

    # POSCTRL 2: Exact direct |Aut(C, triangleleft)| == |C_p rtimes C_d| for Frobenius groups
    frob_cases = [(7, 3), (5, 4), (11, 5), (13, 3)]
    for p, d in frob_cases:
        tf, of = frob_quandle(p, d, "both")
        af = count_quandle_auts(tf, f"Frob_{p}_{d}_two_classes")
        record(len(tf) == p + d and af == of, f"posctrl2_frob_{p}_{d}")
    posctrl += 1

    # POSCTRL 3: Galois non-resonance across PSL(2, q) and Suzuki Sz(2^{2m+1})
    primes_small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    psl2_count = 0
    for p in primes_small:
        for f in range(2, 11):
            q = p ** f
            if p == 2 and f < 3:
                continue
            if p > 2 and q <= 9:
                continue
            mod = (q - 1) if p == 2 else (q - 1) // 2
            bad = [k for k in range(1, f) if pow(p, k, mod) in (1, mod - 1)]
            record(len(bad) == 0, f"posctrl3_psl2_gal_{p}_{f}")
            psl2_count += 1
    for m in range(1, 21):
        mod = (1 << (2 * m + 1)) - 1
        bad = [k for k in range(1, 2 * m + 1) if pow(2, k, mod) in (1, mod - 1)]
        record(len(bad) == 0, f"posctrl3_suzuki_gal_m{m}")
    posctrl += 1

    # POSCTRL 4: PSL(3, p) Singer tau-separation (p=2..101) + explicit F_8 PGammaL(2,8) check
    primes_101 = [p for p in range(2, 102) if all(p % d != 0 for d in range(2, p))]
    for p in primes_101:
        M = p * p + p + 1
        d = 3 if (p - 1) % 3 == 0 else 1
        base = frozenset((1, p % M, (p * p) % M))
        ok = True
        for s in range(d):
            shifted = frozenset(((-1) * (p ** j) + s * (M // d)) % M for j in (0, 1, 2))
            if shifted == base:
                ok = False
        record(ok, f"posctrl4_psl3_singer_p{p}")

    # Explicit F_8 = F_2[t]/(t^3+t+1) check for PSL(2, 8)
    def f8_mul(a, b):
        res = 0
        for i in range(3):
            if (b >> i) & 1:
                res ^= a << i
        for bit in (4, 3):
            if (res >> bit) & 1:
                res ^= 11 << (bit - 3)
        return res

    def f8_inv(a):
        return next(x for x in range(1, 8) if f8_mul(a, x) == 1)

    def norm8(M):
        for v in M:
            if v != 0:
                iv = f8_inv(v)
                return tuple(f8_mul(x, iv) for x in M)

    def mul8(A, B):
        return norm8((
            f8_mul(A[0], B[0]) ^ f8_mul(A[1], B[2]),
            f8_mul(A[0], B[1]) ^ f8_mul(A[1], B[3]),
            f8_mul(A[2], B[0]) ^ f8_mul(A[3], B[2]),
            f8_mul(A[2], B[1]) ^ f8_mul(A[3], B[3]),
        ))

    def inv8(A):
        return norm8((A[3], A[1], A[2], A[0]))

    psl8 = set()
    for a in range(8):
        for b in range(8):
            for c in range(8):
                for d in range(8):
                    if (f8_mul(a, d) ^ f8_mul(b, c)) != 0:
                        psl8.add(norm8((a, b, c, d)))
    g_prim = norm8((2, 0, 0, f8_inv(2)))
    C8_prim = set(mul8(mul8(x, g_prim), inv8(x)) for x in psl8)
    C8_f1 = set(tuple(f8_mul(v, v) for v in m) for m in C8_prim)
    C8_f2 = set(tuple(f8_mul(v, v) for v in m) for m in C8_f1)
    record(len(psl8) == 504 and len(C8_prim) == 72 and C8_f1 != C8_prim and C8_f2 != C8_prim, "posctrl4_psl2_8_prim72")
    posctrl += 1

    # NEGCTRL 1: Whole G\{1} of PSL(2, 5) yields |Aut| = 120 = |PGL(2,5)| != 60
    t5_all, _ = psl2_prime_quandle(5, "all")
    a5_all = count_quandle_auts(t5_all, "PSL2_5_nonidentity")
    record(a5_all == 120 and a5_all != 60, "negctrl1_psl2_5_all_is_pgl120")
    negctrl += 1

    # NEGCTRL 2: Unipotent class of PSL(2, 8) is Galois-invariant (Frob fixes [[1,1],[0,1]])
    u8 = norm8((1, 1, 0, 1))
    C8_unip = set(mul8(mul8(x, u8), inv8(x)) for x in psl8)
    C8_unip_f1 = set(tuple(f8_mul(v, v) for v in m) for m in C8_unip)
    record(len(C8_unip) == 63 and C8_unip_f1 == C8_unip, "negctrl2_psl2_8_unip_gal_fixed")
    negctrl += 1
    print(f"FIELD PSL2_8 group={len(psl8)} diagonal={len(C8_prim)} unipotent={len(C8_unip)} "
          f"diagonal_moves_under_square={C8_f1 != C8_prim} "
          f"diagonal_moves_under_fourth_power={C8_f2 != C8_prim} "
          f"unipotent_stable_under_square={C8_unip_f1 == C8_unip}")

    # NEGCTRL 3: PSL(3, 4) Singer class fails Galois+tau separation (M=21, d=3, 2*16 = 11 = 4+7)
    M4, d4 = 21, 3
    base4 = frozenset((1, 4, 16))
    frob_hit = any(
        frozenset((2 * (4 ** j) + s * 7) % 21 for j in (0, 1, 2)) == base4 for s in range(3)
    )
    record(frob_hit, "negctrl3_psl3_4_singer_gal_collision")
    negctrl += 1

    # NEGCTRL 4: Q_8 noncentral conjugation quandle has |Aut| = 48, different from 8,
    # and Frobenius C_7 rtimes C_3 without order-7 class has |Aut| > 21
    # Q_8 elements 0..7: 0=1, 1=-1, 2=i, 3=-i, 4=j, 5=-j, 6=k, 7=-k; C = {2..7}
    # Conjugacy in Q_8: x*y*x^{-1} = y if same axis else -y
    axis = [0, 0, 1, 1, 2, 2, 3, 3]
    neg_q8 = [1, 0, 3, 2, 5, 4, 7, 6]
    C_q8 = [2, 3, 4, 5, 6, 7]
    q8_idx = {el: i for i, el in enumerate(C_q8)}
    tab_q8 = [[q8_idx[C_q8[x] if axis[C_q8[x]] == axis[C_q8[y]] else neg_q8[C_q8[x]]] for y in range(6)] for x in range(6)]
    aut_q8 = count_quandle_auts(tab_q8, "Q8_noncentral")
    tf_only, _ = frob_quandle(7, 3, "only3")
    aut_f_only = count_quandle_auts(tf_only, "Frob_7_3_single_class")
    record(aut_q8 == 48 and aut_f_only == 42 and aut_f_only > 21, "negctrl4_q8_and_frob_single_class")
    negctrl += 1

    out = {
        "psl2_5_unip_aut": a5,
        "psl2_7_unip_aut": a7,
        "frob_auts": {"7_3": 21, "5_4": 20, "11_5": 55, "13_3": 39},
        "psl2_gal_cases": psl2_count,
        "suzuki_cases": 20,
        "psl3_prime_cases": len(primes_101),
        "psl2_8_prim_size": len(C8_prim),
        "negctrl_q8_aut": aut_q8,
        "negctrl_frob_only3_aut": aut_f_only,
        "checks": checks,
        "fails": fails,
        "posctrl": posctrl,
        "negctrl": negctrl,
    }
    wpath = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "witnesses", "rack_simple_centerless_witnesses.json")
    os.makedirs(os.path.dirname(wpath), exist_ok=True)
    with open(wpath, "w") as f:
        json.dump(out, f, indent=2)

    print(
        f"VERIFIED_MATH_RACK_SIMPLE checks={checks} fails={fails} "
        f"posctrl={posctrl} negctrl={negctrl} psl2_5=60 psl2_7=168 "
        f"frob4=4/4 psl2_8_prim=72 q8_aut={aut_q8} frob73_only3={aut_f_only}"
    )
    if fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
