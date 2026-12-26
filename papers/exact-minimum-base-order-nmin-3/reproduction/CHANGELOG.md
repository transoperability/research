# Changelog

## 1.0.2 — 2026-12-22
- Post-release review fix in Section 2, Lemma 1(2) and its proof: restricted hypothesis from $h\in A$ to $h\in A\setminus A_2$ (excluding the 3-vertex path counterexample $x$--$h$--$y$ with $k_h=3, k_x=k_y=1$, where $N_G(h)$ is the edge of $H$ subdivided by $h$ itself rather than an independent set).
- Replaced the proof parenthetical in Lemma 1(2) with `(here u != h because h not in A_2, so h--x--u--y--h is a genuine 4-cycle in G)`.
- Added clarifying note `(hence h in A \ A_2)` in the proof of Theorem 2 where $d_h(k)\ge 4$ is already enforced; Theorem 2, Theorems 3–4, Table 1, and $n_{\min}(3)=14$ remain unchanged.
- Added `CHANGELOG.md` and updated metadata (`version`, `date-released`, Concept DOI `10.5281/zenodo.25441681`).
- `verify_h111.py` is unchanged (byte-identical SHA-256).

## 1.0.1 — 2026-12-20
- Prior published version (`doi:10.5281/zenodo.25445289`).

## 1.0.0 — 2026-12-20
- Initial published version (`doi:10.5281/zenodo.25441682`).
