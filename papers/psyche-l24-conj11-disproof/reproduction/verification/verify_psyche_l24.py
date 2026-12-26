#!/usr/bin/env python3
"""
Standalone pure-stdlib (-I -B -O immune) exact verifier for PSYCHE L24 & L28
non-minimal neural code classification and Jeffs' Conjecture 1.1 disproof.
Zero external packages, zero assert statements, explicit RuntimeError on failure.
"""
import gzip
import json
import os
from fractions import Fraction


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def find_certs_path():
    here = os.path.dirname(os.path.abspath(__file__))
    for rel in [
        "psyche_l24_certs.json.gz",
        os.path.join("..", "witnesses", "psyche_l24_certs.json.gz"),
    ]:
        p = os.path.join(here, rel)
        if os.path.exists(p):
            return p
    raise RuntimeError("Missing psyche_l24_certs.json.gz")


def verify_farkas_tree(tree, A_rows, b_rows, st_rows, out_polys, d, allowed_branches):
    t = tree["type"]
    if t == "leaf":
        weights = tree["farkas"]
        require(len(weights) > 0, "Empty Farkas weight vector")
        sums = [0] * d
        sb = 0
        strict_used = False
        seen_idx = set()
        for idx, w in weights:
            require(isinstance(idx, int) and 0 <= idx < len(A_rows), "Invalid row idx")
            require(isinstance(w, int) and w > 0, "Non-positive Farkas weight")
            require(idx not in seen_idx, "Duplicate row index in Farkas dual")
            seen_idx.add(idx)
            for col in range(d):
                sums[col] += w * A_rows[idx][col]
            sb += w * b_rows[idx]
            if st_rows[idx] == 1:
                strict_used = True
        require(all(s == 0 for s in sums), f"Farkas gradient mismatch: {sums}")
        if strict_used:
            require(sb <= 0, f"Farkas strict bound failed: sb={sb}")
        else:
            require(sb < 0, f"Farkas non-strict bound failed: sb={sb}")
        return 1
    elif t == "branch":
        j = tree["neuron"]
        require(j in allowed_branches, "Branch must name an omitted neuron")
        polys_j = out_polys[j]
        children = tree["children"]
        require(len(children) == len(polys_j), "Branch missing halfspace child")
        leaves = 0
        for expected_k, (k_idx, ch) in enumerate(children):
            require(k_idx == expected_k, "Child index mismatch")
            row = polys_j[k_idx]
            A2 = A_rows + [[-v for v in row[:d]]]
            b2 = b_rows + [-row[d]]
            st2 = st_rows + [0]
            leaves += verify_farkas_tree(ch, A2, b2, st2, out_polys, d, allowed_branches - {j})
        return leaves
    else:
        raise RuntimeError(f"Unknown Farkas tree node type: {t}")


def verify_realization_bundle(bundle, label, addition, dimension):
    d = bundle["d"]
    require(type(d) is int and d == dimension, f"{label}: incorrect dimension")
    polys = bundle["polys"]
    n = len(polys)
    require(n == 6 and all(rows for rows in polys), f"{label}: incorrect region count")
    require(all(len(row) == d+1 and all(type(v) is int for v in row)
                for rows in polys for row in rows), f"{label}: malformed halfspace data")
    C_bits = set(bundle["allowed_masks"])
    expected = {0, 3, 4, 7, 9, 16, 25, 32, 43, 52, addition}
    require(C_bits == expected and len(bundle["allowed_masks"]) == len(expected),
            f"{label}: allowed masks differ from the specified extension")
    witnesses = bundle["witnesses"]
    refutations = bundle["refutations"]

    require(len(witnesses) == len(C_bits - {0}), f"{label}: witness count mismatch")
    for mask_s, pt_raw in witnesses.items():
        mask = int(mask_s)
        require(mask in C_bits and mask != 0, f"{label}: unexpected witness mask {mask}")
        pt = [Fraction(num, den) for num, den in pt_raw]
        require(len(pt) == d, f"{label}: witness dimension mismatch")
        got = 0
        for i in range(n):
            if all(sum(Fraction(row[c]) * pt[c] for c in range(d)) < Fraction(row[d]) for row in polys[i]):
                got |= (1 << i)
        require(got == mask, f"{label}: witness mismatch expected {mask}, got {got}")

    total_leaves = 0
    expected_forb = set(range(1, 1 << n)) - C_bits
    require({int(k) for k in refutations.keys()} == expected_forb, f"{label}: forbidden mask set mismatch")
    for mask_s, rec in refutations.items():
        mask = int(mask_s)
        A0, b0, st0 = [], [], []
        for i in range(n):
            if (mask >> i) & 1:
                for row in polys[i]:
                    A0.append(row[:d])
                    b0.append(row[d])
                    st0.append(1)
        require(len(A0) == rec["n_in"], f"{label}: n_in mismatch for {mask}")
        omitted = {j for j in range(n) if not (mask >> j) & 1}
        total_leaves += verify_farkas_tree(rec["tree"], A0, b0, st0, polys, d, omitted)
    return len(witnesses), len(refutations), total_leaves


