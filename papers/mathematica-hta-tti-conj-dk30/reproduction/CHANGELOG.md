# Changelog

## 1.0.2 (2026-12-23)
- Post-release review: fixed leftover `k=29` merge lengths and allocation caps in `verification/exhaustive_search_dk30.py` (`top29_merge` keeps 30 entries, `bot28_merge` keeps 29, upper caps `29 -> 30`, lower caps `28 -> 29`, including `q_lo2` in `disjoint_gap`).
- Replaced the invalid `if r2 > c1: continue` skip at all four branching levels (`branch_bounds_dc`, `refined_bounds_for_dc`, `third_level_split`, `fourth_level_split`) with an exact unbounded-knapsack upper-envelope recursion over partitions of `r_2` into paths of size `<= c_1`, combined via `(max, +)`-convolution.
- Updated `verification/expected.txt`, `verification/verify_hta_dk30.py` (now dynamically parses `expected.txt` and adds boundary spider checks at `n=86` and `n=167`), Abstract, Lemma 2(b), Remark 4, and `README.md` to the repaired scan counts: `900,063` internal prunings, `20,320` leaves, `8,645` tight configurations (last tight order `n=167`, none for `168 <= n <= 175`), `4,798` decoupled + `1,029` disjoint + `2,818` coupled (worst margin `-1`), `1,762` tight three-branch configurations, `4,388,520` checks, `0` failures.
- Corrected Lemma 2(a) by removing the false equality clause on `L(T) = L(P_n)` and adding a direct proof of strictness `D_30(T) < D_30(P_n)` for non-path branches at `n >= 122` via the identity gap and the equality case of `F_15`.
- Fixed Lemma 2 proof first sentence (`> 0` to `>= 0` for even `n` with branch size `n/2`), aligned the rooted-tree DP check at `n=60`, updated Concept DOI metadata to `doi:10.5281/zenodo.25412531`, referenced `thm:main` in the Introduction, and maintained a single `SHA256SUMS` file.

## 1.0.1 (2026-12-22)
- Post-release review: restricted Abstract, Introduction, Lemma 2(b), and Theorem 3 (including Case 2) strictly to the certified finite range 60 <= n <= 175, explicitly marking the Case 2 extension to n >= 176 as open.
- Added a concise justification of monotonicity of S_q^*(s; n) in Lemma 2(a) proof and documented the >120 s runtime of `verification/exhaustive_search_dk30.py` in Remark 4 and README.md.
- Standardized clean Version 1.0.1 metadata across `paper/main.tex`, `README.md`, and `CITATION.cff`; removed bare acronym from keywords; updated Acknowledgments and Use of AI Tools to standard verbatim text; replaced legacy manifest with a single `SHA256SUMS`.

## 1.0.0 (2026-12-16)
- Verified Tamura--Palacios--Petojevic Conjecture 7.2 at k=30 for 60 <= n <= 175 with complete path uniqueness in that range.
- Proved parity-split path lower bounds L(P_{2m}) = 2240, L(P_{2m+1}) = 2255 (D_30(P_{2m}) = 30m^2 - 450m, D_30(P_{2m+1}) = 30m^2 - 420m - 225) and unique balanced allocation (15, 15).
- Resolved small-order decoupling breakdown across 60 <= n <= 121 via disjointness-coupled (d, c_1) branching-depth bounds with multi-level refinement over r_2 in {1, 2, 3, 4, 5} up to fourth-level (d_4, c_{1,4}) splitting (worst margin -1).
- Verified with pure-integer exact-arithmetic dual-mode script across 60 <= n <= 175.
