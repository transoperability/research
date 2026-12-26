#!/usr/bin/env python3
"""Independent recomputation of the DLCT / Walsh spectra for five deployed S-boxes.

Shares no code and no transform algorithm with the sealed checker: Walsh values and DLCT
entries are obtained from 2^n-bit truth-table masks and integer popcounts, with the XOR
permutation x -> x ^ Delta implemented as n block swaps of the integer.  Exact integers
only; no float in the mathematical path; no assert (so -O cannot silently drop a check).

Also recomputes the |DLCT| tier table on the sixteen cited affine representatives of the
4-bit bijections with DU = 4, LU = 8, together with their boomerang uniformity BU.
"""
import hashlib
import sys
from collections import Counter

FAIL = "INDEP_SBOX_DLCT_FAIL"


def bad(msg):
    raise SystemExit(FAIL + ": " + msg)


def pc(x):
    return bin(x).count("1")


def par(x):
    return pc(x) & 1


EXP = [0] * 512
LOG = [0] * 256
_v = 1
for _i in range(255):
    EXP[_i] = _v
    LOG[_v] = _i
    _v ^= (_v << 1)
    if _v & 0x100:
        _v ^= 0x11B


def rotl(v, s):
    return ((v << s) | (v >> (8 - s))) & 0xFF


def build_aes():
    out = [0] * 256
    for z in range(256):
        inv = 0 if z == 0 else EXP[(255 - LOG[z]) % 255]
        out[z] = inv ^ rotl(inv, 1) ^ rotl(inv, 2) ^ rotl(inv, 3) ^ rotl(inv, 4) ^ 0x63
    return out


AES = build_aes()
# SHA-256 of the 256 Table 4 bytes in NIST FIPS 197, in input-byte order.
if hashlib.sha256(bytes(AES)).hexdigest() != "c2d8e5eed6cbebd8625fc18f81486a7733c04f9b0129ffbe974c68b90308b4f2":
    bad("AES table differs from NIST FIPS 197 Table 4")
if sorted(AES) != list(range(256)):
    bad("AES not bijective")


BOXES = {
    "PRESENT": (4, [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD, 0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]),
    "MIDORI0": (4, [0xC, 0xA, 0xD, 0x3, 0xE, 0xB, 0xF, 0x7, 0x8, 0x9, 0x1, 0x5, 0x0, 0x2, 0x4, 0x6]),
    "SKINNY4": (4, [0xC, 0x6, 0x9, 0x0, 0x1, 0xA, 0x2, 0xB, 0x3, 0x8, 0x5, 0xD, 0x4, 0xE, 0x7, 0xF]),
    "GIFT4": (4, [0x1, 0xA, 0x4, 0xC, 0x6, 0xF, 0x3, 0x9, 0x2, 0xD, 0xB, 0x7, 0x5, 0x0, 0x8, 0xE]),
    "AES": (8, AES),
}


def block_masks(n, N):
    out = []
    for k in range(n):
        s = 1 << k
        blk = (1 << s) - 1
        m = 0
        pos = 0
        while pos < N:
            m |= blk << pos
            pos += 2 * s
        out.append((m, s))
    return out


def xor_perm(v, d, n, ms):
    for k in range(n):
        if (d >> k) & 1:
            m, s = ms[k]
            v = ((v & m) << s) | ((v >> s) & m)
    return v


