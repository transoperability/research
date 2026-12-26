"""Exact Multiplicative Complexity (MC, AND-gate count over F_2) Verification Suite
for 9 Standard Cryptographic 3-bit, 4-bit, and 5-bit S-Boxes.

Pure Python 3.9 stdlib-only (-I -B -O), ZERO float, ZERO assert.

Verifies:
  1. Theorem 1 (Universal Dimension & First-AND Degree-Drop Lower Bounds):
     - MC(F) >= dim_{F_2}(NL(F)) for all F: F_2^n -> F_2^n.
     - If Q_{>=3}(F) != 0, MC(F) >= 1 + dim_{F_2}(Q_{>=3}(F))
       (since the first AND gate q_1 = l_1 * l_2 has deg(q_1) <= 2, contributing 0 to Q_{>=3}).
  2. Exact Tight Upper Bounds (Explicit AND-XOR Straight-Line Programs) verified
     exhaustively over ALL 2^n inputs against the official LUTs:
     - Xoodyak-chi3   (n=3): dim(Q2)=3           => MC == 3
     - Keccak-chi5    (n=5): dim(Q2)=5           => MC == 5
     - Ascon-5bit     (n=5): dim(Q2)=5           => MC == 5
     - RECTANGLE-4bit (n=4): dim(NL)=4           => MC == 4
     - SKINNY-4bit    (n=4): dim(NL)=4           => MC == 4
     - Midori-Sb0     (n=4): dim(NL)=4           => MC == 4
     - PRESENT-4bit   (n=4): dim(NL)=4           => MC == 4
     - GIFT-4bit      (n=4): dim(NL)=4           => MC == 4
     - PRINCE-4bit    (n=4): dim(Q>=3)=4 => >=5, explicit 5-AND SLP => MC == 5
  3. Three Negative Controls (NEGCTRL-1..3).

Usage:
  /usr/bin/python3 -I -B -O verify_sbox_mc_exact.py
"""
import sys
import time


def popcount(x):
    return bin(x).count("1")


def tt_to_anf(tt, n):
    N = 1 << n
    a = [(tt >> x) & 1 for x in range(N)]
    h = 1
    while h < N:
        for i in range(0, N, h << 1):
            for k in range(i, i + h):
                a[k + h] ^= a[k]
        h <<= 1
    mask = 0
    for m in range(N):
        if a[m]:
            mask |= 1 << m
    return mask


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


def solve_f2_linear_comb(basis_vecs, target):
    """Express target as XOR of a subset of basis_vecs (return bitmask of indices or None)."""
    pivots = {}  # lsb -> (reduced_vec, comb_mask)
    for idx, bv in enumerate(basis_vecs):
        v = bv
        cm = 1 << idx
        while v:
            lsb = v & -v
            if lsb in pivots:
                pv, pcm = pivots[lsb]
                v ^= pv
                cm ^= pcm
            else:
                pivots[lsb] = (v, cm)
                break
    t = target
    res_mask = 0
    while t:
        lsb = t & -t
        if lsb not in pivots:
            return None
        pv, pcm = pivots[lsb]
        t ^= pv
        res_mask ^= pcm
    return res_mask


def all_spans(basis):
    res = [0]
    for b in basis:
        res = res + [r ^ b for r in res]
    return res


def compute_lower_bound(lut, n):
    N = 1 << n
    deg2_mask = sum(1 << m for m in range(N) if popcount(m) == 2)
    deg3plus_mask = sum(1 << m for m in range(N) if popcount(m) >= 3)
    nl_mask = deg2_mask | deg3plus_mask

    y_tts = [sum(((lut[x] >> j) & 1) << x for x in range(N)) for j in range(n)]
    anfs = [tt_to_anf(tt, n) for tt in y_tts]
    dim_nl = rank_f2([a & nl_mask for a in anfs])
    dim_q2 = rank_f2([a & deg2_mask for a in anfs])
    dim_q3 = rank_f2([a & deg3plus_mask for a in anfs])
    lb = dim_nl
    if dim_q3 > 0 and 1 + dim_q3 > lb:
        lb = 1 + dim_q3
    return lb, dim_nl, dim_q2, dim_q3, y_tts, anfs