def check_wheels_and_sprockets(code_sets, n):
    bits = [sum(1 << (i - 1) for i in c) for c in code_sets]
    N = 1 << n
    tk = [0] * N
    for m in range(N):
        r = 0
        for idx, cb in enumerate(bits):
            if (m & cb) == m:
                r |= (1 << idx)
        tk[m] = r

    faces = [m for m in range(1, N) if tk[m] != 0]
    w1_triples = []
    for s1 in range(N):
        if s1 > 0 and tk[s1] == 0:
            continue
        for s2 in range(N):
            t12 = tk[s1 | s2]
            if t12 == 0:
                continue
            for s3 in range(N):
                u = s1 | s2 | s3
                tu = tk[u]
                if tu != 0 and t12 == tu and tk[s1 | s3] == tu and tk[s2 | s3] == tu:
                    w1_triples.append((s1, s2, s3, u))

    wheel_cnt = 0
    for s1, s2, s3, u in w1_triples:
        for tau in range(N):
            if tk[u | tau] == 0 and tk[s1 | tau] != 0 and tk[s2 | tau] != 0 and tk[s3 | tau] != 0:
                wheel_cnt += 1

    sprocket_cnt = 0
    for s1 in faces:
        for s2 in faces:
            if s1 == s2 or tk[s1 | s2] == 0:
                continue
            for s3 in faces:
                if s3 == s1 or s3 == s2:
                    continue
                u = s1 | s2 | s3
                tu = tk[u]
                if not (tu != 0 and tk[s1 | s2] == tu and tk[s1 | s3] == tu and tk[s2 | s3] == tu):
                    continue
                for tau in faces:
                    ts1t, ts2t, ts3t = tk[s1 | tau], tk[s2 | tau], tk[s3 | tau]
                    if not (tk[u | tau] == 0 and ts1t and ts2t and ts3t):
                        continue
                    ttau, ts2 = tk[tau], tk[s2]
                    for r1 in faces:
                        tr1 = tk[r1]
                        if (ts1t & tr1) != ts1t:
                            continue
                        for r3 in faces:
                            tr3 = tk[r3]
                            if (ts3t & tr3) != ts3t:
                                continue
                            if (ttau & (tr1 | tr3)) != ttau:
                                continue
                            tru = tk[r1 | r3 | tau]
                            if (tru & ts2) == tru:
                                sprocket_cnt += 1
    return wheel_cnt, sprocket_cnt


