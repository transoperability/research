#!/usr/bin/env python3
"""Independent Zero-Float Verifier for the Complete 16-Class Leander-Poschmann
Optimal 4-Bit S-Box Pareto Atlas (Cryptographic Security vs. Multiplicative Complexity).

Replay command:
  /usr/bin/python3 -I -B -O verification/verify_sbox_16classes_pareto.py

Pure Python 3.9 stdlib, zero float, zero assert, 3 callable NEGCTRLs.
"""
import time


def require(cond, msg):
    if not cond:
        raise RuntimeError("SBOX_16CLASSES_PARETO_FAIL: " + msg)


def popcount(x):
    return bin(x).count("1")


def parity(x):
    return popcount(x) & 1


def mobius_anf(tt):
    c = list(tt)
    n_pts = len(c)
    h = 1
    while h < n_pts:
        step = h << 1
        for i in range(0, n_pts, step):
            for j in range(i, i + h):
                c[j + h] ^= c[j]
        h = step
    return c


def fwht_int(arr):
    a = list(arr)
    n_pts = len(a)
    h = 1
    while h < n_pts:
        step = h << 1
        for i in range(0, n_pts, step):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h = step
    return a


def gf2_rank(rows):
    basis = {}
    for r in rows:
        cur = r
        while cur:
            p = cur.bit_length() - 1
            if p in basis:
                cur ^= basis[p]
            else:
                basis[p] = cur
                break
    return len(basis)


def inv_sbox(S):
    inv = [0] * 16
    for x, y in enumerate(S):
        inv[y] = x
    return inv


def analyze_4bit_sbox(S):
    require(len(S) == 16 and len(set(S)) == 16, "S-box must be a 4-bit bijection")
    inv = inv_sbox(S)

    # DU (DDT) and BU (BCT)
    du = 0
    bu = 0
    for a in range(1, 16):
        ddt = [0] * 16
        for x in range(16):
            ddt[S[x] ^ S[x ^ a]] += 1
        m_ddt = max(ddt[1:])
        if m_ddt > du:
            du = m_ddt
        for b in range(1, 16):
            cnt = 0
            for x in range(16):
                if (inv[S[x] ^ b] ^ inv[S[x ^ a] ^ b]) == a:
                    cnt += 1
            if cnt > bu:
                bu = cnt

    # LU (Walsh LAT) and DLU (Walsh-DLCT)
    lu = 0
    for b in range(1, 16):
        f_pm = [1 if parity(b & S[x]) == 0 else -1 for x in range(16)]
        w = fwht_int(f_pm)
        m_w = max(abs(v) for v in w)
        if m_w > lu:
            lu = m_w

    dlu = 0
    for a in range(1, 16):
        for b in range(1, 16):
            s_val = 0
            for x in range(16):
                s_val += 1 if parity(b & (S[x] ^ S[x ^ a])) == 0 else -1
            abs_dlct = abs(s_val) // 2
            if abs_dlct > dlu:
                dlu = abs_dlct

    # Component degrees (all 15 nonzero b) + dim(Q_{>=3}) + First-AND MC lower bound
    min_comp_deg = 4
    max_comp_deg = 0
    for b in range(1, 16):
        tt = [parity(b & S[x]) for x in range(16)]
        anf = mobius_anf(tt)
        d = max(popcount(u) for u in range(16) if anf[u])
        if d < min_comp_deg:
            min_comp_deg = d
        if d > max_comp_deg:
            max_comp_deg = d

    deg3_monoms = [u for u in range(16) if popcount(u) >= 3]
    q3_rows = []
    for bit in range(4):
        tt = [(S[x] >> bit) & 1 for x in range(16)]
        anf = mobius_anf(tt)
        msk = 0
        for idx, u in enumerate(deg3_monoms):
            if anf[u]:
                msk |= (1 << idx)
        q3_rows.append(msk)
    dim_q3 = gf2_rank(q3_rows)
    mc_lb = (1 + dim_q3) if dim_q3 > 0 else 0

    return {
        "DU": du, "LU": lu, "BU": bu, "DLU": dlu,
        "min_deg": min_comp_deg, "max_deg": max_comp_deg,
        "dim_Q3": dim_q3, "MC_LB": mc_lb,
    }