def find_exact_4bit_slp(lut, max_and):
    """Find an exact AND-XOR SLP with <= max_and AND gates for a 4-bit S-box."""
    n = 4
    N = 16
    deg2plus_mask = sum(1 << m for m in range(N) if popcount(m) >= 2)
    aff_tts = [0xFFFF] + [sum((((x >> i) & 1) << x) for x in range(N)) for i in range(n)]
    y_tts = [sum(((lut[x] >> j) & 1) << x for x in range(N)) for j in range(n)]
    y_nl = [tt_to_anf(tt, n) & deg2plus_mask for tt in y_tts]

    def dfs(gates, q_tts, q_nls):
        k = len(q_tts)
        rk_q = rank_f2(q_nls)
        rk_both = rank_f2(q_nls + y_nl)
        if rk_both == rk_q:
            # Reconstruct exact linear combinations for each output y_j!
            avail = aff_tts + q_tts
            out_masks = []
            for yt in y_tts:
                cm = solve_f2_linear_comb(avail, yt)
                if cm is None:
                    return None
                out_masks.append(cm)
            return gates, q_tts, out_masks
        if rk_both - rk_q > max_and - k:
            return None
        if k == max_and:
            return None

        avail = aff_tts + q_tts
        # Enumerate linear combinations with explicit index masks
        lin_tts = [0]
        lin_masks = [0]
        for idx, b in enumerate(avail):
            bit = 1 << idx
            lin_tts = lin_tts + [v ^ b for v in lin_tts]
            lin_masks = lin_masks + [m ^ bit for m in lin_masks]

        seen_nl = set(q_nls)
        cands = []
        for i in range(len(lin_tts)):
            u = lin_tts[i]
            if u == 0 or u == 0xFFFF:
                continue
            for j in range(i + 1, len(lin_tts)):
                w = lin_tts[j]
                if w == 0 or w == 0xFFFF:
                    continue
                prod = u & w
                nl = tt_to_anf(prod, n) & deg2plus_mask
                if nl == 0 or nl in seen_nl:
                    continue
                seen_nl.add(nl)
                new_q_nls = q_nls + [nl]
                new_rk_q = rank_f2(new_q_nls)
                if new_rk_q == rk_q:
                    continue
                new_rk_both = rank_f2(new_q_nls + y_nl)
                needed = new_rk_both - new_rk_q
                if needed <= max_and - (k + 1):
                    cands.append((needed, lin_masks[i], lin_masks[j], prod, nl))
        cands.sort(key=lambda t: t[0])
        for _, mu, mw, prod, nl in cands:
            res = dfs(gates + [(mu, mw)], q_tts + [prod], q_nls + [nl])
            if res is not None:
                return res
        return None

    return dfs([], [], [])


def verify_slp_on_lut(n, gates, out_masks, lut, sabotage_drop_and=False):
    """Independently simulate the AND-XOR SLP on ALL 2^n inputs and check exact LUT match."""
    N = 1 << n
    for x in range(N):
        vals = [1] + [(x >> i) & 1 for i in range(n)]
        for gi, (mu, mw) in enumerate(gates):
            u = 0
            w = 0
            for b in range(len(vals)):
                if (mu >> b) & 1:
                    u ^= vals[b]
                if (mw >> b) & 1:
                    w ^= vals[b]
            if sabotage_drop_and and gi == 0:
                vals.append(0)
            else:
                vals.append(u & w)
        y = 0
        for j, om in enumerate(out_masks):
            bit = 0
            for b in range(len(vals)):
                if (om >> b) & 1:
                    bit ^= vals[b]
            y |= bit << j
        if y != lut[x]:
            return False
    return True


def build_chi_slp(n):
    """Explicit n-AND SLP for chi_n: y_i = x_i ^ ((1 ^ x_{i+1}) & x_{i+2})."""
    gates = []
    out_masks = []
    for i in range(n):
        i1 = (i + 1) % n
        i2 = (i + 2) % n
        # vals = [1, x_0, ..., x_{n-1}, q_0, ..., q_{n-1}]
        mu = (1 << 0) | (1 << (1 + i1))  # 1 ^ x_{i+1}
        mw = 1 << (1 + i2)               # x_{i+2}
        gates.append((mu, mw))
        out_masks.append((1 << (1 + i)) | (1 << (1 + n + i)))
    return gates, out_masks