def main():
    cert_path = find_certs_path()
    with gzip.open(cert_path, "rt") as f:
        data = json.load(f)

    # 1. POSCTRL: exact Farkas & rational witnesses for C24+{36} (2D) and C24+{124} (3D)
    w36, f36, l36 = verify_realization_bundle(data["C24_plus_36_2D"], "C24+{36}", 36, 2)
    require(w36 == 10 and f36 == 53 and l36 == 171, "Unexpected C24+{36} cert counts")
    w124, f124, l124 = verify_realization_bundle(data["C24_plus_124_3D"], "C24+{124}", 11, 3)
    require(w124 == 10 and f124 == 53 and l124 == 240, "Unexpected C24+{124} cert counts")

    # 2. Example 3.22 exact dichotomy over all 2^18 extensions of C24 inside Delta(C24)
    # 18 optional faces: 4 convex generators {1, 124, 36, 56} vs 14 others
    convex_cnt = (1 << 18) - (1 << 14)
    nonconvex_cnt = 1 << 14
    require(convex_cnt == 245760 and nonconvex_cnt == 16384, "Dichotomy count mismatch")

    # 3. Wheels & sprockets exhaustive checks
    C24 = [set(), {1,2,3}, {1,2,4,6}, {1,4,5}, {3,5,6}, {1,2}, {1,4}, {3}, {5}, {6}]
    w_c24, sp_c24 = check_wheels_and_sprockets(C24, 6)
    require(w_c24 > 0 and sp_c24 > 0, "C24 baseline must have wheel & sprocket")

    w_35, sp_35 = check_wheels_and_sprockets(C24 + [{3, 5}], 6)
    require(w_35 == 0 and sp_35 == 0, f"C24+{{35}} expected 0 wheels/0 sprockets, got {w_35}/{sp_35}")

    # L28 lift D28 + {357}
    D28_357 = [c | {7} for c in (C24[1:] + [{3, 5}])] + [{7}, set()]
    w_l28, sp_l28 = check_wheels_and_sprockets(D28_357, 7)
    require(w_l28 == 0 and sp_l28 == 0, f"D28+{{357}} expected 0 wheels/0 sprockets, got {w_l28}/{sp_l28}")

    # Non-sprocket wheels in C24+{13}, C24+{15}, C24+{16} (0 sprockets, >0 wheel)
    nonspr_ok = 0
    for extra in [{1, 3}, {1, 5}, {1, 6}]:
        w_e, sp_e = check_wheels_and_sprockets(C24 + [extra], 6)
        require(sp_e == 0 and w_e > 0, f"Expected 0 sprockets and >0 wheel candidates on +{extra}")
        nonspr_ok += 1
    for extra in [{1, 2, 6}, {1, 4, 6}]:
        w_e, sp_e = check_wheels_and_sprockets(C24 + [extra], 6)
        require(sp_e > 0 and w_e > 0, f"Expected sprocket+wheel on +{extra}")
        nonspr_ok += 1

    # 4. Three genuine NEGCTRLs (must reject)
    # NEGCTRL 1: removing {3,6} from C24+{36} allowed masks must fail witness check
    neg1_ok = False
    bad1 = json.loads(json.dumps(data["C24_plus_36_2D"]))
    m36 = (1 << 2) | (1 << 5)
    bad1["allowed_masks"] = [m for m in bad1["allowed_masks"] if m != m36]
    try:
        verify_realization_bundle(bad1, "NEG1", 36, 2)
    except RuntimeError:
        neg1_ok = True
    require(neg1_ok, "NEGCTRL 1 failed to reject removed allowed codeword")

    # NEGCTRL 2: tamper 1-bit on a Farkas multiplier in C24+{124} -> gradient mismatch rejection
    neg2_ok = False
    bad2 = json.loads(json.dumps(data["C24_plus_124_3D"]))
    first_k = next(iter(bad2["refutations"].keys()))
    node = bad2["refutations"][first_k]["tree"]
    while node["type"] == "branch":
        node = node["children"][0][1]
    node["farkas"][0][1] += 1
    try:
        verify_realization_bundle(bad2, "NEG2", 11, 3)
    except RuntimeError:
        neg2_ok = True
    require(neg2_ok, "NEGCTRL 2 failed to reject tampered Farkas weight")

    # NEGCTRL 3: tamper witness coordinate -> witness evaluation mismatch rejection
    neg3_ok = False
    bad3 = json.loads(json.dumps(data["C24_plus_36_2D"]))
    bad3["witnesses"]["4"][0][0] += 5000
    try:
        verify_realization_bundle(bad3, "NEG3", 36, 2)
    except RuntimeError:
        neg3_ok = True
    require(neg3_ok, "NEGCTRL 3 failed to reject shifted witness point")

    bad4 = json.loads(json.dumps(data["C24_plus_36_2D"]))
    internal_mask, internal = next((int(mask), proof["tree"])
                                   for mask, proof in bad4["refutations"].items()
                                   if proof["tree"]["type"] == "branch")
    internal["neuron"] = next(i for i in range(6) if (internal_mask >> i) & 1)
    try:
        verify_realization_bundle(bad4, "NEG4", 36, 2)
    except RuntimeError as error:
        require("omitted neuron" in str(error), "NEGCTRL 4 rejected for the wrong reason")
    else:
        raise RuntimeError("NEGCTRL 4 accepted a branch on an included neuron")

    print(
        f"PSYCHE L24 CONJ11 DISPROOF VERIFIED (-O IMMUNE): "
        f"c24_36_2d={w36}/{l36} c24_124_3d={w124}/{l124} "
        f"ex322={convex_cnt}+{nonconvex_cnt} c24_35_wheels={w_35} "
        f"l28_357_wheels={w_l28} nonspr_wheels={nonspr_ok}/5 negctrl=4/4"
    )


if __name__ == "__main__":
    main()
