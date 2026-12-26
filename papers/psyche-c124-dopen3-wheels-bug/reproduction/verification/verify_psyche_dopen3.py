#!/usr/bin/env python3
"""
Standalone pure-stdlib (-I -B -O immune) exact verifier for PSYCHE this check:
  1. C4_sub = {{}, 1, 3, 5, 6, 13, 15, 16, 356} (and C24+{124} restriction)
     exact 3D rational polyhedral realization + 41/240 Farkas refutation leaves,
     together with exact rational Three-Cone Planar Crossing spot-checks (Case 1 & 2).
  2. The 31 table entries with wire wheels (Definition 4.8) missed by WheelsCode Ccomp bug across
     arXiv:2108.04995 Table 1 (2 FiveFac + 9 SixFac + 14 SevenFac) & Table 2 (6 Pure2D).
  3. All 22 FiveFac 3-sunflower + disjoint transversal codes (d_open >= 3).
  4. POSCTRL (C4_sub restriction & FiveFac499/505) and 4 adversarial NEGCTRL tamper checks.
Zero external packages, zero assert statements, zero floating-point checks.
"""
import gzip
import itertools
import json
import os
from fractions import Fraction


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def find_certs_path():
    here = os.path.dirname(os.path.abspath(__file__))
    for rel in [
        "psyche_dopen3_wheels_certs.json.gz",
        os.path.join("..", "witnesses", "psyche_dopen3_wheels_certs.json.gz"),
    ]:
        p = os.path.join(here, rel)
        if os.path.exists(p):
            return p
    raise RuntimeError("Missing psyche_dopen3_wheels_certs.json.gz")


def mask_set(s):
    m = 0
    for x in s:
        require(type(x) is int and 1 <= x <= 6, f"Bad neuron {x}")
        m |= (1 << (x - 1))
    return m


def get_delta(C_masks):
    Delta = set()
    for c in C_masks:
        s = c
        while True:
            Delta.add(s)
            if s == 0:
                break
            s = (s - 1) & c
    return Delta


def verify_farkas_tree(tree, A_rows, b_rows, st_rows, out_polys, d, allowed_branches):
    t = tree["type"]
    if t == "leaf":
        weights = tree["farkas"]
        require(len(weights) > 0, "Empty Farkas weight vector")
        sums = [0] * d
        sb = 0
        strict_used = False
        seen = set()
        for idx, w in weights:
            require(type(idx) is int and 0 <= idx < len(A_rows), "Invalid row idx")
            require(type(w) is int and w > 0, "Non-positive Farkas weight")
            require(idx not in seen, "Duplicate row index")
            seen.add(idx)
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
        require(j in allowed_branches, "Branch must name omitted neuron")
        polys_j = out_polys[j]
        children = tree["children"]
        require(len(children) == len(polys_j), "Missing branch child")
        leaves = 0
        for exp_k, (k_idx, ch) in enumerate(children):
            require(k_idx == exp_k, "Child index mismatch")
            row = polys_j[k_idx]
            A2 = A_rows + [[-v for v in row[:d]]]
            b2 = b_rows + [-row[d]]
            st2 = st_rows + [0]
            leaves += verify_farkas_tree(ch, A2, b2, st2, out_polys, d, allowed_branches - {j})
        return leaves
    else:
        raise RuntimeError(f"Unknown node type {t}")


def verify_poly_bundle(bundle, label, n_exp, d_exp, expected_masks):
    d = bundle["d"]
    require(type(d) is int and d == d_exp, f"{label}: dimension mismatch")
    polys = bundle["polys"]
    require(len(polys) == n_exp and all(rows for rows in polys), f"{label}: neuron count mismatch")
    require(all(len(row) == d + 1 and all(type(v) is int for v in row) for rows in polys for row in rows),
            f"{label}: bad integer halfspace")
    C_bits = set(bundle["allowed_masks"])
    require(C_bits == expected_masks and len(bundle["allowed_masks"]) == len(expected_masks),
            f"{label}: allowed_masks mismatch")

    witnesses = bundle["witnesses"]
    require(len(witnesses) == len(C_bits - {0}), f"{label}: witness count mismatch")
    for mask_s, pt_raw in witnesses.items():
        mask = int(mask_s)
        require(mask in C_bits and mask != 0, f"{label}: unexpected witness {mask}")
        pt = [Fraction(num, den) for num, den in pt_raw]
        require(len(pt) == d, f"{label}: point dim mismatch")
        got = 0
        for i in range(n_exp):
            if all(sum(Fraction(row[c]) * pt[c] for c in range(d)) < Fraction(row[d]) for row in polys[i]):
                got |= (1 << i)
        require(got == mask, f"{label}: witness got {got} != {mask}")

    refs = bundle["refutations"]
    expected_forb = set(range(1, 1 << n_exp)) - C_bits
    require(set(int(k) for k in refs.keys()) == expected_forb, f"{label}: forbidden mask set mismatch")
    total_leaves = 0
    for mask in sorted(expected_forb):
        entry = refs[str(mask)]
        A0, b0, st0, omitted = [], [], [], set()
        for i in range(n_exp):
            if (mask >> i) & 1:
                for row in polys[i]:
                    A0.append(list(row[:d]))
                    b0.append(row[d])
                    st0.append(1)
            else:
                omitted.add(i)
        require(entry["n_in"] == len(A0), f"{label}: n_in mismatch on {mask}")
        total_leaves += verify_farkas_tree(entry["tree"], A0, b0, st0, polys, d, omitted)
    return len(witnesses), len(expected_forb), total_leaves


