## 1.0.7 (2026-12-25)
- Repaired Theorem almost_simple (b) for odd p: replaced non-normal C_out U C_sigma with the full Frobenius orbit union (Union_{r=0}^{k-1} sigma^r(C_out)) U C_sigma (size 210 at q=9). Added full conjugation-closure checks and 90/90 failure negative control in verify_v15_almost_simple_psl2q.py (RUN_V15_ALMOST_SIMPLE.txt).
- Closed Frobenius-trace case gaps in Theorem all_psl2q (a)-(b) and fixed conjugation-invariant notation in Theorem almost_simple (a).
- Cited Wilson (2009, Section 3.3) for simplicity of PSL(2,q) and Aut(PSL(2,q))=PGammaL(2,q), and narrowed scope phrasing to "no input from [J]".
- Completed wreath-product support-transport step in Theorem conj:D and explicit [S, sigma] subgroup normality argument in Theorem almost_simple (b).
- Added homomorphism/closure checks for phi_outer in verify_v12_simple_selectors.py, added Salix-Wood authors to [MAGQ], clarified isomorphic factor grouping in Corollary uncond, and updated Table 2 caption and archive docs.
- Note on 1.0.4-1.0.5: introduced verify_v14_all_psl2q.py (all PSL(2,q)) and verify_v15_almost_simple_psl2q.py (PGL(2,q), PGammaL(2,q)).

# Changelog

## 1.0.6 — 2026-12-23
- Post-release review fix in Abstract (p. 1): replaced "for ten small groups" with "in ten cycle decompositions of nine small abelian groups" to match Table 1 (where $C_6$ and $C_2 \times C_3$ are isomorphic).
- Consolidated manifests to a single archive-root `SHA256SUMS` (removed nested `verification/*/SHA256SUMS` copies) and updated `README.md` / `paper/main.tex` accordingly.

## 1.0.3 — 2026-12-16
- Added `verification/finite/verify_v13_psl_family.py` and `verification/finite/RUN_V13_PSL_FAMILY.txt`: verified explicit unconditional selectors for `PSL(2,8)` (`9A` of size `56`, `7A` of size `72`, stabilizer `504` of `1,512` in `PGammaL(2,8)`, with negative controls `2A`, `3A`, `9A u 9B u 9C` all having stabilizer `1,512`) and for `PSL(2,p)` (`p in {5,7,11,13}`, unipotent class `pA` of size `(p^2-1)/2` with stabilizer `|PSL(2,p)|` in `PGL(2,p)` and full generation, plus negative controls `pA u pB` and `2A`).
- Added Proposition 10 (unconditional single-class selector `pA` proved for all primes `p >= 5` via matrix conjugation over `F_p` and `Aut(PSL(2,p)) = PGL(2,p)`, plus `PSL(2,8)` selectors) and updated Table 2 and Corollary 13 (unconditional realization for all finite abelian x `{A_6, PSL(2,8)} u {PSL(2,p) : p >= 5 prime}` products) in `paper/main.tex`.
- Updated `README.md`, `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, and all `SHA256SUMS` manifests for version `1.0.3` (16 pages).

## 1.0.2 — 2026-12-16
- Added `verification/finite/verify_v12_simple_selectors.py` and `verification/finite/RUN_V12_SELECTORS.txt`: verified direct BFS generation of `A_5 x A_5` by `D^(2)(A_5)` (order `3,600`), explicit selector `7A` (size `24`) and full `D^(2)(PSL(2,7))` stabilizer (`28,224` of `225,792`, `0` swaps, generates `PSL(2,7)^2`) for `PSL(2,7)`, and two-class selector `3A u 5A` (size `112`, stabilizer `360` of `1,440`) for `A_6` (proving every single conjugacy class of `A_6` has stabilizer `>= 720`).
- Added Proposition 9 and Corollary 12 (unconditional realization for all finite abelian x `{A_5, PSL(2,7), A_6}` products) in `paper/main.tex`, and fixed the minor `Proposition~\ref{thm:mil38}` -> `Theorem~\ref{thm:mil38}` reference in the proof of Theorem 10.
- Updated `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, and `SHA256SUMS` manifests for version `1.0.2` (14 pages).

## 1.0.1 — 2026-12-16
- Updated the Saki citation in `paper/main.tex` (Introduction and bibliography) to `arXiv:2611.35041v2` and noted the sharp order-72 bound (`F_3^2 \rtimes Q_8`).
- Refined the leading raw docstring of `verification/finite/verify_v11_quandle_abelian_semisimple.py` to record the class-selector hypotheses of Theorems 2–3, Militaru Corollary 3.2 attribution for Theorem 1, and `doi:10.5281/zenodo.24983028` (v1.0.1).
- Updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `paper/main.tex` to clean version `1.0.1` and regenerated all `SHA256SUMS` manifests.

## 1.0.0 — 2026-12-09
- First public release.