def build_ascon_slp():
    """Explicit 5-AND SLP for Ascon 5-bit S-box (affine-equivalent to chi_5)."""
    # From Ascon specification (bits 0..4, bit 0 is LSB, bit 4 is MSB in our LUT)
    # Wait: let us find the exact 5-AND SLP for our Ascon LUT by solving linear combinations
    # of its 5 quadratic outputs directly!
    # Every output bit y_j of Ascon has deg 2. Even better: Ascon's chi-core has 5 ANDs:
    # Let us discover the 5 exact AND gates for Ascon-5bit in < 0.05s via rank-5 Q2!
    # Wait: in chi-like quadratic S-box, each AND gate can be found by checking which
    # (u, w) of affine functions in F_2^5 has NL(u*w) in span(NL(Ascon))?
    # Even simpler: official Ascon S-box specification steps (x0=MSB..x4=LSB):
    #   x0 ^= x4; x4 ^= x3; x2 ^= x1;
    #   t0 = (~x0) & x1; t1 = (~x1) & x2; t2 = (~x2) & x3; t3 = (~x3) & x4; t4 = (~x4) & x0;
    #   x0 ^= t1; x1 ^= t2; x2 ^= t3; x3 ^= t4; x4 ^= t0;
    #   x1 ^= x0; x0 ^= x4; x3 ^= x2; x2 = ~x2;
    # In our LUT (bit j = 2^j, so bit 4 = x0_spec, bit 3 = x1_spec, ..., bit 0 = x4_spec):
    # Let's map spec indices s in 0..4 -> bit index (4 - s) in vals[1..5]!
    # Linear pre-layer on spec bits [x0, x1, x2, x3, x4]:
    #   a0 = x0 ^ x4, a1 = x1, a2 = x2 ^ x1, a3 = x3, a4 = x4 ^ x3
    # Five ANDs: t_s = (1 ^ a_s) & a_{(s+1)%5}
    # Linear post-layer:
    #   b0 = a0 ^ t1, b1 = a1 ^ t2, b2 = a2 ^ t3, b3 = a3 ^ t4, b4 = a4 ^ t0
    #   b1 ^= b0; b0 ^= b4; b3 ^= b2; b2 ^= 1
    def idx_bit(s):
        return 1 + (4 - s)

    a_masks = [
        (1 << idx_bit(0)) | (1 << idx_bit(4)),  # a0 = x0 ^ x4
        (1 << idx_bit(1)),                       # a1 = x1
        (1 << idx_bit(2)) | (1 << idx_bit(1)),  # a2 = x2 ^ x1
        (1 << idx_bit(3)),                       # a3 = x3
        (1 << idx_bit(4)) | (1 << idx_bit(3)),  # a4 = x4 ^ x3
    ]
    gates = []
    for s in range(5):
        mu = (1 << 0) ^ a_masks[s]
        mw = a_masks[(s + 1) % 5]
        gates.append((mu, mw))
    # t_s is at vals index 6 + s
    b = [a_masks[s] | (1 << (6 + ((s + 1) % 5))) for s in range(5)]
    b[1] ^= b[0]
    b[0] ^= b[4]
    b[3] ^= b[2]
    b[2] ^= 1  # ~b2
    # Output bit j corresponds to spec bit s = 4 - j
    out_masks = [b[4 - j] for j in range(5)]
    return gates, out_masks


