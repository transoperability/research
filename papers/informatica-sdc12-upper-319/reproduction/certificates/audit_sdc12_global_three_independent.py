#!/usr/bin/env python3
"""
Independent 3-Gate Audit for VT319 (SDC12_UPPER_319 / VT320_UPPER_319_FULL.zip).
Rules:
  - /usr/bin/python3 -I -B compatible (Python 3.9.6: NO bit_count(), NO assert, NO float).
  - Exact rational arithmetic via fractions.Fraction only.
  - Independently verifies:
      GATE 1: Row admissibility from first principles of length-12 1-deletion-correcting codes.
      GATE 2: construction of the twelve excluded orbits and enumeration of the outer profiles.
      GATE 3: exact rational dual bounds for the 79 outer-module leaves, under their branch and orbit hypotheses.
  The companion replay proves the sequential exclusions and the branch hypotheses.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import io
import json
from pathlib import Path
import sys
import time
import zipfile


def require(cond, msg):
    if not cond:
        raise RuntimeError("AUDIT_FAIL: " + msg)


def popcount(x):
    return bin(x).count("1")


def erase_bit(w, j):
    return (w & ((1 << j) - 1)) | ((w >> (j + 1)) << j)


def reverse12(w):
    out = 0
    for i in range(12):
        if (w >> i) & 1:
            out |= 1 << (11 - i)
    return out


def klein4_images(w):
    r = reverse12(w)
    return (w, 4095 ^ w, r, 4095 ^ r)


# Precompute 1-deletion sets D[w] for all 12-bit words
D = [frozenset(erase_bit(w, j) for j in range(12)) for w in range(4096)]
POP = [popcount(w) for w in range(4096)]

# 12 excluded orbit representatives (in sequence from verify_family.py)
ORBIT_SEEDS_12 = [1705, 683, 661, 341, 1321, 685, 1353, 853, 1109, 1189, 1173, 1369]


def build_excluded_12_orbits():
    orbits = []
    seen = set()
    for s in ORBIT_SEEDS_12:
        orb = frozenset(klein4_images(s))
        require(not (orb & seen), f"Duplicate orbit for seed {s}")
        seen |= orb
        orbits.append(orb)
    return orbits, seen


# Independent Q-weight / fee table (from layer_charge_audit)
Q_11 = {
    x: 1
    for x in (
        5, 7, 9, 10, 17, 18, 20, 28, 33, 34, 36, 40, 65, 66, 68, 72, 80, 112,
        129, 130, 132, 136, 144, 160, 257, 258, 260, 264, 272, 288, 320, 448,
        513, 514, 516, 520, 528, 544, 576, 640, 1025, 1026, 1028, 1032, 1040,
        1056, 1088, 1152, 1280, 1792,
    )
}
Q_11.update({x: 2 for x in (3, 6, 12, 24, 48, 96, 192, 384, 768, 1536)})
require(sum(Q_11.values()) == 70, "Q_11 total weight must be 70")
FEES = [sum(Q_11.get(y, 0) for y in D[w]) for w in range(4096)]


def independent_pos_cap(cut):
    """Exact branch-and-bound MIS on {w : pos_weight(w) <= cut}."""
    T = [w for w in range(4096) if sum(i + 1 for i in range(12) if (w >> (11 - i)) & 1) <= cut]
    G = [0] * len(T)
    for i, a in enumerate(T):
        mask = 0
        for j, b in enumerate(T):
            if i != j and not (D[a] & D[b]):
                mask |= 1 << j
        G[i] = mask
    best = 0

    def color_sort(X):
        out = []
        k = 0
        while X:
            Y = X
            k += 1
            while Y:
                q = Y & -Y
                v = q.bit_length() - 1
                out.append((v, k))
                X ^= q
                Y &= ~(q | G[v])
        return out

    def search(X, k):
        nonlocal best
        if k > best:
            best = k
        if k + popcount(X) <= best:
            return
        for v, n in reversed(color_sort(X)):
            if k + n <= best:
                return
            search(X & G[v], k + 1)
            X ^= 1 << v

    search((1 << len(T)) - 1, 0)
    return best


def audit_vt320_odd_and_profiles(iz):
    """GATE 1 + GATE 2 + GATE 3 for vt320_odd_certs.json & vt320_profile_certs.json."""
    rep_map_raw = [min(klein4_images(x)) for x in range(4096)]
    uniq_reps = sorted(set(rep_map_raw))
    rep_idx = {x: i for i, x in enumerate(uniq_reps)}
    rep = [rep_idx[x] for x in rep_map_raw]

    odd_certs = json.loads(iz.read("vt320_odd_certs.json").decode())
    prof_certs = json.loads(iz.read("vt320_profile_certs.json").decode())
    require(len(odd_certs) > 0 and odd_certs[0] is not None, "Missing base odd cert")

    def verify_one(cert, extra_rows):
        Q = cert["Q"]
        require(isinstance(Q, int) and Q > 0, "Invalid Q in odd/prof cert")
        require(len(cert["f"]) == len(uniq_reps), "Invalid f length")
        coef = [0] * 4096
        R = 0
        for K, mask, cap, q in cert["rows"]:
            require(isinstance(q, int) and q >= 0, "Negative multiplier q")
            require(len(set(K)) == len(K) and all(0 <= x < 4096 for x in K), "Invalid K")
            # GATE 1: Row admissibility
            if mask == 0:
                require(cap == 1, "Clique row cap != 1")
                for u, v in combinations(K, 2):
                    require(bool(D[u] & D[v]), f"Non-clique pair {(u, v)} in K")
            else:
                require(0 < mask < 2048 and cap == popcount(mask) // 2, "Invalid matching mask/cap")
                for x in K:
                    require(POP[x] == 2, "Matching row word weight != 2")
                    endpoints = {s for s in D[x] if POP[s] == 1}
                    require(len(endpoints) == 2 and all(mask & s for s in endpoints), "Invalid endpoints")
            for x in K:
                for im in klein4_images(x):
                    coef[im] += q
            R += 4 * q * cap
        require(len(extra_rows) == len(cert["extra"]), "Extra rows length mismatch")
        for (f_vec, b_val), q in zip(extra_rows, cert["extra"]):
            require(isinstance(q, int) and q >= 0, "Negative extra q")
            for x, c_val in enumerate(f_vec):
                coef[x] += q * c_val
            R += q * b_val
        f = [cert["f"][i] for i in rep]
        rhs = R + Q * (f[0] + f[-1]) - coef[0] - coef[-1]
        for x in range(1, 4095):
            require(Fraction(coef[x], Q) >= Fraction(f[x], 1), f"Dual infeasibility at word {x}")
        require(cert["cap"] == rhs, "cap != rhs")
        return f, rhs // Q, Fraction(rhs, Q)

    normal = [([-1] * 4096, -320)]
    cuts = []
    profile_rows = {}
    excluded_words_from_odd = set()

    for i, c in enumerate(odd_certs):
        if c is None:
            continue
        f, b_int, b_frac = verify_one(c, normal if i else [])
        require(b_frac < Fraction(320, 1) or i == 0, f"Odd cert {c['name']} not < 320: {b_frac}")
        if i:
            cuts.append((f, b_int))
            profile_rows[c["name"]] = (f, b_int)
            # Check which words have f[x] == -1 (excluded when |C|>=320)
            for x in range(1, 4095):
                if f[x] == -1 and b_int < 0:
                    excluded_words_from_odd.add(x)

    for c in prof_certs:
        if c is None:
            continue
        f, b_int, b_frac = verify_one(c, normal + cuts)
        profile_rows[c["name"]] = (f, b_int)

    return profile_rows, len(odd_certs) + len(prof_certs)


def build_independent_state_helpers():
    """Independently re-derive M (324), layer16 (50), layer13 (1104), fee15 (20/21/22), and shell_model in pure Python 3.9."""
    W2 = [w for w in range(4096) if POP[w] == 2]
    T3 = [w for w in range(4096) if POP[w] == 3]
    B2 = [sum(1 << j for j, b in enumerate(W2) if not (D[a] & D[b])) for a in W2]
    ALL2 = (1 << len(W2)) - 1

    def maxima(P, start):
        if len(start) == 8:
            yield sum(1 << k for k in start)
            return
        while popcount(P) >= 8 - len(start):
            q = P & -P
            P ^= q
            i = q.bit_length() - 1
            yield from maxima(P & B2[i], start + [i])

    M8 = list(maxima(ALL2, []))
    require(len(M8) == 324, f"Expected 324 8-packs, got {len(M8)}")
    masks3 = {a: sum(1 << i for i, b in enumerate(W2) if D[a] & D[b]) for a in T3}

    G3 = [sum(1 << j for j, b in enumerate(T3) if not (D[a] & D[b])) for a in T3]

    def mis_number(P):
        best = 0

        def color_sort(X):
            out = []
            k = 0
            while X:
                Y = X
                k += 1
                while Y:
                    q = Y & -Y
                    v = q.bit_length() - 1
                    out.append((v, k))
                    X ^= q
                    Y &= ~(q | G3[v])
            return out

        def search(X, k):
            nonlocal best
            if k > best:
                best = k
            if k + popcount(X) <= best:
                return
            for v, n in reversed(color_sort(X)):
                if k + n <= best:
                    return
                search(X & G3[v], k + 1)
                X ^= 1 << v

        search(P, 0)
        return best

    upper3 = [mis_number(sum(1 << j for j, t in enumerate(T3) if not (masks3[t] & m))) for m in M8]
    require(max(upper3) == 13, f"Expected max(upper3)==13, got {max(upper3)}")

    def enumerate_k(P, k, L=()):
        if not k:
            yield L
            return
        colors = []
        C = 0
        X = P
        while X:
            C += 1
            Y = X
            while Y:
                q = Y & -Y
                i = q.bit_length() - 1
                X ^= q
                Y &= ~(q | G3[i])
                colors.append((i, C))
        for i, C in reversed(colors):
            if C < k:
                return
            yield from enumerate_k(P & G3[i], k - 1, L + (T3[i],))
            P ^= 1 << i

    common13 = None
    states13 = []
    for m, v in zip(M8, upper3):
        if v < 13:
            continue
        a = [w for i, w in enumerate(W2) if (m >> i) & 1]
        S = set().union(*(D[w] for w in a))
        P = sum(1 << i for i, t in enumerate(T3) if not (masks3[t] & m))
        for L in enumerate_k(P, 13):
            U = S | set().union(*(D[w] for w in L))
            common13 = U if common13 is None else (common13 & U)
            states13.append(a + list(L))
    require(len(states13) == 1104, f"Expected 1104 layer13 states, got {len(states13)}")

    OUT = sorted(Q_11)
    TB = {y: sum(1 << i for i, t in enumerate(T3) if y in D[t]) for y in OUT}
    CH = [sum(1 << j for j, y in enumerate(OUT) if y in D[t]) for t in T3]
    CF = [sum(1 << j for j, v in enumerate(T3) if D[t] & D[v]) for t in T3]
    FEE3 = [FEES[t] - 3 for t in T3]
    EL6 = [sum(1 << i for i, f in enumerate(FEE3) if f <= b) for b in range(6)]

    def scan(x):
        while x:
            q = x & -x
            x ^= q
            yield q.bit_length() - 1

    def outer22(P, k, f=0, m=0):
        if not k:
            yield f, m
            return
        while popcount(P) >= k:
            q = P & -P
            P ^= q
            i = q.bit_length() - 1
            if f + FEES[W2[i]] <= 22:
                yield from outer22(P & B2[i], k - 1, f + FEES[W2[i]], m | q)

    def enum_t3(A, R, k, b, L):
        if not k:
            yield L
            return
        A &= EL6[b]
        if popcount(A) < k:
            return
        j = min(scan(R), key=lambda u: (popcount(A & TB[OUT[u]]) + (1 if Q_11[OUT[u]] <= b else 0), -Q_11[OUT[u]]))
        y = OUT[j]
        for i in scan(A & TB[y]):
            yield from enum_t3(A & ~CF[i], R & ~CH[i], k - 1, b - FEE3[i], L + [T3[i]])
        if Q_11[y] <= b:
            yield from enum_t3(A & ~TB[y], R ^ (1 << j), k, b - Q_11[y], L)

    states16 = []
    for f, m in outer22(ALL2, 7):
        L = [W2[i] for i in scan(m)]
        D_L = set().union(*(D[w] for w in L))
        R = sum(1 << j for j, y in enumerate(OUT) if y not in D_L)
        A = sum(1 << i for i, t in enumerate(T3) if not (m & masks3[t]))
        for X in enum_t3(A, R, 16, 22 - f, []):
            states16.append(sorted(L + X))
    states16.sort()
    require(len(states16) == 50, f"Expected 50 layer16 states, got {len(states16)}")
    common16 = set.intersection(*(set().union(*(D[w] for w in L)) for L in states16))

    @lru_cache(None)
    def fee15_main(fee):
        S = []
        for f, m in outer22(ALL2, 7):
            if f != fee:
                continue
            L = [W2[i] for i in scan(m)]
            D_L = set().union(*(D[w] for w in L))
            R = sum(1 << j for j, y in enumerate(OUT) if y not in D_L)
            A = sum(1 << i for i, t in enumerate(T3) if not (m & masks3[t]))
            for X in enum_t3(A, R, 15, 25 - f, []):
                S.append(sorted(L + X))
        S.sort()
        require(len(S) == {20: 144384, 21: 43186, 22: 782}[fee], f"fee15({fee}) count mismatch: {len(S)}")
        return S

    @lru_cache(None)
    def shell_model(f_val, W_tuple):
        W_set = set(W_tuple)
        S = fee15_main(f_val)
        L = [C for C in S if set(C) <= W_set]
        n = len(L)
        nb = (n + 7) // 8
        B = (1 << n) - 1
        ys = {y: bytearray(nb) for y in range(2048) if popcount(y) <= 3}
        ws = {w: bytearray(nb) for w in range(4096) if POP[w] in (2, 3)}
        for j, C in enumerate(L):
            a, k = divmod(j, 8)
            for w in C:
                ws[w][a] |= 1 << k
                for y in D[w]:
                    ys[y][a] |= 1 << k
        Y_map = {y: int.from_bytes(p, "little") for y, p in ys.items()}
        V_map = {w: int.from_bytes(p, "little") for w, p in ws.items()}
        for w in W_set:
            if POP[w] == 4:
                r = 0
                for y in D[w]:
                    r |= Y_map.get(y, 0)
                V_map[w] = B ^ r
        return B, V_map, Y_map

    S22 = [set(T) for T in fee15_main(22)]
    R22 = [set().union(*(D[w] for w in T)) for T in S22]
    return {
        "l16": (states16, common16, None),
        "l13": (states13, common13),
        "fee22": (S22, R22),
        "shell_model": shell_model,
    }


def audit_leaf_json(z, name, excluded_words, profile_rows, helpers):
    """GATE 1 + GATE 3 exact Fraction audit of a single LP leaf certificate."""
    F_list = z["F"]
    levels = z["levels"]
    upper = z["partials"]
    require(len(levels) == 2 and len(upper) == 2, f"{name}: bad levels/partials len")
    require(all(i in (0, 6, 7, 8) for i in levels), f"{name}: bad levels {levels}")
    for i, k in zip(upper, levels):
        if k == 7:
            require(i in (0, 14, 15, 16), f"{name}: bad upper {i} for level 7")
        elif k == 8:
            require(i in (0, 12, 13), f"{name}: bad upper {i} for level 8")
        else:
            require(i == 0, f"{name}: bad upper {i} for level {k}")
    require(F_list[0] == 0 and F_list[-1] == 4095, f"{name}: F must contain 0 and 4095")
    require(all(POP[w] not in (2, 3, 9, 10) for w in F_list), f"{name}: F contains forbidden weight")
    F = set(F_list)

    allowed = set()
    for w, v in zip((2, 10), levels):
        if v:
            for sgn in ((1,) if v == 6 else (1, -1)):
                allowed.add((w, sgn, sgn * v))
    for w, v in zip((3, 9), upper):
        if v:
            allowed.add((w, 1, v))
        if v in (13, 16):
            allowed.add((w, -1, -v))

    uses = [i for i, n in enumerate(upper) if n in (13, 16)]
    L = {}
    LR = {}
    state_common = {}
    for i in uses:
        if upper[i] == 16:
            S_raw, C_raw, _ = helpers["l16"]
            L[i] = [{w ^ (4095 * i) for w in S} for S in S_raw]
            state_common[i] = C_raw
        else:
            S_raw, C_raw = helpers["l13"]
            L[i] = [{w ^ (4095 * i) for w in S} for S in S_raw]
            state_common[i] = C_raw
        LR[i] = [set().union(*(D[w] for w in S)) for S in L[i]]

    R = set().union(*(D[w] for w in F))
    Y = set(range(2048)) - R
    W = {w for w in range(4096) if w not in excluded_words and not (D[w] & R)}
    I = {y: [] for y in Y}
    for w in W:
        for y in D[w]:
            I[y].append(w)

    Q = z["Q"]
    require(isinstance(Q, int) and Q > 0, f"{name}: invalid Q")
    total_frac = Fraction(len(F) * Q, 1)
    A = Counter()
    row_count = 0

    for (tag, *args), k in z["prices"]:
        require(isinstance(k, int) and k > 0, f"{name}: invalid price k={k}")
        row_count += 1

        if tag == "shadow":
            (y,) = args
            require(y in Y, f"{name}: shadow y={y} not in Y")
            c = dict.fromkeys(I[y], 1)
            b = 1
        elif tag == "clq":
            (J,) = args
            require(len(J) == len(set(J)) and set(J) <= W, f"{name}: clq invalid J")
            for u, v in combinations(J, 2):
                require(bool(D[u] & D[v]), f"{name}: clq pair {(u,v)} disjoint")
            c = dict.fromkeys(J, 1)
            b = 1
        elif tag in ("subset", "lift"):
            S, J = (args[0], []) if tag == "subset" else args
            require(len(S) == len(set(S)) and set(S) <= Y, f"{name}: {tag} invalid S")
            if tag == "lift" and J:
                require(len(S) % 2 == 0 and len(J) == len(set(J)) and set(J) <= W, f"{name}: lift invalid J")
                for u, v in combinations(J, 2):
                    require(bool(D[u] & D[v]), f"{name}: lift J not clique")
                S_set = set(S)
                for w in J:
                    require(len(D[w] & S_set) % 2 == 1, f"{name}: lift word {w} even degree")
            c0 = Counter(w for y in S for w in I[y])
            JJ = set(J)
            require(JJ <= set(c0.keys()), f"{name}: lift J not in c0")
            c = {w: a // 2 + (1 if w in JJ else 0) for w, a in c0.items() if a >= 2 or w in JJ}
            b = len(S) // 2
        elif tag == "pin":
            w, v = args
            require([w, v] in z.get("pins", []) or (w, v) in z.get("pins", []), f"{name}: pin not declared")
            require(w in W and v in (0, 1), f"{name}: invalid pin")
            c = {w: 1 - 2 * v}
            b = -v
        elif tag == "profile":
            (pname,) = args
            require(pname in profile_rows, f"{name}: unknown profile {pname}")
            ind, b_raw = profile_rows[pname]
            c = {w: ind[w] for w in W if ind[w]}
            b = b_raw - sum(ind[w] for w in F)
        elif tag in ("branch_count", "branch_fee"):
            wt, a, b_raw = args
            require(a in (-1, 1) and isinstance(b_raw, int), f"{name}: invalid branch row")
            if tag == "branch_count":
                require([wt, a, b_raw] in z.get("count_branch", []) or (wt, a, b_raw) in z.get("count_branch", []), f"{name}: undeclared branch_count")
                require(wt in (3, 9), f"{name}: branch_count bad wt")
                cost = lambda w: a * (1 if POP[w] == wt else 0)
            else:
                require(wt in (2, 10) and b_raw == a * z["fees"][1 if wt == 10 else 0], f"{name}: branch_fee mismatch")
                cost = lambda w: a * (1 if POP[w] == wt else 0) * FEES[w ^ (4095 if wt == 10 else 0)]
            b = b_raw - sum(cost(w) for w in F)
            c = {w: cost(w) for w in W if cost(w)}
        elif tag == "count":
            wt, coef_val, b_raw = args
            require((wt, coef_val, b_raw) in allowed, f"{name}: count {(wt, coef_val, b_raw)} not allowed")
            cost = lambda w: coef_val * (1 if POP[w] == wt else 0)
            b = b_raw - sum(cost(w) for w in F)
            c = {w: cost(w) for w in W if cost(w)}
        elif tag == "count_cut":
            wt, j, b_raw = args
            require(wt in (2, 10) and 0 <= j <= 3 and b_raw == [23, 24, 30, 37][j], f"{name}: bad count_cut")
            sw = wt + (1 if wt == 2 else -1)
            cost = lambda w: j * (1 if POP[w] == wt else 0) + (1 if POP[w] == sw else 0)
            b = b_raw - sum(cost(w) for w in F)
            c = {w: cost(w) for w in W if cost(w)}
        elif tag == "rank":
            mask, d = args
            require(mask in (0, 4095) and d in (2, 3, 4, 5), f"{name}: bad rank")
            cost = lambda w: FEES[w ^ mask] // d
            b = (70 // d) - sum(cost(w) for w in F)
            c = {w: cost(w) for w in W if cost(w)}
        elif tag == "pos":
            m, rev, cut, b_raw = args
            require(m in (0, 4095) and isinstance(rev, bool) and 12 <= cut <= 18, f"{name}: bad pos")
            require(b_raw == helpers["pos_caps"][cut], f"{name}: pos cap mismatch")
            cost = lambda w: 1 if sum(i + 1 for i in range(12) if ((w ^ m) >> (i if rev else 11 - i)) & 1) <= cut else 0
            b = b_raw - sum(cost(w) for w in F)
            c = {w: cost(w) for w in W if cost(w)}
        elif tag == "charge7":
            (i,) = args
            require(i in (0, 1) and levels[i] == 7, f"{name}: bad charge7")
            def cost_c7(w):
                ww = w ^ (4095 * i)
                if POP[ww] == 2:
                    return 2 * FEES[ww]
                return 5 if POP[ww] == 3 else 0
            b = 122 - sum(cost_c7(w) for w in F)
            c = {w: cost_c7(w) for w in W if cost_c7(w)}
        elif tag in ("lam", "state_ban", "state_in", "state_compat", "mandatory16"):
            i, *v = args
            require(isinstance(i, int) and i in uses, f"{name}: {tag} bad side {i}")
            m = 4095 * i
            if tag == "lam":
                (a,) = v
                require(a in (-1, 1), f"{name}: lam bad a")
                c = {(i, j): a for j in range(len(L[i]))}
                b = a
            elif tag == "state_ban":
                (j,) = v
                require(0 <= j < len(L[i]) and not (L[i][j] <= (W | F)), f"{name}: invalid state_ban")
                c = {(i, j): 1}
                b = 0
            elif tag == "state_in":
                w, a = v
                require(w in W and POP[w ^ m] in (2, 3) and a in (-1, 1), f"{name}: bad state_in")
                picks = [j for j, S in enumerate(L[i]) if w in S]
                c = {w: a}
                for j in picks:
                    c[(i, j)] = -a
                b = 0
            elif tag == "state_compat":
                (w,) = v
                require(w in W and POP[w ^ m] == 4, f"{name}: bad state_compat")
                picks = [j for j, R0 in enumerate(LR[i]) if not (D[w] & R0)]
                c = {w: 1}
                for j in picks:
                    c[(i, j)] = -1
                b = 0
            else:
                (y,) = v
                require(y in I and (y ^ (2047 * i)) in state_common[i], f"{name}: bad mandatory16")
                c = dict.fromkeys(I[y], -1)
                b = -1
        elif tag == "phantom_round":
            i, J, d, mode = args
            require(i == 1 and levels == [7, 8] and upper == [15, 13] and i in uses, f"{name}: bad phantom_round")
            require(d in (2, 3, 4) and mode in (0, 1) and len(J) == len(set(J)) and 2 <= len(J) <= 36 and set(J) <= Y, f"{name}: bad phantom_round args")
            S = set(J)
            c = {w: len(D[w] & S) // d for w in W if POP[w] not in (9, 10) and len(D[w] & S) >= d}
            b = 0
            if mode:
                require(len(c) <= 8, f"{name}: phantom_round mode=1 len(c)>8")
                d0 = list(c)
                P = [
                    (T, sum(c[w] for w in T))
                    for k2 in range(1, len(d0) + 1)
                    for T in combinations(d0, k2)
                    if all(not (D[u] & D[v]) for u, v in combinations(T, 2))
                ]
            for j, R0 in enumerate(LR[i]):
                rhs = len(S - R0) // d
                if mode:
                    rhs = min(rhs, max((m2 for T, m2 in P if all(not (D[w] & R0) for w in T)), default=0))
                if rhs:
                    c[(i, j)] = -rhs
        elif tag == "phantom_rank":
            i, J = args
            require(i == 1 and levels == [7, 8] and upper == [15, 13] and i in uses, f"{name}: bad phantom_rank")
            require(2 <= len(J) <= 10 and len(J) == len(set(J)) and set(J) <= W, f"{name}: bad phantom_rank args")
            P = []
            for n2 in range(1, len(J) + 1):
                CC = [C for C in combinations(J, n2) if all(not (D[u] & D[v]) for u, v in combinations(C, 2))]
                if not CC:
                    break
                P.append(CC)
            c = dict.fromkeys(J, 1)
            b = 0
            for j, (S, R0) in enumerate(zip(L[i], LR[i])):
                T = set()
                for w in J:
                    nw = POP[w]
                    if nw in (9, 10):
                        if w in S:
                            T.add(w)
                    elif nw in (8, 11):
                        if not (D[w] & R0):
                            T.add(w)
                    else:
                        T.add(w)
                t0 = max((n2 for n2, l in enumerate(P, 1) if any(all(w in T for w in C) for C in l)), default=0)
                if t0:
                    c[(i, j)] = -t0
        elif tag in ("shell_lam", "shell_in", "shell_compat"):
            require(levels == [7, 7] and upper == [15, 15], f"{name}: bad shell levels")
            side, *x = args
            require(side in z.get("state22", []), f"{name}: bad shell side")
            mask = 4095 * side
            S0, R0 = helpers["fee22"]
            if tag == "shell_lam":
                (sign,) = x
                require(sign in (1, -1), f"{name}: bad shell_lam")
                c = {(side, j): sign for j in range(len(S0))}
                b = sign
            elif tag == "shell_in":
                w, sign = x
                require((w ^ mask) in W and POP[w] in (2, 3) and sign in (1, -1), f"{name}: bad shell_in")
                K = [j for j, T in enumerate(S0) if w in T]
                c = {w ^ mask: sign}
                for j in K:
                    c[(side, j)] = -sign
                b = 0
            else:
                (w,) = x
                require((w ^ mask) in W and POP[w] == 4, f"{name}: bad shell_compat")
                K = [j for j, T in enumerate(R0) if not (D[w] & T)]
                c = {w ^ mask: 1}
                for j in K:
                    c[(side, j)] = -1
                b = 0
        elif tag in ("shell_mandatory", "shell_ban", "shell_pair", "shell_clq", "shell_proj_rank"):
            side, f_val, *x = args
            require(levels == [7, 7] and upper == [15, 15] and side in (0, 1), f"{name}: bad shell_model")
            mask = side * 4095
            B, V, YY = helpers["shell_model"](f_val, tuple(sorted(W)))
            if tag == "shell_mandatory":
                (y,) = x
                require(YY[y] == B, f"{name}: shell_mandatory YY!=B")
                h = y ^ (2047 * side)
                c = dict.fromkeys(I[h], -1)
                b = -1
            elif tag == "shell_ban":
                (w,) = x
                require(w in W and V[w ^ mask] == 0, f"{name}: shell_ban invalid")
                c = {w: 1}
                b = 0
            elif tag == "shell_proj_rank":
                (C,) = x
                require(len(C) == len(set(C)) and all((v ^ mask) in W and v in V for v in C), f"{name}: shell_proj_rank invalid C")
                S_supp = [V[v] for v in C]
                adj_c = [sum(1 << j2 for j2, v2 in enumerate(C) if i2 != j2 and not (D[w2] & D[v2])) for i2, w2 in enumerate(C)]
                @lru_cache(None)
                def extend_cap(P_m, H_m):
                    if not P_m or not H_m:
                        return 0
                    k_best = 0
                    while P_m:
                        if popcount(P_m) <= k_best:
                            break
                        v_m = P_m & -P_m
                        P_m ^= v_m
                        j2 = v_m.bit_length() - 1
                        if H_m & S_supp[j2]:
                            cand = 1 + extend_cap(P_m & adj_c[j2], H_m & S_supp[j2])
                            if cand > k_best:
                                k_best = cand
                    return k_best
                H_all = 0
                for b_supp in S_supp:
                    H_all |= b_supp
                exact_cap = extend_cap((1 << len(C)) - 1, H_all)
                c = dict.fromkeys((v ^ mask for v in C), 1)
                b = exact_cap
            else:
                C = x if tag == "shell_pair" else x[0]
                require(2 <= len(C) == len(set(C)) and all((v ^ mask) in W and v in V for v in C), f"{name}: shell_pair/clq invalid")
                for a2, e2 in combinations(C, 2):
                    require(bool(D[a2] & D[e2]) or not (V[a2] & V[e2]), f"{name}: shell_pair/clq independent")
                c = dict.fromkeys((v ^ mask for v in C), 1)
                b = 1
        else:
            raise RuntimeError(f"{name}: Unknown row tag {tag}")

        total_frac += Fraction(b * k, 1)
        for var, val in c.items():
            A[var] += val * k

    # GATE 3: Exact rational dual slack + box check
    fix = sum(max(0, Q - A[w]) for w in W)
    if uses:
        fix += sum(max(0, -A[(i, p)]) for i in uses for p in range(len(L[i])))
    if z.get("state22"):
        fix += sum(max(0, -A[(i, j)]) for i in z["state22"] for j in range(len(helpers["fee22"][0])))
    require(fix == z["box"], f"{name}: box mismatch {fix} != {z['box']}")
    total_frac += Fraction(fix, 1)
    require(total_frac == Fraction(z["cap"], 1), f"{name}: cap mismatch {total_frac} != {z['cap']}")
    bound_frac = total_frac / Q
    # Open certs in pilot/odd are checked separately; closed leaf certs must be < 320
    return bound_frac, row_count


def main():
    t0 = time.time()
    root = Path(__file__).resolve().parents[1]
    full_zip = root / "certificates/VT320_UPPER_319_FULL.zip"

    # GATE 1a: Independent position cap verification
    pos_caps = {cut: independent_pos_cap(cut) for cut in range(12, 19)}
    require(
        pos_caps == {12: 15, 13: 18, 14: 21, 15: 25, 16: 29, 17: 33, 18: 39},
        f"pos_caps mismatch: {pos_caps}",
    )

    # GATE 2a: Independent 12-orbit construction
    orbits12, excluded_words = build_excluded_12_orbits()
    require(len(orbits12) == 12 and len(excluded_words) == 44, f"12 orbits mismatch: {len(orbits12)}, {len(excluded_words)}")

    # GATE 2b: Independent outer-count cover enumeration
    caps = [23, 23, 22, 21, 20, 19, 18, 16, 13]
    def direct_cover(a, b, c, d):
        return (
            a <= 6 or b <= 6
            or (a, b) == (8, 8)
            or ((a, b) == (7, 8) and (c == 16 or d <= 12 or (c <= 15 and d == 13)))
            or ((a, b) == (7, 7) and (c == 16 or d == 16 or min(c, d) <= 14 or (c, d) == (15, 15)))
        )
    covered_tuples = 0
    for a, b in product(range(9), repeat=2):
        for c, d in product(range(caps[a] + 1), range(caps[b] + 1)):
            require(direct_cover(a, b, c, d) or direct_cover(b, a, d, c), f"Uncovered tuple {(a,b,c,d)}")
            covered_tuples += 1

    # Load helpers independently in pure Python 3.9
    with zipfile.ZipFile(full_zip) as zf:
        with zipfile.ZipFile(io.BytesIO(zf.read("VT320_FINAL_FEE22_CLOSED.zip"))) as f22:
            profile_rows, odd_prof_count = audit_vt320_odd_and_profiles(f22)
        helpers = build_independent_state_helpers()
        helpers["pos_caps"] = pos_caps

        # Audit ALL .json leaf certificates across all 6 inner archives
        archives = [
            "VT320_PHANTOM_ROUNDING_MIXED_CLOSED.zip",
            "VT320_GLOBAL_FOUR_CLOSED.zip",
            "VT320_FINAL_FEE22_CLOSED.zip",
            "VT320_FEE20_PAIR_CLOSED.zip",
            "VT320_FEE2021_PAIR_CLOSED.zip",
            "VT320_FEE2121_PAIR_CLOSED.zip",
        ]
        leaf_count = 0
        total_rows = 0
        tightest_bound = Fraction(0, 1)
        tightest_name = ""
        fee22_bound = None

        for aname in archives:
            with zipfile.ZipFile(io.BytesIO(zf.read(aname))) as iz:
                for fn in sorted(iz.namelist()):
                    if not fn.endswith(".json") or fn in ("vt320_odd_certs.json", "vt320_profile_certs.json"):
                        continue
                    cert = json.loads(iz.read(fn).decode())
                    b_frac, r_cnt = audit_leaf_json(cert, f"{aname}/{fn}", excluded_words, profile_rows, helpers)
                    require(b_frac < Fraction(320, 1), f"{aname}/{fn}: bound >= 320 ({b_frac})")
                    leaf_count += 1
                    total_rows += r_cnt
                    if b_frac > tightest_bound:
                        tightest_bound = b_frac
                        tightest_name = f"{aname}/{fn}"
                    if fn == "hull22_0.json":
                        fee22_bound = b_frac

    dt = time.time() - t0
    print(f"GATE1_ROW_ADMISSIBILITY=PASS (pos_caps=7/7, odd_prof_certs={odd_prof_count}, leaf_certs={leaf_count}, total_lp_rows={total_rows})")
    print(f"ORBIT_LIST_AND_OUTER_TUPLES=PASS (orbits=12, excluded_words={len(excluded_words)}, outer_count_tuples={covered_tuples})")
    print(f"TERMINAL_DUAL_BOUNDS=PASS (all {leaf_count} leaves < 320; fee22={fee22_bound.numerator}/{fee22_bound.denominator}; tightest={tightest_name} {tightest_bound.numerator}/{tightest_bound.denominator})")
    print(f"ELAPSED_SEC={dt:.3f}")


if __name__ == "__main__":
    main()
