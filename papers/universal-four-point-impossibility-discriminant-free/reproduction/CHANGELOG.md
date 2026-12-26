## 1.0.1 (2026-12-20)
- Resolved Section 5(i) (incorporating the post-release review of 20 December 2026): proved that the interior B/S and S/C phase boundaries $v=d-sM$ and $v=M^2d/(2M-d)$ hold independently of $k\ge 2$, added the fixed-$d$ seam sensitivity result (differentiable at B/S; strict downward jump $a_2(M,z)>a_2(s,z)$ at S/C) and exact witness $(s,M,d,k)=(1/5,4/5,4/25,3)$ with $v=16/225$ and slopes $2125568/4100625$, $3973/820125$.
- Updated References [21] and [22] to archived editions `10.5281/zenodo.25432241` and `10.5281/zenodo.25432919`.

# Changelog

## 1.0.0 — 2026-12-20

- Proved the universal master chain for $a_2(r,u) = \sum_{j=0}^{2k-2}(j+1)u^j r^{2k-2-j}$ for all integers $k \ge 2$ and $0 < w < u < r$.
- Extended asymmetric four-point impossibility (Theorem 1), discriminant-free regime (B) global dual admissibility (Theorem 2), regime (C) dominance and strict concavity (Theorem 3), and regime (S) margin (Corollary 1) from $k = 2$ to all even central moments $\mathbb{E}[Y^{2k}]$.
- Added pure rational verifier `verify_mmv_all_even_moments.py` (`9/9` checks passed, `144/144` master-chain instances, `81/81` parameter triples per regime and order).
- Added vector figure `fig1_all_even_moments.pdf` with provenance generator stored in `raw/make_fig1.py`.