def spectra(n, S, full_identity=True):
    N = 1 << n
    ms = block_masks(n, N)
    mu = [0] * N
    ms_tab = [0] * N
    for u in range(N):
        m = 0
        for x in range(N):
            if par(u & x):
                m |= 1 << x
        mu[u] = m
    for l in range(N):
        m = 0
        for x in range(N):
            if par(l & S[x]):
                m |= 1 << x
        ms_tab[l] = m
    hist = {}
    lu = 0
    dlu = 0
    ident_bad = 0
    fourth_bad = 0
    pairs_checked = 0
    row_hist = [Counter() for _ in range(N)]
    for l in range(N):
        B = ms_tab[l]
        row = []
        for d in range(N):
            row.append((N - 2 * pc(B ^ xor_perm(B, d, n, ms))) // 2)
        wl = [N - 2 * pc(mu[u] ^ B) for u in range(N)]
        if l:
            for d in range(1, N):
                a = abs(row[d])
                row_hist[d][a] += 1
                hist[a] = hist.get(a, 0) + 1
                if a > dlu:
                    dlu = a
            for w in wl:
                if abs(w) > lu:
                    lu = abs(w)
        elif any(value != N // 2 for value in row):
            bad("zero-mask control failed")
        if full_identity:
            pairs_checked += N
            for d in range(N):
                acc = 0
                for u in range(N):
                    acc += -wl[u] * wl[u] if par(u & d) else wl[u] * wl[u]
                if acc != (2 * N) * row[d]:
                    ident_bad += 1
        lhs = sum((2 * x) * (2 * x) for x in row) * N
        rhs = sum(w * w * w * w for w in wl)
        if lhs != rhs:
            fourth_bad += 1
    return {"N": N, "lu": lu, "dlu": dlu, "hist": dict(sorted(hist.items())),
            "ident_bad": ident_bad, "fourth_bad": fourth_bad,
            "pairs_checked": pairs_checked, "row_hist": row_hist}


EXPECT = {
    "PRESENT": (8, 8, {0: 144, 4: 72, 8: 9}),
    "MIDORI0": (8, 8, {0: 144, 4: 72, 8: 9}),
    "SKINNY4": (8, 8, {0: 144, 4: 72, 8: 9}),
    "GIFT4": (8, 8, {0: 144, 4: 72, 8: 9}),
    "AES": (32, 16, {0: 8160, 4: 21420, 8: 18870, 12: 13260, 16: 3315}),
}

summary = []
all_match = True
for name, (n, S) in BOXES.items():
    r = spectra(n, S, full_identity=True)
    ok = (r["lu"], r["dlu"], r["hist"]) == EXPECT[name] and r["ident_bad"] == 0 and r["fourth_bad"] == 0 and r["pairs_checked"] == (1 << (2 * n))
    if name == "AES":
        expected_row = {0: 32, 4: 84, 8: 74, 12: 52, 16: 13}
        if any(h != expected_row for h in r["row_hist"][1:]):
            bad("AES nonzero-difference row histogram mismatch")
        print(f"AES_FIPS197_BYTES=256 IDENTITY_PAIRS={r['pairs_checked']} ROW_HISTOGRAMS=255")
    all_match = all_match and ok
    summary.append("IND %s N=%d LU=%d DLU=%d hist=%s ident_bad=%d fourth_bad=%d match=%s"
                   % (name, r["N"], r["lu"], r["dlu"], r["hist"], r["ident_bad"], r["fourth_bad"], ok))
    print(summary[-1])

# sixteen cited affine representatives of the 4-bit bijections with DU = 4, LU = 8
REPS = {
    "G0": [0, 1, 2, 13, 4, 7, 15, 6, 8, 11, 12, 9, 3, 14, 10, 5],
    "G1": [0, 1, 2, 13, 4, 7, 15, 6, 8, 11, 14, 3, 5, 9, 10, 12],
    "G2": [0, 1, 2, 13, 4, 7, 15, 6, 8, 11, 14, 3, 10, 12, 5, 9],
    "G3": [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 5, 3, 10, 14, 11, 9],
    "G4": [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 9, 11, 10, 14, 5, 3],
    "G5": [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 11, 9, 10, 14, 3, 5],
    "G6": [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 11, 9, 10, 14, 5, 3],
    "G7": [0, 1, 2, 13, 4, 7, 15, 6, 8, 12, 14, 11, 10, 9, 3, 5],
    "G8": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 9, 5, 10, 11, 3, 12],
    "G9": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 3, 5, 9, 10, 12],
    "G10": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 5, 10, 9, 3, 12],
    "G11": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 10, 5, 9, 12, 3],
    "G12": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 11, 10, 9, 3, 12, 5],
    "G13": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 12, 9, 5, 11, 10, 3],
    "G14": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 12, 11, 3, 9, 5, 10],
    "G15": [0, 1, 2, 13, 4, 7, 15, 6, 8, 14, 12, 11, 9, 3, 10, 5],
}


def boomerang_uniformity(S):
    inv = [0] * 16
    for x in range(16):
        inv[S[x]] = x
    bu = 0
    for d in range(1, 16):
        for dl in range(1, 16):
            c = 0
            for x in range(16):
                if (inv[S[x] ^ dl] ^ inv[S[x ^ d] ^ dl]) == d:
                    c += 1
            if c > bu:
                bu = c
    return bu


TIERS = {}
print("TIER table: class DLU BU histogram")
for name in ("G%d" % i for i in range(16)):
    S = REPS[name]
    r = spectra(4, S, full_identity=False)
    bu = boomerang_uniformity(S)
    key = tuple(r["hist"].items())
    TIERS.setdefault(key, {"dlu": r["dlu"], "bu": set(), "classes": []})
    if TIERS[key]["dlu"] != r["dlu"]:
        all_match = False
    TIERS[key]["bu"].add(bu)
    TIERS[key]["classes"].append(name)
    print("TIER %-4s DLU=%d BU=%2d hist=%s" % (name, r["dlu"], bu, r["hist"]))

tier_view = sorted((v["dlu"], tuple(sorted(v["bu"])), k, v["classes"]) for k, v in TIERS.items())
for dlu, bu, k, classes in tier_view:
    print("TIERGROUP DLU=%d BU=%s hist=%s n=%d" % (dlu, list(bu), dict(k), len(classes)))

if len(TIERS) != 3:
    bad("expected exactly three tiers, got %d" % len(TIERS))
want = {
    ((0, 135), (4, 90)): (4, (6, 8, 10), 8),
    ((0, 138), (4, 84), (8, 3)): (8, (10,), 4),
    ((0, 144), (4, 72), (8, 9)): (8, (16,), 4),
}
for k, (dlu, bu, ncls) in want.items():
    if k not in TIERS:
        bad("missing tier %s" % (k,))
    if TIERS[k]["dlu"] != dlu or tuple(sorted(TIERS[k]["bu"])) != bu or len(TIERS[k]["classes"]) != ncls:
        bad("tier mismatch at %s" % (k,))
print("NEG1 affine LU=16 DLU=8: %s" % (((lambda r: (r["lu"], r["dlu"]))(spectra(4, [x ^ 5 for x in range(16)]))) == (16, 8)))
nb = AES[:]
nb[0] ^= 0x01
r = spectra(8, nb, full_identity=False)
print("NEG3 perturbed AES DLU=%d hist_moved=%s" % (r["dlu"], r["hist"] != EXPECT["AES"][2]))
if not all_match or r["hist"] == EXPECT["AES"][2]:
    bad("independent spectrum comparison or corruption control failed")
if (lambda x: (x["lu"], x["dlu"]))(spectra(4, [x ^ 5 for x in range(16)])) != (16, 8):
    bad("affine control failed")
print("INDEP_SBOX_DLCT_DONE all_match=True tiers=3")