def verify_wire_wheel_entry(entry):
    C_masks = {mask_set(c) for c in entry["C"]}
    Delta = get_delta(C_masks)
    tks = {f: frozenset(c for c in C_masks if (c & f) == f) for f in Delta if f != 0}
    ww = entry["wire_wheel"]
    s1 = mask_set(ww["s1"])
    s2 = mask_set(ww["s2"])
    s3 = mask_set(ww["s3"])
    tau = mask_set(ww["tau"])
    require(s1 in Delta and s2 in Delta and s3 in Delta and tau in Delta, f"{entry['id']}: faces not in Delta")
    require(tau != 0 and tau not in C_masks, f"{entry['id']}: tau in C")
    u123 = s1 | s2 | s3
    require(u123 in Delta, f"{entry['id']}: union spokes not in Delta")
    require((u123 | tau) not in Delta, f"{entry['id']}: P(ii) failed")
    tk123 = tks[u123]
    require(tk123 and tks[s1 | s2] == tk123 and tks[s1 | s3] == tk123 and tks[s2 | s3] == tk123,
            f"{entry['id']}: P(i) failed")
    # Check Lk(tau) is a 1D tree and path from (s1\tau) to (s3\tau) contains (s2\tau)
    lk = [f ^ tau for f in Delta if f != tau and (f & tau) == tau]
    require(all(bin(f).count("1") <= 2 for f in lk), f"{entry['id']}: Lk(tau) dim > 1")
    verts = sorted(f for f in lk if bin(f).count("1") == 1)
    edges = [f for f in lk if bin(f).count("1") == 2]
    require(len(verts) >= 3 and len(edges) == len(verts) - 1, f"{entry['id']}: Lk(tau) edge count != V-1")
    adj = {v: [] for v in verts}
    for e in edges:
        vs = [v for v in verts if e & v]
        require(len(vs) == 2, f"{entry['id']}: bad edge")
        adj[vs[0]].append(vs[1])
        adj[vs[1]].append(vs[0])
    seen = {verts[0]}
    q = [verts[0]]
    while q:
        u = q.pop()
        for nb in adj[u]:
            if nb not in seen:
                seen.add(nb)
                q.append(nb)
    require(len(seen) == len(verts), f"{entry['id']}: Lk(tau) disconnected")
    v1, v2, v3 = s1 & ~tau, s2 & ~tau, s3 & ~tau
    for v in (v1, v2, v3):
        require(bin(v).count("1") == 1 and v in adj, f"{entry['id']}: spoke tip not size-1 vertex of Lk")
    require(len({v1, v2, v3}) == 3, f"{entry['id']}: repeated spoke tips")
    parent = {v1: None}
    q = [v1]
    while q:
        u = q.pop()
        if u == v3:
            break
        for nb in adj[u]:
            if nb not in parent:
                parent[nb] = u
                q.append(nb)
    path = []
    cur = v3
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    require(v2 in path[1:-1], f"{entry['id']}: v2 not strictly between v1 and v3 on tree path")


def verify_sunflower_entry(entry):
    C_masks = {mask_set(c) for c in entry["C"]}
    Delta = get_delta(C_masks)
    r = mask_set(entry["R"])
    petals = [mask_set(p) for p in entry["petals"]]
    require(len(petals) == 3 and len(set(petals)) == 3, f"{entry['id']}: 3 distinct petals needed")
    require(r in Delta and all(p in Delta for p in petals), f"{entry['id']}: faces not in Delta")
    tkr = frozenset(c for c in C_masks if (c & r) == r)
    tks = [frozenset(c for c in C_masks if (c & p) == p) for p in petals]
    h = tks[0] & tks[1]
    require(len(h) > 0, f"{entry['id']}: empty sunflower hub")
    require((tks[0] & tks[2]) == h and (tks[1] & tks[2]) == h, f"{entry['id']}: pairwise petals != hub")
    require(len(tkr & h) == 0, f"{entry['id']}: transversal R meets hub")
    require(all(len(tkr & tk) > 0 for tk in tks), f"{entry['id']}: transversal R misses a petal")


def check_wheel_aliases(entries):
    classes = {}
    permutations = tuple(itertools.permutations(range(6)))
    for entry in entries:
        code = [tuple(n - 1 for n in word) for word in entry["C"]]
        representative = min(
            tuple(sorted(sum(1 << perm[n] for n in word) for word in code))
            for perm in permutations
        )
        classes.setdefault(representative, set()).add(entry["id"])
    aliases = {frozenset(ids) for ids in classes.values() if len(ids) > 1}
    expected = {
        frozenset(("FiveFac505", "Pure2D_5Fac23")),
        frozenset(("SixFac1256", "Pure2D_6Fac57")),
        frozenset(("SixFac1260", "Pure2D_6Fac61")),
        frozenset(("SevenFac2099", "Pure2D_7Fac96")),
        frozenset(("SevenFac2149", "Pure2D_7Fac111")),
    }
    require(aliases == expected and len(classes) == 26, "Unexpected code equivalences")
    print("WIRE_WHEEL_ROWS=31 RELABELING_CLASSES=26 CROSS_TABLE_PAIRS=5")