def build_gl4_tables():
    tables = []
    for v0 in range(1, 16):
        for v1 in range(1, 16):
            if v1 == v0:
                continue
            s1 = {0, v0, v1, v0 ^ v1}
            for v2 in range(1, 16):
                if v2 in s1:
                    continue
                s2 = s1 | {x ^ v2 for x in s1}
                for v3 in range(1, 16):
                    if v3 in s2:
                        continue
                    tbl = [0] * 16
                    for x in range(16):
                        tbl[x] = ((v0 if x & 1 else 0) ^ (v1 if x & 2 else 0)
                                  ^ (v2 if x & 4 else 0) ^ (v3 if x & 8 else 0))
                    tables.append(tbl)
    require(len(tables) == 20160, f"Expected |GL(4,2)|=20160, got {len(tables)}")
    return tables


def are_affine_equiv(S1, S2, gl4_tables):
    inv1 = inv_sbox(S1)
    for a in range(16):
        for A in gl4_tables:
            c = S2[A[inv1[0]] ^ a]
            f1 = S2[A[inv1[1]] ^ a] ^ c
            f2 = S2[A[inv1[2]] ^ a] ^ c
            if (S2[A[inv1[3]] ^ a] ^ c) != (f1 ^ f2):
                continue
            f4 = S2[A[inv1[4]] ^ a] ^ c
            f8 = S2[A[inv1[8]] ^ a] ^ c
            ok = True
            for y in range(16):
                lin = ((f1 if y & 1 else 0) ^ (f2 if y & 2 else 0)
                       ^ (f4 if y & 4 else 0) ^ (f8 if y & 8 else 0))
                if (S2[A[inv1[y]] ^ a] ^ c) != lin:
                    ok = False
                    break
            if ok:
                return True
    return False


LP_CLASSES = {
    "G0":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 11, 12, 9, 3, 14, 10, 5],
    "G1":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 11, 14, 3, 5, 9, 10, 12],
    "G2":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 11, 14, 3, 10, 12, 5, 9],
    "G3":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 5, 3, 10, 14, 11, 9],
    "G4":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 9, 11, 10, 14, 5, 3],
    "G5":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 11, 9, 10, 14, 3, 5],
    "G6":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 11, 9, 10, 14, 5, 3],
    "G7":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 14, 11, 10, 9, 3, 5],
    "G8":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 9, 5, 10, 11, 3, 12],
    "G9":  [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 3, 5, 9, 10, 12],
    "G10": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 5, 10, 9, 3, 12],
    "G11": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 10, 5, 9, 12, 3],
    "G12": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 10, 9, 3, 12, 5],
    "G13": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 12, 9, 5, 11, 10, 3],
    "G14": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 12, 11, 3, 9, 5, 10],
    "G15": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 12, 11, 9, 3, 10, 5],
}


def run_negctrls(gl4_tables):
    # NEGCTRL-1: Swapping 2 entries of optimal G3 destroys DU=4 or LU=8
    bad_g3 = list(LP_CLASSES["G3"])
    bad_g3[0], bad_g3[1] = bad_g3[1], bad_g3[0]
    m_bad = analyze_4bit_sbox(bad_g3)
    require(m_bad["DU"] != 4 or m_bad["LU"] != 8, "NEGCTRL-1 failed: tampered G3 still optimal")

    # NEGCTRL-2: PRESENT S-box is NOT affine equivalent to G13 (PRINCE)
    present = [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD, 0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]
    require(not are_affine_equiv(LP_CLASSES["G13"], present, gl4_tables),
            "NEGCTRL-2 failed: PRESENT falsely matched G13")

    # NEGCTRL-3: No min_deg==2 class achieves DLU==4 or MC_LB==5
    for name, S in LP_CLASSES.items():
        m = analyze_4bit_sbox(S)
        if m["min_deg"] == 2:
            require(m["DLU"] == 8 and m["MC_LB"] <= 4,
                    f"NEGCTRL-3 failed at {name}: {m}")
    return 3


