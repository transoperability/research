"""Pure-integer verifier for R(B4,B7) (1.0.4-rc1):
1) Exhaustive 1-vertex extension exclusion for both LMPV_21_red and IND_21_red.
2) Exact enumeration of admissible degree distributions under Delta_R = 9.
3) Negative controls verifying extension detection on a 20-vertex subgraph.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(str(msg))


def count_one_vertex_extensions(adj):
    n = len(adj)
    forb_s = [0] * n
    forb_t = [0] * n
    red_adj = [0] * n
    blue_adj = [0] * n
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u][v]:
                red_adj[u] |= 1 << v
                red_adj[v] |= 1 << u
                cr = sum(1 for x in range(n) if x != u and x != v and adj[u][x] and adj[v][x])
                if cr >= 3:
                    forb_s[u] |= 1 << v
                    forb_s[v] |= 1 << u
            else:
                blue_adj[u] |= 1 << v
                blue_adj[v] |= 1 << u
                cb = sum(1 for x in range(n) if x != u and x != v and not adj[u][x] and not adj[v][x])
                if cb >= 6:
                    forb_t[u] |= 1 << v
                    forb_t[v] |= 1 << u

    sols = []

    def bt(i, s_mask, t_mask):
        if i == n:
            sols.append(s_mask)
            return
        if (s_mask & forb_s[i]) == 0:
            s_nbrs = s_mask & red_adj[i]
            if s_nbrs.bit_count() <= 3:
                ok = True
                m = s_nbrs
                while m:
                    lsb = m & -m
                    u = lsb.bit_length() - 1
                    if ((s_mask | (1 << i)) & red_adj[u]).bit_count() > 3:
                        ok = False
                        break
                    m ^= lsb
                if ok:
                    bt(i + 1, s_mask | (1 << i), t_mask)
        if (t_mask & forb_t[i]) == 0:
            t_nbrs = t_mask & blue_adj[i]
            if t_nbrs.bit_count() <= 6:
                ok = True
                m = t_nbrs
                while m:
                    lsb = m & -m
                    u = lsb.bit_length() - 1
                    if ((t_mask | (1 << i)) & blue_adj[u]).bit_count() > 6:
                        ok = False
                        break
                    m ^= lsb
                if ok:
                    bt(i + 1, s_mask, t_mask | (1 << i))

    bt(0, 0, 0)
    return len(sols)


def enumerate_delta9_distributions():
    # Coefficients of 3 * [(d - 10)^2 + (d % 2)/3] for d in 5..9:
    # d=5: 76, d=6: 48, d=7: 28, d=8: 12, d=9: 4; RHS = 3 * 44 = 132.
    coeffs = (76, 48, 28, 12, 4)
    degs = (5, 6, 7, 8, 9)
    valid = []
    for n5 in range(23):
        for n6 in range(23 - n5):
            for n7 in range(23 - n5 - n6):
                for n8 in range(23 - n5 - n6 - n7):
                    n9 = 22 - n5 - n6 - n7 - n8
                    counts = (n5, n6, n7, n8, n9)
                    if sum(d * c for d, c in zip(degs, counts)) % 2 != 0:
                        continue
                    if sum(k * c for k, c in zip(coeffs, counts)) <= 132:
                        valid.append(counts)
    return valid


def main():
    if len(sys.argv) != 1:
        print(f"Usage: python3 {Path(sys.argv[0]).name}", file=sys.stderr)
        sys.exit(2)
    w = json.loads(ROOT.joinpath("witnesses", "witnesses_b4b7.json").read_text())
    lmpv = w["LMPV_21_red"]
    ind = w["IND_21_red"]
    require(len(lmpv) == 21 and len(ind) == 21, "expected 21-vertex witnesses")

    ext_lmpv = count_one_vertex_extensions(lmpv)
    ext_ind = count_one_vertex_extensions(ind)
    require(ext_lmpv == 0, f"expected 0 extensions for LMPV_21_red, got {ext_lmpv}")
    require(ext_ind == 0, f"expected 0 extensions for IND_21_red, got {ext_ind}")

    delta9 = enumerate_delta9_distributions()
    expected_delta9 = [
        (0, 0, 0, 0, 22),
        (0, 0, 0, 2, 20),
        (0, 0, 0, 4, 18),
        (0, 0, 1, 0, 21),
        (0, 0, 1, 2, 19),
    ]
    require(delta9 == expected_delta9, f"delta9 mismatch: {delta9}")

    # Negative controls:
    # 1) Deleting vertex 20 from LMPV_21_red leaves a 20-vertex graph that DOES admit 1-vertex extensions.
    sub20 = [row[:20] for row in lmpv[:20]]
    ext_sub20 = count_one_vertex_extensions(sub20)
    require(ext_sub20 >= 1, "negative control sub20 unexpectedly had 0 extensions")

    # 2) Relaxing B7 constraint on IND_21_red by deleting vertex 20 also admits >= 1 extension.
    ind20 = [row[:20] for row in ind[:20]]
    ext_ind20 = count_one_vertex_extensions(ind20)
    require(ext_ind20 >= 1, "negative control ind20 unexpectedly had 0 extensions")

    print(
        "RAMSEY_104_VERIFIED "
        f"ext_lmpv={ext_lmpv} ext_ind={ext_ind} "
        f"delta9_dists={len(delta9)} neg_ctrl=2/2"
    )


if __name__ == "__main__":
    main()