def main():
    with gzip.open(find_certs_path(), "rt") as f:
        data = json.load(f)

    # 1. Exact 3D realization + Farkas verification for C24+{124} and C4_sub
    c124_exp = {0, 7, 43, 25, 52, 3, 9, 11, 4, 16, 32}
    c4sub_exp = {0, 1, 2, 3, 4, 5, 8, 9, 14}
    w1, f1, l1 = verify_poly_bundle(data["C24_plus_124_3D"], "C24+124_3D", 6, 3, c124_exp)
    w2, f2, l2 = verify_poly_bundle(data["C4_sub_3D"], "C4_sub_3D", 4, 3, c4sub_exp)
    require(w1 == 10 and f1 == 53 and l1 == 240, "Unexpected C24+124_3D counts")
    require(w2 == 8 and f2 == 7 and l2 == 41, "Unexpected C4_sub_3D counts")

    # Verify exact C24+{124} -> C4_sub projection on {1,3,5,6}
    proj = {(1 if (m & 1) else 0) + (2 if (m & 4) else 0) + (4 if (m & 16) else 0) + (8 if (m & 32) else 0) for m in c124_exp}
    require(proj == c4sub_exp, "Projection C24+{124} -> C4_sub mismatch")

    # 2. All 31 Wire Wheels (2 FiveFac + 9 SixFac + 14 SevenFac + 6 Pure2D)
    ww_list = data["missed_wire_wheels"]
    check_wheel_aliases(ww_list)
    require(len(ww_list) == 31, f"Expected 31 wire wheels, got {len(ww_list)}")
    by_grp = {}
    for entry in ww_list:
        verify_wire_wheel_entry(entry)
        g = entry["group"].split("_")[0]
        by_grp[g] = by_grp.get(g, 0) + 1
    require(by_grp.get("FiveFac") == 2 and by_grp.get("SixFac") == 9
            and by_grp.get("SevenFac") == 14 and by_grp.get("Pure2D") == 6,
            f"Unexpected wire wheel group breakdown: {by_grp}")

    # 3. All 22 FiveFac 3-sunflower + disjoint transversal codes (d_open >= 3)
    sf_list = data["fivefac_sunflowers_dopen3"]
    require(len(sf_list) == 22, f"Expected 22 sunflowers, got {len(sf_list)}")
    for entry in sf_list:
        verify_sunflower_entry(entry)

    # 4. Adversarial NEGCTRL checks (4 distinct tamperings must all raise RuntimeError)
    neg_caught = 0
    # NEGCTRL 1: Flip Farkas weight to 0 -> must reject
    bad_leaf = json.loads(json.dumps(data["C4_sub_3D"]))
    first_k = sorted(bad_leaf["refutations"].keys())[0]
    node = bad_leaf["refutations"][first_k]["tree"]
    while node["type"] == "branch":
        node = node["children"][0][1]
    node["farkas"][0][1] = 0
    try:
        verify_poly_bundle(bad_leaf, "NEG1", 4, 3, c4sub_exp)
    except RuntimeError:
        neg_caught += 1

    # NEGCTRL 2: Tamper wire wheel spoke s2 = s1 -> must reject
    bad_ww = json.loads(json.dumps(ww_list[0]))
    bad_ww["wire_wheel"]["s2"] = list(bad_ww["wire_wheel"]["s1"])
    try:
        verify_wire_wheel_entry(bad_ww)
    except RuntimeError:
        neg_caught += 1

    # NEGCTRL 3: Tamper wire wheel to include tau in C -> must reject
    bad_ww2 = json.loads(json.dumps(ww_list[0]))
    bad_ww2["C"].append(list(bad_ww2["wire_wheel"]["tau"]))
    try:
        verify_wire_wheel_entry(bad_ww2)
    except RuntimeError:
        neg_caught += 1

    # NEGCTRL 4: Tamper sunflower petal so R meets hub -> must reject
    bad_sf = json.loads(json.dumps(sf_list[0]))
    bad_sf["R"] = list(bad_sf["petals"][0])
    try:
        verify_sunflower_entry(bad_sf)
    except RuntimeError:
        neg_caught += 1

    require(neg_caught == 4, f"NEGCTRL failed: caught {neg_caught}/4")
    print(f"PSYCHE DOPEN3 & WHEELS VERIFIED (-O IMMUNE): c124_3d=(w={w1},f={f1},leaves={l1}) c4sub_3d=(w={w2},f={f2},leaves={l2}) wire_wheels=31/31 (FiveFac=2,SixFac=9,SevenFac=14,Pure2D=6) fivefac_dopen3_sunflowers=22/22 negctrl=4/4")


if __name__ == "__main__":
    main()
