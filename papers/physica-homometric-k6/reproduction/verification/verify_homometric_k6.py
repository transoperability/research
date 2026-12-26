#!/usr/bin/env python3
"""Independent verification script for PHYSICA_HOMOMETRIC_K6."""
import itertools, json, math, pathlib
from collections import defaultdict

def canonical_dihedral(A, n):
    best = None
    A_t = tuple(sorted(A))
    for s in A_t:
        sh = tuple(sorted((x - s) % n for x in A_t))
        if best is None or sh < best: best = sh
        ng = tuple(sorted((s - x) % n for x in A_t))
        if ng < best: best = ng
    return best

def diff_profile(A, n):
    c = [0] * (n // 2 + 1)
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            d = (A[j] - A[i]) % n
            if d > n - d: d = n - d
            c[d] += 1
    return tuple(c[1:])

def fourier_max_err(A, B, n):
    mx = 0.0
    for xi in range(1, n // 2 + 1):
        ca = sum(math.cos(2 * math.pi * xi * a / n) for a in A)
        sa = sum(math.sin(2 * math.pi * xi * a / n) for a in A)
        cb = sum(math.cos(2 * math.pi * xi * b / n) for b in B)
        sb = sum(math.sin(2 * math.pi * xi * b / n) for b in B)
        mx = max(mx, abs((ca*ca + sa*sa) - (cb*cb + sb*sb)))
    return mx

def main():
    data = json.loads(pathlib.Path("witnesses/homometric_k6_n6_28.json").read_text())
    assert data["k"] == 6 and data["n_range"] == [6, 28]
    classes = data["noncomp_classes"]
    assert len(classes) == 1393, f"expected 1393 classes, got {len(classes)}"
    max_err = 0.0
    triples = 0
    quads = 0
    for cl in classes:
        n = cl["n"]
        members = [tuple(m) for m in cl["members"]]
        assert len(members) == cl["size"] >= 2
        if len(members) == 3: triples += 1
        if len(members) == 4: quads += 1
        assert len({canonical_dihedral(m, n) for m in members}) == len(members)
        base_dp = diff_profile(members[0], n)
        assert list(base_dp) == cl["diff_profile"]
        for m in members[1:]:
            assert diff_profile(m, n) == base_dp
            max_err = max(max_err, fourier_max_err(members[0], m, n))
    assert max_err < 1e-11, f"Fourier mismatch {max_err}"
    assert triples == 28 and quads == 5, f"unexpected counts triples={triples}, quads={quads}"
    # Independently re-enumerate n=10..17 from scratch to verify zero omitted classes
    counts_by_n = {row["n"]: row["hom_noncomp"] for row in data["summary_by_n"]}
    for n in range(10, 18):
        orbits = {canonical_dihedral((0,) + r, n) for r in itertools.combinations(range(1, n), 5)}
        by_p = defaultdict(list)
        for o in orbits: by_p[diff_profile(o, n)].append(o)
        h = [c for c in by_p.values() if len(c) >= 2]
        if n == 12:
            nc = 0
            for c in h:
                reps = {min(o, canonical_dihedral(tuple(x for x in range(12) if x not in o), 12)) for o in c}
                if len(reps) >= 2: nc += 1
        else:
            nc = len(h)
        assert nc == counts_by_n[n], f"recount mismatch at n={n}"
    print(f"PHYSICA_HOMOMETRIC_K6_PASS classes={len(classes)} triples={triples} quads={quads} max_fourier_err={max_err:.3e}")

if __name__ == "__main__":
    main()
