"""Independent edge-orientation geometry check for the four 12-partitions of K_12.

On edge uv (u < v), agent a cuts at c_a = (rank_a + 1) / (n + 1) measured from u.
Agent a's piece at u holds [0, c_a); its piece at v holds (c_a, 1].
Pieces of agents i (at u) and j (at v), u != v, can meet only on edge uv,
and are disjoint iff c_i < c_j (for u < v). Reversing orientation flips all cuts.
"""
from fractions import Fraction
import importlib.util
import itertools
import pathlib
import sys

def main() -> None:
    import sys
    if len(sys.argv) > 1:
        sys.stderr.write(f"UNKNOWN_ARG={sys.argv[1]}\n")
        raise SystemExit(2)
    target = pathlib.Path(__file__).with_name("verify_k12_cover.py")
    spec = importlib.util.spec_from_file_location("k12_data", target)
    mod = importlib.util.module_from_spec(spec)
    if spec is None or spec.loader is None:
        raise SystemExit(1)
    spec.loader.exec_module(mod)
    n, m = 4, 12
    flat = mod.K12_FLAT
    perms = mod.PERMS4
    if len(flat) != m * (m - 1) // 2:
        raise SystemExit(1)
    cut = {}
    idx = 0
    for u in range(m):
        for v in range(u + 1, m):
            p = perms[flat[idx]]
            idx += 1
            for r, a in enumerate(p):
                cut[(u, v, a)] = Fraction(r + 1, n + 1)

    def disjoint(cdict, i, u, j, v):
        if u == v:
            return False
        if u < v:
            return cdict[(u, v, i)] < cdict[(u, v, j)]
        return cdict[(v, u, j)] < cdict[(v, u, i)]

    total = m * (m - 1) * (m - 2) * (m - 3)
    for label, cdict in [
        ("from lower vertex", cut),
        ("from higher vertex", {k: 1 - val for k, val in cut.items()}),
    ]:
        bad = 0
        for vs in itertools.permutations(range(m), n):
            if all(disjoint(cdict, i, vs[i], j, vs[j]) for i in range(n) for j in range(i + 1, n)):
                bad += 1
        print(f"orientation {label}: injective vertex choices checked {total}, pairwise-disjoint choices = {bad}")

if __name__ == "__main__":
    main()
