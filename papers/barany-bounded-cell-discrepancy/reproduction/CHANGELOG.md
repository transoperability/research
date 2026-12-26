# Changelog

## 1.0.1 (2026-12-24)
Post-release critical repair (builds on v1.0.0, doi:10.5281/zenodo.25551322):
- **M1 (CRITICAL):** Changed `min` to `max` in the definitions of `disc_BC(L)` and `disc_X(L)`, added per-line definitions (`R4`), corrected the $n=5$ worked example, and supplied the inner-parallel count for Case (c) (`disc_BC(H_j) = |2r - 4j + 2| <= 2(n-2)`).
- **M2:** Added direct proof of Valtr's count `k^2` from the definition (removing any unverified error claim against Bárány p. 3) and dropped the uncited "Pach--Tóth" attribution.
- **M3 & R1:** Added a self-contained **Cone setup** paragraph with exact identities `disc_X(L_1) = m + k_2 - 1`, `disc_X(L_2) = m + k_1 - 1`, removing the cited eq. (3) dependency in the slope-1/2 proof.
- **M4:** Added one-sentence justifications for `G*` simplicity/planarity (`lem:aug`) and distinct red-line intersections (`lem:red`).
- **M5:** Printed explicit `n = 6` (`|X|=5`, `[3,3,3,3,0,0]`) and `n = 7` (`|X|=8`, `[0,4,4,3,3,2,2]`) witnesses in Theorem 2.
- **M6:** Demoted the strictly weaker slope-1/4 theorem to Remark `rem:quarter`.
- **M7 & R2:** Aligned Lean scope, version/DOI metadata, and `liminf`/`limsup` asymptotic phrasing.

## 1.0.0 (2026-12-23)
- Initial complete manuscript confirming Imre Bárány's closing remark $\operatorname{disc}_{BC}(n) = 2(n-2)$ (`arXiv:2609.23203v1`, 19 Sep 2026) with uniqueness of Case (c) (Theorem 1).
- Added two-pencil upper bound $\operatorname{disc}_X(n) \le \lfloor(2n+1)/3\rfloor < n-2$ for $n \ge 8$ (small witnesses for $n = 5, 6, 7$) and asymptotic ratio $1/3$ (Theorem 2), plus a calm remark on Valtr's odd-$n$ tangent count.
- Added crossing-lemma-free Euler lower bounds $\operatorname{disc}_X(n) \ge \max(1, \lceil(n-6)/4\rceil)$ (Theorem 3) and $\operatorname{disc}_X(n) \ge \lceil(n-2)/2\rceil$ with exact $\operatorname{disc}_X(5) = 2$ (Theorem 4).
- Packaged strict dual-mode Python verifiers, ISO C99 verifiers, and Lean 4.35.0 proof sources.

## 1.0.0 (2026-12-23, post-release review revision)
- Updated Lean companion file to `proof_files/BravoLM10BaranyDiscXHalfN_Node1Verified.lean` adding `(hk : k >= 3)` to `cone_k_plus_2m_ge_n`.
- Stated `k = k_1 + k_2 >= 3` explicitly in Lemma `lem:aug` and fixed the minor `L_0 : y = 0` prose sign swap in Theorem 2's proof.
- Cleaned header comments in `proof_files/` and `verification/` to remove internal role labels.

## 1.0.0 (2026-12-23, pre-flight comment cleanup)
- Cleaned header comment in `proof_files/BravoLM10BaranyDiscXHalfN_Node1Verified.lean` (no proof or theorem changes).
