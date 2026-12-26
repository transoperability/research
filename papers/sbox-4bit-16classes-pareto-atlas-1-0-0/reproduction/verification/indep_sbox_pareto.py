#!/usr/bin/env python3
"""Second independent recomputation for the 4-bit S-box 16-class Pareto atlas.
Different code paths: ANF by submask XOR sum (no in-place Moebius), LAT by direct
correlation sums (no FWHT), affine equivalence by constructing the output map from
the composition then testing affineness (no inv-probing early exit)."""
import sys, time, itertools

def pc(x): return bin(x).count("1")
def par(x): return pc(x) & 1

def anf_by_submask(tt):
    """c_u = XOR of f(x) over all x subset of u."""
    c = [0]*16
    for u in range(16):
        s = 0
        sub = u
        while True:
            s ^= tt[sub]
            if sub == 0: break
            sub = (sub-1) & u
        c[u] = s
    return c

def deg(tt):
    c = anf_by_submask(tt)
    return max(pc(u) for u in range(16) if c[u])

def metrics(S):
    inv = [0]*16
    for x,y in enumerate(S): inv[y] = x
    DU = 0
    for a in range(1,16):
        row = [0]*16
        for x in range(16): row[S[x]^S[x^a]] += 1
        DU = max(DU, max(row[1:]))
    LU = 0
    for b in range(1,16):
        w = []
        for a in range(16):
            s = 0
            for x in range(16):
                s += 1 if par((a & x) ^ (b & S[x])) == 0 else -1
            w.append(abs(s))
        LU = max(LU, max(w))
    BU = 0
    for a in range(1,16):
        for b in range(1,16):
            cnt = 0
            for x in range(16):
                if (inv[S[x]^b] ^ inv[S[x^a]^b]) == a: cnt += 1
            BU = max(BU, cnt)
    DLU = 0
    for a in range(1,16):
        for b in range(1,16):
            s = 0
            for x in range(16):
                s += 1 if par(b & (S[x] ^ S[x^a])) == 0 else -1
            DLU = max(DLU, abs(s)//2)
    dmin, dmax = 4, 0
    degs = []
    for b in range(1,16):
        d = deg([par(b & S[x]) for x in range(16)])
        degs.append(d); dmin = min(dmin,d); dmax = max(dmax,d)
    mons = [u for u in range(16) if pc(u) >= 3]      # 4 cubics + 1 quartic
    rows = []
    for bit in range(4):
        c = anf_by_submask([(S[x] >> bit) & 1 for x in range(16)])
        v = 0
        for i,u in enumerate(mons):
            if c[u]: v |= 1 << i
        rows.append(v)
    # rank over GF(2), own elimination
    basis = []
    for r in rows:
        for bb in basis:
            r = min(r, r ^ bb)
        if r: basis.append(r); basis.sort(reverse=True)
    dimq3 = len(basis)
    return dict(DU=DU, LU=LU, BU=BU, DLU=DLU, minD=dmin, maxD=dmax,
                dimQ3=dimq3, MCLB=(1+dimq3) if dimq3 else 0, degmul=tuple(sorted(degs)))

def gl4():
    out = []
    for v0 in range(1,16):
        for v1 in range(1,16):
            if v1 == v0: continue
            s1 = {0,v0,v1,v0^v1}
            for v2 in range(1,16):
                if v2 in s1: continue
                s2 = s1 | {x^v2 for x in s1}
                for v3 in range(1,16):
                    if v3 in s2: continue
                    tbl = [((v0 if x&1 else 0)^(v1 if x&2 else 0)^(v2 if x&4 else 0)^(v3 if x&8 else 0)) for x in range(16)]
                    out.append(tbl)
    return out

def equiv(S1, S2, GL):
    """exists affine alpha,beta: S2 = beta o S1 o alpha."""
    inv1 = [0]*16
    for x,y in enumerate(S1): inv1[y] = x
    m1 = metrics(S1); m2 = metrics(S2)
    if m1["degmul"] != m2["degmul"]: return False, "signature"
    if m1["BU"] != m2["BU"] or m1["DLU"] != m2["DLU"] or m1["dimQ3"] != m2["dimQ3"]: return False, "signature"
    for a in range(16):
        for A in GL:
            # beta determined on y = S1(A[x]^a) -> S2[x]
            arr = [None]*16
            ok = True
            for x in range(16):
                y = S1[A[x] ^ a]
                if arr[y] is not None and arr[y] != S2[x]: ok = False; break
                arr[y] = S2[x]
            if not ok: continue
            c = arr[0]
            cols = [arr[1<<i] ^ c for i in range(4)]
            good = True
            for y in range(16):
                v = c
                for i in range(4):
                    if y >> i & 1: v ^= cols[i]
                if arr[y] != v: good = False; break
            if good: return True, "found a=%d"%a
    return False, "search"

LP = {
 "G0":  [0,1,2,13,4,7,15,6,8,11,12,9,3,14,10,5],
 "G1":  [0,1,2,13,4,7,15,6,8,11,14,3,5,9,10,12],
 "G2":  [0,1,2,13,4,7,15,6,8,11,14,3,10,12,5,9],
 "G3":  [0,1,2,13,4,7,15,6,8,12,5,3,10,14,11,9],
 "G4":  [0,1,2,13,4,7,15,6,8,12,9,11,10,14,5,3],
 "G5":  [0,1,2,13,4,7,15,6,8,12,11,9,10,14,3,5],
 "G6":  [0,1,2,13,4,7,15,6,8,12,11,9,10,14,5,3],
 "G7":  [0,1,2,13,4,7,15,6,8,12,14,11,10,9,3,5],
 "G8":  [0,1,2,13,4,7,15,6,8,14,9,5,10,11,3,12],
 "G9":  [0,1,2,13,4,7,15,6,8,14,11,3,5,9,10,12],
 "G10": [0,1,2,13,4,7,15,6,8,14,11,5,10,9,3,12],
 "G11": [0,1,2,13,4,7,15,6,8,14,11,10,5,9,12,3],
 "G12": [0,1,2,13,4,7,15,6,8,14,11,10,9,3,12,5],
 "G13": [0,1,2,13,4,7,15,6,8,14,12,9,5,11,10,3],
 "G14": [0,1,2,13,4,7,15,6,8,14,12,11,3,9,5,10],
 "G15": [0,1,2,13,4,7,15,6,8,14,12,11,9,3,10,5],
}
PRESENT = [0xC,0x5,0x6,0xB,0x9,0x0,0xA,0xD,0x3,0xE,0xF,0x8,0x4,0x7,0x1,0x2]
RECT = [0x6,0x5,0xC,0xA,0x1,0xE,0x7,0x9,0xB,0x0,0x3,0xD,0x8,0xF,0x4,0x2]
MIDORI = [0xC,0xA,0xD,0x3,0xE,0xB,0xF,0x7,0x8,0x9,0x1,0x5,0x0,0x2,0x4,0x6]
SKINNY = [0xC,0x6,0x9,0x0,0x1,0xA,0x2,0xB,0x3,0x8,0x5,0xD,0x4,0xE,0x7,0xF]
PRINCE = [0xB,0xF,0x3,0x2,0xA,0xC,0x9,0x1,0x6,0x7,0x8,0x0,0xE,0x5,0xD,0x4]

import sys
t0 = time.time()
GL = gl4()
print("GL4_SIZE", len(GL), "expected 20160", "OK" if len(GL)==20160 else "MISMATCH")
res = {}
for k,S in LP.items():
    if sorted(S) != list(range(16)):
        sys.exit(f"Invalid permutation {k}")
    m = metrics(S); res[k] = m
    print(f"IND {k:3s} DU={m['DU']} LU={m['LU']} BU={m['BU']:2d} DLU={m['DLU']} minD={m['minD']} maxD={m['maxD']} dimQ3={m['dimQ3']} MCLB={m['MCLB']} degs={m['degmul']}")

# dichotomy
d3 = [k for k in res if res[k]['minD']==3]
q4 = [k for k in res if res[k]['dimQ3']==4]
m5 = [k for k in res if res[k]['MCLB']==5]
dl4 = [k for k in res if res[k]['DLU']==4]
print("DICHOTOMY", sorted(d3)==sorted(q4)==sorted(m5)==sorted(dl4), sorted(d3))
print("TIER3_COUNT", len(d3), "TIER12_COUNT", 16-len(d3))
print("BU6", sorted(k for k in res if res[k]['BU']==6))
print("BU8", sorted(k for k in res if res[k]['BU']==8))
print("MC4_BY_LB", sorted(k for k in res if res[k]['MCLB']==4), "MCLB3", sorted(k for k in res if res[k]['MCLB']==3))

# affine invariance under random affine maps (5 per class): DU,LU,BU,DLU,minD,dimQ3 must be preserved
import random
random.seed(4)
def rand_affine():
    while True:
        A = random.choice(GL)
        a = random.randrange(16)
        return [A[x]^a for x in range(16)]
bad = 0
for k,S in LP.items():
    for _ in range(5):
        A = random.choice(GL); a = random.randrange(16)
        B = random.choice(GL); c = random.randrange(16)
        T = [B[S[A[x]^a]] ^ c for x in range(16)]
        m = metrics(T)
        if (m['DU'],m['LU'],m['BU'],m['DLU'],m['minD'],m['dimQ3']) != (res[k]['DU'],res[k]['LU'],res[k]['BU'],res[k]['DLU'],res[k]['minD'],res[k]['dimQ3']):
            bad += 1; print("INVARIANCE_FAIL", k, m)
print("INVARIANCE_OK" if bad==0 else f"INVARIANCE_FAIL {bad}", "(80 random affine images)")

valid = bad == 0 and len(GL) == 20160 and len(d3) == 8 and d3 == q4 == m5 == dl4
t1 = time.time()
targets = [("PRESENT",PRESENT,"G1"),("RECTANGLE",RECT,"G1"),("MIDORI-Sb0",MIDORI,"G1"),("SKINNY-4",SKINNY,"G8"),("PRINCE",PRINCE,"G13")]
for name,S,cls in targets:
    ok,how = equiv(S, LP[cls], GL)
    valid = valid and ok
    print(f"MAP {name} -> {cls}: {ok} ({how})")
    for other in LP:
        if other == cls: continue
        if (res[other]['BU'],res[other]['DLU'],res[other]['dimQ3']) == (res[cls]['BU'],res[cls]['DLU'],res[cls]['dimQ3']):
            ok2,how2 = equiv(S, LP[other], GL)
            valid = valid and not ok2
            print(f"   vs same-signature {other}: {ok2} ({how2})")
# negative controls
print("NEG PRESENT-vs-G13:", equiv(PRESENT, LP["G13"], GL)[0])
print("NEG PRESENT-vs-G0:", equiv(PRESENT, LP["G0"], GL)[0])
print("INDEP_DONE time=%.1fs" % (time.time()-t0))

if not valid:
    sys.exit("Independent atlas comparison failed")
print("PARETO_INDEPENDENT_PASS")