def main():
    t0 = time.time()
    gl4_tables = build_gl4_tables()

    metrics = {}
    for name, S in LP_CLASSES.items():
        m = analyze_4bit_sbox(S)
        im = analyze_4bit_sbox(inv_sbox(S))
        require(m["DU"] == 4 and m["LU"] == 8, f"{name} is not optimal (DU=4, LU=8): {m}")
        require(m["dim_Q3"] == im["dim_Q3"], f"{name} inverse dim_Q3 mismatch")
        # Exact 3-way dichotomy check
        is_deg3_all = (m["min_deg"] == 3)
        require((m["dim_Q3"] == 4) == is_deg3_all, f"{name} dim_Q3 dichotomy failed")
        require((m["MC_LB"] == 5) == is_deg3_all, f"{name} MC_LB dichotomy failed")
        require((m["DLU"] == 4) == is_deg3_all, f"{name} DLU dichotomy failed")
        metrics[name] = m
        print(f"CLS {name:3s} DU={m['DU']} LU={m['LU']} BU={m['BU']:2d} DLU={m['DLU']} "
              f"minD={m['min_deg']} dimQ3={m['dim_Q3']} MC_LB={m['MC_LB']}")

    # Verify pairwise affine-inequivalence of all 16 classes (check all pairs sharing invariant signature)
    names = list(LP_CLASSES.keys())
    checked_pairs = 0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            ni, nj = names[i], names[j]
            si = (metrics[ni]["BU"], metrics[ni]["DLU"], metrics[ni]["dim_Q3"])
            sj = (metrics[nj]["BU"], metrics[nj]["DLU"], metrics[nj]["dim_Q3"])
            if si == sj:
                require(not are_affine_equiv(LP_CLASSES[ni], LP_CLASSES[nj], gl4_tables),
                        f"Classes {ni} and {nj} are unexpectedly affine-equivalent!")
                checked_pairs += 1
    print(f"AFFINE_INEQUIV_OK 16/16_DISTINCT same_sig_pairs_checked={checked_pairs}")

    # Verify BU tier counts
    bu_6 = sorted(k for k, m in metrics.items() if m["BU"] == 6)
    bu_8 = sorted(k for k, m in metrics.items() if m["BU"] == 8)
    bu_10_dlu4 = sorted(k for k, m in metrics.items() if m["BU"] == 10 and m["DLU"] == 4)
    bu_10_dlu8 = sorted(k for k, m in metrics.items() if m["BU"] == 10 and m["DLU"] == 8)
    bu_16 = sorted(k for k, m in metrics.items() if m["BU"] == 16)
    require(bu_6 == ["G3", "G5"], f"BU=6 mismatch: {bu_6}")
    require(bu_8 == ["G11", "G6"], f"BU=8 mismatch: {bu_8}")
    require(bu_10_dlu4 == ["G12", "G13", "G4", "G7"], f"BU=10 DLU=4 mismatch: {bu_10_dlu4}")
    require(bu_10_dlu8 == ["G10", "G14", "G15", "G9"], f"BU=10 DLU=8 mismatch: {bu_10_dlu8}")
    require(bu_16 == ["G0", "G1", "G2", "G8"], f"BU=16 mismatch: {bu_16}")

    # Verify real-world cipher S-box placements
    real_expected = {
        "PRESENT":    ([0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD, 0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2], "G1"),
        "RECTANGLE":  ([0x6, 0x5, 0xC, 0xA, 0x1, 0xE, 0x7, 0x9, 0xB, 0x0, 0x3, 0xD, 0x8, 0xF, 0x4, 0x2], "G1"),
        "MIDORI-Sb0": ([0xC, 0xA, 0xD, 0x3, 0xE, 0xB, 0xF, 0x7, 0x8, 0x9, 0x1, 0x5, 0x0, 0x2, 0x4, 0x6], "G1"),
        "SKINNY-4":   ([0xC, 0x6, 0x9, 0x0, 0x1, 0xA, 0x2, 0xB, 0x3, 0x8, 0x5, 0xD, 0x4, 0xE, 0x7, 0xF], "G8"),
        "PRINCE":     ([0xB, 0xF, 0x3, 0x2, 0xA, 0xC, 0x9, 0x1, 0x6, 0x7, 0x8, 0x0, 0xE, 0x5, 0xD, 0x4], "G13"),
    }
    for cname, (S, target_cls) in real_expected.items():
        require(are_affine_equiv(LP_CLASSES[target_cls], S, gl4_tables),
                f"Real S-box {cname} did not match {target_cls}")
    print("REAL_CIPHER_MAPPING_OK PRESENT=G1 RECTANGLE=G1 MIDORI-Sb0=G1 SKINNY-4=G8 PRINCE=G13")

    n_neg = run_negctrls(gl4_tables)
    print(f"NEGCTRL_OK {n_neg}/3 CALLABLE_NEGCTRL_PASS")
    print(f"SBOX_16CLASSES_PARETO_ALL_PASS time={time.time() - t0:.3f}s")


if __name__ == "__main__":
    main()