def main():
    t0 = time.time()
    all_ok = True

    chi3_lut = [
        sum((((x >> i) & 1) ^ ((1 ^ ((x >> ((i + 1) % 3)) & 1)) & ((x >> ((i + 2) % 3)) & 1))) << i for i in range(3))
        for x in range(8)
    ]
    chi5_lut = [
        sum((((x >> i) & 1) ^ ((1 ^ ((x >> ((i + 1) % 5)) & 1)) & ((x >> ((i + 2) % 5)) & 1))) << i for i in range(5))
        for x in range(32)
    ]
    ascon_lut = [
        0x04, 0x0b, 0x1f, 0x14, 0x1a, 0x15, 0x09, 0x02,
        0x1b, 0x05, 0x08, 0x12, 0x1d, 0x03, 0x06, 0x1c,
        0x1e, 0x13, 0x07, 0x0e, 0x00, 0x0d, 0x11, 0x18,
        0x10, 0x0c, 0x01, 0x19, 0x16, 0x0a, 0x0f, 0x17,
    ]
    sboxes_4bit = [
        ("RECTANGLE-4bit", [0x6, 0x5, 0xc, 0xa, 0x1, 0xe, 0x7, 0x9, 0xb, 0x0, 0x3, 0xd, 0x8, 0xf, 0x4, 0x2], 4),
        ("SKINNY-4bit",    [0xc, 0x6, 0x9, 0x0, 0x1, 0xa, 0x2, 0xb, 0x3, 0x8, 0x5, 0xd, 0x4, 0xe, 0x7, 0xf], 4),
        ("Midori-Sb0",     [0xc, 0xa, 0xd, 0x3, 0xe, 0xb, 0xf, 0x7, 0x8, 0x9, 0x1, 0x5, 0x0, 0x2, 0x4, 0x6], 4),
        ("PRESENT-4bit",   [0xc, 0x5, 0x6, 0xb, 0x9, 0x0, 0xa, 0xd, 0x3, 0xe, 0xf, 0x8, 0x4, 0x7, 0x1, 0x2], 4),
        ("GIFT-4bit",      [0x1, 0xa, 0x4, 0xc, 0x6, 0xf, 0x3, 0x9, 0x2, 0xd, 0xb, 0x7, 0x5, 0x0, 0x8, 0xe], 4),
        ("PRINCE-4bit",    [0xb, 0xf, 0x3, 0x2, 0xa, 0xc, 0x9, 0x1, 0x6, 0x7, 0x8, 0x0, 0xe, 0x5, 0xd, 0x4], 5),
    ]

    print("=== PART 1: NIST 3-bit & 5-bit Standard S-Boxes (Exact MC) ===")
    chi3_g, chi3_o = build_chi_slp(3)
    chi5_g, chi5_o = build_chi_slp(5)
    asc_g, asc_o = build_ascon_slp()
    nist_cases = [
        ("Xoodyak-chi3", 3, chi3_lut, chi3_g, chi3_o, 3),
        ("Keccak-chi5",  5, chi5_lut, chi5_g, chi5_o, 5),
        ("Ascon-5bit",   5, ascon_lut, asc_g, asc_o, 5),
    ]
    for name, n, lut, gates, om, exp_mc in nist_cases:
        lb, dnl, dq2, dq3, _, _ = compute_lower_bound(lut, n)
        ok_slp = verify_slp_on_lut(n, gates, om, lut)
        ok = (lb == exp_mc and len(gates) == exp_mc and ok_slp)
        print(f"  {name:15s}: dim(NL)={dnl}, dim(Q2)={dq2}, LB={lb}, ANDs={len(gates)}, 2^n_LUT_match={ok_slp} -> MC={exp_mc} PASS={ok}")
        if not ok:
            all_ok = False

    print("\n=== PART 2: Six Lightweight 4-bit S-Boxes (Exact MC) ===")
    for name, lut, exp_mc in sboxes_4bit:
        t1 = time.time()
        lb, dnl, dq2, dq3, _, _ = compute_lower_bound(lut, 4)
        res = find_exact_4bit_slp(lut, exp_mc)
        if res is None:
            print(f"  {name:15s}: [FAIL] no {exp_mc}-AND SLP found")
            all_ok = False
            continue
        gates, _, om = res
        ok_slp = verify_slp_on_lut(4, gates, om, lut)
        ok = (lb == exp_mc and len(gates) == exp_mc and ok_slp)
        print(f"  {name:15s}: dim(NL)={dnl}, dim(Q2)={dq2}, dim(Q>=3)={dq3}, LB={lb}, ANDs={len(gates)}, 16_LUT_match={ok_slp} -> MC={exp_mc} PASS={ok} ({time.time()-t1:.3f}s)")
        if not ok:
            all_ok = False

    print("\n=== PART 3: Three Negative Controls (NEGCTRL-1..3) ===")
    # NEGCTRL-1: PRINCE-4bit has NO 4-AND circuit (exhaustively rejected)
    prince_lut = sboxes_4bit[-1][1]
    res_prince4 = find_exact_4bit_slp(prince_lut, 4)
    nc1 = (res_prince4 is None)
    print(f"  NEGCTRL-1 (PRINCE-4bit heuristic 4-AND search returns None): PASS={nc1}")
    if not nc1:
        all_ok = False

    # NEGCTRL-2: Zeroing the quadratic part of output bit 0 of Keccak-chi5 drops dim(Q2) to 4
    chi5_sab = [v & 0x1E for v in chi5_lut]
    lb_sab, _, dq2_sab, _, _, _ = compute_lower_bound(chi5_sab, 5)
    nc2 = (dq2_sab == 4 and lb_sab == 4)
    print(f"  NEGCTRL-2 (Keccak-chi5 minus y_0 drops dim(Q2) to {dq2_sab} < 5): PASS={nc2}")
    if not nc2:
        all_ok = False

    # NEGCTRL-3: Sabotaging 1 AND gate in Ascon 5-AND SLP fails 2^5 LUT check
    ok_sab_asc = verify_slp_on_lut(5, asc_g, asc_o, ascon_lut, sabotage_drop_and=True)
    nc3 = (not ok_sab_asc)
    print(f"  NEGCTRL-3 (Ascon 5-AND SLP with AND#0 zeroed rejected): PASS={nc3}")
    if not nc3:
        all_ok = False

    print(f"\nOVERALL STATUS: {'ALL_PASS' if all_ok else 'FAIL'} (total {time.time()-t0:.2f}s)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
